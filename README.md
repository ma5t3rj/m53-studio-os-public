# M53 Studio OS — Autonomous Solo-Studio Architecture & Zero-Subscription Content Factory

**Built in public by [`@MA5T3RJ`](https://www.twitch.tv/ma5t3rj) · Flagship Stylized Cinema: [`@AoA_Series`](https://www.youtube.com/@AoA_Series) · Studio Hub: [`m53studios.com`](https://m53studios.com)**

> *"Storytelling from cave walls to ComfyUI — AI compresses the learning curve, not the mastery gap."*

**M53 Studio OS** is the open-source, zero-subscription operating system powering a one-human creative studio building flagship stylized cinema (`@AoA_Series`), real-world documentaries (`@CubaInitiative`), interactive apps/games (`@motorbakery`, `M53 Earth Readiness`), and daily live build-in-public streams (`@MA5T3RJ`).

No bloated SaaS chains. No black-box "autopilot" slop. Just **Git-tracked studio memory**, **reusable AI agent skills**, **procedural Python audio/video factories**, **Google Colab GPU media sorting**, and **official `$0` distribution rails** behind hard human approval gates.

---

## Architecture Overview (4-Layer Studio OS)

```mermaid
flowchart TD
    L1["Layer 1: Human Core (Live Stream, Taste, Real-World Capture, Approval Gates)"]
    L2["Layer 2: Persistent Studio Brain (AGENTS.md, voice.md, lessons.md, Skills)"]
    L3["Layer 3: Automated Production Factories (X-Reply Engine, 6-Slide Carousels, SFX, Colab Scanner)"]
    L4["Layer 4: Distribution Rails (Flat 00_POST_NOW Cockpit + $0 YouTube Data API v3)"]

    L1 --> L2
    L2 --> L3
    L3 --> L4
    L4 -. "Verified Receipts & Failure Rules" .-> L2
```

### Core Design Principles
1. **Strict Cinema Firewall:** Promotional pipelines (`@MA5T3RJ`, `@thenarrativereport`, `@littleperspective`) NEVER bleed into flagship prestige IP (`@AoA_Series`). Asserted in code on every render and upload.
2. **Compounding Studio Memory:** Every failure (bad framing, Unicode glyph bugs, homograph mispronunciations, alpha-blending artifacts) is logged once into `memory/lessons.md` and enforced in `SKILL.md` so no agent repeats it.
3. **Human-in-the-Loop Gates:** Agents prepare, transcribe, render, QA, and stage — humans approve spend, external outreach, public publishing, and source deletion.
4. **Hardware-Respectful Execution:** Frame-by-frame PyAV streaming (`<400 MB` RAM, max 1 local CPU encode while OBS is live) + GPU-heavy media sorting offloaded to Google Colab.

---

## What Is Inside This Repo

```text
m53-studio-os-public/
├── AGENTS.md                                      # Universal studio operating charter for AI agents
├── memory/
│   ├── voice.md                                   # Founder voice, anti-hype stance, and editorial blacklist
│   └── lessons.md                                 # 13 hard-won visual, audio, and pipeline QA rules
├── skills/
│   ├── m53-x-reply-engine/SKILL.md                # Live fact-check + broadcast video reply factory skill
│   └── m53-6slide-carousel/SKILL.md               # Zero-subscription 6-slide vertical carousel skill
├── scripts/
│   ├── m53_sfx_engine.py                          # Pure-NumPy 48kHz stereo procedural broadcast SFX engine
│   └── m53_youtube_uploader.py                    # $0 official YouTube Data API v3 batch uploader (100/day)
├── notebooks/
│   └── M53_Colab_4Bucket_Drive_Media_Scanner.ipynb # OpenCLIP + InsightFace + Whisper 4-bucket Drive sorter
├── .env.example                                   # Safe environment variable template (zero real keys)
├── .gitignore                                     # Strict protection against secrets, OAuth tokens & raw media
├── verify_zero_secrets.py                         # Pre-commit / pre-push leak & brand-hygiene scanner
├── publish_to_github.ps1                          # 3-step verified GitHub publish helper (Windows PowerShell)
└── LICENSE                                        # MIT License
```

---

## Quickstart

### 1. Clone & Configure Environment
```bash
git clone https://github.com/ma5t3rj/m53-studio-os-public.git
cd m53-studio-os-public
cp .env.example .env
```

### 2. Verify Procedural Broadcast SFX Engine (`0` External Audio Files Needed)
```bash
pip install numpy
python -c "import numpy as np; from scripts.m53_sfx_engine import mix_sfx; buf = np.zeros((2, 48000), dtype=np.float32); out = mix_sfx(buf, [(0.1, 'intro_pop', 0.8), (0.4, 'fact_check', 0.7)]); print('Mixed shape:', out.shape, 'peak:', float(np.max(np.abs(out))))"
```

### 3. Dry-Run the `$0` YouTube Batch Uploader (`100` Free Uploads/Day)
```bash
pip install google-api-python-client google-auth-oauthlib google-auth-httplib2
python scripts/m53_youtube_uploader.py --dir "./your_export_folder" --channel your_channel_slug --privacy private --dry-run
```
*(Follow Google Cloud Console's free YouTube Data API v3 Desktop OAuth setup to place `youtube_client_secret.json` in `oauth_credentials/` — strictly gitignored.)*

### 4. Run the Pre-Push Secret & Hygiene Scanner
```bash
python verify_zero_secrets.py
```

---

## Follow the Build Live
- **Daily Live Build & R&D:** [`https://www.twitch.tv/ma5t3rj`](https://www.twitch.tv/ma5t3rj)
- **X / Twitter:** [`https://x.com/ma5t3rj`](https://x.com/ma5t3rj)
- **Flagship Stylized Cinema:** [`https://www.youtube.com/@AoA_Series`](https://www.youtube.com/@AoA_Series)
- **Studio Hub:** [`https://m53studios.com`](https://m53studios.com)
- **Contact:** `arturo@m53studios.com`

---

## License
Released under the [MIT License](LICENSE). Steal the architecture, build your own slice of the `$650T` global economy, and keep real human taste at the center.
