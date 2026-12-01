<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/brand/logo-mark-reverse.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/brand/logo-mark.svg">
  <img alt="codefilm-studio logo" src="./assets/brand/logo-mark.svg" width="88" height="88">
</picture>

# codefilm-studio

**English** | [中文](README_CN.md)

[![License](https://img.shields.io/badge/license-Apache--2.0-blue)](LICENSE)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-skill-d97757)](SKILL.md)
[![Codex](https://img.shields.io/badge/Codex-skill-10a37f)](SKILL.md)
[![Antigravity](https://img.shields.io/badge/Antigravity-skill-4285F4)](SKILL.md)
[![Style Packs](https://img.shields.io/badge/Style%20Packs-32%20verified-ff9800)](#style-library)
[![Output](https://img.shields.io/badge/Output-1080p%2060fps%20CRF%2015-111111)](#what-you-get)

<img src="./assets/readme/cover.webp" width="100%" alt="12-Style Preview Mosaic: 1-Bit Crank Handheld, Editorial Citation Search, Amber Quant Terminal, Gamified 3D Candy, Split-Flap Board, Emotive Watercolor, Codeflow Diff IDE, Archival Ink Blocks, Elastic Auto-Zoom, Multiplayer Vector Canvas, Luminous Fintech Mesh, 3D Topographic Sandtable">

[**▶ Browse all 32 Style Packs**](#style-library) · [**⚙️ How it works**](#what-it-does) · [**🚀 1-Command Install**](#install)

</div>

## What it does

Tell Claude Code, Codex, or Antigravity *"make a launch film for my product"*. The agent picks one of **32 verified aesthetic Style Packs** (or mixes primitives from multiple packs), writes a single self-contained **HTML5 Canvas 2D + WebGL2 GLSL** motion engine with your real copy and metrics, syncs every scene to the beat with **key-matched procedural foley**, audits **16 frames visually** (`qa_sheet.png`), and renders dual **1080p @ 60fps** MP4 masters locally.

It is **not** an AI video generator. Zero AI video credits, zero hallucinations, zero garbled text, zero Blender, zero heavy Remotion scaffolds. Every refraction, candlestick, split-flap hinge, and 1-bit pixel is mathematically rendered by code—so the result is razor-sharp, deterministic, and 100% editable.

**How it works**

![Five-step animated workflow: Brief or Repo → Pick 1 of 32 Style Packs → Deterministic WebGL2 + Canvas 60fps Code → 16-Frame Visual & Beat-Sync QA → Dual 1080p60 CRF-15 MP4 Masters](assets/readme/workflow.webp)

> [!TIP]
> ### Why 1 Unified Skill instead of 32 separate skills?
> Installing 32 separate skills bloats every conversation's system prompt and gets truncated by context budgets. **codefilm-studio** uses **Progressive Disclosure**: only a compact `~5 KB` router ([SKILL.md](SKILL.md)) stays in context, while the chosen `styles/<id>/style.md` and reference engine load strictly on demand.

---

## Install

Built and tuned for **Claude Code**, **Codex**, and **Antigravity**. The simplest way is to hand your agent the link:

```text
Install this skill for me: https://github.com/WoYun520/codefilm-studio
```

Or with the [skills](https://skills.sh/) CLI:

```bash
npx skills add WoYun520/codefilm-studio
```

Or by hand:

```bash
git clone https://github.com/WoYun520/codefilm-studio.git
cd codefilm-studio

ln -s "$(pwd)" ~/.claude/skills/codefilm-studio        # Claude Code
ln -s "$(pwd)" ~/.codex/skills/codefilm-studio         # Codex
ln -s "$(pwd)" ~/.gemini/config/skills/codefilm-studio # Antigravity
```

---

## Use

Just describe the film. No command needed.

| Say | What happens |
|---|---|
| `Use codefilm-studio to make a launch film for my product.` | The agent recommends the top 3 matching Style Packs for your domain, maps your soundtrack beat grid, and renders dual 1080p60 masters |
| `Make a 08-editorial-teal-search film for our AI research engine.` | Loads the *Stargazing* deep-teal editorial pack (deliberate 2–4s pacing, parabolic vectors, inline citation proof drawer) |
| `Use 25-amber-quant-terminal to showcase our trading platform.` | Builds the color-coded `<GO>` keyboard, live OHLC Supercharts, `axis-rescale-shock` breakout, L2 depth wall & treemap heatmap |
| `Mix 03-monochrome-3d-dof bokeh with 24-splitflap-fintech-board.` | Combines WebGL2 16-tap Vogel-disk shallow depth-of-field with physical 3D hinged Solari split-flap boards via [motion-primitives.md](references/motion-primitives.md) |
| `Turn my GitHub repo into a 09-repo-showcase-grid promo + 6-panel grid.` | Pulls real assets & GIFs from your repo and outputs a 30s HD Director's Cut plus a 6-panel staggered README teaser |

---

## Style library

**32 verified pure-code Style Packs** organized into 5 commercial categories. Every clip below is recorded directly from our actual deterministic 1080p60 WebGL2/Canvas renders—zero AI video footage.

<table>
<tr>
<td align="center" width="50%"><b>08 · Editorial Teal Search</b> · SaaS & AI<br><img src="./assets/readme/examples/saas-search.webp" width="100%" alt="08-editorial-teal-search: inline citation hover and primary-source proof drawer"><br><sub><code>08-editorial-teal-search</code>: deliberate "Stargazing" pacing, inline <code>[1][2]</code> proof drawer & parabolic orbits</sub></td>
<td align="center" width="50%"><b>07 · Elastic Auto-Zoom Demo</b> · SaaS & AI<br><img src="./assets/readme/examples/saas-zoom.webp" width="100%" alt="07-elastic-zoom-demo: smooth Bezier cursor and spring-damped 3D auto-zoom"><br><sub><code>07-elastic-zoom-demo</code>: spring-damped 3D auto-zoom, Bezier cursor smoothing & wallpaper inspector</sub></td>
</tr>
<tr>
<td align="center" width="50%"><b>06 · Codeflow Diff IDE</b> · Developer Tools<br><img src="./assets/readme/examples/dev-codeflow.webp" width="100%" alt="06-codeflow-diff-ide: multi-file unified diff stream and parallel agents"><br><sub><code>06-codeflow-diff-ide</code>: obsidian IDE multi-file unified Diff, live test runner & parallel agents</sub></td>
<td align="center" width="50%"><b>03 · Monochrome 3D Shallow-DOF</b> · Developer Tools<br><img src="./assets/readme/examples/dev-dof.webp" width="100%" alt="03-monochrome-3d-dof: WebGL2 3D perspective UI with 16-tap Vogel-disk bokeh"><br><sub><code>03-monochrome-3d-dof</code>: WebGL2 ray-plane projection with physical 16-tap Vogel-disk bokeh</sub></td>
</tr>
<tr>
<td align="center" width="50%"><b>19 · Crank 1-Bit Handheld</b> · Hardware & Optics<br><img src="./assets/readme/examples/hw-crank.webp" width="100%" alt="19-crank-1bit-handheld: fold-out stainless steel crank driving 400x240 1-bit Sharp LCD"><br><sub><code>19-crank-1bit-handheld</code>: physical fold-out 360° crank + pixel-exact 400×240 1-bit Bayer LCD</sub></td>
<td align="center" width="50%"><b>18 · Liquid Glass Optics</b> · Hardware & Optics<br><img src="./assets/readme/examples/hw-glass.webp" width="100%" alt="18-liquid-glass-optics: real-time GLSL 2.5D SDF convex edge lensing and dispersion"><br><sub><code>18-liquid-glass-optics</code>: real-time GLSL ES 3.00 2.5D SDF lensing, frosted blur & chromatic bevels</sub></td>
</tr>
<tr>
<td align="center" width="50%"><b>25 · Amber Quant Terminal</b> · Fintech & Markets<br><img src="./assets/readme/examples/fin-terminal.webp" width="100%" alt="25-amber-quant-terminal: axis-rescale-shock candlestick breakout on amber obsidian terminal"><br><sub><code>25-amber-quant-terminal</code>: color-coded <code>&lt;GO&gt;</code> deck, <code>axis-rescale-shock</code> breakout & L2 depth wall</sub></td>
<td align="center" width="50%"><b>24 · Split-Flap Fintech Board</b> · Fintech & Markets<br><img src="./assets/readme/examples/fin-splitflap.webp" width="100%" alt="24-splitflap-fintech-board: physical 3D hinged Solari split-flap ticker board"><br><sub><code>24-splitflap-fintech-board</code>: physical 3D hinged Solari split-flap board & brushed titanium card</sub></td>
</tr>
<tr>
<td align="center" width="50%"><b>11 · Emotive Watercolor Point</b> · Brand Craft<br><img src="./assets/readme/examples/brand-watercolor.webp" width="100%" alt="11-emotive-watercolor-point: daylight watercolor morph shader and 1400-dot pointillism"><br><sub><code>11-emotive-watercolor-point</code>: silky daylight watercolor shader & 1,400-dot pointillism sculptures</sub></td>
<td align="center" width="50%"><b>27 · Gamified Candy 3D</b> · Consumer Growth<br><img src="./assets/readme/examples/pop-candy.webp" width="100%" alt="27-gamified-candy-3d: zero-blur 3D extruded candy buttons and button-expansion wipe"><br><sub><code>27-gamified-candy-3d</code>: zero-blur 3D candy buttons, button-expansion wipes & confetti streaks</sub></td>
</tr>
</table>

<details>
<summary><b>Browse all 32 Style Packs (full 5-category index with direct links)</b></summary>

#### A. SaaS, AI Tools & Developer Cinema (9)
| ID | Style Pack | Aesthetic Inspiration | Core Visual Primitive |
| :--- | :--- | :--- | :--- |
| `01` | [`01-kinetic-rsvp-launch`](styles/01-kinetic-rsvp-launch/style.md) | Apple "Don't Blink" | 150 BPM integer-frame RSVP typography & deadpan silence brakes |
| `02` | [`02-macro-ui-shader`](styles/02-macro-ui-shader/style.md) | Framer #5/#6 | Pitch-black 300% macro prompt box & 6-shader WebGL2 roulette |
| `03` | [`03-monochrome-3d-dof`](styles/03-monochrome-3d-dof/style.md) | Linear Releases/Diffs | WebGL2 3D ray-plane UI with 16-tap Vogel-disk shallow bokeh |
| `04` | [`04-3d-command-palette`](styles/04-3d-command-palette/style.md) | Raycast | Floating 3D dark-glass command launcher & shortcut choreography |
| `05` | [`05-prism-edge-network`](styles/05-prism-edge-network/style.md) | Vercel | Chromatic prism light dispersion & global edge deployment globe |
| `06` | [`06-codeflow-diff-ide`](styles/06-codeflow-diff-ide/style.md) | Cursor / Claude Code | Multi-file unified diff stream, live test runner & parallel agents |
| `07` | [`07-elastic-zoom-demo`](styles/07-elastic-zoom-demo/style.md) | Screen Studio | Spring-damped 3D auto-zoom, Bezier cursor smoothing & 9:16 reframe |
| `08` | [`08-editorial-teal-search`](styles/08-editorial-teal-search/style.md) | Perplexity × Studio Freight | Deliberate "Stargazing" parabolic orbits & inline `[1][2]` proof drawer |
| `09` | [`09-repo-showcase-grid`](styles/09-repo-showcase-grid/style.md) | Open-Source Studio | Real repo asset intake + 30s HD film + 6-panel README showcase grid |

#### B. Brand Manifesto, Editorial & Illustration (8)
| ID | Style Pack | Aesthetic Inspiration | Core Visual Primitive |
| :--- | :--- | :--- | :--- |
| `10` | [`10-parchment-serif-editorial`](styles/10-parchment-serif-editorial/style.md) | Anthropic | Warm parchment paper, literary serif pacing & thoughtful typography |
| `11` | [`11-emotive-watercolor-point`](styles/11-emotive-watercolor-point/style.md) | OpenAI × Studio Dumbar | Silky daylight watercolor shader & 1,400-dot pointillism sculptures |
| `12` | [`12-monochrome-ink-blocks`](styles/12-monochrome-ink-blocks/style.md) | Notion | Archival cotton ink-line illustrations & modular Lego building blocks |
| `13` | [`13-multiplayer-vector-canvas`](styles/13-multiplayer-vector-canvas/style.md) | Figma Config | Live multiplayer cursors, vector Bezier handles & timeline curves |
| `14` | [`14-swiss-bauhaus-poster`](styles/14-swiss-bauhaus-poster/style.md) | Swiss / Bauhaus / DIA | MoMA lithograph flat inks, 12fps risograph grain & elastic letterpress |
| `15` | [`15-tactile-gouache-motion`](styles/15-tactile-gouache-motion/style.md) | Ordinary Folk / BUCK | Volume-preserving squash-and-stretch characters & gouache stipple |
| `16` | [`16-editorial-data-explainer`](styles/16-editorial-data-explainer/style.md) | Vox | Journalism paper-cutout collage, highlighter sweeps & animated charts |
| `17` | [`17-cinemascope-35mm-trailer`](styles/17-cinemascope-35mm-trailer/style.md) | A24 | 2.39:1 anamorphic letterbox, 35mm halation & minimalist title cards |

#### C. Hardware, Optics & Tactile Industrial (5)
| ID | Style Pack | Aesthetic Inspiration | Core Visual Primitive |
| :--- | :--- | :--- | :--- |
| `18` | [`18-liquid-glass-optics`](styles/18-liquid-glass-optics/style.md) | Apple WWDC25 Liquid Glass | Real-time GLSL 2.5D SDF convex edge lensing, chromatic bevel & caustics |
| `19` | [`19-crank-1bit-handheld`](styles/19-crank-1bit-handheld/style.md) | Playdate × TE | Fold-out 360° stainless crank + pixel-exact 400×240 1-bit Bayer LCD |
| `20` | [`20-glyph-dot-matrix`](styles/20-glyph-dot-matrix/style.md) | Nothing Phone | 5×7 NDot bitmap LED typography & 17×17 recessed diffuser halation |
| `21` | [`21-industrial-spec-manual`](styles/21-industrial-spec-manual/style.md) | Teenage Engineering / Rams | Flat Swiss hardware schematic drafting, millimeter callouts & knobs |
| `22` | [`22-optical-lens-monograph`](styles/22-optical-lens-monograph/style.md) | Leica | Monochrome optical aperture blades, brass precision & darkroom focus |

#### D. Fintech, Markets & Tactical Telemetry (4)
| ID | Style Pack | Aesthetic Inspiration | Core Visual Primitive |
| :--- | :--- | :--- | :--- |
| `23` | [`23-luminous-mesh-fintech`](styles/23-luminous-mesh-fintech/style.md) | Stripe | Iridescent WebGL mesh gradients, frosted cards & global checkout arcs |
| `24` | [`24-splitflap-fintech-board`](styles/24-splitflap-fintech-board/style.md) | Ramp | True 3D hinged Solari split-flap boards & brushed black titanium card |
| `25` | [`25-amber-quant-terminal`](styles/25-amber-quant-terminal/style.md) | Bloomberg × TradingView | Color-coded `<GO>` keyboard, `axis-rescale-shock` breakout, L2 depth & treemap |
| `26` | [`26-tactical-contour-sandtable`](styles/26-tactical-contour-sandtable/style.md) | Anduril / NASA | Raymarched 3D alpine terrain, `fwidth()` luminous contours & flight splines |

#### E. Gamified Consumer, Pop, Sci-Fi & Experimental (6)
| ID | Style Pack | Aesthetic Inspiration | Core Visual Primitive |
| :--- | :--- | :--- | :--- |
| `27` | [`27-gamified-candy-3d`](styles/27-gamified-candy-3d/style.md) | Duolingo × Rive | Zero-blur 3D extruded candy buttons, button-expansion wipes & streak flame |
| `28` | [`28-dopamine-wrapped-data`](styles/28-dopamine-wrapped-data/style.md) | Spotify Wrapped | High-contrast dopamine data cards, bold display numerals & beat flips |
| `29` | [`29-elastic-pastel-browser`](styles/29-elastic-pastel-browser/style.md) | Arc Browser | Rubber-band pastel windows, split-view snaps & playful desktop UI |
| `30` | [`30-cosmos-starfield-chronicle`](styles/30-cosmos-starfield-chronicle/style.md) | Grok / xAI | Deep-space volumetric starfields, orbital telemetry & cosmic scale |
| `31` | [`31-phosphor-crt-arcade`](styles/31-phosphor-crt-arcade/style.md) | 1989 Retro CRT | Curved CRT barrel distortion, RGB aperture grille & phosphor persistence |
| `32` | [`32-high-contrast-mincho-teaser`](styles/32-high-contrast-mincho-teaser/style.md) | Anno / Matisse Mincho | Brutalist black-white-vermilion Mincho typography & stark title cards |

</details>

---

## What you get

| Output | Details |
|---|---|
| **Master film** | `MP4`, `1920×1080`, `60 fps`, `H.264 CRF 15`, `AAC 256k`, music + key-matched procedural foley (`~-17.4 dB` RMS, zero clipping) |
| **Clean BGM master** | `*_bgm_only_1080p60.mp4` — lossless video stream-copy paired with the clean music bed for easy voiceover or re-edit |
| **Self-contained source** | Single HTML5 + WebGL2 file (`*_1080p60.html`) you can preview live in Chrome or tweak frame-by-frame |
| **16-frame QA contact sheet** | `qa_sheet.png` — 4×4 visual audit sheet verified before full rendering |
| **Procedural foley mixer** | Standalone Python + NumPy audio script (`make_audio_*.py`) locked to your exact BPM & musical key |

Also in the box: universal beat/onset analyzer ([scripts/beat_probe.py](scripts/beat_probe.py)), deterministic 2-worker Chromium CDP renderer ([scripts/render_parallel_cdp.mjs](scripts/render_parallel_cdp.mjs)), dual-master muxer ([scripts/mux_dual_masters.sh](scripts/mux_dual_masters.sh)), and distilled craft rules in [references/](references/craft-rules.md).

---

## Requirements

| Needs | For |
|---|---|
| **Node.js 18+** & **Chrome / Chromium** | Headless CDP 60fps deterministic frame capture (`--workers 2`) |
| **Python 3.9+** (`numpy`, `pillow`) | Beat/onset probing, procedural foley synthesis & 16-frame QA sheet stitching |
| **FFmpeg / FFprobe** | CRF-15 dual MP4 muxing, loudness (`volumedetect`) & stream verification |

<details>
<summary><b>16 GB RAM Mac & Headless Linux notes</b></summary>

- **Memory safety cap**: Always keep `--workers 2` on 16 GB machines and run full renders serially (`~65–88s` for 2,500 full 1080p frames on Apple Silicon).
- **Zero disk bloat**: `scripts/mux_dual_masters.sh` automatically deletes temporary `frames/` and `qa_frames/` right after verifying the muxed MP4s.
- **No external browser download needed**: `render_parallel_cdp.mjs` launches your system Chrome/Chromium directly via CDP.

</details>

<details>
<summary><b>Repository structure</b></summary>

```text
codefilm-studio/
├── SKILL.md                     # Single lightweight router (~5 KB — zero context bloat)
├── assets/
│   ├── brand/                   # Adaptive light/dark SVG logo marks
│   └── readme/                  # Cover mosaic, workflow loop & 10 live animated WebP demos
├── scripts/
│   ├── render_parallel_cdp.mjs  # 2-worker deterministic 1080p60 Chromium CDP capturer
│   ├── beat_probe.py            # Universal audio onset (T_START), BPM & bar-energy analyzer
│   ├── qa_sheet.py              # Universal 16-frame 4x4 visual QA contact-sheet stitcher
│   └── mux_dual_masters.sh      # CRF-15 dual MP4 encoder + ffprobe + volumedetect + cleanup
├── references/
│   ├── craft-rules.md           # Anti-template pacing, measureText, safety guards & QA rules
│   ├── audio-design.md          # Key-matched procedural foley synthesis & loudness targeting
│   └── motion-primitives.md     # Composable WebGL2 optical & transition primitive library
└── styles/                      # 32 on-demand, trademark-safe aesthetic Style Packs
    ├── 01-kinetic-rsvp-launch/
    ├── ...
    └── 32-high-contrast-mincho-teaser/
```

</details>

---

## Trademark & License

Licensed under [Apache-2.0](LICENSE).  
All brand and studio names cited in the "Aesthetic Inspiration" column are referenced solely as historical visual/motion design inspiration. This project is independent and unaffiliated with any listed company; always substitute your own brand marks and product copy in production outputs.
