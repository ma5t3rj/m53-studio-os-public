---
name: m53-x-reply-engine
description: >-
  M53 Studios daily X-reply research, live fact-checking, cue-card generation,
  and broadcast video clip production (with drawn vector VERIFIED cards,
  corrected word-highlighted captions, stereo SFX, matched 16:9 / 9:16 covers, and
  YOUTUBE TITLE headers). Use whenever reviewing X posts/articles, clipping OBS
  recordings for promotional pipelines, or running visual QA before publishing.
---

# M53 Studios — Daily X-Reply & Promotional Clip Factory

## 1. Canonical 4-Product / 3-Promo Architecture
Always read your studio's `CANONICAL_HANDLES.json` as single source of truth.
- **4 Product Creation Fronts (Protect Craft):**
  - `@AoA_Series` (`https://www.youtube.com/@AoA_Series` — underscore mandatory; **STRICT CINEMA FIREWALL**: NEVER route stream clips, vlogs, X replies, or carousels into `@AoA_Series`!)
  - `@motorbakery` (automotive builds & free-to-play open-world Marketplace game)
  - `@eatwithyoureyesanyway` (culinary craft & fine-dining visual IP)
  - `@CubaInitiative` / `@yessitcan` (documentary, somatic future & infrastructure vision)
- **3 Promotional Distribution Pipelines (Audience & Funnel):**
  - `@MA5T3RJ` (daily Twitch build-in-public, X-replies, live R&D)
  - `@thenarrativereport` (macro capital flows, `$650T` global pie, tech decoders)
  - `@littleperspective` (`90-9-1` rule, engineering/data receipts, Shorts & 6-slide carousels)

## 2. End-to-End 5-Step Operational Loop
1. **Read-Only X Inspection:** Inspect target `x.com` URLs strictly read-only (never auto-like, auto-reply, or scrape aggressively). Always verify the exact `@handle` spelling from the visible header or screenshot before writing copy.
2. **Live Fact-Check:** Verify every macro stat, dollar figure, and date before building cue cards or graphics:
   - **90-9-1 Rule:** `~90%` consume, only `~1–4%` consistently create (`~5B+` social users vs `~207M` creators).
   - **Global Pie Math:** `~$650T` global gross assets/wealth (`~$126T` annual GDP, IMF 2026; expanding toward `~$850T` by 2030).
     - `0.0000001%` × `$650T` = **`$650,000/yr`**
     - `0.00000015%` × `$650T` = **`~$1,000,000/yr`**
     - `0.00000046%` × `$650T` = **`$3,000,000`**
3. **4-Beat Live Cue Card:** Prepare (1) Hook + verified receipt, (2) `$650T` / `90-9-1` bridge, (3) Studio craft connection, (4) Punchy sign-off (`TWITCH.TV/MA5T3RJ`).
4. **Automatic Sequential CPU or Colab GPU Production:**
   - **Daily Time Cap:** Cap daily X-reply research/clip sprints to 1–2 hours max so deep-work creation time on Product Fronts stays protected.
   - **Hardware Guardrail:** While OBS is live, check GPU VRAM first; run **MAX 1 local CPU video encode at a time** (PyAV frame-by-frame streaming — zero giant RAM frame buffers), OR offload overflow batches to Google Colab GPU. Reserve paid H200 GPUs strictly for flagship `@AoA_Series` cinema shots.
   - **Transcription:** `faster_whisper` (`small`, CPU `int8`, `word_timestamps=True`, `vad_filter=True`). If OBS auto-split a take (~3 min chunks), stitch consecutive MP4s chronologically and trim any intro slate or voice-bot bleed.
   - **Broadcast Audio & SFX:** Normalize voice to `-15.4` to `-15.5 dBFS`, mix stereo procedural SFX from `scripts/m53_sfx_engine.py` (`intro_pop`, `whoosh_in`, `whoosh_out`, `fact_check`, `cash_impact`, `pop_tick`), soft-clip with `tanh` at `0.88`.
   - **Caption Naming:** Always refer to captions as **"word-highlighted captions"** or **"dynamic captions"** (NEVER `"karaoke captions"`).
5. **Account-Safe Publishing & Memory Logging:**
   - Keep final X thread replies **human-clicked** (5–15 high-signal video replies/day) to protect account health from anti-spam throttling.
   - Log every completed clip into `X_REPLY_LEDGER.json`.

## 3. Hard-Won Visual QA Rules (Failure Log — NEVER Repeat!)
1. **Auto-Detect PiP Coordinates:** ALWAYS detect the OBS camera/browser border per recording — NEVER hardcode coordinates, and keep captions/cards strictly outside the PiP rectangle.
2. **Vector Checkmarks Only:** NEVER print Unicode `✓` in fonts that lack the glyph. Draw a crisp vector checkmark using `ImageDraw.line(..., width=3, joint="curve")` inside the emerald `VERIFIED` pill.
3. **Auto-Fit Card Widths:** Measure tag, title, and subtitle pixel widths before drawing; keep text strictly inside card borders with `>= 30px` right margin.
4. **True Alpha Vignettes Only:** NEVER call `ImageDraw.Draw(rgba_im, "RGBA").line()` directly on a video frame. Pre-render gradients onto a transparent `RGBA` overlay and merge with `Image.alpha_composite`.
5. **Aspect-Matched Thumbnails & Frame-0 X Cover Prepend:**
   - `16:9` horizontal videos → `1280×720` split thumbnail (crisp headline left, emerald divider, curated Hero Portrait right).
   - `9:16` vertical Shorts/Reels/TikToks → native `1080×1920` vertical cover.
   - **NEVER grab random mid-speech / open-mouth freeze frames for covers.** Rotate from a visually QA-verified Hero Portrait Pack (`hero_portraits/`).
   - **Frame-0 X Thumbnail Prepend (Mandatory):** Prepend **4 frames (`0.13s` @ 30fps)** of the full-resolution Hero Cover onto **Frame 0** of every rendered MP4 so X displays the branded cover cleanly in feeds and replies.
6. **Mandatory `YOUTUBE TITLE:` Header:** Every `_POST_COPY.txt` MUST start with `YOUTUBE TITLE: ...` using direct documentary/narrative framing (NO `"How to"`, ALWAYS include `$` on dollar amounts).
7. **Brand & Stream-Safe Assertions:** Assert copy contains valid canonical handles (`@AoA_Series` with underscore, `@MA5T3RJ`), zero private emails, zero API keys, and zero promo leaks into `@AoA_Series` (`AOA=0`).
8. **Zero Premature Ready Claims:** NEVER announce a video or cover ready until exit code = `0`, disk size `> 0`, and you visually inspect the 4-panel QA contact sheet.
