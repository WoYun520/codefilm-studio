#!/usr/bin/env python3
"""
Batch-converts vintage B&W halftone illustrations (on pure #FFFFFF) into transparent RGBA
paper-cutout stickers with warm archival newsprint tint + 7px hand-cut off-white border (#F5EFE2).
Uses exterior flood-fill so internal white highlights (shirts, paper pages, cups) stay intact!

Usage:
  python3 prep_cutouts.py --in <raw_dir> --out <assets_dir> [--qa <qa_sheet.png>]
"""
import argparse
import glob
import os
from collections import deque
import numpy as np
from PIL import Image, ImageDraw, ImageFilter


def make_sticker(src_path: str, dst_path: str, thresh: int = 240, border_px: int = 7, max_side: int = 780):
    im = Image.open(src_path).convert("RGB")
    if max(im.size) > max_side:
        im.thumbnail((max_side, max_side), Image.Resampling.LANCZOS)
    arr = np.array(im, dtype=np.uint8)
    h, w, _ = arr.shape
    gray = (0.299 * arr[:, :, 0] + 0.587 * arr[:, :, 1] + 0.114 * arr[:, :, 2]).astype(np.uint8)

    # Exterior flood-fill of pure white background
    bg = np.zeros((h, w), dtype=bool)
    q = deque()
    for x in range(w):
        if gray[0, x] >= thresh:
            bg[0, x] = True
            q.append((0, x))
        if gray[h - 1, x] >= thresh:
            bg[h - 1, x] = True
            q.append((h - 1, x))
    for y in range(h):
        if gray[y, 0] >= thresh:
            bg[y, 0] = True
            q.append((y, 0))
        if gray[y, w - 1] >= thresh:
            bg[y, w - 1] = True
            q.append((y, w - 1))
    while q:
        cy, cx = q.popleft()
        for ny, nx in ((cy - 1, cx), (cy + 1, cx), (cy, cx - 1), (cy, cx + 1)):
            if 0 <= ny < h and 0 <= nx < w and not bg[ny, nx] and gray[ny, nx] >= thresh:
                bg[ny, nx] = True
                q.append((ny, nx))

    fg = (~bg).astype(np.uint8) * 255
    ys, xs = np.where(fg > 0)
    pad = border_px + 8
    y0, y1 = max(0, ys.min() - pad), min(h, ys.max() + pad + 1)
    x0, x1 = max(0, xs.min() - pad), min(w, xs.max() + pad + 1)
    fg = fg[y0:y1, x0:x1]
    gray_c = gray[y0:y1, x0:x1]
    ch, cw = fg.shape

    # Warm archival newsprint tint
    tint_r = np.clip(gray_c * 0.96 + 8, 0, 255).astype(np.uint8)
    tint_g = np.clip(gray_c * 0.94 + 6, 0, 255).astype(np.uint8)
    tint_b = np.clip(gray_c * 0.88 + 2, 0, 255).astype(np.uint8)

    mask_im = Image.fromarray(fg)
    dilated = mask_im.filter(ImageFilter.MaxFilter(size=border_px * 2 + 1))
    dilated_soft = dilated.filter(ImageFilter.GaussianBlur(radius=0.8))
    d_arr = np.array(dilated_soft, dtype=np.uint8)

    out = np.zeros((ch, cw, 4), dtype=np.uint8)
    out[:, :, 0] = 245  # #F5EFE2 archival hand-cut sticker border
    out[:, :, 1] = 239
    out[:, :, 2] = 226
    out[:, :, 3] = d_arr

    fg_bool = fg > 128
    out[fg_bool, 0] = tint_r[fg_bool]
    out[fg_bool, 1] = tint_g[fg_bool]
    out[fg_bool, 2] = tint_b[fg_bool]
    out[fg_bool, 3] = 255

    Image.fromarray(out).save(dst_path)
    return cw, ch


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--in", dest="in_dir", required=True)
    ap.add_argument("--out", dest="out_dir", required=True)
    ap.add_argument("--qa", default="")
    ap.add_argument("--thresh", type=int, default=240)
    ap.add_argument("--border", type=int, default=7)
    args = ap.parse_args()

    os.makedirs(args.out_dir, exist_ok=True)
    files = sorted(
        glob.glob(os.path.join(args.in_dir, "*.jpg"))
        + glob.glob(os.path.join(args.in_dir, "*.jpeg"))
        + glob.glob(os.path.join(args.in_dir, "*.png"))
    )
    saved = []
    for fp in files:
        stem = os.path.splitext(os.path.basename(fp))[0]
        dst = os.path.join(args.out_dir, f"{stem}.png")
        cw, ch = make_sticker(fp, dst, thresh=args.thresh, border_px=args.border)
        print(f"Cutout {stem}.png -> {cw}x{ch}")
        saved.append((stem, dst))

    if args.qa and saved:
        cols = min(4, len(saved))
        rows = (len(saved) + cols - 1) // cols
        sheet = Image.new("RGB", (cols * 320, rows * 320), (24, 38, 56))
        draw = ImageDraw.Draw(sheet)
        for idx, (stem, dst) in enumerate(saved):
            st = Image.open(dst)
            st.thumbnail((280, 260), Image.Resampling.LANCZOS)
            r, c = divmod(idx, cols)
            sheet.paste(st, (c * 320 + (320 - st.width) // 2, r * 320 + (300 - st.height) // 2 + 16), st)
            draw.text((c * 320 + 12, r * 320 + 6), stem, fill=(240, 200, 60))
        sheet.save(args.qa)
        print(f"Saved sticker QA sheet: {args.qa}")


if __name__ == "__main__":
    main()
