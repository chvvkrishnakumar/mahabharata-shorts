"""Render the series in Telugu with English captions, or an English standalone story."""
import math
import re
import subprocess
import sys
import tempfile
from array import array
from datetime import datetime
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import os
from functools import lru_cache

ROOT = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / '.engine'))
os.environ.setdefault('DYLD_FALLBACK_LIBRARY_PATH','/opt/homebrew/lib:/usr/local/lib:/usr/lib')
from cairosvg.surface import PNGSurface
from cairosvg.parser import Tree
from imageio_ffmpeg import get_ffmpeg_exe
from storypot import Bookends
from bhaagalu import name as episode_name
import widescreen
import staging
import cinema
import telugu
from epic import CAST, ALIASES, PLACES, epic
from lake_art import vow_scene, scene, g, o, lotus, halo, G, C, ease, doc, lake

ff = get_ffmpeg_exe()
FPS, RATE = 24, 24000
SAMPLES = RATE // FPS
MODEL = ROOT / '.voice/kokoro-int8-multi-lang-v1_0'
RUNNER = ROOT / '.voice' / ('linux' if sys.platform.startswith('linux') else '') / 'bin/sherpa-onnx-offline-tts'

def narrate(line, path, sid=18, speed=1.07):
    text = line.strip('“”').replace("’","'").replace('…',',')
    text = re.sub(r"\bDad's\b", "Dads", text).replace('slip-ons','slipons')
    lexicon = str(MODEL/'lexicon-us-en.txt') + ',' + str(ROOT/'.engine/story-lexicon.txt')
    pending = path.with_suffix('.pending.wav')
    cmd = [RUNNER, '--kokoro-model=model.int8.onnx','--kokoro-tokens=tokens.txt',
           '--kokoro-voices=voices.bin',f'--kokoro-lexicon={lexicon}', '--num-threads=4',
           f'--sid={sid}',f'--speed={speed}',f'--output-filename={pending.resolve()}',text]
    result = subprocess.run(cmd,cwd=MODEL,capture_output=True,text=True)
    if result.returncode or 'OOV word skipped' in result.stderr+result.stdout:
        raise ValueError(result.stderr+result.stdout)
    pending.replace(path)


def decode(ff, path):
    pcm = subprocess.check_output([ff, "-v", "error", "-i", path, "-vn",
                                   "-ac", "1", "-ar", str(RATE), "-f", "s16le", "-"])
    if not pcm:
        raise ValueError(f"No audio in {path}. Try --silent or --audio.")
    return pcm


def trim_take(data):
    # Keep consonants on both sides of the detected speech.
    samples = memoryview(data).cast("h")
    first = next((i for i,v in enumerate(samples) if abs(v)>200),None)
    if first is None:
        raise ValueError("Silent speech take")
    tail = next(i for i,v in enumerate(reversed(samples)) if abs(v)>200)
    return data[2*max(0,first-960):2*(len(samples)-max(0,tail-1680))]


def svg(art,wide=False):
    xml=doc(art)
    if wide:
        xml=xml.replace('width="720" height="1280"', 'width="1280" height="720" viewBox="-440 0 1600 900"',1)
    canvas=PNGSurface(Tree(bytestring=xml.encode()),None,96)
    return Image.frombytes('RGBA',(1280,720) if wide else (720,1280),canvas.cairo.get_data(),'raw','BGRa')
@lru_cache(None)
def background(warm):
    return svg(lake(warm)).convert('RGB')
@lru_cache(8)
def wide_background(warm,place):
    return svg(widescreen.scenery(warm,place),True).convert('RGB')
@lru_cache(None)
def shade():
    im=Image.new('RGBA',(720,1280))
    d=ImageDraw.Draw(im)
    for y in range(736,1280):
        d.line((0,y,720,y),(7,22,34,round(255*min(1,(y-736)/176))))
    d.line((242,892,337,892),'#c39556',2)
    d.line((383,892,478,892),'#c39556',2)
    d.polygon([(360,881),(372,892),(360,903),(348,892)],'#ffce70')
    return im


def encode_movie(dest,cards,ends,samples,draw_frame,wide=False,language="tel"):
    name=dest.stem
    temp=dest.with_name(name+'-partial.mp4')
    cmd=[ff,'-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720' if wide else '720x1280','-r',str(FPS),'-i','-','-i',cards.audio,
         '-c:v','libx264','-threads','3','-crf','17','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-metadata:s:a:0','language='+language,'-disposition:a:0','default','-movflags','+faststart',temp]
    start=0
    with subprocess.Popen(cmd,stdin=subprocess.PIPE) as proc:
        cards.write(proc.stdin)
        for i,end in enumerate(ends):
            print(name,i+1,flush=True)
            for k in range(start,end):
                chunk=samples[k*SAMPLES:(k+1)*SAMPLES]
                level=min(1,math.sqrt(sum(v*v for v in chunk)/len(chunk))/4200)
                frame=draw_frame(i,(k-start)/max(1,end-start-1),level)
                proc.stdin.write(frame.tobytes())
            start=end
        cards.write(proc.stdin,closing=True)
    if proc.returncode: raise RuntimeError('encoding failed')
    subprocess.run([ff,'-v','error','-xerror','-i',temp,'-map','0:v','-map','0:a','-f','null','-'],check=True)
    temp.replace(dest)


VOICES = {'narrator':(3,1.05), 'yaksha':(16,1.02), 'king':(18,1.03), 'bhishma':(13,1.03)}
VOICES.update({name:(spec[2],1.03) for name,spec in CAST.items()})
SHOTS = dict(zip('yaksha fallen meeting king bhima arjuna mothers heart madri blessing miracle brothers'.split(),range(12)))
VOW = {'prince','palace','father','warrior','river','destiny'}
SIGHTS = set(CAST) | PLACES | set(SHOTS) | VOW | {'lake','lotus','stars','sunrise'}


def parse(text):
    lines = [(i,s.strip()) for i,s in enumerate(text.splitlines(),1)
             if s.strip() and not s.strip().startswith('#')]
    if len(lines)<2 or '|' in lines[0][1]:
        raise ValueError('Put a title on the first line and at least one scene below it.')
    beats=[]
    assigned={}
    for n,s in lines[1:]:
        fields=[v.strip() for v in s.split('|')]
        if len(fields)!=3 or not fields[2]:
            raise ValueError(f'Line {n} needs Speaker | scene | spoken words')
        voice,shot,line=fields
        voice,shot=voice.lower(),shot.lower()
        if not voice or not shot:
            raise ValueError(f'Line {n} needs a speaker and scene.')
        voice=ALIASES.get(voice,voice)
        shot='+'.join(ALIASES.get(part.strip(),part.strip()) for part in shot.split('+'))
        if shot=='auto':
            shot=voice if voice in CAST else 'lake'
        if voice not in VOICES:
            if voice not in assigned:
                choices = ['king','yaksha','bhishma','narrator']
                assigned[voice] = choices[len(assigned)%len(choices)]
                print(f'Line {n}: using the {assigned[voice]} voice for {voice}.')
            voice = assigned[voice]
        pair=shot.count('+')==1 and all(name in CAST for name in shot.split('+'))
        if shot not in SIGHTS and not pair:
            fallback = ['sunrise','lake','stars','lotus'][len(beats)%4]
            print(f'Line {n}: no artwork for {shot}. Using {fallback}.')
            shot = fallback
        if not re.search('[a-zA-Z]',line) or line.startswith('-'):
            raise ValueError(f'Line {n} needs English dialogue starting with a word or quote.')
        beats.append((n,voice,shot,line,layout(line,n)))
    # Location shots follow a named character when present in this story.
    cast={name for _,speaker,shot,_,_ in beats for name in [speaker,*shot.split('+')] if name in CAST}
    for i,(n,speaker,shot,line,style) in enumerate(beats):
        if shot in ('forest','boat','river'):
            names=[name for name in cast if re.search(r'\b'+re.escape(name)+r'\b',line,re.I)]
            if speaker in CAST:
                names=[speaker]
            if shot=='boat' and not names and {'shantanu','ganga'}<=cast and 'satyavati' not in cast:
                names=['shantanu','ganga']
            if names:
                beats[i]=(n,speaker,shot+':'+ '+'.join(sorted(names)[:2]),line,style)
    return lines[0][1],beats


def layout(line,n):
    words=line.split()
    for size in range(52,31,-2):
        font=ImageFont.truetype(os.getenv('SERIES_SERIF','Georgia Bold.ttf'),size)
        rows=[]
        for word in words:
            if rows and font.getlength(rows[-1]+' '+word)<=590:
                rows[-1]+=' '+word
            else:
                rows.append(word)
        if len(rows)<=3 and all(font.getlength(r)<=590 for r in rows):
            if len(rows)>1 and len(rows[-1].split())==1:
                prev=rows[-2].split()
                if len(prev)>1 and font.getlength(prev[-1]+' '+rows[-1])<590:
                    rows[-1]=prev.pop()+' '+rows[-1]
                    rows[-2]=' '.join(prev)
            return font,rows
    raise ValueError(f'Line {n} is too long. Split it across two scene lines.')


def record(beats,folder,dialogue=None):
    series = dialogue is not None
    if series and len(dialogue) != len(beats):
        raise ValueError("Dialogue and shot counts differ")
    pcm=array('h')
    ends=[]
    for i,(n,voice,shot,line,(_,rows)) in enumerate(beats):
        print(f'Recording {i+1}/{len(beats)}  {voice}',flush=True)
        if series and i==0:
            pcm.extend([0]*(4*SAMPLES))
        take=folder/'voice.wav'
        try:
            if series:
                telugu.speak(dialogue[i],voice,take)
            else:
                narrate(line,take,*VOICES[voice])
        except ValueError as exc:
            skipped=re.findall(r"OOV word skipped: '(.+?)'\s*\n",str(exc))
            if skipped:
                raise ValueError(f'Line {n} needs a different spelling or pronunciation for '+', '.join(skipped)) from None
            raise
        src=array('h',trim_take(decode(ff,take)))
        take.unlink()
        rms=math.sqrt(sum(v*v for v in src)/len(src))
        gain=min(20500/max(map(abs,src)),2320/rms)
        pcm.extend(int(v*gain*min(1,k/120,(len(src)-k)/240)) for k,v in enumerate(src))
        gap=12 if i==len(beats)-1 else (6 if line.endswith('?') else 3)
        if series:
            if i==len(beats)-1:
                gap=12
            elif i==len(beats)-2:
                gap=8
            elif i==0:
                gap=7
        pcm.extend([0]*((-len(pcm))%SAMPLES+gap*SAMPLES))
        ends.append(len(pcm)//SAMPLES)
    subprocess.run([ff,'-v','error','-f','s16le','-ar',str(RATE),'-ac','1','-i','-',
                    '-af','highpass=f=65,loudnorm=I=-20:TP=-4:LRA=8','-ar','48000',
                    folder/'narration.wav'],input=pcm.tobytes(),check=True)
    return ends,pcm


def frame(beat,t,level,wide=False):
    _,voice,shot,_,(font,rows)=beat
    warm=shot in ('palace','father','warrior','destiny','sunrise','bhima','arjuna','mothers','madri','brothers')
    place=shot.partition(':')[0]
    if '+' in place:
        place='pair'
    im=(wide_background(warm,place) if wide else background(warm)).copy()
    if ':' in shot:
        place,people=shot.split(':')
        art=epic(place,t,voice,level,people.split('+'))
    elif shot in PLACES or '+' in shot or (shot in CAST and (shot not in SHOTS or voice==shot)):
        art=epic(shot,t,voice,level)
    elif shot in VOW:
        art=vow_scene(shot,t,level if voice!='narrator' else 0)
    elif shot in SHOTS:
        moving=(voice=='king' and shot in ('king','heart','blessing')) or (voice==shot=='yaksha')
        art=scene(SHOTS[shot],t,level if moving else 0)
    else:
        art=''
        if shot=='stars':
            for j in range(70):
                art+=o((j*113)%717,140+(j*83)%345,1.5+1.25*math.sin(t*6+j),C)
        if shot=='lotus':
            art+=halo(365,526,.96,23*t)+lotus(365,650,3.4,ease(t))
        for j in range(14):
            x=335+125*math.sin(j*8+t*3)
            art+=g(x,590+17*j,1,f'<ellipse rx="{35+23*math.sin(j+t*5)}" ry="2" fill="#94ccbc"/>')
        for j in range(5):
            art+=lotus(12+j*176,802+18*math.sin(j+t*6),.94,ease(t))
    layer=svg(widescreen.compose(art,shot,t) if wide else art,wide)
    im.paste(layer,(0,0),layer)
    if wide:
        return widescreen.caption(im,beat[3])
    im.paste(shade(),(0,0),shade())
    d=ImageDraw.Draw(im)
    for r,row in enumerate(rows):
        d.text((360,1030+(r-(len(rows)-1)/2)*font.size*1.25),row,font=font,
               anchor='mm',fill=G if len(rows)==1 else '#fff3d9')
    return im


def read_episodes(book):
    entries={}
    for part in re.split(r'^[ \t]*##[ \t]+',book,flags=re.MULTILINE)[1:]:
        heading,_,body=part.strip().partition('\n')
        clean=heading.replace('**','').strip()
        match=re.fullmatch(r'(?:episode\s+)?(\d+)(?:\s*[:.\-–—]\s*|\s+)(.+)',clean,re.I)
        if not match:
            raise ValueError(f'Invalid heading "{heading}". Example: ## Episode 1: Title')
        number=int(match[1])
        if number in entries:
            raise ValueError(f'Episode {number} appears twice in Mahabharata.txt.')
        entries[number]=match[2].strip()+'\n'+body.strip()
    if not entries:
        raise ValueError('Add a numbered heading to Mahabharata.txt, for example ## Episode 1: Title')
    return entries


def episodes():
    return read_episodes((ROOT/'Mahabharata.txt').read_text(encoding='utf-8-sig'))


def main():
    text='' if '--episode' in sys.argv else (ROOT/'Daily Story.txt').read_text(encoding='utf-8-sig')
    number=None
    choice=re.fullmatch(r'episode +([0-9]+)',text.strip(),re.I)
    if '--episode' in sys.argv or choice:
        book=episodes()
        if '--episode' in sys.argv:
            index=sys.argv.index('--episode')+1
            if index<len(sys.argv) and not sys.argv[index].startswith('--'):
                answer=sys.argv[index]
            else:
                for number,story in book.items():
                    print(f'{number:02d}  {story.splitlines()[0]}')
                answer=input('Choose an episode number or press Return to cancel > ').strip()
                if not answer:
                    return
        else:
            answer=choice.group(1)
        if not answer.isdigit() or int(answer) not in book:
            raise ValueError('Choose a number listed in Mahabharata.txt.')
        number=int(answer)
        text=f'Episode {number:02d} '+book[number]
    title,beats=parse(text)
    shots=staging.plan(beats,number)
    dialogue = list(telugu.lines(number, beats)) if number is not None else None
    last_number = number
    if '--pair' in sys.argv:
        if number is None or number + 1 not in book or '--landscape' in sys.argv:
            raise ValueError('Pairing needs two consecutive portrait episodes.')
        last_number = number + 1
        _, second = parse(book[last_number])
        shots.extend(staging.plan(second,last_number))
        dialogue.extend(telugu.lines(last_number, second))
        beats.extend(second)
        title = f'Episodes {number:02d}-{last_number:02d} ' + book[number].splitlines()[0]
    wide='--landscape' in sys.argv
    if '--choose-format' in sys.argv:
        answer=input('Format: press Return for portrait (9:16), or type L for landscape (16:9) > ').strip().lower()
        if answer not in ('','p','portrait','l','landscape'):
            raise ValueError('Use P for portrait or L for landscape.')
        wide=answer in ('l','landscape')
    if '--check' in sys.argv:
        print(title, len(beats), 'scenes', '1280x720' if wide else '720x1280')
        return
    out=ROOT/'output'
    out.mkdir(exist_ok=True,parents=True)
    slug=re.sub('[^A-Za-z0-9]+','-',title).strip('-')[:75] or 'Story'
    if wide:
        slug+='-Landscape'
    with tempfile.TemporaryDirectory(dir=ROOT,prefix='.render-') as work:
        folder=Path(work)
        ends,pcm=record(beats,folder,dialogue)
        classic='--classic' in sys.argv
        def draw(i,t,v):
            if classic:return frame(beats[i],t,v,wide)
            start=ends[i-1] if i else 0
            seconds=(start+t*(ends[i]-start-1))/FPS
            return cinema.render(shots[i],beats[i],t,seconds,v,wide)
        if number is None:
            title_take = folder/'title.wav'
            narrate(title,title_take,*VOICES['narrator'])
            takes = [title_take]
            display = title
        else:
            indices = range(number,last_number+1)
            takes = [ROOT/'title_audio'/f'{i:03}.mp3' for i in indices]
            display = ' · '.join(episode_name(i) for i in indices)
        video=folder/(slug+'.mp4')
        audio = folder/'narration.wav'
        if number is not None and '--no-bgm' not in sys.argv:
            from score import mix
            audio = mix(ff, folder, pcm, [end/FPS for end in ends],
                        [beat[3] for beat in beats], number)
        cards = Bookends(audio,takes,display,'Mahabharatam',FPS,ends[-1],
                         portrait=not wide,closing='--continues' not in sys.argv)
        if not classic:
            cards.shot=shots[0]
            cards.final_shot=shots[-1]
        encode_movie(video,cards,ends,pcm,draw,wide,'tel' if number is not None else 'eng')
        dest=out/(datetime.now().strftime('%Y-%m-%d_%H%M%S_%f_')+slug+'.mp4')
        video.rename(dest)
    print('Saved',dest)
    if '--open' in sys.argv:
        subprocess.run(['open',dest],check=True)


if __name__=='__main__':
    try:
        main()
    except (OSError,ValueError,subprocess.CalledProcessError) as exc:
        sys.exit(str(exc))
