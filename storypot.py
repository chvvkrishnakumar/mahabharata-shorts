"""Story Pot opening and closing, timed to the spoken title at 24 kHz."""
from array import array
from functools import lru_cache
from math import sin, cos, exp, pi, ceil, sqrt
from pathlib import Path
import os
import subprocess
import wave

from PIL import Image, ImageDraw, ImageFont
from imageio_ffmpeg import get_ffmpeg_exe

RATE = 24000
CREAM = '#fff1cd'
GOLD = '#ffca70'
NIGHT = '#091529'


@lru_cache(100)
def font(size, serif=False):
    path = os.environ.get('SERIES_SERIF' if serif else 'SERIES_SANS')
    if not path:
        family = 'DejaVuSerif-Bold.ttf' if serif else 'DejaVuSans-Bold.ttf'
        path = Path('/usr/share/fonts/truetype/dejavu') / family
        if not path.exists():
            path = 'Georgia Bold.ttf' if serif else 'Arial Bold.ttf'
    return ImageFont.truetype(str(path),size)


def fit(text,width,height):
    for size in range(78,15,-2):
        face = font(size,True)
        lines = ['']
        for word in text.split():
            line = (lines[-1]+' '+word).strip()
            if face.getlength(line) > width:
                lines.append(word)
            else:
                lines[-1] = line
        if len(lines)*size*1.22 <= height and all(face.getlength(s)<=width for s in lines):
            return lines,face
    raise ValueError('Shorten the display title')


def artwork(size,series,title,closing):
    w,h = size
    cx = w//2
    cy = h//2
    portrait = w<h
    base = Image.new('RGB',size,NIGHT)
    draw = ImageDraw.Draw(base)
    tint = {'Needa Kathalu':(74,31,66),'Maya Kathalu':(11,76,85)}.get(series,(84,40,45))
    for r in range(970,0,-4):
        v = exp(-r*r/202000)
        shade = tuple(round(a+(b-a)*v) for a,b in zip((7,12,27),tint))
        draw.ellipse((cx-r,cy-r-100,cx+r,cy+r-100),shade)
    for inset in (26,34):
        draw.rounded_rectangle((inset,inset,w-inset,h-inset),radius=31,outline='#815d48',width=1)
    for x in (30,w-30):
        for y in (h//2,):
            draw.polygon([(x-6,y),(x,y-14),(x+6,y),(x,y+14)],GOLD)
    # A lacquered pot, painted with a row of small diamonds.
    cy -= 202 if portrait else 155
    pot = Image.new('RGBA',(400,308))
    brush = ImageDraw.Draw(pot)
    brush.ellipse((66,60,334,283), '#aa3731',outline=GOLD,width=6)
    brush.ellipse((77,65,302,259),'#e75d38')
    brush.ellipse((100,79,254,226),'#f68043')
    brush.rectangle((112,27,288,98),'#af342a')
    brush.rounded_rectangle((80,21,320,52),13,fill='#e56132',outline=GOLD,width=7)
    brush.ellipse((94,15,306,41),'#321e31',outline=GOLD,width=4)
    brush.arc((80,41,320,131),8,172,GOLD,9)
    brush.polygon([(72,139),(328,139),(328,198),(72,198)],'#14283c')
    for x in range(100,320,40):
        brush.polygon([(x-15,168),(x,149),(x+15,168),(x,187)],GOLD)
        brush.ellipse((x-4,164,x+4,172),'#c13b2d')
    brush.rounded_rectangle((135,269,265,292),10,fill='#ad3c29',outline=GOLD,width=5)
    pot=pot.resize((168,129),Image.Resampling.LANCZOS)
    base.paste(pot,(cx-84,cy-65),pot)
    for side in (-1,1):
        for j in range(3):
            length=109-25*j
            x=cx+side*89
            draw.line((x,cy+j*9,x+length*side,cy+j*9),fill='#b2804c',width=2)
    draw.text((cx,cy+102),'Story Pot',font=font(46,True),fill=GOLD,anchor='mm')
    draw.text((cx,cy+168),'  '.join(series.upper()),font=font(17),fill='#eed7b8',anchor='mm')
    lines,face=fit('Malli Kaluddaam' if closing else title,w-138,325 if portrait else 183)
    center = cy+(362 if portrait else 281)
    for i,line in enumerate(lines):
        y=center+(i-(len(lines)-1)/2)*face.size*1.19
        draw.text((cx,y),line,font=face,fill=CREAM,anchor='mm')
    return base


def frames(size,series,title,count,fps,closing=False):
    base=artwork(size,series,title,closing)
    w,h=size
    blank=Image.new('RGB',size,NIGHT)
    for k in range(count):
        t=k/fps
        im=base.copy()
        draw=ImageDraw.Draw(im)
        for j in range(44):
            x=(j*181+18*sin(t+j))%w
            y=(j*71-18*t)%h
            if 52<x<w-52 and 52<y<h-52 and (abs(x-w/2)>.39*w or y<h*.12 or y>.88*h):
                r=1.4+sin(t*3+j)
                draw.ellipse((x-r,y-r,x+r,y+r),GOLD)
        for j in range(7):
            phase=(t*.49+j/7)%1
            x=w/2+sin(phase*5+j)*phase*78
            y=h/2-(252 if w<h else 205)-phase*94
            r=(4+j%4)*sin(phase*pi)
            draw.polygon([(x-r,y),(x-r*.2,y-r*.25),(x,y-r*1.6),(x+r*.2,y-r*.25),
                          (x+r,y),(x+r*.2,y+r*.25),(x,y+r*1.6),(x-r*.2,y+r*.25)],CREAM)
        span=round(min(1,t*1.8)*min(w*.3,290))
        y=h//2+(390 if w<h else 258)
        draw.line((w/2-span,y,w/2+span,y),GOLD,2)
        fade=min(1,(k+1)/(fps*.25),(count-k-1)/(fps*.29))
        yield (im if fade>=1 else Image.blend(blank,im,fade)).tobytes()


def decode(path):
    data=subprocess.check_output([get_ffmpeg_exe(),'-v','error','-i',str(path),'-ar',str(RATE),
                                  '-ac','1','-f','s16le','-'])
    return array('h',data)


def bell(pcm,start,hz):
    for j in range(min(RATE,len(pcm)-start)):
        t=j/RATE
        x=2*pi*hz*t
        value=1450*min(1,t*80)*exp(-4*t)*(sin(x)+.32*sin(2.02*x))
        pcm[start+j]=max(-32768,min(32767,pcm[start+j]+round(value)))


class Bookends:
    def __init__(self,wav,takes,title,series,fps,body_frames,skip=0,portrait=False,closing=True):
        self.size=(720,1280) if portrait else (1280,720)
        self.series,self.title,self.fps=series,title,fps
        step=RATE//fps
        intro=array('h',[0])*int(.58*RATE)
        for take in takes:
            voice=decode(take)
            first=next((i for i,v in enumerate(voice) if abs(v)>120),None)
            if first is None:
                raise ValueError('Empty title recording')
            last=next(i for i,v in enumerate(reversed(voice)) if abs(v)>120)
            voice=voice[max(0,first-1152):len(voice)-max(0,last-2160)]
            gain=min(22300/max(map(abs,voice)),2600/sqrt(sum(x*x for x in voice)/len(voice)))
            intro.extend(round(v*gain) for v in voice)
            intro.extend([0]*6000)
        self.start=ceil(max(2.75*fps,(len(intro)+8400)/step))
        intro.extend([0]*(self.start*step-len(intro)))
        bell(intro,0,523.25)
        bell(intro,4350,784)
        body=decode(wav)[skip*step:(skip+body_frames)*step]
        body.extend([0]*(body_frames*step-len(body)))
        for j in range(min(1400,len(body)//2)):
            body[j]=round(body[j]*j/1400)
            body[-1-j]=round(body[-1-j]*j/1400)
        self.tail=round(fps*2.6) if closing else 0
        outro=array('h',[0])*(self.tail*step)
        if closing:
            for j,hz in enumerate((784,659.25,523.25)):
                bell(outro,6800*j,hz)
        self.audio=Path(wav).with_name('story-pot.wav')
        with wave.open(str(self.audio),'wb') as f:
            f.setparams((1,2,RATE,0,'NONE',''))
            for part in (intro,body,outro):
                f.writeframes(part.tobytes())

    def write(self,pipe,closing=False):
        count=self.tail if closing else self.start
        if hasattr(self,'shot'):
            from cinema import titles
            stream=titles(self.size,self.title,count,self.fps,getattr(self,"final_shot",self.shot) if closing else self.shot,closing)
        else:
            stream=frames(self.size,self.series,self.title,count,self.fps,closing)
        for data in stream:
            pipe.write(data)
