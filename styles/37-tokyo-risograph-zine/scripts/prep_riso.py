#!/usr/bin/env python3
"""
True 2-Drum Tokyo Risograph Halftone Color Separator.
Converts high-contrast editorial ink/woodcut illustrations on pure #FFFFFF into TWO separate
transparent RGBA ink-drum plates:
  - <name>_blue.png   : International Cobalt Blue (#1338CE) — deep ink lines & 15° halftone shadows
  - <name>_orange.png : Fluorescent Vermilion Orange (#FF4A26) — luminous midtones & 75° halftone grain

When composited over warm Japanese washi paper (#F6F1E5) using `multiply` blend mode with subtle
±2–3px mechanical drum misregistration, overlapping ink naturally creates deep velvet indigo-plum!
"""
import argparse
import os
import numpy as np
from PIL import Image, ImageDraw

BLUE_RGB   = (19, 56, 206)   # #1338CE Cobalt Klein Blue
ORANGE_RGB = (255, 74, 38)   # #FF4A26 Fluorescent Vermilion-Orange


def make_halftone_screen(h: int, w: int, angle_deg: float, pitch: float) -> np.ndarray:
    """Returns a periodic [0, 1] circular dot threshold field rotated at angle_deg."""
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    rad = np.deg2rad(angle_deg)
    ca, sa = np.cos(rad), np.sin(rad)
    rx = (xx * ca - yy * sa) / pitch
    ry = (xx * sa + yy * ca) / pitch
    fx = rx - np.floor(rx) - 0.5
    fy = ry - np.floor(ry) - 0.5
    dist = np.sqrt(fx * fx + fy * fy) / 0.7071  # 0 at dot center, ~1 at corner
    return np.clip(dist, 0.0, 1.0)


def separate_riso(src_path: str, out_dir: str, stem: str, max_side: int = 760):
    im = Image.open(src_path).convert("RGB")
    if max(im.size) > max_side:
        im.thumbnail((max_side, max_side), Image.Resampling.LANCZOS)
    arr = np.array(im, dtype=np.float32)
    gray = (0.299 * arr[:, :, 0] + 0.587 * arr[:, :, 1] + 0.114 * arr[:, :, 2]) / 255.0
    # Ink density: 0 = pure white paper, 1 = solid black ink
    ink = np.clip((0.95 - gray) / 0.90, 0.0, 1.0)

    # Crop tightly around actual ink with clean margin
    ys, xs = np.where(ink > 0.06)
    if len(ys) > 0:
        pad = 12
        y0, y1 = max(0, ys.min() - pad), min(ink.shape[0], ys.max() + pad + 1)
        x0, x1 = max(0, xs.min() - pad), min(ink.shape[1], xs.max() + pad + 1)
        ink = ink[y0:y1, x0:x1]

    h, w = ink.shape
    rng = np.random.default_rng(abs(hash(stem)) % (2**31))
    riso_grain = rng.normal(0.0, 0.045, (h, w)).astype(np.float32)

    # --- DRUM B: COBALT BLUE (#1338CE) — strong structural linework + deep shadows (15° screen) ---
    # Deep blacks (>0.55) stay crisp solid cobalt linework; mid-darks (0.18..0.60) get tactile 15° dot screening!
    sc_blue = make_halftone_screen(h, w, 15.0, 4.4)
    blue_line = np.clip((ink - 0.42) / 0.30, 0.0, 1.0)
    blue_dots = ((ink * 1.15 + riso_grain) > (sc_blue * 0.88 + 0.14)).astype(np.float32) * np.clip(ink * 1.4, 0.0, 0.85)
    blue_alpha = np.clip(np.maximum(blue_line, blue_dots) * 0.94, 0.0, 1.0)
    blue_alpha[ink < 0.05] = 0.0

    # --- DRUM A: FLUORESCENT ORANGE (#FF4A26) — rich midtones + glowing graphic fills (75° screen) ---
    # Peaks strongly in midtones & soft shading (0.12..0.75) + partial overprint on darks for deep velvet indigo-plum!
    sc_org = make_halftone_screen(h, w, 75.0, 5.2)
    org_tone = np.clip((ink - 0.08) * 1.35, 0.0, 0.92)
    org_dots = ((org_tone + riso_grain) > (sc_org * 0.82 + 0.12)).astype(np.float32) * 0.86
    # Solid accent core on mid-dense zones so fluorescent orange REALLY pops!
    org_mid_fill = np.clip(1.0 - np.abs(ink - 0.42) / 0.34, 0.0, 1.0) * 0.58
    org_alpha = np.clip(np.maximum(org_dots, org_mid_fill), 0.0, 0.92)
    org_alpha[ink < 0.06] = 0.0

    def save_plate(alpha_f, rgb, path):
        rgba = np.zeros((h, w, 4), dtype=np.uint8)
        rgba[:, :, 0] = rgb[0]
        rgba[:, :, 1] = rgb[1]
        rgba[:, :, 2] = rgb[2]
        rgba[:, :, 3] = np.clip(alpha_f * 255.0, 0, 255).astype(np.uint8)
        Image.fromarray(rgba).save(path)
        return rgba

    b_rgba = save_plate(blue_alpha, BLUE_RGB, os.path.join(out_dir, f"{stem}_blue.png"))
    o_rgba = save_plate(org_alpha, ORANGE_RGB, os.path.join(out_dir, f"{stem}_orange.png"))
    print(f"Separated {stem}: {w}x{h} -> {stem}_blue.png & {stem}_orange.png")
    return b_rgba, o_rgba


def preview_overprint(b_rgba, o_rgba, offset=(4, -3)):
    """Simulates real multiply overprint on warm Japanese washi (#F6F1E5) with drum offset."""
    h, w, _ = b_rgba.shape
    paper = np.full((h, w, 3), [246, 241, 229], dtype=np.float32) / 255.0

    def apply_mul(base, plate, dx=0, dy=0):
        shifted = np.zeros_like(plate)
        src_y0 = max(0, -dy); src_y1 = min(h, h - dy)
        dst_y0 = max(0, dy);  dst_y1 = min(h, h + dy)
        src_x0 = max(0, -dx); src_x1 = min(w, w - dx)
        dst_x0 = max(0, dx);  dst_x1 = min(w, w + dx)
        shifted[dst_y0:dst_y1, dst_x0:dst_x1] = plate[src_y0:src_y1, src_x0:src_x1]
        a = shifted[:, :, 3:4].astype(np.float32) / 255.0
        col = shifted[:, :, :3].astype(np.float32) / 255.0
        # Physical ink multiply: base * (1 - a + a * col)
        return base * (1.0 - a + a * col)

    comp = apply_mul(paper, o_rgba, offset[0], offset[1])
    comp = apply_mul(comp, b_rgba, 0, 0)
    return Image.fromarray(np.clip(comp * 255.0, 0, 255).astype(np.uint8))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--manifest", required=True, help="JSON mapping stem -> source jpg path")
    ap.add_argument("--out", required=True)
    ap.add_argument("--qa", default="")
    args = ap.parse_args()

    import json
    os.makedirs(args.out, exist_ok=True)
    manifest = json.load(open(args.manifest, encoding="utf-8"))
    previews = []
    for stem, src in manifest.items():
        b, o = separate_riso(src, args.out, stem)
        previews.append((stem, preview_overprint(b, o)))

    if args.qa and previews:
        cols = 4
        rows = (len(previews) + cols - 1) // cols
        sheet = Image.new("RGB", (cols * 340, rows * 340), (246, 241, 229))
        draw = ImageDraw.Draw(sheet)
        for idx, (stem, pim) in enumerate(previews):
            pim.thumbnail((300, 290), Image.Resampling.LANCZOS)
            r, c = divmod(idx, cols)
            sheet.paste(pim, (c * 340 + (340 - pim.width) // 2, r * 340 + 34))
            draw.rectangle([c * 340 + 10, r * 340 + 6, c * 340 + 185, r * 340 + 28], fill=(19, 56, 206))
            draw.text((c * 340 + 16, r * 340 + 11), stem, fill=(246, 241, 229))
        sheet.save(args.qa)
        print(f"Saved 2-drum overprint QA sheet: {args.qa}")
