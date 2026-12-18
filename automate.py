#!/usr/bin/env python3
"""
Automate Mahabharata video generation (vertical Shorts + compiled landscape videos)
and YouTube uploads using the existing daily.py generator and YouTube Data API v3.

Works both locally on macOS and unattended in GitHub Actions.
Drop this file into the same folder as daily.py, Mahabharata.txt, .engine/, .voice/, and .venv/.
"""

import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
from datetime import datetime, timezone, timedelta
from pathlib import Path
from youtube_metadata import short_details, compilation_details

ROOT = Path(__file__).resolve().parent
PYTHON = ROOT / ".venv" / "bin" / "python"
DAILY_PY = ROOT / "daily.py"
BOOK_PATH = ROOT / "Mahabharata.txt"
OUTPUT_DIR = ROOT / "output"
COMPILATIONS_DIR = OUTPUT_DIR / "compilations"
STATE_PATH = ROOT / "automation_state.json"
CLIENT_SECRET_PATH = ROOT / "client_secret.json"
TOKEN_PATH = ROOT / "token.json"

SCOPES = ["https://www.googleapis.com/auth/youtube.upload"]


def load_state() -> dict:
    if STATE_PATH.exists():
        return json.loads(STATE_PATH.read_text(encoding="utf-8"))
    return {
        "shorts": {},         # "1": {"file": "...", "youtube_id": "...", "uploaded_at": "..."}
        "landscape": {},      # "1": {"file": "..."}
        "compilations": [],   # [{"episodes": [1,2,3], "file": "...", "youtube_id": "..."}]
    }


def save_state(state: dict) -> None:
    pending = STATE_PATH.with_suffix(".pending")
    pending.write_text(json.dumps(state, indent=2)+"\n", encoding="utf-8")
    pending.replace(STATE_PATH)


def parse_episodes() -> dict[int, str]:
    """Read episode numbers and titles from Mahabharata.txt using the same pattern as daily.py."""
    book = BOOK_PATH.read_text(encoding="utf-8-sig")
    entries: dict[int, str] = {}
    for part in re.split(r"^[ \t]*##[ \t]+", book, flags=re.MULTILINE)[1:]:
        heading, _, _ = part.strip().partition("\n")
        clean = heading.replace("**", "").strip()
        match = re.fullmatch(r"(?:episode\s+)?(\d+)(?:\s*[:.\-–—]\s*|\s+)(.+)", clean, re.I)
        if not match:
            continue
        number = int(match[1])
        title = match[2].strip()
        entries[number] = title
    if not entries:
        raise ValueError(f"No episodes found in {BOOK_PATH}")
    return dict(sorted(entries.items()))


def get_ffmpeg() -> str:
    try:
        from imageio_ffmpeg import get_ffmpeg_exe
        return get_ffmpeg_exe()
    except ImportError:
        return "ffmpeg"


def probe_duration_seconds(video_path: Path) -> float:
    """Measure media duration using ffmpeg stderr (no ffprobe binary required)."""
    ff = get_ffmpeg()
    res = subprocess.run(
        [ff, "-i", str(video_path)],
        capture_output=True,
        text=True,
    )
    match = re.search(r"Duration:\s*(\d+):(\d+):(\d+(?:\.\d+)?)", res.stderr)
    if not match:
        raise RuntimeError(f"Could not determine duration of {video_path}")
    h, m, s = int(match[1]), int(match[2]), float(match[3])
    return h * 3600 + m * 60 + s


def format_timestamp(seconds: float) -> str:
    total = max(0, int(seconds))
    h, rem = divmod(total, 3600)
    m, s = divmod(rem, 60)
    if h:
        return f"{h}:{m:02d}:{s:02d}"
    return f"{m:02d}:{s:02d}"


def run_daily(episode: int, landscape: bool = False, pair: bool = False) -> Path:
    """Invoke daily.py for a single episode and return the path to the generated MP4."""
    python_exe = str(PYTHON) if PYTHON.exists() else sys.executable
    cmd = [python_exe, "-B", str(DAILY_PY), "--episode", str(episode)]
    if pair:
        cmd.append("--pair")
    if landscape:
        cmd.append("--landscape")

    mode = "landscape" if landscape else "portrait"
    print(f"[generate] Episode {episode:02d} ({mode}) ...")
    res = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, env={k:v for k,v in os.environ.items() if k not in ("GH_TOKEN", "GITHUB_TOKEN") and not k.startswith(("YOUTUBE_", "INSTAGRAM_"))})
    if res.returncode != 0:
        raise RuntimeError(
            f"daily.py failed for episode {episode} ({mode}):\n{res.stdout}\n{res.stderr}"
        )
    # daily.py prints: "Saved /path/to/file.mp4"
    match = re.search(r"^Saved\s+(.+\.mp4)\s*$", res.stdout, flags=re.MULTILINE)
    if match:
        path = Path(match[1].strip())
        if path.exists():
            return path

    raise RuntimeError(f"Generation succeeded, but output MP4 not found.\nOutput:\n{res.stdout}")


def compile_landscape(ep_files: list[tuple[int, str, Path]], out_path: Path) -> tuple[Path, list[tuple[str, int, str]]]:
    """
    Concatenate multiple 1280x720 landscape MP4 episodes into a single video
    and return (output_path, chapters) where each chapter is (timestamp, ep_num, title).
    """
    COMPILATIONS_DIR.mkdir(parents=True, exist_ok=True)
    ff = get_ffmpeg()

    chapters: list[tuple[str, int, str]] = []
    elapsed = 0.0
    for ep_num, title, path in ep_files:
        chapters.append((format_timestamp(elapsed), ep_num, title))
        elapsed += probe_duration_seconds(path)

    with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False, encoding="utf-8") as f:
        concat_list = Path(f.name)
        for _, _, path in ep_files:
            escaped = str(path.resolve()).replace("'", "'\\''")
            f.write(f"file '{escaped}'\n")

    try:
        # First try lossless stream copy (fast; works since daily.py uses identical encoding settings)
        cmd_copy = [
            ff, "-v", "error", "-y",
            "-f", "concat", "-safe", "0", "-i", str(concat_list),
            "-c", "copy", "-movflags", "+faststart",
            str(out_path),
        ]
        res = subprocess.run(cmd_copy, capture_output=True, text=True)
        if res.returncode != 0:
            # Fallback: re-encode to guarantee matching fps, pixel format, and audio rate
            print("[compile] Stream copy failed, re-encoding compilation ...")
            inputs = []
            for _, _, path in ep_files:
                inputs.extend(["-i", str(path)])
            n = len(ep_files)
            filter_parts = "".join(f"[{i}:v][{i}:a]" for i in range(n))
            filter_complex = f"{filter_parts}concat=n={n}:v=1:a=1[v][a]"
            cmd_re = [
                ff, "-v", "error", "-y",
                *inputs,
                "-filter_complex", filter_complex,
                "-map", "[v]", "-map", "[a]",
                "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p",
                "-c:a", "aac", "-b:a", "128k", "-ar", "48000",
                "-movflags", "+faststart",
                str(out_path),
            ]
            subprocess.run(cmd_re, check=True)
    finally:
        concat_list.unlink(missing_ok=True)

    print(f"[compile] Saved {out_path} ({format_timestamp(elapsed)} total)")
    return out_path, chapters


def store_credentials(creds):
    if not creds.refresh_token:
        raise RuntimeError("Google did not issue a refresh token.")
    with tempfile.NamedTemporaryFile(dir=ROOT, mode="w", delete=False) as tmp:
        tmp.write(creds.to_json())
    Path(tmp.name).replace(TOKEN_PATH)


def get_youtube_client():
    """
    Authenticate via OAuth 2.0.
    In GitHub Actions, reads YOUTUBE_TOKEN_JSON (and optionally YOUTUBE_CLIENT_SECRET_JSON)
    from environment variables. Locally, caches refresh token in token.json.
    """
    try:
        from google.auth.transport.requests import Request
        from google.oauth2.credentials import Credentials
        from google_auth_oauthlib.flow import InstalledAppFlow
        from googleapiclient.discovery import build
    except ImportError as exc:
        raise RuntimeError(
            "Missing YouTube API libraries. Run:\n"
            "  python -m pip install -r requirements-youtube.txt"
        ) from exc

    creds = None
    env_token = os.environ.pop("YOUTUBE_TOKEN_JSON", "").strip()
    if os.environ.get("GITHUB_ACTIONS") and not env_token:
        raise RuntimeError("Missing YOUTUBE_TOKEN_JSON")
    if env_token:
        creds = Credentials.from_authorized_user_info(json.loads(env_token), SCOPES)
    elif TOKEN_PATH.exists():
        creds = Credentials.from_authorized_user_file(str(TOKEN_PATH), SCOPES)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
            # Persist refreshed token locally (in CI, the refresh token itself stays valid)
            if not env_token:
                store_credentials(creds)
        else:
            env_secret = os.environ.get("YOUTUBE_CLIENT_SECRET_JSON", "").strip()
            if env_secret:
                raise RuntimeError(
                    "YOUTUBE_TOKEN_JSON is missing or cannot refresh without interactive login. "
                    "Run `python automate.py --auth-only` on your Mac once and update the YOUTUBE_TOKEN_JSON secret."
                )
            if not CLIENT_SECRET_PATH.exists():
                raise FileNotFoundError(
                    f"Missing {CLIENT_SECRET_PATH}.\n"
                    "Download OAuth 2.0 Desktop App credentials from Google Cloud Console "
                    "and save them as client_secret.json in this folder."
                )
            flow = InstalledAppFlow.from_client_secrets_file(str(CLIENT_SECRET_PATH), SCOPES)
            creds = flow.run_local_server(host="127.0.0.1", port=0, authorization_prompt_message="Complete authorization in your browser.", access_type="offline", prompt="select_account consent")
            store_credentials(creds)

    return build("youtube", "v3", credentials=creds)


def upload_to_youtube(
    youtube,
    video_path: Path,
    title: str,
    description: str,
    tags: list[str],
    privacy: str = "private",
    category_id: str = "24",
    publish_at: str | None = None,
    dry_run: bool = False,
) -> tuple[str, bool]:
    """Return the video ID and whether YouTube confirmed the requested schedule."""
    safe_title = title[:100]
    status_body: dict = {
        "privacyStatus": "private" if publish_at else privacy,
        "selfDeclaredMadeForKids": False,
    }
    if publish_at:
        target = datetime.fromisoformat(publish_at.replace("Z", "+00:00"))
        if target.tzinfo is None or target <= datetime.now(timezone.utc) + timedelta(minutes=3):
            raise ValueError("Publication must be at least three minutes in the future with a timezone.")
        status_body["publishAt"] = publish_at

    if dry_run:
        print(f"[dry-run] Would upload: {video_path.name}")
        print(f"          Title: {safe_title}")
        print(f"          Privacy: {status_body['privacyStatus']}")
        print(f"          Tags: {tags}")
        print(f"          Description:\n{description}\n")
        return "DRY_RUN", True

    from googleapiclient.http import MediaFileUpload

    body = {
        "snippet": {
            "title": safe_title,
            "description": description[:5000],
            "tags": tags,
            "categoryId": category_id,
        },
        "status": status_body,
    }
    media = MediaFileUpload(str(video_path), mimetype="video/mp4", chunksize=-1, resumable=True)
    request = youtube.videos().insert(part="snippet,status", body=body, media_body=media)

    print(f"[upload] Uploading {video_path.name} -> '{safe_title}' ...")
    response = None
    while response is None:
        status, response = request.next_chunk()
        if status:
            print(f"         {int(status.progress() * 100)}%")

    actual = response.get("status", {}).get("privacyStatus", "unknown")
    requested = status_body["privacyStatus"]
    print(f"[upload] YouTube reported visibility: {actual}")
    if actual != requested:
        print(f"::warning::Requested {requested}, received {actual}. Check YouTube Studio.")
    video_id = response["id"]
    print(f"[upload] Done: https://youtu.be/{video_id}")
    confirmed = True
    if publish_at:
        reported = response.get("status", {}).get("publishAt") or ""
        try:
            confirmed = actual == "private" and datetime.fromisoformat(
                reported.replace("Z", "+00:00")) == target
        except ValueError:
            confirmed = False
        print(f"[upload] YouTube publishAt: {reported or 'missing'}")
    return video_id, confirmed


def record_schedule(entry, publish_at, confirmed):
    if publish_at:
        entry["publish_at"] = publish_at
        entry["schedule_confirmed"] = confirmed


def check_confirmation(confirmed):
    if not confirmed:
        raise RuntimeError("YouTube did not confirm publication time. Video ID saved. Review YouTube Studio.")


def next_pending_episode(episodes: dict[int, str], state: dict) -> int | None:
    for ep_num in episodes:
        key = str(ep_num)
        if key not in state["shorts"] or not state["shorts"][key].get("youtube_id"):
            return ep_num
    return None


IST = timezone(timedelta(hours=5, minutes=30))


def pending_groups(episodes, state):
    """Group source chapters by actual YouTube Short, preserving book order."""
    compiled = {n for batch in state["compilations"] for n in batch["episodes"]}
    groups = {}
    for n in episodes:
        video = state["shorts"].get(str(n), {}).get("youtube_id")
        if video and n not in compiled:
            groups.setdefault(video, []).append(n)
    return list(groups.values())


def scheduled_limit(state, landscape, now):
    entries = state["compilations"] if landscape else state["shorts"].values()
    count = len({item["youtube_id"] for item in entries if item.get("youtube_id")
                 and (stamp := item.get("publish_at") or item.get("uploaded_at"))
                 and datetime.fromisoformat(stamp).astimezone(IST).date() == now.date()})
    if landscape and not 16 <= now.hour < 18:
        return "Outside the afternoon compilation window. Keeping the batch queued."
    if count >= (1 if landscape else 5):
        return "Daily upload target already reached."
    return None


def main():
    parser = argparse.ArgumentParser(description="Automate Mahabharata video generation and YouTube upload.")
    parser.add_argument("--episode", type=int, help="Generate and upload a specific episode number.")
    parser.add_argument("--batch-size", type=int, default=5, help="Number of landscape episodes per compilation video (default: 5).")
    parser.add_argument("--compile-now", action="store_true", help="Compile all uncompiled landscape episodes immediately even if below batch size.")
    parser.add_argument("--stateless-landscape", action="store_true", help="For CI/GitHub Actions: only render landscape episodes when a full batch is ready to compile (avoids storing MP4s in git).")
    parser.add_argument("--no-upload", action="store_true", help="Generate and compile videos without uploading to YouTube.")
    parser.add_argument("--dry-run", action="store_true", help="Run generation and print upload metadata without calling YouTube API.")
    parser.add_argument("--privacy", choices=["private", "unlisted", "public"], default="private", help="YouTube privacy status (default: private).")
    parser.add_argument("--category-id", default="24", help="YouTube category ID (24=Entertainment, 27=Education).")
    parser.add_argument("--publish-at", help="Optional ISO-8601 UTC timestamp to schedule publication, e.g. 2026-12-20T12:30:00Z.")
    parser.add_argument("--scheduled", action="store_true", help="Apply the India-time daily upload limits.")
    parser.add_argument("--landscape-only", action="store_true", help="Compile uploaded Shorts without generating another Short.")
    parser.add_argument("--skip-landscape", action="store_true", help="Only generate/upload the vertical Short.")
    parser.add_argument("--auth-only", action="store_true", help="Only run OAuth login and save token.json.")
    args = parser.parse_args()

    if args.batch_size < 1:
        parser.error("Batch size must be positive.")
    if args.auth_only:
        get_youtube_client()
        print("Authentication successful. token.json saved.")
        return

    episodes = parse_episodes()
    state = load_state()

    if args.landscape_only and (args.skip_landscape or args.episode is not None):
        parser.error("Landscape-only runs cannot select a Short or skip landscape.")
    if args.scheduled:
        reason = scheduled_limit(state, args.landscape_only, datetime.now(IST))
        if reason:
            print(reason)
            return
    ep_num = None if args.landscape_only else (
        args.episode if args.episode is not None else next_pending_episode(episodes, state))
    youtube = None

    if ep_num is not None:
        if ep_num not in episodes:
            raise ValueError(f"Episode {ep_num} not found in Mahabharata.txt (available: {list(episodes)})")

        ep_title = episodes[ep_num]
        key = str(ep_num)

        # 1. Generate & upload vertical Short
        short_entry = state["shorts"].get(key, {})
        pair = (args.episode is None and args.stateless_landscape and ep_num >= 7
                and ep_num + 1 in episodes and not state["shorts"].get(str(ep_num+1), {}).get("youtube_id"))
        short_path = Path(short_entry["file"]) if short_entry.get("file") else None
        if not short_entry.get("youtube_id") and (pair or not short_path or not short_path.exists()):
            short_path = run_daily(ep_num, pair=pair)
            if not args.stateless_landscape:
                short_entry["file"] = str(short_path)
            state["shorts"][key] = short_entry
            if not args.dry_run and not args.stateless_landscape:
                save_state(state)

        if not args.no_upload and not short_entry.get("youtube_id"):
            if youtube is None and not args.dry_run:
                youtube = get_youtube_client()
            short_yt_title = f"Mahabharata Ep {ep_num:02d}: {ep_title} #Shorts"
            short_desc, short_tags = short_details(
                ep_num, ep_title, BOOK_PATH.read_text(encoding="utf-8-sig"))
            if pair:
                second = episodes[ep_num+1]
                label = f"Mahabharata Ep {ep_num:02d}–{ep_num+1:02d}"
                short_yt_title = f"{label}: {ep_title} & {second} #Shorts"
                if len(short_yt_title) > 100:
                    short_yt_title = f"{label}: {ep_title[:65]} #Shorts"
                _, extra = short_details(ep_num+1, second, BOOK_PATH.read_text(encoding="utf-8-sig"))
                short_tags = list(dict.fromkeys(short_tags + extra))
                while sum(len(t)+3 for t in short_tags) > 450:
                    short_tags.pop()
                short_desc = (f"{label}\n{ep_num}. {ep_title}\n{ep_num+1}. {second}\n\n"
                              + short_desc.split("\n\n")[0] + "\n\n#Mahabharata #Shorts")
            vid, confirmed = upload_to_youtube(
                youtube,
                short_path,
                title=short_yt_title,
                description=short_desc,
                tags=short_tags,
                privacy=args.privacy,
                category_id=args.category_id,
                publish_at=args.publish_at,
                dry_run=args.dry_run,
            )
            short_entry["youtube_id"] = vid
            if not args.dry_run:
                record_schedule(short_entry, args.publish_at, confirmed)
                short_entry["uploaded_at"] = datetime.now(timezone.utc).isoformat()
                if pair:
                    short_entry.pop("file", None)
                    short_entry["episodes"] = [ep_num, ep_num+1]
                    state["shorts"][str(ep_num+1)] = short_entry.copy()
                state["shorts"][key] = short_entry
                save_state(state)
                check_confirmation(confirmed)

        # 2. Generate landscape version locally (skipped in CI stateless mode until batch is full)
        if not args.skip_landscape and not args.stateless_landscape:
            land_entry = state["landscape"].get(key, {})
            land_path = Path(land_entry["file"]) if land_entry.get("file") else None
            if not land_path or not land_path.exists():
                land_path = run_daily(ep_num, landscape=True)
                land_entry["file"] = str(land_path)
                state["landscape"][key] = land_entry
                if not args.dry_run:
                    save_state(state)
    elif not args.landscape_only:
        print("All episodes in Mahabharata.txt have already been uploaded as Shorts.")

    # 3. Compile landscape batch when ready
    if args.skip_landscape:
        return

    compiled_eps = {e for comp in state["compilations"] for e in comp["episodes"]}

    if args.stateless_landscape:
        groups = pending_groups(episodes, state)
        if not groups or (len(groups) < args.batch_size and not args.compile_now):
            print(f"[compile] {len(groups)}/{args.batch_size} Shorts queued.")
            return
        selected = groups if args.compile_now else groups[:args.batch_size]
        batch_nums = [n for group in selected for n in group]
        ready_landscape = []
        for num in batch_nums:
            path = run_daily(num, landscape=True)
            ready_landscape.append((num, episodes[num], path))
    else:
        ready_landscape = []
        for num, title in episodes.items():
            if num in compiled_eps:
                continue
            entry = state["landscape"].get(str(num))
            if entry and entry.get("file") and Path(entry["file"]).exists():
                ready_landscape.append((num, title, Path(entry["file"])))
        should_compile = (
            len(ready_landscape) >= args.batch_size
            or (args.compile_now and len(ready_landscape) > 0)
        )
        if not should_compile:
            print(
                f"[compile] {len(ready_landscape)}/{args.batch_size} uncompiled landscape episode(s) ready. "
                "Use --compile-now to combine them early."
            )
            return
        ready_landscape = ready_landscape[: args.batch_size] if not args.compile_now else ready_landscape

    start_ep, end_ep = ready_landscape[0][0], ready_landscape[-1][0]
    comp_slug = f"Mahabharata-Ep-{start_ep:02d}-to-{end_ep:02d}-Full.mp4"
    comp_path = COMPILATIONS_DIR / comp_slug
    comp_path, chapters = compile_landscape(ready_landscape, comp_path)

    comp_title, comp_desc, comp_tags = compilation_details(chapters)

    if args.scheduled and scheduled_limit(state, True, datetime.now(IST)):
        print("Compilation missed its publishing window. Keeping the batch queued.")
        return
    comp_record = {
        "episodes": [n for n, _, _ in ready_landscape],
        **({} if args.stateless_landscape else {"file": str(comp_path)}),
        "created_at": datetime.now(timezone.utc).isoformat(),
    }
    if not args.no_upload:
        if youtube is None and not args.dry_run:
            youtube = get_youtube_client()
        vid, confirmed = upload_to_youtube(
            youtube,
            comp_path,
            title=comp_title,
            publish_at=args.publish_at if args.landscape_only else None,
            description=comp_desc,
            tags=comp_tags,
            privacy=args.privacy,
            category_id=args.category_id,
            dry_run=args.dry_run,
        )
        if not args.dry_run:
            record_schedule(comp_record, args.publish_at if args.landscape_only else None, confirmed)
            comp_record["youtube_id"] = vid
            comp_record["uploaded_at"] = datetime.now(timezone.utc).isoformat()
    if not args.dry_run and not args.no_upload:
        state["compilations"].append(comp_record)
        save_state(state)
        check_confirmation(confirmed)


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        sys.exit(f"Error: {exc}")
