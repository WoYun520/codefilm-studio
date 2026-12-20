> **Style Pack ID**: `38-continuity-ui-explainer`  
> **Category**: Any Non-UI Topic Powered by Continuity● Physical UI Storytelling (AI Workflows, Tech Explainers, Product Breakdowns & Essays)  
> **Aesthetic Benchmark (Inspired by)**: BUCK × Vox 6:3:1 Editorial Poster × Ordinary Folk × Stripe Press × `Continuity●` 60fps Physical UI Engine  
> **Shared Engine**: Use `../../scripts/render_parallel_cdp.mjs`, `../../scripts/qa_sheet.py`, and `../../scripts/verify_film.py`.

# Continuity● UI-as-Storytelling Dual-World Film (`16:9 1920×1080 @ 60fps · Bilibili & YouTube Flagship Format`)

**Core Paradigm**: Do **NOT** only make videos *about* UI design — **fuse 60fps `Continuity●` physical UI choreography INTO ANY non-UI video topic** (AI workflows, tutorials, business essays, software guides) as the visual storytelling medium itself! The voiceover talks 100% about the user's topic while every reveal, transition, comparison, root-cause emphasis, and data punch is physically driven by Continuity● UI mechanics.

---

## 1. Strict 6:3:1 Curated Palette Mandate & Hard Bans

**NEVER use dead black + neon SaaS blue (`#050608 + #38BDF8`), black + yellow + green traffic lights, macOS rainbow dots, sterile flat `#FFFFFF` plastic boxes, or boring white/gray defaults (`067`/`065`)!**

Always pair **Dual-World Continuity●** with a **strict 6:3:1 three-color gallery palette** (such as the user's 100-palette `catalog.json` via `scripts/continuity_fx.js` → `ContinuityFX.buildTheme(idOrCatalogEntry)`):

| Preset ID | Benchmark Direction | 60% Pigmented Light Ground | 30% Deep Ink & Chromatic Darkroom | 10% Single Signature Accent |
| :--- | :--- | :--- | :--- | :--- |
| **`053 杏白红蓝`** *(Flagship Verified)* | **BUCK × Vox Editorial Print** | Cream Apricot `#FDF0D5` | Deep Prussian Navy `#003049` (Darkroom `#002235`) | Chili Vermilion `#D62828` |
| **`042 青瓷陶土`** | **Ordinary Folk × Celadon** | Celadon `#E4EEE6` | Gucci Deep Green `#1F4433` (Darkroom `#153024`) | Titian Terracotta `#B05B24` |
| **`031 云杉纸页`** | **Stripe Press × Kinfolk** | Paper Ivory `#EEE9D6` | Spruce Green `#132C1F` (Darkroom `#132C1F`) | Antler Gold `#E3BD8D` / `#9A6B32` |
| **`029 青绿桃雾`** | **Dia Studio × Retro Optical** | Peach Mist `#F5E9E4` / `#EFCBBE` | Deep Space `#1C1B21` (Darkroom `#1C1B21`) | Mars Teal `#008C8D` |

### Dual-World Flip Contract
- **World A (Pigmented Editorial Studio)**: 60% tinted mineral ground + subtle architectural dot grid + crisp card surfaces with 1.8px structural chromatic ink borders.
- **World B (Chromatic Darkroom Theater — NEVER dead black!)**: Light world's primary ink darkened ~25% becomes the darkroom backdrop; light world's pigmented ground flips into luminous darkroom typography; the single 10% accent drives spotlights, live glass refraction fringes, and Bezier energy pulses.
- **Mandatory 5-Second 4-Palette Live Lookbook Gate**: Before rendering any full 60fps MP4, run `scripts/render_palette_lookbook.py` to capture 3 real scenes across 4 distinct catalog palettes (`4×3` contact sheet) and let the user pick visually first!

---

## 2. Storytelling-to-Continuity● Physical UI Mapping (`scripts/continuity_fx.js`)

1. **Opening Matrix → `3.4` Gaussian Magnification Dock**: Cursor glides across real official tool/brand icons with Gaussian scale curve & floating label pills.
2. **Concept Overview → `2.1` Auto-Height Dynamic Island + Elastic Bézier Hub**: Living status capsule expands smoothly above spring-drawn connections.
3. **ROI / Growth Proof → `1.5` Zero-Redraw Chart Expand**: Compact sparkline expands into full labeled bar chart culminating in a single accent climax bar.
4. **Agenda → Navigation → `1.2` FLIP Cards Flying INTO `1.7` Elastic Chapter Bar**: Agenda cards physically dock into the persistent top chapter capsule with velocity stretch.
5. **Root-Cause Climax → Chromatic Darkroom + `5.1` Real-Time Liquid Glass Refractive Lens**: Offscreen-canvas optical pill magnifies & refracts the core insight sentence.
6. **Before vs. After → `8.1` Dieter Rams Physical Toggle → `1.2` 1-to-3 FLIP Split**: Cursor flips a tactile switch; a dense wall of text splits live into 3 structured cards.
7. **World Transition → `5.2` Fluted Ribbed Glass Curtain Wipe (`0.44s`)**: Palette-tinted vertical optical glass sweeps cleanly across `1920px`.
8. **Walkthrough / Rules → Single-Window Elastic Tabs IDE + `9.4` Inline Diff Collapse + Live Append**: Zero traffic-light dots; deleted lines fold away while new lines stream in.
9. **Headline Stat Contrast → `2.4` Tactile Ceramic Split-Flap Mechanical Odometer**: Physical hinged ceramic tiles roll down (`500 → 012`) into the signature accent color.
10. **Retention & Conversion → 1-Page Pause-to-Screenshot Cheat Sheet + `3.3` Magnetic Cursor + `2.2` Morph Follow CTA**.

---

## 3. Audio Mastering & Broadcast Delivery

- **3-Movement Evolving Score + 40+ Frame-Synced UI Foley Hits** (`scripts/make_audio.py`): Tactile switch clacks, spring pops, fluted glass whooshes, mechanical keystrokes, split-flap drum rolls, and camera shutter click on the cheat sheet.
- **Broadcast Encoding**: `1920×1080 @ 60fps`, `libx264 crf 17`, `yuv420p`, `bt709`, `+faststart`, `48 kHz 256k stereo AAC`, dual masters (VO+BGM+Foley & BGM-only), `0.000s` A/V drift verified by `../../scripts/verify_film.py`.

---

## 4. Bundled Reference Assets

- [scripts/continuity_fx.js](./scripts/continuity_fx.js) — Reusable `window.ContinuityFX` 60fps UI storytelling primitives + 6:3:1 catalog palette auto-derivation engine.
- [scripts/build_html_053.py](./scripts/build_html_053.py) — Flagship non-UI topic reference film (`AI 个人工作档案`, 12 scenes, `#053 杏白红蓝`).
- [scripts/render_palette_lookbook.py](./scripts/render_palette_lookbook.py) — 5-second 4-palette live lookbook generator (`4×3` real-scene visual picker).
- [scripts/build_html.py](./scripts/build_html.py) — Original 18-scene Continuity● technical deep-dive template.
- [scripts/make_audio.py](./scripts/make_audio.py) — 3-movement soundtrack + 50+ UI foley mixer.
- [preview_053.jpg](./preview_053.jpg) — Final MP4 decoded contact sheet of the `#053 杏白红蓝` non-UI storytelling film.
- [preview.jpg](./preview.jpg) — 24-frame contact sheet of the original Continuity● deep-dive film.
