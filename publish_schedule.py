"""Keep the next 24 hours of releases queued in YouTube Studio."""
import os
import subprocess
import sys
from datetime import datetime, time, timedelta, timezone

from automate import IST, load_state, parse_episodes, pending_groups

LEAD = timedelta(minutes=10)


def release(item):
    stamp = item.get("publish_at") or item["uploaded_at"]
    return datetime.fromisoformat(stamp.replace("Z", "+00:00")).astimezone(IST)


def next_slot(first, period, earliest):
    """Skip missed slots without changing the phase or skipping any chapters."""
    if earliest <= first:
        return first
    steps, extra = divmod(earliest - first, period)
    return first + (steps + bool(extra)) * period


def plan(state, episodes, now):
    now = now.astimezone(IST)
    start = datetime.fromisoformat(state["start_at"]).astimezone(IST)
    period = timedelta(hours=state["short_interval_hours"])
    size = state["shorts_per_compilation"]
    if period <= timedelta(0) or size < 1:
        raise ValueError("Invalid release interval or compilation size")
    # Only the active language edition advances the series.
    shorts = state["shorts"]
    compilations = state["compilations"]
    if any(v.get("schedule_confirmed") is False for v in [*shorts.values(), *compilations]):
        print("::warning::YouTube queue paused. Review unconfirmed release in YouTube Studio.")
        return "idle", None

    uploaded = {n: release(shorts[str(n)]) for n in episodes
                if shorts.get(str(n), {}).get("youtube_id")}
    candidates = []
    if len(uploaded) < len(episodes):
        earliest = now + LEAD
        if uploaded:
            earliest = max(earliest, max(uploaded.values()) + period)
        candidates.append((next_slot(start, period, earliest), "short"))

    batch = pending_groups(episodes, state)[:size]
    if len(batch) == size:
        last = max(uploaded[n] for group in batch for n in group)
        # Allow time for all landscape chapters to render on a delayed runner.
        earliest = max(last + period / 2, now + timedelta(minutes=45))
        for item in compilations:
            if item.get("youtube_id"):
                earliest = max(earliest, release(item) + period)
        candidates.append((next_slot(start + period / 2, period, earliest), "compilation"))

    if candidates:
        at, mode = min(candidates)
        if at <= now + timedelta(hours=24):
            return mode, at
    return "idle", None


def reel_due(state, now):
    if state.get("start_at") and now < datetime.fromisoformat(state["start_at"]):
        return False
    return time(7) <= now.time() < time(14, 15) and not any(
        item.get("date") == now.date().isoformat() for item in state.get("reels", {}).values())


def fill(single=False):
    episodes = parse_episodes()
    # One full group plus its compilation per job. Subsequent checks top up the queue.
    for _ in range(1 if single else load_state()["shorts_per_compilation"] + 1):
        state = load_state()
        mode, at = plan(state, episodes, datetime.now(IST))
        if not at:
            break
        stamp = at.astimezone(timezone.utc).isoformat()
        print(f"Queueing {mode} for {at.isoformat()}", flush=True)
        subprocess.run([sys.executable, "-B", "-u", "automate.py", "--stateless-landscape",
                        "--skip-landscape" if mode == "short" else "--landscape-only",
                        "--batch-size", str(state["shorts_per_compilation"]), "--publish-at", stamp], check=True)


if __name__ == "__main__":
    if sys.argv[1:] in (["--fill"], ["--one"]):
        fill(single=sys.argv[1] == "--one")
    else:
        state, now = load_state(), datetime.now(IST)
        mode, at = plan(state, parse_episodes(), now)
        reel = reel_due(state, now)
        print(f"YouTube={mode}, release={at}, Reel due={reel}")
        with open(os.environ["GITHUB_OUTPUT"], "a") as output:
            print(f"mode={mode}", file=output)
            print(f"reel={str(reel).lower()}", file=output)
