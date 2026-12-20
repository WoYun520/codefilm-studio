#!/usr/bin/env python3
"""Prepare crisp resized JPEGs of Continuity-Craft real museum screenshots for fast Chromium preload."""
import os
from PIL import Image

SRC_DIR = os.path.expanduser("~/Downloads/视频/continuity-craft/assets")
OUT_DIR = os.path.expanduser("~/Downloads/视频/continuity_explainer_v2/assets_opt")
os.makedirs(OUT_DIR, exist_ok=True)

ASSETS = {
    "hero": ("preview-monograph-hero.png", 1440),
    "optics_spread": ("preview-chapter-spread.png", 1440),
    "studio": ("preview-studio-theater.png", 1440),
    "hardware": ("preview-hardware.png", 1440),
    "wall6x6": ("preview-wall-6x6.png", 1600),
    "playground": ("preview-playground.png", 1440),
    "split_compare": ("preview-optics.png", 1440),
}

for key, (fname, max_w) in ASSETS.items():
    p = os.path.join(SRC_DIR, fname)
    im = Image.open(p).convert("RGB")
    if im.width > max_w:
        nh = int(round(im.height * (max_w / im.width)))
        im = im.resize((max_w, nh), Image.Resampling.LANCZOS)
    out = os.path.join(OUT_DIR, f"{key}.jpg")
    im.save(out, quality=92, optimize=True)
    print(f"Prepared {key}: {im.size} -> {os.path.getsize(out) // 1024} KB")
