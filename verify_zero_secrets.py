"""
M53 Studio OS — Zero-Secret & Brand-Hygiene Pre-Push Gate (`verify_zero_secrets.py`)
------------------------------------------------------------------------------------
Scans EVERY file in this repository to PROVE:
  1. Zero API keys, OAuth tokens, or private PEM keys
  2. Zero private personal email addresses (only allowlisted public contact email)
  3. Zero Google Drive file/folder IDs
  4. Zero banned social handles (non-canonical AoA / studio-name handle / 404 typo)
  5. Zero hardcoded local Windows user directory paths
  6. Zero forbidden secret or binary media files present in the repo tree

Exits with code 0 ONLY if 0 leaks are detected.
"""
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent

ALLOWED_PUBLIC_EMAILS = {
    "arturo@m53studios.com",
    "you@example.com",
}

FORBIDDEN_FILENAMES = {
    ".env",
    "youtube_client_secret.json",
    "client_secret.json",
    "credentials.json",
}

FORBIDDEN_EXTENSIONS = {
    ".mp4", ".mov", ".m4v", ".mkv", ".avi", ".webm",
    ".wav", ".mp3", ".flac", ".aac", ".m4a",
    ".heic", ".png", ".jpg", ".jpeg", ".webp",
    ".safetensors", ".ckpt", ".pt", ".pth", ".pem", ".key", ".p12",
}

# Build regexes cleanly without embedding literal secrets or banned handles in source
SECRET_PATTERNS = [
    ("OpenAI/Anthropic Key", re.compile(r"\bsk-(?:proj-|ant-)?[A-Za-z0-9_-]{20,}\b")),
    ("ElevenLabs Key", re.compile(r"\bsk_[A-Fa-f0-9]{24,}\b")),
    ("Google API Key", re.compile(r"\bAIza[0-9A-Za-z_-]{35}\b")),
    ("GitHub Token", re.compile(r"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{30,}\b|\bgithub_pat_[A-Za-z0-9_]{30,}\b")),
    ("AWS Access Key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("RunPod API Key", re.compile(r"\brpa_[A-Za-z0-9]{20,}\b")),
    ("Stripe/Slack Secret", re.compile(r"\b(?:sk_live_|rk_live_|xoxb-|xoxp-)[A-Za-z0-9_-]{16,}\b")),
    ("Private Key Block", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("Google Drive File/Folder ID URL", re.compile(r"drive\.google\.com/(?:file/d|drive/folders)/[A-Za-z0-9_-]{15,}", re.IGNORECASE)),
    ("Google Drive Query ID", re.compile(r"drive\.google\.com/open\?id=[A-Za-z0-9_-]{15,}", re.IGNORECASE)),
    ("Local Windows User Path", re.compile(r"[A-Za-z]:\\Users\\[^\\\s\"']+", re.IGNORECASE)),
    # Banned handle detectors constructed via regex groups (zero literal banned handle strings)
    ("Banned Handle (Missing Underscore AoA)", re.compile(r"@" + r"aoa(?!_series)series\b", re.IGNORECASE)),
    ("Banned Handle (Non-Canonical Studio Handle)", re.compile(r"(?<![A-Za-z0-9._%+-])@" + r"m53studios\b", re.IGNORECASE)),
    ("Banned Handle (404 Typos)", re.compile(r"@" + r"01mv5t3rj4\b", re.IGNORECASE)),
    ("Pre-Jan-1 LLC Legal Suffix", re.compile(r"M53\s+Studios,\s*LLC", re.IGNORECASE)),
]

EMAIL_RE = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")


def scan_repo() -> int:
    findings = []
    scanned_files = 0

    for path in sorted(REPO_ROOT.rglob("*")):
        if ".git" in path.parts or "__pycache__" in path.parts:
            continue
        if path.is_dir():
            if path.name.lower() == "oauth_credentials":
                findings.append(f"[FORBIDDEN DIR] {path.relative_to(REPO_ROOT)}")
            continue

        rel = path.relative_to(REPO_ROOT)
        scanned_files += 1

        # 1. Check forbidden filenames & media/secret extensions
        lname = path.name.lower()
        if lname in FORBIDDEN_FILENAMES or lname.startswith("token_") or "client_secret" in lname or "service_account" in lname:
            findings.append(f"[FORBIDDEN FILE] {rel}")
        if path.suffix.lower() in FORBIDDEN_EXTENSIONS:
            findings.append(f"[FORBIDDEN BINARY/MEDIA] {rel}")
            continue

        # 2. Read text content and scan line-by-line
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            findings.append(f"[UNEXPECTED BINARY FILE] {rel}")
            continue

        for lineno, line in enumerate(text.splitlines(), start=1):
            # Skip regex-builder lines in verify_zero_secrets.py itself
            if rel.name == "verify_zero_secrets.py" and ("re.compile(" in line):
                continue

            for label, rx in SECRET_PATTERNS:
                if rx.search(line):
                    findings.append(f"[{label}] {rel}:{lineno}")

            for match in EMAIL_RE.finditer(line):
                addr = match.group(0).lower()
                if addr not in ALLOWED_PUBLIC_EMAILS:
                    findings.append(f"[UNALLOWLISTED EMAIL: {addr}] {rel}:{lineno}")

    print("=" * 68)
    print("M53 Studio OS — Zero-Secret & Brand-Hygiene Verification Gate")
    print("=" * 68)
    print(f"Repo Root     : {REPO_ROOT}")
    print(f"Files Scanned : {scanned_files}")
    print(f"Leaks Found   : {len(findings)}")
    print("-" * 68)
    if findings:
        for item in findings:
            print("  FAIL ->", item)
        print("=" * 68)
        return 1

    print("  PASS -> 0 API keys | 0 private emails | 0 Drive IDs | 0 banned handles | 0 binaries")
    print("=" * 68)
    return 0


if __name__ == "__main__":
    sys.exit(scan_repo())
