"""Cue sheets for the finished book. Free-form daily stories still use staging.plan."""
from functools import lru_cache
from importlib import import_module
from pathlib import Path
import re
from performers import STAGE_CAST

PLACES = dict(H='hall', G='garden', W='war', F='forest', R='river', N='night',
              M='mountain', L='lake', D='deep')
ARCS = {'river':range(1,11), 'kashi':range(11,21), 'heirs':range(21,31),
        'training':range(35,47), 'flight':range(47,58), 'palace':range(58,69), 'exile':range(69,105),
        'war':range(105,141), 'aftermath':range(141,176)}
SPECIAL = {25,31,32,33,34,39}
SHARED = set("""enter exit approach retreat cross chase circle kneel rise bow salute pray
reach offer take point warn refuse plead recoil grieve turn listen answer whisper argue
command vow reveal hide embrace guard draw aim shoot dodge slash clash fall mourn lift
lower pull push throw catch summon bless vanish stride rally charge drawSword strike
shield ride sail dice wheel crown lotus deer horse snake bird cradle""".split())


@lru_cache(None)
def sheet(arc):
    module = import_module(f'direction.{arc}')
    for name, spec in module.EXTRA.items():
        STAGE_CAST.setdefault(name,spec)
    cues = {}
    for row in Path(__file__).with_name(arc+'.txt').read_text().splitlines():
        if not row.strip() or row.lstrip().startswith('#'):
            continue
        key,*tokens = row.split()
        n = int(key)
        if n in cues or n not in ARCS[arc] or n in SPECIAL:
            raise ValueError(f'Invalid or repeated chapter {n} in {arc}')
        cues[n] = tokens
    return module, cues


def directed(Shot, beats, n):
    arc = next(k for k,r in ARCS.items() if n in r)
    _, cues = sheet(arc)
    tokens = cues.get(n,[])
    if len(tokens) != len(beats):
        raise ValueError(f'Chapter {n}: {len(tokens)} cues for {len(beats)} beats')
    out = []
    for i,(token,beat) in enumerate(zip(tokens,beats)):
        loc,cast,action,*feel = token.split(':')
        roles = cast.split('+')
        people = tuple(x.removeprefix('young') for x in roles)
        unknown = set(people) - STAGE_CAST.keys()
        if unknown:
            raise ValueError(f'{n}.{i+1}: unknown cast {unknown}')
        children = tuple(j for j,x in enumerate(roles) if x.startswith('young'))
        mood = 'quiet'
        for expression,emotion in [('died|death|grief|wept|lost|tears|mourn|farewell|grieve','grief'),
                                   ('fear|afraid|terrified|recoil|shook|curse','fear'),
                                   ('fight|attack|angry|rage|revenge|strike|slash','rage'),
                                   ('arrow|battle|aim|vow|draw|oath','focus')]:
            if re.search(expression,beat[3]+' '+action,re.I):
                mood = emotion
                break
        out.append(Shot(PLACES[loc],action,people,feel[0] if feel else mood,n,i,arc,children))
    return out
