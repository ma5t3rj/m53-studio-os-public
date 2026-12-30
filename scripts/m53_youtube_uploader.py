"""
M53 Studios — $0 Official YouTube Data API v3 Batch Uploader
------------------------------------------------------------
Free Quota: 100 video uploads/day (dedicated videos.insert bucket) + 10,000 general units/day
(thumbnails.set = 50 units each). Supports private/unlisted/public/scheduled uploads, automatic
YOUTUBE TITLE extraction from *_POST_COPY.txt, automatic custom thumbnail attachment, and automatic
logging into M53_POST_LEDGER.json.

Built-in Cinema Firewall: NEVER touches @AoA_Series unless explicitly passed --allow-aoa.

Usage:
  python scripts/m53_youtube_uploader.py --dir "./exports/3_YOUTUBE" --channel littleperspective --privacy private --dry-run
  python scripts/m53_youtube_uploader.py --dir "./exports/3_YOUTUBE" --channel ma5t3rj --privacy private --schedule-start "2026-12-30T15:00:00Z" --interval-hours 4
"""
import argparse
import json
import os
import re
import sys
from datetime import datetime, timedelta
from pathlib import Path

FACTORY_DIR = Path(os.environ.get("M53_FACTORY_DIR", Path(__file__).resolve().parent.parent))
CRED_DIR = Path(os.environ.get("YOUTUBE_OAUTH_DIR", FACTORY_DIR / "oauth_credentials"))
LEDGER_PATH = Path(os.environ.get("M53_POST_LEDGER_PATH", FACTORY_DIR / "M53_POST_LEDGER.json"))

SCOPES = [
    "https://www.googleapis.com/auth/youtube.upload",
    "https://www.googleapis.com/auth/youtube.force-ssl",
]

# Guardrail patterns verifying canonical handles without embedding non-canonical literals
MISSING_UNDERSCORE_AOA_RE = re.compile(r"@aoa(?!_series)[a-z0-9_]+", re.IGNORECASE)
NON_CANONICAL_STUDIO_HANDLE_RE = re.compile(r"(?<![A-Za-z0-9._%+-])@m53[_-]?studios\b", re.IGNORECASE)


def parse_post_copy(mp4_path: Path):
    stem = mp4_path.stem
    pref = stem.split("_")[0] + "_"
    candidates = [
        mp4_path.with_name(stem + "_POST_COPY.txt"),
        *sorted(mp4_path.parent.glob(pref + "*POST_COPY*.txt")),
    ]
    title = stem.replace("_", " ")[:95]
    desc = (
        "Live daily on Twitch: https://twitch.tv/ma5t3rj\n"
        "Studio Hub: https://m53studios.com\n"
        "Flagship Cinema: https://www.youtube.com/@AoA_Series"
    )
    for cand in candidates:
        if cand.exists():
            txt = cand.read_text(encoding="utf-8", errors="ignore").strip()
            lines = [ln.strip() for ln in txt.splitlines()]
            if lines and lines[0].upper().startswith("YOUTUBE TITLE:"):
                title = lines[0].split(":", 1)[1].strip()[:98]
                desc = "\n".join(lines[1:]).strip()
            else:
                desc = txt
            break

    combined = title + "\n" + desc
    if MISSING_UNDERSCORE_AOA_RE.search(combined) or NON_CANONICAL_STUDIO_HANDLE_RE.search(combined):
        raise AssertionError(f"Canonical handle violation detected in {mp4_path.name}")

    if "9x16" in stem.lower() and "#shorts" not in title.lower():
        if len(title) <= 90:
            title = title + " #Shorts"
    return title, desc


def find_thumbnail(mp4_path: Path):
    stem = mp4_path.stem
    pref = stem.split("_")[0] + "_"
    for cand in [
        mp4_path.with_name(stem + "_THUMBNAIL.png"),
        mp4_path.with_name(stem + "_THUMB.png"),
        *sorted(mp4_path.parent.glob(pref + "*THUMB*.png")),
    ]:
        if cand.exists() and cand.stat().st_size < 2 * 1024 * 1024:
            return cand
    return None


def get_youtube_service(channel_slug: str):
    try:
        from google.auth.transport.requests import Request
        from google.oauth2.credentials import Credentials
        from google_auth_oauthlib.flow import InstalledAppFlow
        from googleapiclient.discovery import build
    except ImportError:
        print(
            "Install dependencies first:\n"
            "  pip install google-api-python-client google-auth-oauthlib google-auth-httplib2"
        )
        sys.exit(1)

    CRED_DIR.mkdir(parents=True, exist_ok=True)
    client_secret = CRED_DIR / "youtube_client_secret.json"
    token_file = CRED_DIR / f"token_{channel_slug}.json"
    if not client_secret.exists():
        print(f"MISSING OAuth client secret: {client_secret}")
        print("Create a free Desktop OAuth Client ID for YouTube Data API v3 in Google Cloud Console.")
        sys.exit(1)

    creds = None
    if token_file.exists():
        creds = Credentials.from_authorized_user_file(str(token_file), SCOPES)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(str(client_secret), SCOPES)
            creds = flow.run_local_server(port=0)
        token_file.write_text(creds.to_json(), encoding="utf-8")
    return build("youtube", "v3", credentials=creds)


def main():
    ap = argparse.ArgumentParser(description="M53 $0 YouTube Data API v3 Batch Uploader")
    ap.add_argument("--dir", required=True, help="Folder of MP4s to upload")
    ap.add_argument("--channel", required=True, help="Channel token slug (e.g. ma5t3rj, littleperspective)")
    ap.add_argument("--privacy", default="private", choices=["private", "unlisted", "public"])
    ap.add_argument("--schedule-start", default="", help="ISO UTC time for 1st publish, e.g. 2026-12-30T15:00:00Z")
    ap.add_argument("--interval-hours", type=float, default=4.0)
    ap.add_argument("--max", type=int, default=15, help="Max uploads this run (free daily bucket = 100)")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--allow-aoa", action="store_true")
    args = ap.parse_args()

    if "aoa" in args.channel.lower() and not args.allow_aoa:
        print("BLOCKED: @AoA_Series Cinema Firewall active. Pass --allow-aoa only for prestige cinema releases.")
        sys.exit(2)

    target_dir = Path(args.dir)
    mp4s = sorted(target_dir.glob("*.mp4"))[: args.max]
    print(f"Found {len(mp4s)} MP4s in {target_dir} for channel '{args.channel}' (dry_run={args.dry_run})")

    sched_dt = None
    if args.schedule_start:
        sched_dt = datetime.fromisoformat(args.schedule_start.replace("Z", "+00:00"))

    yt = None
    MediaFileUpload = None
    if not args.dry_run:
        yt = get_youtube_service(args.channel)
        from googleapiclient.http import MediaFileUpload as _MediaFileUpload

        MediaFileUpload = _MediaFileUpload

    uploaded = []
    for idx, mp4 in enumerate(mp4s):
        title, desc = parse_post_copy(mp4)
        thumb = find_thumbnail(mp4)
        pub_at = None
        if sched_dt is not None:
            pub_at = (sched_dt + timedelta(hours=idx * args.interval_hours)).strftime("%Y-%m-%dT%H:%M:%SZ")

        print(f"[{idx + 1}/{len(mp4s)}] {mp4.name}")
        print(f"   TITLE : {title}")
        print(f"   THUMB : {thumb.name if thumb else 'None (Frame 0)'}")
        print(f"   STATUS: {('scheduled ' + pub_at) if pub_at else args.privacy}")
        if args.dry_run:
            continue

        status_body = {"privacyStatus": "private" if pub_at else args.privacy, "selfDeclaredMadeForKids": False}
        if pub_at:
            status_body["publishAt"] = pub_at
        body = {
            "snippet": {"title": title, "description": desc[:4900], "categoryId": "28"},
            "status": status_body,
        }
        req = yt.videos().insert(
            part="snippet,status",
            body=body,
            media_body=MediaFileUpload(str(mp4), chunksize=-1, resumable=True),
        )
        resp = req.execute()
        vid_id = resp["id"]
        if thumb:
            try:
                yt.thumbnails().set(videoId=vid_id, media_body=MediaFileUpload(str(thumb))).execute()
            except Exception as exc:
                print(f"   WARN thumbnail upload skipped (verify phone-verified channel): {exc}")
        url = f"https://youtu.be/{vid_id}"
        print(f"   UPLOADED -> {url}")
        uploaded.append({"file": mp4.name, "channel": args.channel, "url": url, "publish_at": pub_at or args.privacy})

    if uploaded and LEDGER_PATH.exists():
        ld = json.loads(LEDGER_PATH.read_text(encoding="utf-8"))
        ld.setdefault("youtube_api_uploads", []).extend(uploaded)
        LEDGER_PATH.write_text(json.dumps(ld, indent=2), encoding="utf-8")
    print(f"DONE | uploaded={len(uploaded)}")


if __name__ == "__main__":
    main()
