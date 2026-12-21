"""Resolve geography and stage directions before encoding either aspect ratio."""
from dataclasses import dataclass
import re
from epic import CAST, ALIASES
from performers import STAGE_CAST
from direction import directed, SPECIAL

@dataclass(frozen=True)
class Shot:
    realm: str
    action: str
    people: tuple
    mood: str
    number: int
    index: int
    arc: str = ""
    children: tuple = ()

HUNT=[
    ('forest','hook','pandu','focus'),
    ('garden','wedding','pandu kunti madri','quiet'),
    ('mountain','travel','pandu kunti madri','quiet'),
    ('forest','track','pandu','focus'),
    ('forest','stags','pandu','focus'),
    ('forest','aim','pandu','focus'),
    ('forest','release','pandu','focus'),
    ('forest','reveal','pandu hermit','fear'),
    ('forest','curse','hermit pandu','rage'),
    ('night','apart','pandu kunti','grief'),
    ('hall','abdicate','pandu dhritarashtra','grief')
]

LESSON=[
    ('bird','drona'),('birdWide','drona'),('pair','drona yudhishthira'),
    ('speak','yudhishthira'),('close','drona'),('pair','bhima yudhishthira arjuna'),
    ('bird','arjuna'),('aim','arjuna'),('track','arjuna'),('speak','arjuna'),
    ('strike','arjuna')
]

LOCATIONS={
    'hall':'court throne crown palace blindfold king dice',
    'river':'river boat',
    'garden':'sisters mothers petals heart-prince',
    'forest':'forest',
    'war':'battlefield duel wheel chariot arrows fallen warrior',
    'night':'stars',
    'mountain':'sunrise destiny blessing miracle',
    'lake':'lake lotus yaksha meeting'
}
SETS={word:realm for realm,words in LOCATIONS.items() for word in words.split()}
NAMES=re.compile(r'\b('+'|'.join(map(re.escape,sorted(set(STAGE_CAST)|set(ALIASES),key=len,reverse=True)))+r')\b',re.I)

def mentions(text):
    return [ALIASES.get(k,k) for k in NAMES.findall(text.lower())]

def unique(names):
    return list(dict.fromkeys(n for n in names if n in STAGE_CAST))

def plan(beats,number=None):
    if number==25 and len(beats)==len(HUNT) and 'single arrow' in beats[0][3]:
        return [Shot(realm,act,tuple(cast.split()),mood,25,i)
                for i,(realm,act,cast,mood) in enumerate(HUNT)]
    if number==39 and len(beats)==len(LESSON) and 'whole tree' in beats[0][3]:
        return [Shot('forest',act,tuple(cast.split()),'focus',39,i)
                for i,(act,cast) in enumerate(LESSON)]
    if number==31 and len(beats)==11 and 'five boys' in beats[0][3]:
        return [Shot(place,action,tuple(cast.split()),mood,31,i)
                for i,(place,action,cast,mood) in enumerate([
            ('forest','homecoming','kunti','grief'), ('garden','spring','pandu madri','quiet'),
            ('garden','embrace','pandu madri','quiet'), ('night','loss','madri','fear'),
            ('forest','pair','madri kunti','grief'), ('forest','speak','madri','grief'),
            ('garden','memory','kunti madri','quiet'), ('forest','twins','nakula sahadeva','grief'),
            ('forest','arms','kunti','grief'), ('forest','gather','kunti','grief'),
            ('hall','homecoming','kunti','quiet')])]
    if number==32 and len(beats)==11 and "children's game" in beats[0][3]:
        return [Shot(place,action,tuple(cast.split()),mood,32,i)
                for i,(place,action,cast,mood) in enumerate([
            ('garden','race','duryodhana bhima','quiet'), ('forest','overtake','bhima duryodhana','quiet'),
            ('forest','tree','bhima duryodhana','quiet'), ('forest','rise','duryodhana','grief'),
            ('forest','children','bhima duryodhana','quiet'), ('forest','childClose','duryodhana','rage'),
            ('hall','pair','yudhishthira bhima arjuna','quiet'), ('hall','crown','yudhishthira','fear'),
            ('hall','pair','duryodhana bhima','rage'), ('river','children','duryodhana','quiet'),
            ('night','childClose','duryodhana','rage')])]
    if number==33 and len(beats)==11 and 'snakebite' in beats[0][3]:
        return [Shot(place,action,tuple(cast.split()),mood,33,i)
                for i,(place,action,cast,mood) in enumerate([
            ('deep','snake','bhima','fear'), ('river','picnic','duryodhana bhima','quiet'),
            ('river','bound','bhima','quiet'), ('deep','sink','bhima','fear'),
            ('deep','bound','bhima','fear'), ('deep','snake','bhima','fear'),
            ('deep','childClose','bhima','fear'), ('deep','swarm','bhima','rage'),
            ('deep','childClose','bhima','rage'), ('deep','breakFree','bhima','rage'),
            ('deep','children','bhima','focus')])]
    if number==34 and len(beats)==11 and 'underwater' in beats[0][3]:
        return [Shot(place,action,tuple(cast.split()),mood,34,i)
                for i,(place,action,cast,mood) in enumerate([
            ('deep','children','bhima','focus'), ('hall','close','kunti','grief'),
            ('hall','four','kunti','fear'), ('hall','speak','kunti','fear'),
            ('garden','children','arjuna yudhishthira','grief'), ('deep','snake','bhima','quiet'),
            ('deep','bowl','bhima','quiet'), ('deep','children','bhima','quiet'),
            ('hall','return','kunti bhima','quiet'), ('hall','childClose','bhima','quiet'),
            ('hall','children','duryodhana bhima','fear')])]
    if number and 1 <= number <= 175:
        if number in SPECIAL:
            raise ValueError(f'Chapter {number} no longer matches its choreography')
        return directed(Shot, beats, number)
    people=[]
    for _,voice,shot,line,_ in beats:
        ids=shot.replace(':','+').split('+')
        people.append(unique([voice,*ids,*mentions(line)]))
    main=unique(n for group in people for n in group)
    here='hall'
    last=[]
    out=[]
    for i,(_,voice,shot,line,_) in enumerate(beats):
        tag=shot.partition(':')[0]
        text=line.lower()
        cast=people[i]
        later=next((g for g in people[i+1:] if g),[])
        if tag in ('forest','river','boat','court','palace','battlefield','lake','throne','duel'):
            here=SETS[tag]
        realm=SETS.get(tag,here)
        if tag in ('arrows','chariot') and here=='forest':realm='forest'
        if 'in the forest' in text:here=realm='forest'
        if 'dice' in text and not cast:cast=unique(['shakuni',*last])
        if tag=='brothers' and not cast:cast=['yudhishthira','bhima','arjuna']
        if tag=='sisters' and not cast and 'amba' in main:cast=['amba','ambika','ambalika']
        if tag=='yaksha':cast=['yaksha']
        if tag=='king' and voice=='king':cast=['yudhishthira']
        if not cast:cast=last[:1] or later[:1]
        mood='quiet'
        if re.search('battle|kill|angry|fight|revenge|burn|arrow|vow|rage',text):mood='rage'
        elif re.search('die|dead|death|lost|tears|pain|left|never|grief|alone',text):mood='grief'
        elif re.search('fear|afraid|shook|curse|shock|terrified',text):mood='fear'
        action='pair' if len(cast)>1 else ('close','full','medium')[(i+(number or 0))%3]
        if voice in CAST and voice in cast:action='speak'
        if tag=='arrows' and cast and cast[0] in ('arjuna','karna','pandu','ekalavya','bhishma','drona','abhimanyu','elder','devavrata','ashwatthama'):
            action='archery'
        elif tag in ('dice','wheel','boat','chariot','lotus','crown','duel','blindfold'):
            action={'chariot':'travel','blindfold':'close'}.get(tag,tag)
        elif tag in ('throne','stars','sunrise','palace','battlefield','river','lake','forest','court') and not people[i] and i%2==0:
            action='vista'
        elif mood=='grief' and action!='pair':action='close'
        elif action=='full':action='track'
        if not cast and action not in ('dice','lotus','wheel','crown'):action='vista'
        if out and (out[-1].action,out[-1].realm)==(action,realm) and action not in ('pair','speak'):
            action='medium' if cast and action!='medium' else 'vista'
        if action=='duel' and len(cast)<2:cast=unique([*cast,*last,*later,*main])[:2]
        if (number,i) in {(24,3),(24,4),(24,6),(24,7),(26,9),(27,2),(27,5),(27,8),(27,9),(30,3)}:
            action='cradle'
            if number==24:realm='river'
            if number==27:realm='hall' if i>6 else 'mountain'
        if (number,i) in {(27,10),(30,9)}:action='twoCradles'
        if cast:last=cast
        out.append(Shot(realm,action,tuple(cast[:3]),mood,number or 0,i))
    return out
