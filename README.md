<div align="center">

# CodeFilm Studio

**1 Unified AI Agent Skill · 32 Pure-Code WebGL2 & Canvas Commercial Film Style Packs · Zero AI Video Credits**

**English** | [中文](README_CN.md)

[![License](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](LICENSE)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-Skill-d97757.svg)](SKILL.md)
[![Codex](https://img.shields.io/badge/Codex-Skill-10a37f.svg)](SKILL.md)
[![Antigravity](https://img.shields.io/badge/Antigravity-Skill-4285F4.svg)](SKILL.md)
[![Resolution](https://img.shields.io/badge/Output-1080p%2060fps%20CRF%2015-111111.svg)](#architecture)

<img src="./assets/gallery_hero.png" width="100%" alt="12-Style Preview Mosaic: Playdate 1-Bit Crank, Perplexity Citation Drawer, Bloomberg Starboard Keyboard, Duolingo Candy 3D, Ramp Solari Split-Flap, OpenAI Emotive Watercolor, Cursor Codeflow, Notion Ink Blocks, Screen Studio Auto-Zoom, Figma Vector Canvas, Stripe Luminous Mesh, Tactical 3D Contour Sandtable">

</div>

## What is CodeFilm Studio?

**CodeFilm Studio** turns your coding agent (Claude Code, Codex, Antigravity) into an end-to-end commercial film director. Describe your product, repo, or launch announcement — the agent picks (or mixes) from **32 verified pure-code aesthetic Style Packs**, writes a deterministic **HTML5 Canvas 2D + WebGL2 GLSL** motion engine, synthesizes **key-matched procedural foley** over your beat-mapped soundtrack, runs a **mandatory 16-frame visual QA audit**, and renders dual **1080p @ 60fps** broadcast MP4 masters locally.

- **Zero AI video generation credits, zero hallucinations, zero garbled text.** Every letter, chart tick, 3D reflection, candlestick, and 1-bit pixel is mathematically rendered by code.
- **Zero Blender, zero heavy Remotion scaffolds.** Single self-contained HTML + WebGL2 files captured deterministically at 60fps via headless Chromium CDP.
- **1 Unified Skill — NOT 32 bloated skills.** Uses progressive disclosure: only `SKILL.md` (~5 KB) lives in your agent's system prompt; the chosen `styles/<id>/style.md` and reference engine load on demand with zero context bloat.
- **Dual-Master Delivery.** Every render outputs both `*_1080p60.mp4` (music + key-matched procedural foley) and `*_bgm_only_1080p60.mp4` (clean music bed, lossless video stream-copy).

---

## Install (1 Command)

### Requirements
- **Node.js 18+** & **Google Chrome / Chromium** (for headless CDP capture)
- **Python 3.9+** with `numpy` and `Pillow` (`pip install numpy pillow`)
- **FFmpeg** (`brew install ffmpeg` on macOS)

### Add as a Skill
```bash
# One-line install via skills CLI (recommended)
npx skills add WoYun520/codefilm-studio

# Or clone manually
git clone https://github.com/WoYun520/codefilm-studio.git
cd codefilm-studio

# Claude Code
ln -s "$(pwd)" ~/.claude/skills/codefilm-studio

# Codex
ln -s "$(pwd)" ~/.codex/skills/codefilm-studio

# Antigravity
ln -s "$(pwd)" ~/.gemini/config/skills/codefilm-studio
```

---

## Usage

Just talk to your agent in plain English or Chinese:

- *"Use `codefilm-studio` to make a `08-editorial-teal-search` launch film for my AI research app."*
- *"Recommend the best 3 styles in `codefilm-studio` for my crypto quant platform and build one."*
- *"Mix `03-monochrome-3d-dof` shallow depth-of-field with `25-amber-quant-terminal` live candlesticks for our release."*
- *"Turn my GitHub repository `https://github.com/...` into a `09-repo-showcase-grid` launch video + 6-panel teaser."*

---

## Architecture

```text
codefilm-studio/
├── SKILL.md                     # Single lightweight router (~5 KB — zero context bloat)
├── scripts/                     # Zero-duplication shared render & audio pipeline
│   ├── render_parallel_cdp.mjs  # 2-worker deterministic 1080p60 Chromium CDP capturer
│   ├── beat_probe.py            # Universal audio onset (T_START), BPM & bar-energy analyzer
│   ├── qa_sheet.py              # Universal 16-frame 4x4 visual QA contact-sheet stitcher
│   └── mux_dual_masters.sh      # CRF-15 dual MP4 encoder + ffprobe + volumedetect + cleanup
├── references/                  # Distilled cross-style director rules
│   ├── craft-rules.md           # Anti-template pacing, measureText, safety guards, QA rules
│   ├── audio-design.md          # Key-matched procedural foley synthesis & loudness targeting
│   └── motion-primitives.md     # Composable WebGL2 optical & transition primitive library
└── styles/                      # 32 on-demand, trademark-safe aesthetic Style Packs
    ├── 01-kinetic-rsvp-launch/
    ├── ...
    └── 32-high-contrast-mincho-teaser/
```

---

## All 32 Style Packs (5 Categories)

### A. SaaS, AI Tools & Developer Cinema (9)
| ID | Style Pack | Aesthetic Inspiration | Key Technical Engine |
| :--- | :--- | :--- | :--- |
| `01` | [`01-kinetic-rsvp-launch`](styles/01-kinetic-rsvp-launch/style.md) | Apple "Don't Blink" | 150 BPM integer-frame RSVP typography & deadpan comedy brakes |
| `02` | [`02-macro-ui-shader`](styles/02-macro-ui-shader/style.md) | Framer #5/#6 | Pitch-black 300% macro prompt box & 6-shader WebGL2 roulette |
| `03` | [`03-monochrome-3d-dof`](styles/03-monochrome-3d-dof/style.md) | Linear Releases/Diffs | WebGL2 3D ray-plane UI with 16-tap Vogel-disk shallow bokeh |
| `04` | [`04-3d-command-palette`](styles/04-3d-command-palette/style.md) | Raycast | Floating 3D dark-glass command launcher & keyboard choreography |
| `05` | [`05-prism-edge-network`](styles/05-prism-edge-network/style.md) | Vercel | Chromatic prism light dispersion & global edge deployment globe |
| `06` | [`06-codeflow-diff-ide`](styles/06-codeflow-diff-ide/style.md) | Cursor / Claude Code | Multi-file unified diff stream, live test runner & parallel agents |
| `07` | [`07-elastic-zoom-demo`](styles/07-elastic-zoom-demo/style.md) | Screen Studio | Spring-damped 3D auto-zoom, Bezier cursor smoothing & 9:16 reframe |
| `08` | [`08-editorial-teal-search`](styles/08-editorial-teal-search/style.md) | Perplexity × Studio Freight | Deliberate "Stargazing" parabolic orbits, inline `[1][2]` proof drawer |
| `09` | [`09-repo-showcase-grid`](styles/09-repo-showcase-grid/style.md) | Open-Source Studio | Real repo asset intake + 30s HD film + 6-panel README showcase grid |

### B. Brand Manifesto, Editorial & Illustration (8)
| ID | Style Pack | Aesthetic Inspiration | Key Technical Engine |
| :--- | :--- | :--- | :--- |
| `10` | [`10-parchment-serif-editorial`](styles/10-parchment-serif-editorial/style.md) | Anthropic | Warm parchment paper, literary serif pacing & thoughtful typography |
| `11` | [`11-emotive-watercolor-point`](styles/11-emotive-watercolor-point/style.md) | OpenAI × Studio Dumbar | Silky daylight watercolor shader & 1,400-dot pointillism sculptures |
| `12` | [`12-monochrome-ink-blocks`](styles/12-monochrome-ink-blocks/style.md) | Notion | Archival cotton ink-line illustrations & modular Lego building blocks |
| `13` | [`13-multiplayer-vector-canvas`](styles/13-multiplayer-vector-canvas/style.md) | Figma Config | Live multiplayer cursors, vector Bezier handles & timeline curves |
| `14` | [`14-swiss-bauhaus-poster`](styles/14-swiss-bauhaus-poster/style.md) | Swiss / Bauhaus / DIA | MoMA lithograph flat inks, 12fps risograph grain & elastic letterpress |
| `15` | [`15-tactile-gouache-motion`](styles/15-tactile-gouache-motion/style.md) | Ordinary Folk / BUCK | Volume-preserving squash-and-stretch characters & gouache stipple |
| `16` | [`16-editorial-data-explainer`](styles/16-editorial-data-explainer/style.md) | Vox | Journalism paper-cutout collage, highlighter sweeps & animated charts |
| `17` | [`17-cinemascope-35mm-trailer`](styles/17-cinemascope-35mm-trailer/style.md) | A24 | 2.39:1 anamorphic letterbox, 35mm halation & minimalist title cards |

### C. Hardware, Optics & Tactile Industrial (5)
| ID | Style Pack | Aesthetic Inspiration | Key Technical Engine |
| :--- | :--- | :--- | :--- |
| `18` | [`18-liquid-glass-optics`](styles/18-liquid-glass-optics/style.md) | Apple WWDC25 Liquid Glass | Real-time GLSL 2.5D SDF convex edge lensing, chromatic bevel & caustics |
| `19` | [`19-crank-1bit-handheld`](styles/19-crank-1bit-handheld/style.md) | Playdate × TE | Fold-out 360° stainless crank + pixel-exact 400×240 1-bit Bayer LCD |
| `20` | [`20-glyph-dot-matrix`](styles/20-glyph-dot-matrix/style.md) | Nothing Phone | 5×7 NDot bitmap LED typography & 17×17 recessed diffuser halation |
| `21` | [`21-industrial-spec-manual`](styles/21-industrial-spec-manual/style.md) | Teenage Engineering / Rams | Flat Swiss hardware schematic drafting, millimeter callouts & knobs |
| `22` | [`22-optical-lens-monograph`](styles/22-optical-lens-monograph/style.md) | Leica | Monochrome optical aperture blades, brass precision & darkroom focus |

### D. Fintech, Markets & Tactical Telemetry (4)
| ID | Style Pack | Aesthetic Inspiration | Key Technical Engine |
| :--- | :--- | :--- | :--- |
| `23` | [`23-luminous-mesh-fintech`](styles/23-luminous-mesh-fintech/style.md) | Stripe | Iridescent WebGL mesh gradients, frosted cards & global checkout arcs |
| `24` | [`24-splitflap-fintech-board`](styles/24-splitflap-fintech-board/style.md) | Ramp | True 3D hinged Solari split-flap boards & brushed black titanium card |
| `25` | [`25-amber-quant-terminal`](styles/25-amber-quant-terminal/style.md) | Bloomberg × TradingView | Color-coded `<GO>` keyboard, `axis-rescale-shock` breakout, L2 depth & treemap |
| `26` | [`26-tactical-contour-sandtable`](styles/26-tactical-contour-sandtable/style.md) | Anduril / NASA | Raymarched 3D alpine terrain, `fwidth()` luminous contours & flight splines |

### E. Gamified Consumer, Pop, Sci-Fi & Experimental (6)
| ID | Style Pack | Aesthetic Inspiration | Key Technical Engine |
| :--- | :--- | :--- | :--- |
| `27` | [`27-gamified-candy-3d`](styles/27-gamified-candy-3d/style.md) | Duolingo × Rive | Zero-blur 3D extruded candy buttons, button-expansion wipes & streak flame |
| `28` | [`28-dopamine-wrapped-data`](styles/28-dopamine-wrapped-data/style.md) | Spotify Wrapped | High-contrast dopamine data cards, bold display numerals & beat flips |
| `29` | [`29-elastic-pastel-browser`](styles/29-elastic-pastel-browser/style.md) | Arc Browser | Rubber-band pastel windows, split-view snaps & playful desktop UI |
| `30` | [`30-cosmos-starfield-chronicle`](styles/30-cosmos-starfield-chronicle/style.md) | Grok / xAI | Deep-space volumetric starfields, orbital telemetry & cosmic scale |
| `31` | [`31-phosphor-crt-arcade`](styles/31-phosphor-crt-arcade/style.md) | 1989 Retro CRT | Curved CRT barrel distortion, RGB aperture grille & phosphor persistence |
| `32` | [`32-high-contrast-mincho-teaser`](styles/32-high-contrast-mincho-teaser/style.md) | Anno / Matisse Mincho | Brutalist black-white-vermilion Mincho typography & stark title cards |

---

## Trademark & License

Licensed under [Apache-2.0](LICENSE).  
All brand and studio names listed in the "Aesthetic Inspiration" column are cited solely as historical visual/motion design references. This project is independent and unaffiliated with any listed company; always substitute your own brand marks and product copy in rendered outputs.
