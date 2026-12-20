> **Style Pack ID**: `36-investigative-red-thread`  
> **Category**: Brand Manifesto, Editorial & Illustration  
> **Aesthetic Benchmark (Inspired by)**: David Fincher *Zodiac* × Netflix *Dirty Money* Financial-Crime War-Room Evidence Corkboard  
> **Shared Engine**: Use `../../scripts/render_parallel_cdp.mjs`, `../../scripts/qa_sheet.py`, and `../../scripts/verify_film.py`.  
> *Trademark Notice: Film and series titles above are cited solely as visual/lighting inspiration. Always substitute the user's own investigative topic, narration copy, and custom documentary photos in production outputs.*

# Investigative Dossier & Red-Thread Evidence Corkboard (`4:5 X-Native 1080×1350 @ 60fps · Continuous World Camera`)

Produce gripping, Netflix-grade **financial crime, corporate scandal, Silicon Valley boardroom drama, and historical mystery mini-documentaries** in pure local code — built on ONE continuous `3600×4400` physical dark-walnut corkboard where a smooth virtual documentary camera glides from clue to clue along live-threading catenary red yarn, zooms over realistic 35mm documentary Polaroids & manila case files, sweeps yellow highlighter across key filings, peels back black redacted bars (`██████`), and pulls way back in the climax to reveal the entire interconnected conspiracy web.

---

## 1. Continuous World-Space Camera Architecture (NOT Flat Slides!)

- **One Shared Physical Board**: Place all 6–8 Evidence Stations at real `(x, y)` coordinates across a continuous woven corkboard (`3600×4400` with a dark walnut perimeter frame). Give vertical neighbors ≥ `950–1,200 px` clearance so adjacent stations never accidentally peek into each other during tight close-ups!
- **Spring-Damped Flight With Zoom-Breath**: Between narration acts (`0.55s` window), glide `(camX, camY, camZoom, camRot)` smoothly to the next station while dipping zoom slightly (`-sin(π·u) * 0.18`) as a fresh **braided catenary red yarn** zips taut from pushpin A to pushpin B.
- **Signature Climax — Full-Board Web Pullback**: In the final act, pull zoom all the way out (`1.0 → 0.34`) to expose ALL Polaroids, memos, and newly firing cross-web red yarn threads simultaneously beneath a sleek translucent dark-glass forensic audit card (`rgba(16, 12, 10, 0.88)`), then glide down to a single spotlighted **CASE CLOSED** truth card!

---

## 2. Tactile Investigative Craft Laws

1. **Moody 35mm Documentary Photography (Zero Cartoons / Zero Bright Paper Cutouts)**:
   - Generate 6 full-bleed `1:1` candid documentary photos (muted teal shadows, warm tungsten desk lamps, subtle Kodak 400 grain, zero borders/text) and embed them via hidden DOM `<img id="asset_...">` tags for 100% deterministic Chromium pre-decode.
   - Frame each photo procedurally inside an aged `#F2EFE6` Polaroid border with wider bottom chin, handwritten Sharpie caption, optional translucent masking tape strips (`rgba(235,224,195,0.48)`), and a glossy 3D metallic pushpin casting a soft directional corkboard shadow.
   - **Zero-Overlap Golden Rule**: Pin every station's Polaroid & forensic red rubber stamp cleanly **ABOVE** its document (`cy - 285`), keeping the full printed memo / SEC filing / legal contract / newspaper front page 100% unobstructed below (`cy + 180`).
2. **Physical Red Yarn (`drawRedYarn`)**:
   - Always render 3 passes along a parabolic gravity-sag curve (`sag = min(115, dist * 0.075)`): (a) displaced dark cast shadow onto corkboard beneath the sag, (b) `#A81818` crimson wool base, (c) `#E64942` dashed braided fiber highlight.
3. **Interactive Evidence Reveals Locked to Exact Spoken Words**:
   - **Yellow Highlighter (`rgba(246, 206, 44, 0.44)`)**: Sweeps left-to-right across exact printed lines right when the narrator speaks them.
   - **Redacted Censorship Bars (`██████`)**: Solid `#151311` ink blocks that smoothly retract to uncover hidden facts on cue.
   - **Warm Tungsten Lamp Cone + Drifting Dust Motes**: Screen-space radial lighting cone (`rgba(255,200,120,0.11)` center → `rgba(6,4,3,0.66)` moody dark edge vignette) + drifting dust particles + fine 35mm grain + minimal top-left `CASE #... · MM:SS:FF` REC timecode HUD.

---

## 3. Dark D-Minor Thriller Soundscape & X-Native Encoding

- **Audio (`scripts/make_audio.py`)**: 92 BPM D-minor tension score — deep bowed cello drone, 8th-note pizzicato double-bass ostinato, stereo analog wristwatch ticks, sparse dark felt-piano chords, and heartbeat sub-pulse, sidechain-ducked `-9 dB` under calm Edge-TTS narration (`zh-CN-YunjianNeural`, `+13%`, `-2Hz`), layered with word-synced typewriter bursts, cork pushpin thwacks, red yarn zip-snaps, felt-tip highlighter swipes, forensic stamp thuds, and a deep sub-bass collapse boom.
- **X-Native Zero-Border Spec**: Default `4:5` (`1080×1350 @ 60fps`), duration `75–135s` (under X's 2:20 cap), strictly encoded with `scale=1080:1350:in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p` + `-colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -movflags +faststart`.

---

## 4. Bundled Reference Assets

- [scripts/build_html.py](./scripts/build_html.py) — Complete `3600×4400` continuous corkboard camera, catenary red-yarn web, Polaroid/highlighter/redaction engine (verified 9/9 QA PASS in *The Big Short Dossier*).
- [scripts/make_audio.py](./scripts/make_audio.py) — 92 BPM D-minor cello/wristwatch thriller score + detective foley + Edge-TTS `WordBoundary` timeline builder.
- [references/episode_template.json](./references/episode_template.json) — 7-act investigative documentary script template.
- [preview.jpg](./preview.jpg) — 16-frame QA contact sheet of the verified 4:5 reference film.
