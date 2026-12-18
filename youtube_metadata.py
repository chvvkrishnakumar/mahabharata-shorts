"""Build video details from the actual script and the rendered chapters."""
import json
import re
from pathlib import Path

GROUPS = json.loads(Path(__file__).with_name("topics.json").read_text(encoding="utf8"))
TOPICS = {title: topic for group in GROUPS for title, topic in group["topics"].items()}
BATCHES = {tuple(group["topics"]): group["title"] for group in GROUPS}
SPELLINGS = {
    'Bhishma': 'Bheeshma', 'Arjuna': 'Arjun', 'Bhima': 'Bheem',
    'Drona': 'Dronacharya', 'Yudhishthira': 'Yudhishthir', 'Karna': 'Karn',
    'Duryodhana': 'Duryodhan', 'Draupadi': 'Panchali', 'Krishna': 'Sri Krishna',
    'Ghatotkacha': 'Ghatotkach', 'Ashwatthama': 'Ashwathama',
}
NAMES = set(SPELLINGS) | set("""
Shantanu Ganga Devavrata Shakuntala Bharata Satyavati Amba Parashurama Shikhandi
Vyasa Vidura Gandhari Kunti Pandu Madri Dhritarashtra Nakula Sahadeva Ekalavya
Shakuni Hidimbi Abhimanyu Subhadra Jarasandha Nala Damayanti Hanuman Shiva
Savitri Satyavan Yama Yaksha Virata Jayadratha Balarama Sanjaya Satyaki
Sthuna Shakuntala Kuru Chitrangada Mandavya Pritha Duhshala Ashwatthama Nagas
Adhiratha Ulupi Bakasura Jara Shishupala Hanuman Durvasa Satyavan Jayadratha
Shalya Iravan Alambusha Samba Vaishampayana Takshaka Yadavas Dwaraka
Vishnu Parikshit Janamejaya Astika Kurukshetra Chakravyuha Indraprastha
""".split())


def keywords(topics, text, short):
    names = list(dict.fromkeys(w for w in re.findall(r"[A-Za-z]+", " ".join(topics)+" "+text)
                               if w in NAMES))
    tags = ["Mahabharata", "Mahabharat", "Mahabharata in English",
            "Mahabharata Shorts" if short else "Mahabharata compilation", *topics]
    if any(t in ("Karma Yoga", "The restless mind", "Bhakti Yoga", "Vishvarupa",
                 "Arjuna's dilemma") for t in topics):
        tags.extend(["Bhagavad Gita", "Bhagavad Gita in English"])
        names.insert(0, "BhagavadGita")
    tags.extend(n for n in names[:5] if n != "BhagavadGita")
    tags.extend(SPELLINGS[n] for n in names[:3] if n in SPELLINGS)
    tags = list(dict.fromkeys(tags))
    while sum(len(t)+3 for t in tags) > 450:
        tags.pop()
    focus = names[0] if names else "IndianEpic"
    return tags, f"#Mahabharata #{focus} " + ("#Shorts" if short else "#IndianEpic" if names else "#Mahabharat")


def short_details(number, title, book):
    parts = re.split(r"^\s*##[ \t]+", book, flags=re.M)
    body = next((p.partition("\n")[2] for p in parts
                 if p.partition("\n")[0].replace("**", "").strip().endswith(title)
                 and re.match(rf"(?:episode\s+)?0*{number}\b", p.replace("**", "").strip(), re.I)), "")
    lines = [line.split("|", 2)[2].strip() for line in body.splitlines()
             if line.count("|") >= 2 and not line.lstrip().startswith("#")]
    topic = TOPICS.get(title, title)
    tags, hashtags = keywords([topic], " ".join(lines), True)
    hook = lines[0] if lines else title
    if len(lines)>1 and lines[1].split()[0] not in {"He", "She", "They", "His", "Her", "It", "That", "Then"}:
        hook += " " + lines[1]
    description = (f"{hook}\n\nMahabharata in English · Episode {number} · {topic}\n"
                   f"An illustrated retelling of the Indian epic.\n\n{hashtags}")
    return description, tags


def compilation_details(chapters):
    titles = tuple(title for _, _, title in chapters)
    topics = [TOPICS.get(t, t) for t in titles]
    headline = BATCHES.get(titles) or (topics[0] if len(topics)==1 else f"{topics[0]} to {topics[-1]}")
    numbers = [n for _, n, _ in chapters]
    if len(numbers)==1:
        label = f"Episode {numbers[0]}"
    elif numbers == list(range(numbers[0], numbers[-1]+1)):
        label = f"Episodes {numbers[0]}–{numbers[-1]}"
    else:
        label = "Selected episodes"
    tags, hashtags = keywords(topics, "", False)
    title = f"{headline} | Mahabharata {label}"
    if len(title)>100:
        title = f"Mahabharata in English | {label}"
    times = "\n".join(f"{ts} Episode {n} · {t}" for ts,n,t in chapters)
    desc = f"{headline}\nMahabharata in English · {label}\n\nChapters\n{times}\n\n{hashtags}"
    return title, desc, tags
