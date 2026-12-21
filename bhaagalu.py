"""Searchable Telugu and romanized episode titles, tags and chapter markers."""
import json
import re
from functools import lru_cache
from pathlib import Path

from youtube_metadata import NAMES, SPELLINGS, TOPICS

ROOT = Path(__file__).resolve().parent


def names(file):
    return [s.strip() for line in (ROOT/file).read_text().splitlines() for s in line.split('|')]


NAMES_LATIN = names('bhaagalu.txt')
NAMES_TELUGU = names('spoken.txt')
HOOKS = {
    1: 'శంతనుడిని పెళ్లి చేసుకోవడానికి గంగ పెట్టిన షరతు ఏమిటి?',
    2: 'ఏడుసార్లు మౌనంగా ఉన్న శంతనుడు ఎనిమిదోసారి ఎందుకు మాట తప్పాడు?',
    3: 'గంగ తన బిడ్డల్ని నదిలో ఎందుకు వదిలేసింది?',
    4: 'బాణాలతో గంగానదిని ఆపిన ఆ యువకుడు ఎవరు?',
    5: 'సింహం పిల్ల పళ్లు లెక్కించిన బాలుడే భరత మహారాజు ఎలా అయ్యాడు?',
    6: 'యుద్ధానికి ముందే కురుక్షేత్రం పుణ్యభూమి ఎలా అయింది?',
    7: 'సత్యవతి కోసం దేవవ్రతుడు భీష్మ ప్రతిజ్ఞ ఎందుకు చేశాడు?',
    9: 'బాణాల మీద పడుకున్నా భీష్ముడు తన ప్రాణాలు ఎలా నిలుపుకున్నాడు?',
}


def name(number):
    return NAMES_LATIN[number-1] if 1 <= number <= len(NAMES_LATIN) else f'Bhaagam {number}'


def spoken_name(number):
    return NAMES_TELUGU[number-1] if 1 <= number <= len(NAMES_TELUGU) else f'భాగం {number}'


@lru_cache(maxsize=1)
def scripts():
    return json.loads((ROOT/'telugu.json').read_text(encoding='utf8'))


def discover(numbers, kind):
    topics = [list(TOPICS.values())[n-1] for n in numbers if 0 < n <= len(TOPICS)]
    focus = []
    others = []
    for topic in topics:
        if topic in ('Karma Yoga', 'The restless mind', 'Bhakti Yoga', 'Vishvarupa', "Arjuna's dilemma"):
            focus.append('BhagavadGita')
        people = [w for w in re.findall('[a-zA-Z]+', topic) if w in NAMES]
        focus.extend(people[:1])
        others.extend(people[1:])
    focus = list(dict.fromkeys(focus + others))
    medium = {'short':'TeluguShorts', 'reel':'TeluguReels', 'compilation':'TeluguStories'}[kind]
    hashtags = ['మహాభారతం', 'Mahabharatam', medium, *(focus[:2] or ['TeluguMythology'])]
    tags = ['Mahabharatam', 'Mahabharata in Telugu', 'మహాభారతం', 'Telugu mythology',
            *focus[:4], *(SPELLINGS[w] for w in focus[:3] if w in SPELLINGS),
            *topics[:3], *(name(n) for n in numbers[:3]), *(spoken_name(n) for n in numbers[:3])]
    first = numbers[0]
    hook = HOOKS.get(first) or scripts()[str(first)]['lines'][0]
    if first == 7 and len(numbers) == 1:
        hook = 'సత్యవతి తండ్రి అడిగిన ఒక్క ప్రశ్నకు శంతనుడు ఎందుకు మౌనంగా తిరిగొచ్చాడు?'
    return hook, ' '.join('#'+tag for tag in hashtags), list(dict.fromkeys(tags))


def short_metadata(number, paired):
    numbers = [number, number+1] if paired else [number]
    label = '–'.join(f'{n:02d}' for n in numbers)
    topics = ' · '.join(spoken_name(n) for n in numbers)
    title = f'{topics} | Mahabharatam Telugu {label} #Shorts'
    if len(title) > 100:
        title = f'{spoken_name(number)} | Mahabharatam Telugu {label} #Shorts'
    hook, hashtags, tags = discover(numbers, 'short')
    lines = '\n'.join(f'{n}. {name(n)} · {spoken_name(n)}' for n in numbers)
    description = f'{hook}\n\nMahabharatam – Chinna Kathalu · Telugu audio · English captions\n{lines}\n\n{hashtags}'
    return title, description, ['MahabharatamChinnaKathalu', *tags]


def chapters_metadata(chapters):
    numbers = [n for _, n, _ in chapters]
    label = f'Bhaagam {numbers[0]}'
    if len(numbers)>1:
        label = f'Bhaagaalu {numbers[0]}–{numbers[-1]}' if numbers==list(range(numbers[0], numbers[-1]+1)) else 'Enchukunna Kathalu'
    hook, hashtags, tags = discover(numbers, 'compilation')
    title = f'{spoken_name(numbers[0])} | Mahabharatam Telugu | {label}'
    times = '\n'.join(f'{ts} {n}. {name(n)} · {spoken_name(n)}' for ts,n,_ in chapters)
    return title, f'{hook}\n\nMahabharatam · {label} · Telugu audio · English captions\n\n{times}\n\n{hashtags}', ['MahabharatamBhaagalu', *tags]
