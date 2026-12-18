"""Publish one scheduled portrait Reel via Instagram Login. Never post from a manual run."""
import json
import os
import re
import subprocess
import sys
import time
from contextlib import contextmanager
from datetime import datetime, timedelta, timezone
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from urllib.error import HTTPError

from automate import BOOK_PATH, OUTPUT_DIR, load_state, parse_episodes, run_daily, save_state
from youtube_metadata import short_details

RELEASE = "reels-transfer"
IST = timezone(timedelta(hours=5, minutes=30))


def graph(token, path, **fields):
    data = urlencode(fields).encode() if fields else None
    req = Request("https://graph.instagram.com/v25.0/" + path, data=data,
                  headers={"Authorization": "Bearer " + token})
    try:
        with urlopen(req, timeout=60) as response:
            return json.load(response)
    except HTTPError as exc:
        raise RuntimeError(f"Instagram API returned HTTP {exc.code}. Check permissions and token.") from None


def gh(*args):
    env = {k: v for k, v in os.environ.items() if not k.startswith("INSTAGRAM_")}
    return subprocess.check_output(["gh", *args], text=True, env=env).strip()


@contextmanager
def transfer(path):
    # The only public asset is the approved portrait. Never attach credentials or entire folders.
    if path.resolve().parent != OUTPUT_DIR.resolve() or path.is_symlink() or path.suffix != ".mp4":
        raise ValueError("Expected an MP4 in output.")
    name = f"reel-{os.environ['GITHUB_RUN_ID']}-{os.environ['GITHUB_RUN_ATTEMPT']}.mp4"
    asset = OUTPUT_DIR / name
    asset.hardlink_to(path)
    try:
        gh("release", "upload", RELEASE, str(asset))
        url = f"https://github.com/{os.environ['GITHUB_REPOSITORY']}/releases/download/{RELEASE}/{name}"
        yield url
    finally:
        asset.unlink(missing_ok=True)
        gh("release", "delete-asset", RELEASE, name, "--yes")


def caption(n, title):
    desc, _ = short_details(n, title, BOOK_PATH.read_text(encoding="utf-8-sig"))
    hook = desc.split("\n\n")[0]
    tags = desc.splitlines()[-1].replace("#Shorts", "#MahabharataStories")
    return f"{hook}\n\nEpisode {n} · {title}\nMahabharata in English\nWatch on YouTube · youtube.com/@playeruknown007\n\n{tags}"


def portrait(n):
    # A fresh Actions checkout contains only this run's outputs. Never use a landscape compilation.
    for path in OUTPUT_DIR.glob(f"*_Episode-{n:02d}-*.mp4"):
        if not path.name.endswith(("-Landscape.mp4", "-partial.mp4")):
            return path
    return run_daily(n, landscape=False)


def main():
    if os.getenv("GITHUB_EVENT_NAME") != "schedule" or os.getenv("GITHUB_REF") != "refs/heads/main":
        raise RuntimeError("Reels are only enabled for scheduled main runs.")
    token = os.environ.pop("INSTAGRAM_ACCESS_TOKEN", "")
    expected = os.environ["INSTAGRAM_USERNAME"].lstrip("@").lower()
    if not token or not expected:
        raise RuntimeError("Missing Instagram credentials.")
    identity = graph(token, "me?fields=user_id,username")
    if identity["username"].lower() != expected:
        raise RuntimeError("Instagram account mismatch. Publishing blocked.")
    user_id = str(identity["user_id"])
    if not user_id.isdecimal():
        raise RuntimeError("Invalid user ID.")
    state = load_state()
    reels = state.setdefault("reels", {})
    today = datetime.now(IST).date().isoformat()
    if any(item.get("date") == today for item in reels.values()):
        print("Already published a Reel today.")
        return
    episodes = parse_episodes()
    n = next((n for n in episodes if str(n) not in reels), None)
    if n is None:
        print("No pending Reels.")
        return
    pending = state.get("pending_reel")
    if pending:
        if pending["episode"] != n or pending["user_id"] != user_id:
            raise RuntimeError("Review pending Reel before changing the queue.")
        status = graph(token, pending["container"]+"?fields=status_code")["status_code"]
        if status == "PUBLISHED":
            reels[str(n)] = {"date": today, "confirmed": True}
            del state["pending_reel"]
            save_state(state)
            return
        if status not in ("ERROR", "EXPIRED"):
            raise RuntimeError("Previous publication uncertain. Check Instagram before retrying.")
    video = portrait(n)
    with transfer(video) as url:
        container = graph(token, user_id+"/media", media_type="REELS",
                          video_url=url, caption=caption(n, episodes[n]), share_to_feed="true")["id"]
        if not re.fullmatch(r"[0-9]+", container):
            raise RuntimeError("Invalid container ID.")
        for _ in range(20):
            time.sleep(15)
            status = graph(token, container+"?fields=status_code")["status_code"]
            if status == "FINISHED":
                break
            if status != "IN_PROGRESS":
                raise RuntimeError("Instagram could not process the Reel.")
        else:
            raise RuntimeError("Timed out waiting for Instagram.")
    state["pending_reel"] = {"episode": n, "container": container, "user_id": user_id}
    save_state(state)
    media = graph(token, user_id+"/media_publish", creation_id=container)
    reels[str(n)] = {"date": today, "instagram_id": media["id"]}
    del state["pending_reel"]
    save_state(state)
    print(f"Published Reel {n}.")


if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        print(f"::error::Reel publishing stopped ({type(error).__name__}). Check Meta authorization, pending state and temporary release assets.", file=sys.stderr)
        sys.exit(1)
