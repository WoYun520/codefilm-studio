#!/usr/bin/env python3
"""
Render a 4-Palette Live Lookbook using ACTUAL scenes from ai_profile_continuity
across 4 distinctive, benchmark-backed palettes from the user's catalog.json:
  1. 042 青瓷陶土 (Ordinary Folk x Japanese Celadon)
  2. 031 云杉纸页 (Stripe Press x Kinfolk Monograph)
  3. 053 杏白红蓝 (BUCK x Vox 6:3:1 Editorial)
  4. 029 青绿桃雾 (Dia Studio x Vimeo Staff Picks Retro Optical)
"""
import os
import re
import json
import subprocess
from PIL import Image, ImageDraw, ImageFont

CDP_RENDER = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "scripts", "render_parallel_cdp.mjs"))

BASE = os.path.dirname(os.path.abspath(__file__))
SRC_HTML = os.path.join(BASE, "ai_profile_continuity_1080p60.html")
OUT_IMG = os.path.join(BASE, "palette_lookbook_4way.jpg")

THEMES = [
    {
        "id": "042",
        "name": "042 青瓷陶土",
        "bench": "对标 Ordinary Folk × 日系博物志",
        "swatches": [("鸭卵青", "#E4EEE6"), ("古驰绿", "#1F4433"), ("提香红", "#B05B24")],
        "pal": {
            "paper": "#E4EEE6",
            "paperWarm": "#D3E3D7",
            "card": "#F7FAF7",
            "ink": "#1F4433",
            "inkBorder": "#1F4433",
            "inkMuted": "#436655",
            "inkFaint": "#6D8C7D",
            "gold": "#E6A574",        # warm terracotta tint on dark pills/badges
            "copper": "#B05B24",      # Titian red primary accent
            "copperWash": "#F2E5DB",
            "emerald": "#B05B24",     # STRICT 3-color: unify highlight under Titian red!
            "emeraldLt": "#E6A574",   # light terracotta on deep Gucci green darkroom
            "emeraldWash": "#F2E5DB",
            "crimson": "#B05B24",
            "crimsonLt": "#E6A574",
            "crimsonWash": "#F2E5DB",
            "obsidian": "#153024",    # Deep Gucci Forest darkroom (NOT dead black!)
            "obsCard": "#1F4433",
        },
        "folderTop": "#C9733A",
        "folderBot": "#9E4F1E",
        "folderTab": "#8A4217",
        "darkGlow": "rgba(176, 91, 36, 0.24)",
        "darkGlow2": "rgba(228, 238, 230, 0.08)",
        "headerLightBg": "rgba(228, 238, 230, 0.94)",
        "headerDarkBg": "rgba(21, 48, 36, 0.92)",
        "darkInk": "#F2F7F3",
        "darkPillBg": "#E6A574",
        "darkPillInk": "#153024",
    },
    {
        "id": "031",
        "name": "031 云杉纸页",
        "bench": "对标 Stripe Press × Kinfolk 出版动效",
        "swatches": [("纸本白", "#EEE9D6"), ("云杉绿", "#132C1F"), ("鹿角金", "#E3BD8D")],
        "pal": {
            "paper": "#EEE9D6",
            "paperWarm": "#E2DAC1",
            "card": "#FAF7EE",
            "ink": "#132C1F",
            "inkBorder": "#132C1F",
            "inkMuted": "#3B5346",
            "inkFaint": "#6C8074",
            "gold": "#E3BD8D",        # Antler gold
            "copper": "#8F632E",      # Deep bronze-antler for crisp legibility on light paper
            "copperWash": "#F4EBDA",
            "emerald": "#132C1F",     # Spruce ink on light
            "emeraldLt": "#E3BD8D",   # Antler gold on Spruce darkroom
            "emeraldWash": "#E5ECDF",
            "crimson": "#8F632E",
            "crimsonLt": "#E3BD8D",
            "crimsonWash": "#F4EBDA",
            "obsidian": "#132C1F",    # True Spruce Green darkroom!
            "obsCard": "#1D3E2D",
        },
        "folderTop": "#E3BD8D",
        "folderBot": "#C59A62",
        "folderTab": "#AE834C",
        "darkGlow": "rgba(227, 189, 141, 0.20)",
        "darkGlow2": "rgba(238, 233, 214, 0.06)",
        "headerLightBg": "rgba(238, 233, 214, 0.94)",
        "headerDarkBg": "rgba(19, 44, 31, 0.92)",
        "darkInk": "#EEE9D6",
        "darkPillBg": "#E3BD8D",
        "darkPillInk": "#132C1F",
    },
    {
        "id": "053",
        "name": "053 杏白红蓝",
        "bench": "对标 BUCK × Vox 编辑部 6:3:1 撞色",
        "swatches": [("米杏白", "#FDF0D5"), ("深海藏青", "#003049"), ("辣椒红", "#D62828")],
        "pal": {
            "paper": "#FDF0D5",
            "paperWarm": "#F3E0B8",
            "card": "#FFFBF2",
            "ink": "#003049",
            "inkBorder": "#003049",
            "inkMuted": "#355B70",
            "inkFaint": "#678596",
            "gold": "#F7B267",        # warm apricot tint inside dark pills
            "copper": "#D62828",      # Chili red!
            "copperWash": "#FDE8E6",
            "emerald": "#D62828",     # STRICT 3-color: chili red hero accent!
            "emeraldLt": "#F26A63",   # bright coral-chili legible on deep navy
            "emeraldWash": "#FDE8E6",
            "crimson": "#D62828",
            "crimsonLt": "#F26A63",
            "crimsonWash": "#FDE8E6",
            "obsidian": "#002336",    # Deep Prussian Navy darkroom!
            "obsCard": "#003049",
        },
        "folderTop": "#E0403E",
        "folderBot": "#B91C1C",
        "folderTab": "#991B1B",
        "darkGlow": "rgba(214, 40, 40, 0.24)",
        "darkGlow2": "rgba(253, 240, 213, 0.07)",
        "headerLightBg": "rgba(253, 240, 213, 0.94)",
        "headerDarkBg": "rgba(0, 35, 54, 0.92)",
        "darkInk": "#FDF0D5",
        "darkPillBg": "#FDF0D5",
        "darkPillInk": "#003049",
    },
    {
        "id": "029",
        "name": "029 青绿桃雾",
        "bench": "对标 Dia Studio × Vimeo 复古光学",
        "swatches": [("深空黑", "#1C1B21"), ("淡桃色", "#EFCBBE"), ("马尔斯绿", "#008C8D")],
        "pal": {
            "paper": "#F5E9E4",
            "paperWarm": "#EFCBBE",   # Verbatim catalog peach!
            "card": "#FFFBF9",
            "ink": "#1C1B21",
            "inkBorder": "#1C1B21",
            "inkMuted": "#524D59",
            "inkFaint": "#857F8E",
            "gold": "#EFCBBE",        # Verbatim peach on dark ink pills!
            "copper": "#008C8D",      # Verbatim Mars Teal!
            "copperWash": "#DFF1F1",
            "emerald": "#008C8D",
            "emeraldLt": "#26B5B6",   # Luminous Mars Teal on deep space darkroom
            "emeraldWash": "#DFF1F1",
            "crimson": "#008C8D",
            "crimsonLt": "#EFCBBE",
            "crimsonWash": "#F8E3DB",
            "obsidian": "#1C1B21",    # Verbatim Deep Space Charcoal!
            "obsCard": "#282630",
        },
        "folderTop": "#EFCBBE",
        "folderBot": "#DDA997",
        "folderTab": "#C99280",
        "darkGlow": "rgba(0, 140, 141, 0.24)",
        "darkGlow2": "rgba(239, 203, 190, 0.09)",
        "headerLightBg": "rgba(245, 233, 228, 0.94)",
        "headerDarkBg": "rgba(28, 27, 33, 0.92)",
        "darkInk": "#F7ECE8",
        "darkPillBg": "#EFCBBE",
        "darkPillInk": "#1C1B21",
    },
]

# 3 representative frames: Light 3-Card Agenda, Dark 8-Agent Hub, Light Ceramic Odometer (user's screenshot frame!)
SAMPLE_TIMES = [
    ("亮场 · 三步卡片", 21.0),
    ("暗场 · 八大平台中枢", 63.0),
    ("亮场 · 500→012 翻页牌", 92.2),
]


def patch_html(base_html, th):
    h = base_html
    # 1. Replace PAL object
    pal_js = "const PAL = " + json.dumps(th["pal"], indent=2) + ";"
    h = re.sub(r"const PAL = \{[\s\S]*?\};", pal_js, h, count=1)

    # 2. Replace Folder Icon colors so no stray yellow!
    h = h.replace("c.fillStyle = '#D98218';", f"c.fillStyle = '{th['folderTab']}';")
    h = h.replace("g.addColorStop(0, '#F8B84E');", f"g.addColorStop(0, '{th['folderTop']}');")
    h = h.replace("g.addColorStop(1, '#E3921B');", f"g.addColorStop(1, '{th['folderBot']}');")

    # 3. Replace Dark Theater Bg glows (zero green+yellow!)
    h = re.sub(
        r"if \(mood === 'crimson'\) \{[\s\S]*?g1\.addColorStop\(1, 'rgba\(6, 7, 9, 0\)'\);",
        f"g1.addColorStop(0, '{th['darkGlow']}');\n"
        f"  g1.addColorStop(0.55, '{th['darkGlow2']}');\n"
        f"  g1.addColorStop(1, 'rgba(0, 0, 0, 0)');",
        h,
        count=1,
    )

    # 4. Replace header backgrounds & dark pill colors
    h = h.replace(
        "c.fillStyle = dark ? 'rgba(6, 7, 9, 0.90)' : 'rgba(250, 248, 242, 0.94)';",
        f"c.fillStyle = dark ? '{th['headerDarkBg']}' : '{th['headerLightBg']}';",
    )
    h = h.replace("bg: dark ? '#181B22' : PAL.ink,", "bg: dark ? PAL.obsCard : PAL.ink,")
    h = h.replace("c.fillStyle = dark ? '#12151C' : '#FFFFFF';", "c.fillStyle = dark ? PAL.obsCard : PAL.card;")
    h = h.replace("c.fillStyle = dark ? 'rgba(16, 18, 23, 0.94)' : '#FFFFFF';", "c.fillStyle = dark ? PAL.obsCard : PAL.card;")

    # 5. Unify Dark Hub glow & central pill + wire color (NO black+yellow+green!)
    h = h.replace(
        "c.shadowColor = 'rgba(245,166,35,0.28)'; c.shadowBlur = 46;",
        f"c.shadowColor = '{th['darkGlow']}'; c.shadowBlur = 46;",
    )
    h = h.replace(
        "bg: PAL.gold, color: PAL.ink, font: `800 15px ${FONT_ZH}`, h: 34, padX: 18, center: true,",
        f"bg: '{th['darkPillBg']}', color: '{th['darkPillInk']}', font: `800 15px ${{FONT_ZH}}`, h: 34, padX: 18, center: true,",
    )
    h = h.replace(
        "drawElevatedCard(c, cx - hubW / 2, cy - hubH / 2 + (1 - ent) * 24, hubW, hubH, 26, true, PAL.gold);",
        f"drawElevatedCard(c, cx - hubW / 2, cy - hubH / 2 + (1 - ent) * 24, hubW, hubH, 26, true, '{th['darkPillBg']}');",
    )
    # Unify dark hub agent card strokes & text to palette darkInk
    h = h.replace("c.font = `700 22px ${FONT_EN}`; c.fillStyle = '#FFFFFF';", f"c.font = `700 22px ${{FONT_EN}}`; c.fillStyle = '{th['darkInk']}';")
    h = h.replace("c.font = `800 30px ${FONT_MONO}`; c.fillStyle = '#FFFFFF';", f"c.font = `800 30px ${{FONT_MONO}}`; c.fillStyle = '{th['darkInk']}';")
    # Unify light split-flap tile fill to PAL.card instead of stark #FFFFFF
    h = h.replace("rrect(c, dx, dy, dw, dh, 16);\n    c.fillStyle = '#FFFFFF'; c.fill();", "rrect(c, dx, dy, dw, dh, 16);\n    c.fillStyle = PAL.card; c.fill();")
    # Unify light agenda STEP 02/03 accents to clean 2-tier (Ink + Accent, no 3-color rainbow!)
    h = h.replace(
        "col: PAL.copper, wash: PAL.copperWash",
        "col: PAL.ink, wash: PAL.paperWarm",
    )
    # Remove any red/yellow/green macOS traffic dots
    h = h.replace("['#E53935', '#F5A623', '#0E7C50']", "[PAL.inkFaint, PAL.inkFaint, PAL.inkFaint]")
    h = h.replace("['#E53935', '#F5A623', '#16A36A']", "['rgba(255,255,255,0.28)', 'rgba(255,255,255,0.28)', 'rgba(255,255,255,0.28)']")
    return h


def load_font(size, bold=False):
    candidates = [
        "/System/Library/Fonts/PingFang.ttc",
        "/System/Library/Fonts/STHeiti Medium.ttc",
        "/System/Library/Fonts/Hiragino Sans GB.ttc",
    ]
    for path in candidates:
        if os.path.exists(path):
            try:
                return ImageFont.truetype(path, size, index=2 if bold and path.endswith(".ttc") else 0)
            except Exception:
                try:
                    return ImageFont.truetype(path, size)
                except Exception:
                    pass
    return ImageFont.load_default()


def main():
    with open(SRC_HTML, encoding="utf-8") as f:
        base_html = f.read()

    tmp_dir = os.path.join(BASE, "_lookbook_tmp")
    os.makedirs(tmp_dir, exist_ok=True)

    captured = {}  # (theme_id, idx) -> PIL.Image
    frame_nums = [int(round(sec * 60)) for _, sec in SAMPLE_TIMES]
    frames_arg = ",".join(str(n) for n in frame_nums)

    for th in THEMES:
        html_path = os.path.join(tmp_dir, f"theme_{th['id']}.html")
        with open(html_path, "w", encoding="utf-8") as f:
            f.write(patch_html(base_html, th))
        f_out = os.path.join(tmp_dir, f"frames_{th['id']}")
        os.makedirs(f_out, exist_ok=True)
        subprocess.run(
            [
                "node", CDP_RENDER,
                "--html", html_path,
                "--out", f_out,
                "--width", "1920", "--height", "1080",
                "--workers", "1",
                "--frames", frames_arg,
                "--format", "jpeg",
            ],
            check=True,
        )
        for idx, fn in enumerate(frame_nums):
            p1 = os.path.join(f_out, f"frame_{fn:05d}.jpg")
            p2 = os.path.join(f_out, f"frame_{fn:04d}.jpg")
            fp = p1 if os.path.exists(p1) else p2
            captured[(th["id"], idx)] = Image.open(fp).convert("RGB")
            print(f"Captured {th['name']} @ frame {fn}")

    # Compose crisp high-res 4-row x 3-col lookbook (left info panel + 3 thumbnails)
    thumb_w, thumb_h = 640, 360
    left_w = 420
    pad = 24
    header_h = 88
    row_h = thumb_h + 24

    total_w = pad + left_w + pad + (thumb_w + 18) * 3 - 18 + pad
    total_h = header_h + len(THEMES) * row_h + pad

    sheet = Image.new("RGB", (total_w, total_h), (24, 24, 27))
    draw = ImageDraw.Draw(sheet)

    f_title = load_font(30, bold=True)
    f_sub = load_font(18, bold=False)
    f_name = load_font(26, bold=True)
    f_bench = load_font(16, bold=False)
    f_hex = load_font(15, bold=True)

    draw.text((pad, 20), "AI 个人工作档案 · 精选 4 套非普通配色实景对比（均出自你的 100 组配色库）", fill=(248, 248, 250), font=f_title)
    draw.text((pad, 56), "严格 6:3:1 三色克制原则 · 告别死黑蓝 / 黑黄绿 / 廉价白底 · 左至右：亮场卡片 / 暗场中枢 / 翻页数字牌", fill=(175, 178, 188), font=f_sub)

    for r_idx, th in enumerate(THEMES):
        y0 = header_h + r_idx * row_h
        # Left info card
        draw.rounded_rectangle([pad, y0, pad + left_w, y0 + thumb_h], radius=16, fill=(36, 37, 42), outline=(64, 66, 74), width=2)
        draw.text((pad + 22, y0 + 24), f"方案 {r_idx + 1} · {th['name']}", fill=(255, 255, 255), font=f_name)
        draw.text((pad + 22, y0 + 62), th["bench"], fill=(195, 198, 208), font=f_bench)

        # Draw 3 large crisp color swatches
        sy = y0 + 112
        for s_idx, (cname, chex) in enumerate(th["swatches"]):
            by = sy + s_idx * 74
            rgb = tuple(int(chex[i:i+2], 16) for i in (1, 3, 5))
            draw.rounded_rectangle([pad + 22, by, pad + 110, by + 54], radius=10, fill=rgb, outline=(255, 255, 255), width=1)
            draw.text((pad + 128, by + 6), cname, fill=(245, 245, 248), font=f_bench)
            draw.text((pad + 128, by + 30), chex, fill=(165, 170, 182), font=f_hex)

        # Paste 3 actual rendered scene frames
        for c_idx in range(3):
            x0 = pad + left_w + pad + c_idx * (thumb_w + 18)
            im = captured[(th["id"], c_idx)].resize((thumb_w, thumb_h), Image.Resampling.LANCZOS)
            sheet.paste(im, (x0, y0))
            draw.rectangle([x0, y0, x0 + thumb_w - 1, y0 + thumb_h - 1], outline=(75, 78, 86), width=2)

    sheet.save(OUT_IMG, quality=93)
    print(f"Saved 4-palette lookbook -> {OUT_IMG} ({sheet.size[0]}x{sheet.size[1]})")


if __name__ == "__main__":
    main()
