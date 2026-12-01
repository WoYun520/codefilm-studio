> **Style Pack ID**: `33-inflatable-ceramic-3d`  
> **Category**: Consumer, Tactile 3D & Experimental  
> **Aesthetic Benchmark (Inspired by)**: Airbnb Summer 2025 3D Icons × Spline Tactile Matte Ceramic & Soft-Body Motion  
> **Shared Engine**: Use `../../scripts/render_parallel_cdp.mjs`, `../../scripts/beat_probe.py`, `../../scripts/qa_sheet.py`, and `../../scripts/mux_dual_masters.sh`.  
> *Trademark Notice: Brand names above are cited solely as visual/motion design inspiration. Always substitute the user's own product copy and marks in production outputs.*

# Inflatable Matte Ceramic 3D Soft-Body Launch Film (`1080p 60fps · Pure Local WebGL2`)

Produce authentic **Airbnb 2025 / Spline Studio–grade matte ceramic & inflatable soft-body 3D** product films in **100% pure local WebGL2 GLSL + HTML5 Canvas 2D** — zero Blender, zero polygon meshes, zero AI video credits.

---

## 1. Visual & Optical Craft Laws (Verified Benchmarks)

1. **Infinite Studio Soft-Box Cyclorama (`#F2EFE9 → #F7F5F0`)**:
   - Seamless warm chalk-white cyclorama sweep that fades smoothly into the backdrop (`smoothstep(4.2, 12.0, length(pos.xz))`) so no harsh horizon line ever appears.
   - Calibrate linear backdrop luminance (`vec3(1.24, 1.21, 1.16)` to `vec3(1.48, 1.46, 1.41)`) before ACES Filmic tone mapping so the final studio white stays airy and luminous, never dull grey.
   - Never inject hard `opUnion` nearest-object color switches onto the floor (causes sharp Voronoi seams); rely on clean warm-tinted soft contact shadows (`mix(vec3(0.84, 0.805, 0.765), vec3(1.0), sh)`) + 5-tap physical Ambient Occlusion (`calcAO`).
2. **Matte Ceramic Clay / Soft-Touch Silicone BRDF (Zero Cheap Plastic Glare)**:
   - **High Roughness (`0.78–0.86`)**: Broad soft-box satin sheen (`pow(NdotH, 11.0) * 0.13`) — never tight needle specular highlights on clay surfaces.
   - **Wrapped Soft-Box Diffuse + Subsurface Scattering (SSS)**: Wrap diffuse (`(dot(N, L) + 0.38) / 1.38`) + warm backlit Fresnel translucency (`pow(1.0 - NdotV, 2.3) * sssTint`) so terracotta, sage, butter ochre, and cobalt objects feel like tactile bisque porcelain or matte silicone.
   - **Micro-Bisque Surface Tooth**: Subtle 3D procedural normal perturbation (`noise3(pos * 48.0) * 0.022`) eliminates dead CG smoothness.
   - **Accent Contrast Materials**: Reserve brushed champagne brass (`mat = 2.0`, chimneys/collars) and glossy obsidian glass (`mat = 3.0`, camera lens dome) strictly for tiny mechanical accents.
3. **Curated 5-Swatch Tactile Ceramic Palette**:
   - **Bisque Cream** (`#F2ECE1`), **Coral Terracotta** (`#E86F52`), **Sage Eucalyptus** (`#7CA58B`), **Cobalt Cerulean** (`#4D79C7`), **Butter Ochre** (`#EBB852`) + Espresso Charcoal ink (`#1D1B1A`).
4. **Physical Soft-Body Motion Grammar**:
   - **Pneumatic Cushion Inflation**: `sdPillow()` combines `sdRoundBox` with a center-weighted pneumatic dome bulge + faint equatorial seam crease, Lipschitz-scaled (`* 0.78`) to eliminate raymarch silhouette rim artifacts.
   - **Volume-Preserving Squash & Stretch**: Compress `p.y` by `1.0 / sy` while expanding `p.xz` by `sqrt(sy)` on bounce impact so object volume stays physically constant.
   - **Smooth Multi-Glaze `smin` Union**: Blend both distance AND material albedo smoothly (`opSmoothUnion`), keeping `spread >= 0.84` so biomorphic clusters retain sculptural multi-lobed silhouettes instead of collapsing into a single oval.
   - **GLSL ES 3.00 Safety**: Never use ternary `?:` on `struct` types in WebGL2 (`if (a.d < b.d) return a; return b;`), and apply 2-tap rotated-grid supersampling (`(-0.25, +0.25)` & `(+0.25, -0.25)`) for razor-clean antialiased edges.

---

## 2. Recommended 8-Shot Architecture (`32.00s · 1,920 frames @ 60fps · 120.0 BPM`)

Every shot spans **2 bars (`4.00s` · `240 frames`)** locked to `120.0 BPM`:

1. **Shot 1 (`0.0–4.0s`) — The Inflation**: Flat matte coral tile inhales with damped pneumatic spring overshoot into a plump 3D pillow cushion flanked by floating bisque & ochre pearls.
2. **Shot 2 (`4.0–8.0s`) — Drop & Squish Physics**: Sage sphere, butter-ochre torus, and cobalt capsule drop sequentially on the beat with volume-preserving elastic squash and soft contact shadows.
3. **Shot 3 (`8.0–12.0s`) — Biomorphic Metaball Fusion**: Four ceramic glazes smoothly melt together via `opSmoothUnion` with velvety color bridges pulsing on the 120 BPM groove.
4. **Shot 4 (`12.0–16.0s`) — Tactile 3D Icon Trio**: Three handcrafted pure-SDF studio icons (Coral-roofed ceramic Home with brass chimney, puffy Cloud + Sun, chunky Sage Camera with obsidian glass lens) pop forward in sequence with spring spins and aligned bottom pills.
5. **Shot 5 (`16.0–20.0s`) — Studio Soft-Box Light Lab**: Hero macro fluted inflatable ceramic ring cradling a bisque pearl while the overhead studio key light orbits `135°`, paired with a minimal frosted-chalk telemetry card on the left.
6. **Shot 6 (`20.0–24.0s`) — Interactive Tactile UI Dock**: Floating ceramic pill dock with 3 cushioned keys + sliding pill toggle; a minimal vector cursor physically depresses Key 1 and flips the toggle from Sage → Coral, inflating a floating coral notification bubble.
7. **Shot 7 (`24.0–28.0s`) — 3×3 Ceramic Gallery Wall**: Nine distinct miniature soft-body sculptures rise in a diagonal spring wave across the chalk studio.
8. **Shot 8 (`28.0–32.0s`) — Calm Studio Finale**: Balanced 3-pebble sculpture settles gracefully on the left, leaving generous clean studio chalk negative space on the right for the minimalist brand lockup.

---

## 3. Audio & Tactile Foley (`120.0 BPM · F Major`)

- **Bundled Zero-Dependency Score (`scripts/make_audio.py`)**: Warm F-major Rhodes electric piano (`Fmaj9 → Dm9 → Bbmaj9 → C11/9`) + wooden marimba ostinato + pillowy studio kick & brushed shaker, layered with frame-synced **pneumatic air-inflation puffs**, **elastic silicone bounce thumps**, **matte bisque ceramic clacks**, and **F-major harmonic merge swells** (`RMS ~-17.7 dB`, `Peak <= -3.2 dBFS`, zero clipping).
- Or generate a custom studio soundtrack via `python3 ../../scripts/gemini_bgm.py --out bgm_48k.wav --style 33-inflatable-ceramic-3d --duration 32 --probe --fallback-synth`.

---

## 4. Bundled Reference Assets

- [references/style33_inflatable_ceramic_1080p60.html](./references/style33_inflatable_ceramic_1080p60.html) — Complete 8-shot 1080p60 WebGL2 Raymarched SDF + 2D Editorial Overlay studio engine.
- [scripts/make_audio.py](./scripts/make_audio.py) — 120.0 BPM F-major Rhodes/Marimba score + frame-synced inflatable/ceramic tactile foley dual-master mixer.
