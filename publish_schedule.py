"""Select work from the current IST clock, even when cron events arrive late."""
import os
from datetime import datetime, time

from automate import IST, load_state, parse_episodes

SHORT_TIMES = (time(7), time(10), time(13), time(14, 15), time(15, 30))


def plan(state, episodes, now):
    now = now.astimezone(IST)
    clock = now.time()
    if not SHORT_TIMES[0] <= clock < time(18):
        return "idle", False

    def today(entry):
        stamp = entry.get("uploaded_at")
        return bool(entry.get("youtube_id") and stamp and
                    datetime.fromisoformat(stamp).astimezone(IST).date() == now.date())

    shorts = state["shorts"]
    uploaded = {n for n in episodes if shorts.get(str(n), {}).get("youtube_id")}
    due = sum(slot <= clock for slot in SHORT_TIMES)
    mode = "idle"
    if len(uploaded) < len(episodes) and sum(map(today, shorts.values())) < due:
        mode = "short"
    elif clock >= time(16, 45) and not any(map(today, state["compilations"])):
        compiled = {n for batch in state["compilations"] for n in batch["episodes"]}
        if len(uploaded - compiled) >= 5:
            mode = "compilation"

    reels = state.get("reels", {})
    reel_due = clock < time(14, 15) and not any(
        item.get("date") == now.date().isoformat() for item in reels.values())
    return mode, reel_due


if __name__ == "__main__":
    mode, reel = plan(load_state(), parse_episodes(), datetime.now(IST))
    print(f"Scheduled work: YouTube={mode}, Reel due={reel}")
    with open(os.environ["GITHUB_OUTPUT"], "a") as output:
        print(f"mode={mode}", file=output)
        print(f"reel={str(reel).lower()}", file=output)
