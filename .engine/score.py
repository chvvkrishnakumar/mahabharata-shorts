"""Original, scene-aware instrumental accompaniment. No external samples."""
from array import array
from bisect import bisect_right
from functools import lru_cache
from math import exp, sin, sqrt, tau
import re
import subprocess

RATE = 24000
PHRASES = {
    'calm': ((7, 12, 14, 12), (15, 14, 12, 7), (5, 7, 12, 7)),
    'sorrow': ((15, 14, 12, 7), (10, 7, 5, 3), (7, 5, 3, 0)),
    'tension': ((0, 7, 10, 7), (3, 5, 7, 12), (12, 10, 7, 5)),
    'hope': ((7, 12, 14, 19), (15, 19, 17, 14), (12, 14, 15, 12)),
}


def mood(text):
    for name, pattern in [
        ('sorrow', r'death|died|dead|lost|grief|tears|wept|sorrow|mourn\w*|farewell'),
        ('tension', r'battle\w*|war|fought|fight\w*|kill\w*|attack\w*|rage|anger|curse\w*|danger|revenge|arrows?'),
        ('hope', r'victory|bless\w*|hope|joy|rejoic\w*|peace|miracle|sunrise|triumph\w*'),
    ]:
        if re.search(r'\b(' + pattern + r')\b', text, re.I):
            return name
    return 'calm'


@lru_cache(maxsize=64)
def tone(kind, pitch):
    hz = 146.8324 * 2 ** (pitch / 12)
    length = {'drone': 7, 'string': 4, 'pulse': .7}[kind]
    sound = array('f')
    for k in range(int(RATE * length)):
        t = k / RATE
        x = tau * hz * t
        if kind == 'drone':
            voice = (sin(x) + .55*sin(1.003*x) + .35*sin(2*x) + .13*sin(3*x))
            value = voice * sin(tau*t/(2*length))**2
        elif kind == 'string':
            x += .37*exp(-t*22) + .045*sin(tau*4*t)
            value = (sin(x) + .32*sin(2.002*x)*exp(-2*t) + .16*sin(3*x)*exp(-4*t))
            value *= (1-exp(-110*t))*exp(-1.28*t)
        else:
            value = sin(x - 4*exp(-27*t)) * exp(-9*t) * min(1, t*110)
        sound.append(value * min(1, (length-t)*20))
    return sound


def compose(pcm, ends, lines, episode):
    bed = array('f', [0]) * len(pcm)
    duration = len(pcm) / RATE

    def play(start, kind, pitch, gain):
        offset = round(start*RATE)
        note = tone(kind, pitch)
        for j in range(max(0, -offset), min(len(note), len(bed)-offset)):
            bed[offset+j] += gain * note[j]

    beat = 60 / (68 + (episode % 4)*2)
    for index in range(int(duration / 3.5)+2):
        play(index*3.5-3, 'drone', 0, .48)
        play(index*3.5-1.5, 'drone', 7, .23)
    for bar in range(int(duration / (4*beat))+1):
        start = bar * 4 * beat
        scene = min(len(lines)-1, bisect_right(ends, start+.35))
        feel = mood(lines[scene])
        notes = PHRASES[feel][(bar+episode) % 3]
        for i, pos in enumerate((0, 1.5, 2, 3.25)):
            if i == 1 and feel in ('sorrow', 'calm'):
                continue
            t = start + pos*beat
            play(t, 'string', notes[i], .85 if i == 0 else .58)
            play(t+.29, 'string', notes[i], .12)
        if feel == 'tension':
            for pos in (0, 1.5, 2, 3.5):
                play(start+pos*beat, 'pulse', -12, .95 if pos == 0 else .52)

    # Use 50 ms windows with lookahead and slow release between spoken lines.
    block = RATE//20
    levels = [sqrt(sum(x*x for x in pcm[i:i+block])/block)
              for i in range(0, len(pcm), block)]
    level = .55
    music = array('h')
    for i, offset in enumerate(range(0, len(pcm), block)):
        speech = max(levels[i:i+3]) > 240
        goal = .52 if speech else 1
        end = level + (goal-level)*(.82 if speech else .065)
        for j, val in enumerate(bed[offset:offset+block]):
            t = (offset+j)/RATE
            fade = min(1, t/.65, (duration-t)/1.4)
            music.append(round(650*val*fade*(level+(end-level)*j/block)))
        level = end
    return music


def mix(ff, folder, pcm, ends, lines, episode):
    music = compose(pcm, ends, lines, episode)
    dest = folder/'soundtrack.wav'
    subprocess.run([ff, '-v', 'error', '-y', '-i', folder/'narration.wav',
                    '-f','s16le','-ar',str(RATE),'-ac','1','-i','-',
                    '-filter_complex','[0:a][1:a]amix=inputs=2:duration=first:normalize=0',
                    '-ar','48000',dest], input=music.tobytes(), check=True)
    return dest
