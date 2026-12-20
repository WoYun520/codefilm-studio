> **Style Pack ID**: `35-editorial-magazine-collage`  
> **Category**: Brand Manifesto, Editorial & Illustration  
> **Aesthetic Benchmark (Inspired by)**: Vox Journalism × Bloomberg Businessweek × Vintage Halftone Paper-Cutout Commercial Biographies  
> **Shared Engine**: Use `../../scripts/render_parallel_cdp.mjs`, `../../scripts/qa_sheet.py`, and `../../scripts/verify_film.py`.  
> *Trademark Notice: Brand and publication names above are cited solely as visual/motion design inspiration. Always substitute the user's own topic, narrative copy, and custom generated assets in production outputs.*

# Commercial Editorial Magazine Halftone Collage Documentary (`4:5 X-Native 1080×1350 @ 60fps · Voice & Word-Synced`)

Produce viral, high-information-density **editorial magazine paper-collage biographies, company histories, and commercial explainers** in pure local code — uniting a disciplined 4-color editorial poster palette, custom vintage B&W newsprint halftone paper-cutout stickers (with hand-cut `#F5EFE2` borders), 12fps stop-motion micro-wiggle, Edge-TTS millisecond `WordBoundary` narration & keyword-highlighted subtitles, automatic `-8.5 dB` jazz BGM sidechain ducking, and word-locked tactile rubber-stamp / cash-register / paper-rip foley.

---

## 1. Platform Aspect Ratio & X Zero-Border Law (CRITICAL)

- **For X / Twitter (Default)**: ALWAYS render at **4:5 (`1080×1350 @ 60fps`)** and keep total duration **≤ 139.0s (`2:19`)** (strictly under X's universal 2:20 upload limit). Why? X's Light Mode timeline caps vertical video containers at 4:5 — uploading 9:16 forces X to add ugly white sidebars, whereas `4:5` fills maximum vertical feed area with **zero borders**.
- **For YouTube / Bilibili**: Adapt canvas to `16:9` (`1920×1080 @ 60fps`).
- **For Douyin / Reels / Shorts**: Adapt canvas to `9:16` (`1080×1920 @ 60fps`).
- **Strict X Transcoder Color Pipeline**: Never mux raw `mjpeg` frames as `yuvj420p / bt470bg`! Always convert cleanly to broadcast-standard `yuv420p + bt709 + tv` range:
  ```bash
  ffmpeg -y -framerate 60 -i frames/frame_%04d.jpg -i master.wav \
    -vf "scale=1080:1350:in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p" \
    -c:v libx264 -preset slow -crf 15 -profile:v high -level:v 4.2 \
    -pix_fmt yuv420p -color_range tv -colorspace bt709 -color_primaries bt709 -color_trc bt709 \
    -c:a aac -b:a 256k -ar 48000 -ac 2 -movflags +faststart -shortest output_4x5_60fps.mp4
  ```

---

## 2. Visual Density & 3–4 Second Beat Mandate (Anti-Boredom Law)

- **NEVER linger on one static collage layout for 10–12 seconds.** A great documentary collage transforms every **3–4 seconds** (25–30 visual beats across 8–10 acts).
- Pair concrete human stories & surprising historical numbers with tactile visual metaphors:
  - Full-screen **Vermilion Red (`#BA2A1E`) Chapter Cards** (`0.42s`, bold serif numeral + mustard year/title banner) separating major life/company eras.
  - **10–12 Cohesive Vintage Halftone Stickers** (3–4 character ages + 6–8 era-specific physical props: books, cash registers, industrial machines, crates, smartphones, houses, food bags) generated on pure `#FFFFFF` with zero drop shadows and batch-processed via `scripts/prep_cutouts.py` (exterior flood-fill preserving internal white highlights + warm archival newsprint tint + `7px` hand-cut `#F5EFE2` paper border).
  - **Pre-Decode Reliability Trick**: Embed base64 stickers as hidden DOM `<img id="asset_..." src="...">` elements inside `<div style="display:none">` rather than `new Image()` in JS so Chromium's `window.onload` strictly guarantees 100% decoded stickers before CDP captures frame 0.
  - **Live Editorial Data & Archival Artifacts**: Real newspaper clippings (`WALL STREET EXTRA`), parody magazine covers that rip/crack on beat, diagonal torn-paper `VS` splits, live mechanical tally counters (`AMEX: 01 → 47 ✓`), rising cash-dividend bar charts, and exponential hockey-stick curves with a growing rolling paper snowball.
  - **12fps Tactile Paper Wiggle**: Apply quantized `Math.floor(t * 12)` deterministic micro-offset (`±2px` XY, `±0.009 rad` rotation) to cutouts and props, layered over procedural halftone dot + archival cotton-paper grain tiles.

---

## 3. Disciplined Magazine Color Palette

| Role | Hex | Usage |
| :--- | :--- | :--- |
| **Mustard Editorial Yellow** | `#E8B924` | Opening hook, compound-interest curve, keyword highlights, top progress bar |
| **Deep Prussian Navy** | `#12243F` | Early hustle, Wall Street panic half, exponential rocket climax |
| **Vermilion Chapter Red** | `#BA2A1E` | Full-screen `0.42s` chapter cards, contrarian desk half, rubber stamps, finale seal |
| **Heritage Forest Green** | `#153225` | Moat engine, wealth/land deeds, philanthropy seal |
| **Scene-Specific Accents** | `#26201E` / `#123338` / `#8F1B17` / `#181A20` | Espresso (academic/books), Vintage Teal (field research), Coke Crimson, Obsidian (modern tech) |
| **Archival Newsprint Paper** | `#F3ECE0` | Collector's front-page finale (`THE ... EDITION`), newspaper cards, land deeds, stock tickets |

---

## 4. Word-Synced Voiceover, Auto-Ducking BGM & Subtitles

1. Write a punchy 8–10 act narration script (`references/episode_template.json`, brisk `+15%` to `+16%` Mandarin documentary pace via Edge-TTS `zh-CN-YunjianNeural`).
2. Synthesize per-act `.mp3` + exact millisecond `WordBoundary` JSON via `uvx --with edge-tts python3 ... --print-words`.
3. Run `scripts/make_audio_v2.py` to generate:
   - `timeline.json`: Exact global `t0`/`t1` timestamps for every act, chapter card, and spoken word token.
   - `*_master.wav`: Normalized voiceover + 120 BPM editorial Rhodes/upright-bass/brushed-drum jazz automatically sidechain-ducked `-8.5 dB` under speech + 25–35 word-synced foley hits (rubber stamps, cash-register bells, paper rips, gear clanks, harmonic swells).
   - `*_bgm_only.wav`: Clean BGM + foley bed.
4. Render crisp single-line bottom subtitles in the 4:5 safe zone (`y = 1232`, dark ink backing pill with thin gold border) highlighting the exact spoken hook keyword in Mustard Yellow `#E8B924`, and hide subtitles cleanly during the final serene 2.5s visual lockup hold.

---

## 5. Bundled Reference Assets

- [scripts/prep_cutouts.py](./scripts/prep_cutouts.py) — Batch exterior-flood-fill cutout converter with warm archival newsprint tint and `7px` hand-cut `#F5EFE2` paper sticker border + dark-bg QA sheet generator.
- [scripts/make_audio_v2.py](./scripts/make_audio_v2.py) — 10-act `WordBoundary` timeline assembler + auto-ducked editorial jazz BGM + 32-cue word-locked tactile foley mixer.
- [scripts/build_html_v2.py](./scripts/build_html_v2.py) — Complete 4:5 (`1080×1350 @ 60fps`) 10-act / 28-beat magazine collage HTML builder (proven in the 9/9 QA-passed *Warren Buffett Director's Cut 2.0*).
- [references/episode_template.json](./references/episode_template.json) — Reference 10-act biography narration schema.
- [preview.jpg](./preview.jpg) — 20-frame visual QA overview of the verified 4:5 reference film.
