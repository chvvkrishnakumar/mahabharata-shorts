"""Keep the next 24 hours of releases queued in YouTube Studio."""
import os
import subprocess
import sys
from datetime import datetime, time, timedelta, timezone

from automate import IST, load_state, parse_episodes, pending_groups

SHORT_TIMES = (time(7), time(10), time(13), time(14, 15), time(15, 30))
LEAD = timedelta(minutes=10)


def release(item):
    stamp = item.get("publish_at") or item["uploaded_at"]
    return datetime.fromisoformat(stamp.replace("Z", "+00:00")).astimezone(IST)


def plan(state, episodes, now):
    now = now.astimezone(IST)
    shorts = state["shorts"]
    if any(item.get("schedule_confirmed") is False
           for item in [*shorts.values(), *state["compilations"]]):
        print("::warning::YouTube queue paused. Review unconfirmed release in YouTube Studio.")
        return "idle", None
    uploaded = {n: release(shorts[str(n)]) for n in episodes
                if shorts.get(str(n), {}).get("youtube_id")}
    batch = pending_groups(episodes, state)[:5]
    videos = {shorts[str(n)]["youtube_id"]: at for n, at in uploaded.items()}
    comp_days = {release(c).date() for c in state["compilations"] if c.get("youtube_id")}
    for day in (now.date(), now.date() + timedelta(days=1)):
        times = [dt for dt in videos.values() if dt.date() == day]
        if len(uploaded) < len(episodes) and len(times) < len(SHORT_TIMES):
            for clock in SHORT_TIMES:
                at = datetime.combine(day, clock, IST)
                if now + LEAD <= at <= now + timedelta(days=1) and at > max(times, default=now):
                    return "short", at
        at = datetime.combine(day, time(16, 45), IST)
        if (now + LEAD <= at <= now + timedelta(days=1) and day not in comp_days
                and len(batch) == 5 and all(uploaded[n] < at for group in batch for n in group)):
            return "compilation", at
    return "idle", None


def reel_due(state, now):
    return time(7) <= now.time() < time(14, 15) and not any(
        item.get("date") == now.date().isoformat() for item in state.get("reels", {}).values())


def fill():
    episodes = parse_episodes()
    for _ in range(6):
        mode, at = plan(load_state(), episodes, datetime.now(IST))
        if not at:
            break
        stamp = at.astimezone(timezone.utc).isoformat()
        print(f"Queueing {mode} for {at.isoformat()}", flush=True)
        subprocess.run([sys.executable, "-B", "-u", "automate.py", "--stateless-landscape",
                        "--skip-landscape" if mode == "short" else "--landscape-only",
                        "--publish-at", stamp], check=True)


if __name__ == "__main__":
    if sys.argv[1:] == ["--fill"]:
        fill()
    else:
        state, now = load_state(), datetime.now(IST)
        mode, at = plan(state, parse_episodes(), now)
        reel = reel_due(state, now)
        print(f"YouTube={mode}, release={at}, Reel due={reel}")
        with open(os.environ["GITHUB_OUTPUT"], "a") as output:
            print(f"mode={mode}", file=output)
            print(f"reel={str(reel).lower()}", file=output)
