"""Upload titles, paired Shorts and chapter markers for the channel."""
from pathlib import Path

NAMES = [name.strip() for row in Path(__file__).with_name('bhaagalu.txt').read_text().splitlines()
         for name in row.split('|')]


def name(number):
    return NAMES[number-1] if 1 <= number <= len(NAMES) else f'Bhaagam {number}'


def short_metadata(number, paired):
    numbers = [number, number+1] if paired else [number]
    label = '–'.join(f'{n:02d}' for n in numbers)
    topics = [name(n) for n in numbers]
    title = f"Mahabharatam {label} | {' · '.join(topics)} #Shorts"
    if len(title) > 100:
        title = f'Mahabharatam {label} | {topics[0]} #Shorts'
    lines = [f'{n}. {name(n)}' for n in numbers]
    description = 'Mahabharatam – Chinna Kathalu\n\n' + '\n'.join(lines) + '\n\n#Mahabharatam #Shorts'
    return title, description, ['MahabharatamChinnaKathalu', 'Mahabharatam', *topics]


def chapters_metadata(chapters):
    numbers = [n for _, n, _ in chapters]
    label = f'Bhaagam {numbers[0]}'
    if len(numbers)>1:
        label = f'Bhaagaalu {numbers[0]}–{numbers[-1]}' if numbers==list(range(numbers[0], numbers[-1]+1)) else 'Enchukunna Kathalu'
    topics = [name(n) for n in numbers]
    title = f'Mahabharatam | {label} | {topics[0]}'
    times = '\n'.join(f'{ts} {n}. {name(n)}' for ts,n,_ in chapters)
    return title, f'Mahabharatam · {label}\n\n{times}\n\n#Mahabharatam', ['MahabharatamBhaagalu','Mahabharatam',*topics[:8]]
