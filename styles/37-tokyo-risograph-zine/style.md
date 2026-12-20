> **Style Pack ID**: `37-tokyo-risograph-zine`  
> **Category**: Brand Manifesto, Editorial & Illustration  
> **Aesthetic Benchmark (Inspired by)**: Tokyo Indie Risograph Zine (`RISO MZ-1070`) × *Brutus* / *POPEYE* Two-Drum Fluorescent Overprint Editorial  
> **Shared Engine**: Use `../../scripts/render_parallel_cdp.mjs`, `../../scripts/qa_sheet.py`, and `../../scripts/verify_film.py`.  
> *Trademark Notice: Magazine and printer names above are cited solely as print-craft inspiration. Always substitute the user's own editorial essay, custom woodcut artworks, and narration in production outputs.*

# Tokyo Two-Tone Risograph Zine (`4:5 X-Native 1080×1350 @ 60fps · True 2-Drum Halftone Overprint`)

Produce unmistakable, museum-grade **tech commentary, design manifestos, cultural essays, and AI-era opinion films** in pure local code — powered by a **true two-drum Risograph color-separation pipeline (`prep_riso.py`)** that splits custom monochrome woodcut/editorial illustrations into separate **Cobalt Blue (`#1338CE`, 15° halftone screen)** and **Fluorescent Orange (`#FF4A26`, 75° halftone screen)** transparent PNG ink plates, then composites them live onto warm cotton paper (`#F5EFE4`) with **`multiply` overprint blending** (creating genuine deep plum/indigo shadows where both drums overlap) and **12fps mechanical drum registration micro-jitter**!

---

## 1. True Two-Drum Risograph Separation Pipeline (`scripts/prep_riso.py`)

Never fake Risograph with a lazy CSS color filter! Run `prep_riso.py` on 6–8 bespoke monochrome ink-cut artworks:
- **Drum A — Cobalt Blue (`#1338CE`)**: Separates mid-to-deep shadows (`luminance < 0.72`) onto a crisp **15° rotated halftone dot screen**, outputting a transparent PNG (`plates/<id>_blue.png`).
- **Drum B — Fluorescent Orange (`#FF4A26`)**: Separates highlights, focal accents, and contrast edges onto a **75° rotated halftone dot screen**, outputting a transparent PNG (`plates/<id>_orange.png`).
- **Live Canvas Overprint**: Draw Drum A (`blue`) and Drum B (`orange`) separately using `ctx.globalCompositeOperation = 'multiply'`, shifting Drum B by a deliberate **±2.2px mechanical misregistration offset quantized to 12fps (`Math.floor(t * 12)`)** so every frame breathes with authentic Tokyo print-shop physicality!
- **Cotton Paper Substrate**: Procedural warm `#F5EFE4` cotton paper tooth + corner registration crop marks (`⊕`), subtle folio numbers (`NO. 01 / 07 · RISO MZ-2DRUM`), and occasional stamped fluorescent orange seals (`急`, `新`, `注`).

---

## 2. Editorial Typography & Anti-Clutter Framing

- **2-Ink Strict Discipline**: Every single text block, rule, barcode, and kinetic graphic obeys the exact two-drum ink palette (`#1338CE` Cobalt Blue, `#FF4A26` Fluorescent Orange, `#1A1423` Overprint Plum). Zero extra rainbow hues, zero drop shadows, zero glossy gradients!
- **Kinetic Zine Page-Flips & Word-Synced Stamps**:
  - Transition between acts via snappy **Risograph drum feed wipes** (paper sliding swiftly upward off the rollers with mechanical paper-feed swoosh).
  - Sync bold boxed pull-quotes, stamped red-orange emphasis seals, and live Risograph halftone data bars directly to `WordBoundary` timestamps.
- **Zero-Overlap Safe Zones (`4:5` `1080×1350`)**:
  - Top folio header (`y = 0..86`), Hero 2-drum overprint artwork (`y = 110..810`), Bold Swiss/Japanese editorial typography card (`y = 830..1180`), and clean bottom subtitle strip (`y = 1200..1315`).

---

## 3. Shibuya Lo-Fi Jazz Drum-Pocket & Print-Shop Foley (`scripts/make_audio.py`)

- **Score**: 106 BPM warm Tokyo jazz-funk pocket — Rhodes electric piano chords, upright walking bass, brushed snare swing, and dry rim clicks, smoothly ducked (`-8.5 dB`) beneath crisp Edge-TTS narration (`zh-CN-YunjianNeural` or `zh-CN-YunxiNeural`).
- **Tactile Print-Shop Foley**: Authentic Risograph rotary drum hum/feed sweeps on scene cuts, rubber ink-stamp thuds on headline seals, crisp cotton paper flips, and subtle mechanical counter ticks.
- **X-Native Zero-Border Spec**: `1080×1350 @ 60fps`, `75–120s`, strictly encoded with `scale=1080:1350:in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p` + `bt709` color metadata + `-movflags +faststart`.

---

## 4. Bundled Reference Assets

- [scripts/prep_riso.py](./scripts/prep_riso.py) — True 2-drum 15°/75° rotated halftone color separator (Cobalt Blue + Fluorescent Orange transparent PNG plates).
- [scripts/build_html.py](./scripts/build_html.py) — Complete `4:5` `1080×1350 @ 60fps` live `multiply` overprint & 12fps registration-jitter Risograph zine engine (verified 9/9 QA PASS).
- [scripts/make_audio.py](./scripts/make_audio.py) — 106 BPM Tokyo jazz-funk score + print-shop foley + `WordBoundary` timeline mixer.
- [references/manifest_template.json](./references/manifest_template.json) — Plate separation manifest template.
- [preview.jpg](./preview.jpg) — Verified 16-frame QA contact sheet of the Tokyo Risograph Zine reference film.
