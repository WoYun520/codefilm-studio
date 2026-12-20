#!/usr/bin/env python3
"""
Builds self-contained X-native 4:5 (1080x1350 @ 60fps) Warren Buffett Director's Cut 2.0 HTML.
10 Acts · 28+ Rapid Visual Beats · 11 Custom Vintage Halftone Paper-Cutout Stickers · Word-Synced Subtitles.
"""
import base64
import json
import os

V2_DIR = os.path.dirname(os.path.abspath(__file__))
ASSETS_DIR = os.path.join(os.path.dirname(V2_DIR), "assets")
tl = json.load(open(os.path.join(V2_DIR, "timeline.json"), encoding="utf-8"))

ASSET_NAMES = [
    "buffett_boy", "buffett_young", "buffett_munger", "buffett_elder",
    "prop_graham_book", "prop_steakhouse", "prop_loom",
    "prop_coke_crate", "prop_smartphone", "prop_omaha_house", "prop_breakfast",
]
assets_b64 = {}
for name in ASSET_NAMES:
    p = os.path.join(ASSETS_DIR, f"{name}.png")
    assets_b64[name] = "data:image/png;base64," + base64.b64encode(open(p, "rb").read()).decode("ascii")


def build_subtitle_cues(timeline):
    cues = []
    # Exact token index slices verified against v2/timeline.json WordBoundary output!
    slices = {
        "01": [
            (0, 5, "如果你把 100 美元", "100 美元"),
            (5, 15, "放进一台能跑 84 年的复利机器", "84 年"),
            (15, 22, "最后吐出来的，不是几万块", "几万块"),
            (22, 26, "而是巴菲特的一生", "巴菲特的一生"),
        ],
        "02": [
            (0, 9, "6 岁批发 6 瓶可乐拆卖赚 5 美分", "赚 5 美分"),
            (9, 16, "11 岁用攒下的 114 美元", "114 美元"),
            (16, 21, "买下人生第一只股票", "第一只股票"),
            (21, 25, "三天就暴跌三分之一", "暴跌三分之一"),
            (25, 34, "14 岁就用送报纸的钱", "14 岁"),
            (34, 39, "买下 40 英亩农场收租", "40 英亩农场"),
        ],
        "03": [
            (0, 6, "19 岁，哈佛商学院面试十分钟", "十分钟"),
            (6, 11, "就把他拒之门外", "拒之门外"),
            (11, 18, "这是他一生最幸运的拒绝", "最幸运的拒绝"),
            (18, 22, "他转身考进哥伦比亚大学", "哥伦比亚大学"),
            (22, 30, "拜入价值投资之父格雷厄姆门下", "格雷厄姆"),
            (30, 35, "甚至愿意义务免费打工", "免费打工"),
        ],
        "04": [
            (0, 7, "1964 年，美国运通爆出色拉油丑闻", "美国运通"),
            (7, 12, "股价腰斩，华尔街一片恐慌", "股价腰斩"),
            (12, 17, "巴菲特没有看 K 线", "没有看 K 线"),
            (17, 26, "亲自蹲在奥马哈牛排馆收银台后", "牛排馆收银台"),
            (26, 35, "数结账的人手里还在掏运通卡", "掏运通卡"),
            (35, 40, "当场押上四成仓位", "四成仓位"),
        ],
        "05": [
            (0, 8, "因老板少报 12.5 美分", "12.5 美分"),
            (8, 17, "他一怒赌气买下濒临倒闭的伯克希尔", "赌气买下"),
            (17, 22, "直到查理·芒格点醒他", "查理·芒格"),
            (22, 25, "彻底丢掉「捡烟蒂」", "捡烟蒂"),
            (25, 37, "用保险浮存金买有护城河的伟大公司", "护城河"),
        ],
        "06": [
            (0, 7, "1988 年，砸下 10 亿美元重仓可口可乐", "10 亿美元"),
            (7, 15, "死拿 37 年，一股未卖", "37 年"),
            (15, 25, "如今光每年现金分红就超 7 亿美元", "7 亿美元"),
            (25, 33, "几乎一年赚回当年全部本金", "一年赚回本金"),
        ],
        "07": [
            (0, 3, "1999 年互联网狂热", "1999 年"),
            (3, 12, "杂志封面公开群嘲他是「过时老头」", "过时老头"),
            (12, 18, "半年后纳斯达克崩盘 78%", "崩盘 78%"),
            (18, 24, "2008 金融危机，华尔街都在逃命", "2008 金融危机"),
            (24, 31, "他坐在奥马哈旧书桌前", "旧书桌前"),
            (31, 36, "反手写下 50 亿美元支票", "50 亿美元支票"),
            (36, 46, "在纽约时报写下：我正在买入美国", "我正在买入美国"),
        ],
        "08": [
            (0, 7, "很多人说他不懂科技", "不懂科技"),
            (7, 14, "可就在 86 岁那年", "86 岁"),
            (14, 19, "他看透苹果不是手机", "苹果"),
            (19, 27, "而是黏性最强的消费品护城河", "消费品护城河"),
            (27, 35, "一笔重仓狂赚超 1,000 亿美元", "1,000 亿美元"),
            (35, 40, "创下人类单笔投资纪录", "单笔投资纪录"),
        ],
        "09": [
            (0, 12, "最震撼的，从不是哪一笔神操作", "神操作"),
            (12, 16, "巴菲特 99% 的财富", "99%"),
            (16, 26, "全是在 50 岁以后才滚出来的", "50 岁以后"),
            (26, 33, "六十年下来，伯克希尔暴涨 55,000 倍", "55,000 倍"),
        ],
        "10": [
            (0, 5, "直到 95 岁这年", "95 岁"),
            (5, 11, "他正式把伯克希尔交棒出去", "交棒出去"),
            (11, 21, "一辈子住在 3 万美元的老房子里", "3 万美元"),
            (21, 37, "看股市决定买 $2.61 还是 $3.17 麦当劳", "麦当劳"),
            (37, 40, "喝着樱桃可乐", "樱桃可乐"),
            (40, 45, "捐出几乎全部身家", "全部身家"),
            (45, 52, "巴菲特留给世界最贵的答案", "最贵的答案"),
            (52, 58, "其实就两个字：时间", "时间"),
        ],
    }
    for sc in timeline["scenes"]:
        sid = sc["id"]
        ws = sc["words"]
        for i0, i1, txt, hl in slices[sid]:
            a = ws[min(i0, len(ws) - 1)]["t0"]
            b = ws[min(i1 - 1, len(ws) - 1)]["t1"]
            cues.append({"t0": a, "t1": b + 0.14, "text": txt, "hl": hl, "scene": sid})
    return cues


cues = build_subtitle_cues(tl)

HTML_TEMPLATE = r'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8" />
<title>巴菲特的一生 · 导演剪辑版 2.0 (X 原生 4:5 1080×1350 @ 60fps)</title>
<style>
  * { margin: 0; padding: 0; box-sizing: border-box; }
  html, body {
    width: 1080px; height: 1350px; overflow: hidden; background: #E8B924;
    font-family: "PingFang SC", -apple-system, BlinkMacSystemFont, "SF Pro Display", "Hiragino Sans GB", sans-serif;
    -webkit-font-smoothing: antialiased;
  }
  canvas { display: block; width: 1080px; height: 1350px; }
</style>
</head>
<body>
<div style="display:none">__HIDDEN_IMGS__</div>
<canvas id="c" width="1080" height="1350"></canvas>
<script>
(() => {
  const W = 1080, H = 1350, FPS = 60;
  const TL = __TL_JSON__;
  const CUES = __CUES_JSON__;
  const TOTAL_FRAMES = TL.total_frames;

  const canvas = document.getElementById('c');
  const ctx = canvas.getContext('2d');

  const FONT_ZH = '"PingFang SC", "Hiragino Sans GB", -apple-system, "Microsoft YaHei", sans-serif';
  const FONT_SERIF = 'Georgia, "Songti SC", "STSong", serif';
  const FONT_MONO = '"SF Mono", ui-monospace, Menlo, monospace';

  // --- Editorial Magazine Collage Palette ---
  const MUSTARD  = '#E8B924';
  const NAVY     = '#12243F';
  const RED      = '#BA2A1E';
  const COKE_RED = '#8F1B17';
  const FOREST   = '#153225';
  const TEAL     = '#123338';
  const ESPRESSO = '#26201E';
  const OBSIDIAN = '#181A20';
  const PAPER    = '#F3ECE0';
  const KRAFT    = '#CFA878';
  const KRAFT_D  = '#A68052';
  const INK      = '#171718';
  const CREAM    = '#FAF5E8';
  const GOLD     = '#F3C746';
  const EMERALD  = '#1F7A4D';

  const IMG = {};
  for (const name of [
    'buffett_boy','buffett_young','buffett_munger','buffett_elder',
    'prop_graham_book','prop_steakhouse','prop_loom',
    'prop_coke_crate','prop_smartphone','prop_omaha_house','prop_breakfast'
  ]) {
    IMG[name] = document.getElementById('asset_' + name);
  }

  function mulberry32(a) {
    return function() {
      let t = a += 0x6D2B79F5;
      t = Math.imul(t ^ (t >>> 15), t | 1);
      t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }
  const grainCan = document.createElement('canvas');
  grainCan.width = 256; grainCan.height = 256;
  const gctx = grainCan.getContext('2d');
  const gimg = gctx.createImageData(256, 256);
  const rand = mulberry32(19302);
  for (let i = 0; i < gimg.data.length; i += 4) {
    const v = Math.floor(rand() * 255);
    gimg.data[i] = v; gimg.data[i+1] = v; gimg.data[i+2] = v; gimg.data[i+3] = 20;
  }
  gctx.putImageData(gimg, 0, 0);
  const grainPat = ctx.createPattern(grainCan, 'repeat');

  const dotCan = document.createElement('canvas');
  dotCan.width = 16; dotCan.height = 16;
  const dctx = dotCan.getContext('2d');
  dctx.fillStyle = 'rgba(20, 18, 16, 0.08)';
  dctx.beginPath(); dctx.arc(4, 4, 1.8, 0, Math.PI * 2); dctx.arc(12, 12, 1.8, 0, Math.PI * 2); dctx.fill();
  const dotPat = ctx.createPattern(dotCan, 'repeat');

  const clamp = (x, a, b) => Math.max(a, Math.min(b, x));
  const lerp = (a, b, t) => a + (b - a) * t;
  const smooth = (a, b, x) => { const t = clamp((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t); };
  const easeOutCubic = x => 1 - Math.pow(1 - clamp(x, 0, 1), 3);
  const easeOutBack = (x, s = 1.55) => { const t = clamp(x, 0, 1) - 1; return 1 + (s + 1) * t * t * t + s * t * t; };

  function rr(x, y, w, h, r) {
    if (w <= 0 || h <= 0) { ctx.beginPath(); return; }
    const rad = Math.max(0, Math.min(r, w * 0.5, h * 0.5));
    ctx.beginPath();
    ctx.moveTo(x + rad, y);
    ctx.arcTo(x + w, y, x + w, y + h, rad);
    ctx.arcTo(x + w, y + h, x, y + h, rad);
    ctx.arcTo(x, y + h, x, y, rad);
    ctx.arcTo(x, y, x + w, y, rad);
    ctx.closePath();
  }

  function stopJitter(t, seed = 1) {
    const s = Math.floor(t * 12.0) + seed * 37;
    const h1 = Math.sin(s * 12.9898) * 43758.5453;
    const h2 = Math.sin(s * 78.233) * 43758.5453;
    return {
      dx: ((h1 - Math.floor(h1)) - 0.5) * 4.0,
      dy: ((h2 - Math.floor(h2)) - 0.5) * 4.0,
      rot: ((h1 - Math.floor(h1)) - 0.5) * 0.018
    };
  }

  function drawBg(color, vignetteDark = true) {
    ctx.fillStyle = color;
    ctx.fillRect(0, 0, W, H);
    ctx.fillStyle = dotPat;
    ctx.fillRect(0, 0, W, H);
    ctx.fillStyle = grainPat;
    ctx.fillRect(0, 0, W, H);
    if (vignetteDark) {
      const g = ctx.createRadialGradient(W * 0.5, H * 0.45, 200, W * 0.5, H * 0.5, 960);
      g.addColorStop(0, 'rgba(0,0,0,0)');
      g.addColorStop(1, 'rgba(0,0,0,0.28)');
      ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
    }
  }

  function drawCutout(key, cx, cy, targetH, t, rot = 0, flipX = false, seed = 1, alpha = 1.0) {
    const im = IMG[key];
    if (!im || !im.naturalWidth || alpha <= 0.01) return;
    const sc = targetH / im.naturalHeight;
    const dw = im.naturalWidth * sc;
    const dh = targetH;
    const j = stopJitter(t, seed);
    ctx.save();
    ctx.globalAlpha = alpha;
    ctx.translate(cx + j.dx, cy + j.dy);
    ctx.rotate(rot + j.rot);
    if (flipX) ctx.scale(-1, 1);
    ctx.shadowColor = 'rgba(10, 8, 6, 0.36)';
    ctx.shadowBlur = 22;
    ctx.shadowOffsetX = 9;
    ctx.shadowOffsetY = 12;
    ctx.drawImage(im, -dw * 0.5, -dh * 0.5, dw, dh);
    ctx.restore();
  }

  function drawGear(cx, cy, rOuter, teeth, angle, fill, stroke = INK) {
    ctx.save();
    ctx.translate(cx, cy);
    ctx.rotate(angle);
    ctx.beginPath();
    for (let i = 0; i < teeth; i++) {
      const a0 = (i / teeth) * Math.PI * 2;
      const step = (Math.PI * 2) / teeth;
      const rIn = rOuter * 0.80;
      const pts = [
        [Math.cos(a0) * rIn, Math.sin(a0) * rIn],
        [Math.cos(a0 + step * 0.20) * rIn, Math.sin(a0 + step * 0.20) * rIn],
        [Math.cos(a0 + step * 0.32) * rOuter, Math.sin(a0 + step * 0.32) * rOuter],
        [Math.cos(a0 + step * 0.58) * rOuter, Math.sin(a0 + step * 0.58) * rOuter],
        [Math.cos(a0 + step * 0.70) * rIn, Math.sin(a0 + step * 0.70) * rIn],
      ];
      pts.forEach(([px, py], k) => (i === 0 && k === 0) ? ctx.moveTo(px, py) : ctx.lineTo(px, py));
    }
    ctx.closePath();
    ctx.fillStyle = fill; ctx.fill();
    ctx.strokeStyle = stroke; ctx.lineWidth = 3.2; ctx.stroke();
    ctx.beginPath(); ctx.arc(0, 0, rOuter * 0.34, 0, Math.PI * 2);
    ctx.fillStyle = CREAM; ctx.fill(); ctx.stroke();
    ctx.restore();
  }

  function drawRubberStamp(cx, cy, text, sub, tHit, t, angle = -0.10, col = RED, bgFill = 'rgba(243,236,224,0.96)', scaleMul = 1.0) {
    if (t < tHit) return;
    const dt = t - tHit;
    const u = clamp(dt / 0.16, 0, 1);
    const sc = lerp(2.0, 1.0, easeOutBack(u, 1.3)) * scaleMul;
    const j = stopJitter(t, 9);
    ctx.save();
    ctx.globalAlpha = clamp(dt / 0.06, 0, 1);
    ctx.translate(cx + j.dx * 0.4, cy + j.dy * 0.4);
    ctx.rotate(angle);
    ctx.scale(sc, sc);
    ctx.font = `900 48px ${FONT_ZH}`;
    const tw = Math.max(ctx.measureText(text).width, sub ? 195 : 110);
    const bw = tw + 60, bh = sub ? 106 : 76;
    ctx.shadowColor = 'rgba(0,0,0,0.28)'; ctx.shadowBlur = 18; ctx.shadowOffsetY = 8;
    rr(-bw * 0.5, -bh * 0.5, bw, bh, 12);
    ctx.fillStyle = bgFill; ctx.fill();
    ctx.shadowColor = 'transparent';
    ctx.strokeStyle = col; ctx.lineWidth = 5.5; ctx.stroke();
    rr(-bw * 0.5 + 8, -bh * 0.5 + 8, bw - 16, bh - 16, 6);
    ctx.lineWidth = 2; ctx.stroke();
    ctx.fillStyle = col;
    ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.fillText(text, 0, sub ? -13 : 2);
    if (sub) {
      ctx.font = `700 19px ${FONT_MONO}`;
      ctx.fillText(sub, 0, 29);
    }
    ctx.restore();
  }

  function drawTopTag(text, bg = MUSTARD, fg = INK, x = 58, y = 52) {
    ctx.save();
    ctx.font = `800 20px ${FONT_MONO}`;
    const w = ctx.measureText(text).width + 38;
    rr(x, y, w, 42, 6); ctx.fillStyle = bg; ctx.fill();
    ctx.fillStyle = fg; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
    ctx.fillText(text, x + 19, y + 22);
    ctx.restore();
  }

  function drawChapterCard(num, yearStr, titleZh, dt) {
    drawBg(RED, true);
    const sc = lerp(1.16, 1.0, easeOutCubic(clamp(dt / 0.22, 0, 1)));
    ctx.save();
    ctx.translate(W * 0.5, H * 0.47);
    ctx.scale(sc, sc);
    ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.fillStyle = CREAM;
    ctx.font = `900 290px ${FONT_SERIF}`;
    ctx.fillText(num, 0, -34);
    ctx.fillStyle = MUSTARD;
    rr(-270, 115, 540, 64, 10); ctx.fill();
    ctx.fillStyle = INK;
    ctx.font = `900 33px ${FONT_ZH}`;
    ctx.fillText(`${yearStr}  ·  ${titleZh}`, 0, 148);
    ctx.restore();
  }

  function drawNewspaperCard(cx, cy, w, h, headline, sub, rot = 0, accent = RED, mast = 'WALL STREET EXTRA') {
    ctx.save();
    ctx.translate(cx, cy);
    ctx.rotate(rot);
    ctx.shadowColor = 'rgba(0,0,0,0.30)'; ctx.shadowBlur = 16; ctx.shadowOffsetY = 8;
    rr(-w * 0.5, -h * 0.5, w, h, 8);
    ctx.fillStyle = PAPER; ctx.fill();
    ctx.shadowColor = 'transparent';
    ctx.strokeStyle = INK; ctx.lineWidth = 3; ctx.stroke();
    ctx.fillStyle = accent;
    ctx.fillRect(-w * 0.5 + 10, -h * 0.5 + 9, w - 20, 20);
    ctx.fillStyle = CREAM; ctx.font = `700 12px ${FONT_MONO}`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.fillText(mast, 0, -h * 0.5 + 19);
    ctx.fillStyle = INK; ctx.font = `900 31px ${FONT_ZH}`;
    ctx.fillText(headline, 0, 6);
    if (sub) {
      ctx.fillStyle = '#555049'; ctx.font = `600 17px ${FONT_MONO}`;
      ctx.fillText(sub, 0, 40);
    }
    ctx.restore();
  }

  // =========================================================================
  // ACT 01 (0.00–7.84s): MUSTARD YELLOW · 84-YEAR COMPOUND MACHINE
  // =========================================================================
  function renderAct01(t) {
    drawBg(MUSTARD, true);
    const j = stopJitter(t, 2);

    ctx.save();
    ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    if (t < 6.30) {
      const fadeOut = 1 - smooth(5.95, 6.30, t);
      ctx.globalAlpha = fadeOut;
      rr(W * 0.5 - 235, 56, 470, 44, 7); ctx.fillStyle = INK; ctx.fill();
      ctx.fillStyle = MUSTARD; ctx.font = `800 21px ${FONT_MONO}`;
      ctx.fillText('THE OMAHA EXPERIMENT · 1942–2025', W * 0.5, 79);
      ctx.fillStyle = INK; ctx.font = `900 74px ${FONT_ZH}`;
      ctx.fillText('$100 × 84 年 = ?', W * 0.5, 160);
      ctx.fillStyle = 'rgba(23,23,24,0.68)'; ctx.font = `700 26px ${FONT_ZH}`;
      ctx.fillText('一场跨越八十四年的复利实验', W * 0.5, 222);
      ctx.globalAlpha = 1.0;
    } else {
      const pop = easeOutBack(clamp((t - 6.30) / 0.34, 0, 1));
      ctx.translate(W * 0.5, 134); ctx.scale(pop, pop);
      ctx.fillStyle = INK; ctx.font = `900 112px ${FONT_ZH}`;
      ctx.fillText('巴菲特的一生', 0, 0);
      rr(-250, 68, 500, 44, 8); ctx.fillStyle = RED; ctx.fill();
      ctx.fillStyle = CREAM; ctx.font = `700 22px ${FONT_MONO}`;
      ctx.fillText('84 YEARS · COMPOUNDING LEGEND', 0, 91);
    }
    ctx.restore();

    const cascadeT = smooth(3.4, 6.4, t);
    if (cascadeT > 0.01) {
      const steps = [
        { y: '1942', v: '$114' }, { y: '1956', v: '$174K' }, { y: '1962', v: '$1M' },
        { y: '1980', v: '$370M' }, { y: '1995', v: '$12B' }, { y: '2025', v: '$150B+' }
      ];
      steps.forEach((st, idx) => {
        const k = clamp((cascadeT * 1.4 - idx * 0.14) / 0.30, 0, 1);
        if (k <= 0.01) return;
        const px = lerp(695, 560 + idx * 72, easeOutCubic(k));
        const py = lerp(690, 628 - idx * 65, easeOutCubic(k));
        ctx.save();
        ctx.translate(px + j.dx * 0.5, py + j.dy * 0.5);
        ctx.rotate(-0.07 + idx * 0.018);
        ctx.shadowColor = 'rgba(0,0,0,0.22)'; ctx.shadowBlur = 10; ctx.shadowOffsetY = 5;
        rr(-70, -38, 140, 76, 6);
        ctx.fillStyle = idx === 5 ? RED : PAPER; ctx.fill();
        ctx.shadowColor = 'transparent';
        ctx.strokeStyle = INK; ctx.lineWidth = 2.8; ctx.stroke();
        ctx.fillStyle = idx === 5 ? MUSTARD : RED;
        ctx.font = `800 16px ${FONT_MONO}`; ctx.textAlign = 'center';
        ctx.fillText(st.y, 0, -10);
        ctx.fillStyle = idx === 5 ? CREAM : INK;
        ctx.font = `900 26px ${FONT_MONO}`;
        ctx.fillText(st.v, 0, 20);
        ctx.restore();
      });
    }

    const machX = 735, machY = 855;
    const spinSpeed = t > 3.2 ? 5.2 : 1.5;
    ctx.save();
    ctx.translate(machX + j.dx * 0.6, machY + j.dy * 0.6);
    ctx.scale(0.92, 0.92);
    drawGear(-155, -135, 62, 12, t * spinSpeed, KRAFT, INK);
    drawGear(150, -120, 50, 10, -t * spinSpeed * 1.2, GOLD, INK);
    ctx.beginPath();
    ctx.moveTo(-125, -240); ctx.lineTo(125, -240); ctx.lineTo(85, -145); ctx.lineTo(-85, -145); ctx.closePath();
    ctx.fillStyle = KRAFT; ctx.fill(); ctx.strokeStyle = INK; ctx.lineWidth = 4; ctx.stroke();
    ctx.shadowColor = 'rgba(0,0,0,0.34)'; ctx.shadowBlur = 22; ctx.shadowOffsetY = 14;
    rr(-170, -150, 340, 285, 16); ctx.fillStyle = RED; ctx.fill();
    ctx.shadowColor = 'transparent'; ctx.strokeStyle = INK; ctx.lineWidth = 4.5; ctx.stroke();
    rr(-135, -110, 270, 92, 10); ctx.fillStyle = CREAM; ctx.fill(); ctx.strokeStyle = INK; ctx.lineWidth = 3; ctx.stroke();
    ctx.fillStyle = INK; ctx.font = `900 32px ${FONT_ZH}`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.fillText('复利机器', 0, -76);
    ctx.fillStyle = RED; ctx.font = `800 20px ${FONT_MONO}`;
    const yrNow = Math.min(2025, Math.round(lerp(1942, 2025, smooth(2.7, 6.8, t))));
    ctx.fillText(`YEAR: ${yrNow}  ·  RUN`, 0, -40);
    rr(-120, 12, 240, 86, 10); ctx.fillStyle = '#34110E'; ctx.fill(); ctx.stroke();
    rr(-104, 28, 208, 24, 12); ctx.fillStyle = KRAFT; ctx.fill(); ctx.stroke();
    rr(-104, 62, 208, 24, 12); ctx.fillStyle = KRAFT_D; ctx.fill(); ctx.stroke();
    ctx.beginPath(); ctx.arc(135, 55, 24, 0, Math.PI * 2); ctx.fillStyle = GOLD; ctx.fill(); ctx.stroke();
    ctx.restore();

    if (t >= 0.7 && t <= 3.1) {
      const u = smooth(0.8, 2.7, t);
      const bx = lerp(430, 735, u);
      const by = lerp(770, 645, u) - Math.sin(u * Math.PI) * 145;
      const sc = 1.0 - smooth(0.75, 1.0, u) * 0.6;
      ctx.save();
      ctx.translate(bx, by); ctx.rotate(-0.18 + u * 0.6); ctx.scale(sc, sc);
      rr(-84, -44, 168, 88, 8);
      ctx.fillStyle = '#E6F0D8'; ctx.fill(); ctx.strokeStyle = '#1E4620'; ctx.lineWidth = 3.5; ctx.stroke();
      ctx.fillStyle = '#1E4620'; ctx.font = `900 42px ${FONT_MONO}`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
      ctx.fillText('$100', 0, 2);
      ctx.restore();
    }

    const boyX = lerp(-120, 310, easeOutCubic(clamp(t / 0.50, 0, 1)));
    drawCutout('buffett_young', boyX, 868, 545, t, 0.02, false, 1);
    drawRubberStamp(310, 412, '84 年复利', '1942 → 2025', 2.71, t, -0.10, RED, 'rgba(243,236,224,0.96)', 0.94);
  }

  // =========================================================================
  // ACT 02 (7.84–20.40s): 1936–1944 · 3 RAPID BEATS (COKE -> FIRST STOCK -> 40-ACRE FARM)
  // =========================================================================
  function renderAct02(t, sc) {
    if (t < sc.chapter_card_end) {
      drawChapterCard('01', '1936–1944', '少年商业奇才', t - sc.start);
      return;
    }
    drawBg(NAVY, true);
    const lt = t - sc.chapter_card_end;
    const j = stopJitter(t, 3);

    drawTopTag('OMAHA, NEBRASKA · AGE 6 → 14', MUSTARD, INK);

    // Hero Left: 11yo Newspaper Boy Cutout anchored throughout Act 02
    const boyX = lerp(-150, 250, easeOutCubic(clamp(lt / 0.45, 0, 1)));
    drawCutout('buffett_boy', boyX, 765, 650, t, -0.02, false, 4);

    // BEAT 2A (8.27–11.35s): 6-Year-Old Coke Arbitrage (prop_coke_crate + 25c -> 30c!)
    if (t < 11.45) {
      const a = 1 - smooth(11.15, 11.45, t);
      const pop = easeOutBack(clamp(lt / 0.42, 0, 1));
      ctx.save();
      ctx.globalAlpha = a;
      // Vintage Coke Crate sticker
      drawCutout('prop_coke_crate', 735, 520, 405 * pop, t, 0.04, false, 21, a);
      // Bold price-arbitrage card underneath
      ctx.translate(735 + j.dx * 0.4, 865 + j.dy * 0.4);
      rr(-225, -108, 450, 216, 14); ctx.fillStyle = PAPER; ctx.fill(); ctx.strokeStyle = INK; ctx.lineWidth = 4; ctx.stroke();
      ctx.fillStyle = RED; ctx.font = `800 22px ${FONT_MONO}`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
      ctx.fillText('AGE 6 · FIRST ARBITRAGE', 0, -68);
      ctx.fillStyle = INK; ctx.font = `900 48px ${FONT_MONO}`;
      ctx.fillText('25¢  →  30¢', 0, -4);
      rr(-165, 42, 330, 44, 8); ctx.fillStyle = EMERALD; ctx.fill();
      ctx.fillStyle = CREAM; ctx.font = `800 24px ${FONT_ZH}`;
      ctx.fillText('6 瓶拆卖 · 净赚 +20%', 0, 65);
      ctx.restore();
      drawRubberStamp(765, 255, '6 岁创业', '+5¢ PROFIT', 9.93, t, -0.08, RED, 'rgba(243,236,224,0.96)', 0.88);
    }

    // BEAT 2B (11.30–16.55s): 11-Year-Old First Stock ($114.75 -> -33% Crash)
    if (t >= 11.25 && t < 16.65) {
      const fade = smooth(11.25, 11.55, t) * (1 - smooth(16.30, 16.65, t));
      const dropHit = smooth(15.30, 15.65, t);
      ctx.save();
      ctx.globalAlpha = fade;
      // Cardboard funnel top-right
      ctx.save();
      ctx.translate(715 + j.dx * 0.4, 310 + j.dy * 0.4); ctx.scale(0.76, 0.76);
      ctx.beginPath();
      ctx.moveTo(-200, -110); ctx.lineTo(200, -110); ctx.lineTo(48, 80); ctx.lineTo(48, 155);
      ctx.lineTo(-48, 155); ctx.lineTo(-48, 80); ctx.closePath();
      ctx.fillStyle = KRAFT; ctx.fill(); ctx.strokeStyle = INK; ctx.lineWidth = 4.5; ctx.stroke();
      ctx.beginPath(); ctx.ellipse(0, -110, 200, 26, 0, 0, Math.PI * 2); ctx.fillStyle = KRAFT_D; ctx.fill(); ctx.stroke();
      ctx.restore();

      // Conveyor belt bottom-right (6 equidistant rollers)
      const beltY = 985;
      rr(420, beltY, 640, 66, 33); ctx.fillStyle = KRAFT_D; ctx.fill(); ctx.strokeStyle = INK; ctx.lineWidth = 4; ctx.stroke();
      for (let i = 0; i < 6; i++) {
        const rx = 465 + ((i * 92 + lt * 120) % 552);
        ctx.beginPath(); ctx.arc(rx, beltY + 33, 19, 0, Math.PI * 2); ctx.fillStyle = KRAFT; ctx.fill(); ctx.stroke();
      }

      // Stock Certificate Card
      const u = easeOutBack(clamp((t - 11.45) / 0.50, 0, 1));
      ctx.save();
      ctx.translate(730 + j.dx * 0.4, lerp(510, 760, u) + j.dy * 0.4);
      ctx.rotate(dropHit * 0.06);
      rr(-215, -138, 430, 276, 12); ctx.fillStyle = PAPER; ctx.fill(); ctx.strokeStyle = INK; ctx.lineWidth = 4; ctx.stroke();
      ctx.fillStyle = NAVY; ctx.font = `800 20px ${FONT_MONO}`; ctx.textAlign = 'center';
      ctx.fillText('AGE 11 · CITIES SERVICE', 0, -96);
      ctx.fillStyle = INK; ctx.font = `900 52px ${FONT_MONO}`;
      ctx.fillText('$114.75', 0, -38);
      ctx.beginPath();
      ctx.moveTo(-160, 22); ctx.lineTo(-92, 16); ctx.lineTo(-22, 24);
      ctx.lineTo(55, lerp(20, 68, dropHit)); ctx.lineTo(150, lerp(18, 96, dropHit));
      ctx.strokeStyle = dropHit > 0.2 ? RED : EMERALD; ctx.lineWidth = 7; ctx.lineCap = 'round'; ctx.lineJoin = 'round'; ctx.stroke();
      ctx.restore();
      ctx.restore();
      if (t < 16.45) {
        drawRubberStamp(760, 845, '−33%', 'FIRST LESSON', 15.35, t, -0.09, RED, 'rgba(243,236,224,0.96)', 0.90);
      }
    }

    // BEAT 2C (16.40–20.40s): 14-Year-Old Buys 40-Acre Nebraska Farmland!
    if (t >= 16.40) {
      const p = easeOutBack(clamp((t - 16.40) / 0.42, 0, 1));
      ctx.save();
      ctx.translate(730 + j.dx * 0.4, 625 + j.dy * 0.4);
      ctx.scale(p, p); ctx.rotate(-0.02);
      ctx.shadowColor = 'rgba(0,0,0,0.38)'; ctx.shadowBlur = 24; ctx.shadowOffsetY = 12;
      rr(-250, -320, 500, 640, 14); ctx.fillStyle = PAPER; ctx.fill();
      ctx.shadowColor = 'transparent'; ctx.strokeStyle = INK; ctx.lineWidth = 4.5; ctx.stroke();
      rr(-234, -304, 468, 608, 8); ctx.strokeStyle = '#8C7A5B'; ctx.lineWidth = 2; ctx.stroke();

      // Official Land Deed Header
      ctx.fillStyle = FOREST; ctx.fillRect(-220, -288, 440, 54);
      ctx.fillStyle = MUSTARD; ctx.font = `900 24px ${FONT_MONO}`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
      ctx.fillText('NEBRASKA LAND DEED · 1944', 0, -261);

      // Stylized Vintage Isometric Farmland Furrows Collage
      ctx.save();
      rr(-200, -210, 400, 230, 10); ctx.clip();
      ctx.fillStyle = '#D9B76B'; ctx.fillRect(-200, -210, 400, 230);
      ctx.fillStyle = '#2B5B3F';
      for (let k = -4; k < 12; k++) {
        ctx.beginPath();
        ctx.moveTo(-220 + k * 48, 25); ctx.lineTo(-195 + k * 48, 25);
        ctx.lineTo(-105 + k * 48, -215); ctx.lineTo(-130 + k * 48, -215); ctx.closePath();
        ctx.fill();
      }
      // Small red barn silhouette on horizon
      ctx.fillStyle = RED; ctx.fillRect(65, -135, 76, 54);
      ctx.beginPath(); ctx.moveTo(55, -135); ctx.lineTo(103, -172); ctx.lineTo(151, -135); ctx.closePath(); ctx.fill();
      ctx.strokeStyle = INK; ctx.lineWidth = 3; ctx.strokeRect(65, -135, 76, 54);
      ctx.restore();
      rr(-200, -210, 400, 230, 10); ctx.strokeStyle = INK; ctx.lineWidth = 3; ctx.stroke();

      ctx.fillStyle = INK; ctx.font = `900 72px ${FONT_MONO}`;
      ctx.fillText('40 ACRES', 0, 96);
      ctx.fillStyle = '#575047'; ctx.font = `800 28px ${FONT_ZH}`;
      ctx.fillText('14 岁用送报纸攒下的钱买地收租', 0, 174);
      rr(-145, 214, 290, 52, 8); ctx.fillStyle = MUSTARD; ctx.fill();
      ctx.fillStyle = INK; ctx.font = `900 26px ${FONT_MONO}`;
      ctx.fillText('COST: $1,200 · 1944', 0, 241);
      ctx.restore();
      drawRubberStamp(795, 535, '14 岁农场主', 'CASH FLOW', 19.42, t, -0.07, FOREST, 'rgba(243,236,224,0.96)', 0.84);
    }
  }

  // =========================================================================
  // ACT 03 (20.40–33.28s): 1950 · HARVARD REJECTION -> COLUMBIA & BEN GRAHAM
  // =========================================================================
  function renderAct03(t, sc) {
    if (t < sc.chapter_card_end) {
      drawChapterCard('02', '1950', '哈佛拒信与导师', t - sc.start);
      return;
    }
    drawBg(ESPRESSO, true);
    const lt = t - sc.chapter_card_end;
    const j = stopJitter(t, 5);

    // BEAT 3A (20.82–26.85s): Harvard Business School 10-Min Rejection Letter!
    if (t < 27.0) {
      const slideOut = smooth(26.55, 27.0, t);
      const pop = easeOutBack(clamp(lt / 0.42, 0, 1));
      drawTopTag('CHICAGO INTERVIEW · AGE 19', RED, CREAM);

      ctx.save();
      ctx.translate(W * 0.5 - slideOut * 1150 + j.dx * 0.4, 625 + j.dy * 0.4);
      ctx.rotate(-0.025 - slideOut * 0.2);
      ctx.scale(pop, pop);
      ctx.shadowColor = 'rgba(0,0,0,0.45)'; ctx.shadowBlur = 28; ctx.shadowOffsetY = 16;
      rr(-380, -420, 760, 840, 12); ctx.fillStyle = PAPER; ctx.fill();
      ctx.shadowColor = 'transparent'; ctx.strokeStyle = INK; ctx.lineWidth = 4.5; ctx.stroke();

      // Harvard Crimson Crest Bar
      ctx.fillStyle = '#8C1D24'; ctx.fillRect(-355, -395, 710, 96);
      ctx.fillStyle = CREAM; ctx.font = `900 34px ${FONT_SERIF}`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
      ctx.fillText('HARVARD BUSINESS SCHOOL', 0, -356);
      ctx.fillStyle = MUSTARD; ctx.font = `700 17px ${FONT_MONO}`;
      ctx.fillText('ADMISSIONS COMMITTEE  ·  1950', 0, -318);

      // Typewriter letter lines
      ctx.textAlign = 'left'; ctx.fillStyle = INK; ctx.font = `700 28px ${FONT_MONO}`;
      ctx.fillText('APPLICANT: Warren E. Buffett (Age 19)', -315, -230);
      ctx.fillText('INTERVIEW DURATION: 10 MINUTES', -315, -180);
      ctx.strokeStyle = 'rgba(23,23,24,0.22)'; ctx.lineWidth = 2;
      ctx.beginPath(); ctx.moveTo(-315, -142); ctx.lineTo(315, -142); ctx.stroke();

      ctx.font = `italic 30px ${FONT_SERIF}`; ctx.fillStyle = '#3A3530';
      ctx.fillText('"Forget it. You are not going', -315, -75);
      ctx.fillText(' to Harvard."', -315, -30);

      // Subtle ruled document lines
      ctx.fillStyle = 'rgba(23,23,24,0.12)';
      for (let r = 0; r < 4; r++) {
        ctx.fillRect(-315, 55 + r * 38, r === 3 ? 380 : 630, 10);
      }

      // Sticky note pops at 25.2s ("最幸运的拒绝")
      if (t >= 25.15) {
        const sp = easeOutBack(clamp((t - 25.15) / 0.32, 0, 1));
        ctx.save();
        ctx.translate(155, 290); ctx.rotate(0.06); ctx.scale(sp, sp);
        ctx.shadowColor = 'rgba(0,0,0,0.26)'; ctx.shadowBlur = 14; ctx.shadowOffsetY = 8;
        rr(-185, -62, 370, 124, 8); ctx.fillStyle = MUSTARD; ctx.fill();
        ctx.shadowColor = 'transparent'; ctx.strokeStyle = INK; ctx.lineWidth = 3; ctx.stroke();
        ctx.fillStyle = INK; ctx.font = `900 32px ${FONT_ZH}`; ctx.textAlign = 'center';
        ctx.fillText('一生最幸运的拒绝', 0, -10);
        ctx.fillStyle = RED; ctx.font = `800 18px ${FONT_MONO}`;
        ctx.fillText('TURNING POINT → COLUMBIA', 0, 30);
        ctx.restore();
      }
      ctx.restore();

      if (t < 26.65) {
        drawRubberStamp(W * 0.5, 620, 'REJECTED', '10 MIN INTERVIEW', 23.84, t, -0.14, RED, 'rgba(243,236,224,0.95)', 1.24);
      }
    }

    // BEAT 3B (26.75–33.28s): Columbia University & Mentor Benjamin Graham (prop_graham_book + buffett_young!)
    if (t >= 26.75) {
      const enter = easeOutCubic(clamp((t - 26.75) / 0.45, 0, 1));
      drawTopTag('COLUMBIA UNIVERSITY · BENJAMIN GRAHAM', MUSTARD, INK);

      // Bold editorial quote banner at top
      ctx.save();
      ctx.globalAlpha = enter;
      rr(58, 122, W - 116, 132, 12); ctx.fillStyle = NAVY; ctx.fill(); ctx.strokeStyle = GOLD; ctx.lineWidth = 3.5; ctx.stroke();
      ctx.fillStyle = MUSTARD; ctx.font = `900 44px ${FONT_ZH}`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
      ctx.fillText('价值投资之父 · 本杰明·格雷厄姆', W * 0.5, 168);
      ctx.fillStyle = CREAM; ctx.font = `700 22px ${FONT_MONO}`;
      ctx.fillText('THE INTELLIGENT INVESTOR  ·  MARGIN OF SAFETY', W * 0.5, 222);
      ctx.restore();

      // Left: Young Buffett leaning eagerly toward the book
      drawCutout('buffett_young', lerp(-140, 295, enter), 860, 550, t, 0.02, false, 6);

      // Right: Custom Vintage Halftone Hardcover Finance Book + Rejected Envelope!
      drawCutout('prop_graham_book', lerp(1240, 755, enter), 660, 560, t, 0.03, false, 22);

      // Margin of Safety Badge below book
      ctx.save();
      ctx.globalAlpha = enter;
      ctx.translate(755, 1025);
      rr(-210, -48, 420, 96, 10); ctx.fillStyle = PAPER; ctx.fill(); ctx.strokeStyle = INK; ctx.lineWidth = 3.5; ctx.stroke();
      ctx.fillStyle = NAVY; ctx.font = `900 32px ${FONT_ZH}`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
      ctx.fillText('第一法则：安全边际', 0, -10);
      ctx.fillStyle = RED; ctx.font = `800 18px ${FONT_MONO}`;
      ctx.fillText('MARGIN OF SAFETY · VALUE INVESTING', 0, 26);
      ctx.restore();

      // Volunteer "$0 Salary" stamp on "免费打工" (32.22s)!
      drawRubberStamp(760, 355, '义务免费打工', 'SALARY: $0 / YR', 31.89, t, -0.08, RED, 'rgba(243,236,224,0.96)', 0.90);
    }
  }

  // =========================================================================
  // ACT 04 (33.28–48.50s): 1964 AMEX SALAD OIL -> OMAHA STEAKHOUSE CASHIER!
  // =========================================================================
  function renderAct04(t, sc) {
    if (t < sc.chapter_card_end) {
      drawChapterCard('03', '1964', '牛排馆数运通卡', t - sc.start);
      return;
    }
    drawBg(TEAL, true);
    const lt = t - sc.chapter_card_end;
    const j = stopJitter(t, 7);

    // BEAT 4A (33.70–40.00s): 1964 Salad Oil Scandal · AXP −50% Wall Street Panic!
    if (t < 40.15) {
      const fadeOut = 1 - smooth(39.75, 40.15, t);
      const pop = easeOutBack(clamp(lt / 0.40, 0, 1));
      ctx.save(); ctx.globalAlpha = fadeOut;
      drawTopTag('NEW YORK STOCK EXCHANGE · 1964', RED, CREAM);

      // Giant plunging stock chart background panel
      rr(72, 132, W - 144, 520, 14); ctx.fillStyle = 'rgba(18,36,63,0.85)'; ctx.fill();
      ctx.strokeStyle = 'rgba(243,236,224,0.35)'; ctx.lineWidth = 3; ctx.stroke();
      ctx.fillStyle = MUSTARD; ctx.font = `800 24px ${FONT_MONO}`; ctx.textAlign = 'left';
      ctx.fillText('AMERICAN EXPRESS (AXP) · SALAD OIL SCANDAL', 108, 180);

      const crashU = smooth(35.3, 38.2, t);
      ctx.strokeStyle = RED; ctx.lineWidth = 10; ctx.lineCap = 'round'; ctx.lineJoin = 'round';
      ctx.beginPath();
      const cpts = [[118,260],[270,250],[410,275],[540,390],[680,455],[820,565],[950,595]];
      const nSeg = Math.max(2, Math.floor(crashU * (cpts.length - 1)) + 2);
      cpts.slice(0, Math.min(nSeg, cpts.length)).forEach(([px, py], idx) => {
        const sh = Math.sin(t * 24 + idx) * 5;
        idx === 0 ? ctx.moveTo(px, py + sh) : ctx.lineTo(px, py + sh);
      });
      ctx.stroke();

      // Breaking Newspaper Clipping below
      ctx.save(); ctx.translate(W * 0.5 + j.dx * 0.4, 885 + j.dy * 0.4); ctx.scale(pop, pop);
      drawNewspaperCard(0, 0, 780, 260, '美国运通爆出 1.5 亿色拉油骗局', 'WALL STREET PANIC  ·  STOCK CUT IN HALF (−50%)', -0.025, RED, 'FINANCIAL CHRONICLE · 1964');
      ctx.restore();
      ctx.restore();

      if (t < 39.85) {
        drawRubberStamp(720, 415, '股价腰斩', 'AXP −50%', 37.52, t, -0.12, RED, 'rgba(243,236,224,0.96)', 1.05);
      }
    }

    // BEAT 4B (39.90–48.50s): Sitting Behind Omaha Steakhouse Cash Register Counting AMEX Cards!
    if (t >= 39.90) {
      const enter = easeOutCubic(clamp((t - 39.90) / 0.45, 0, 1));
      drawTopTag('ROSS STEAKHOUSE · OMAHA, NEBRASKA', MUSTARD, INK);

      // Live Mechanical Clicker Tally Board at Top!
      const countU = smooth(43.20, 46.90, t);
      const cardCount = Math.max(1, Math.min(47, Math.round(lerp(1, 47, countU))));
      ctx.save();
      ctx.globalAlpha = enter;
      rr(72, 125, W - 144, 175, 14); ctx.fillStyle = INK; ctx.fill(); ctx.strokeStyle = GOLD; ctx.lineWidth = 4; ctx.stroke();
      ctx.fillStyle = CREAM; ctx.font = `800 22px ${FONT_MONO}`; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
      ctx.fillText('FIELD RESEARCH · CASH REGISTER TALLY', 110, 168);
      ctx.fillStyle = '#53E294'; ctx.font = `900 72px ${FONT_MONO}`;
      ctx.fillText(`AMEX: ${String(cardCount).padStart(2, '0')} ✓`, 110, 240);
      ctx.fillStyle = MUSTARD; ctx.font = `900 34px ${FONT_ZH}`; ctx.textAlign = 'right';
      ctx.fillText('没人退卡！', W - 110, 222);
      ctx.fillStyle = 'rgba(250,245,232,0.75)'; ctx.font = `700 20px ${FONT_ZH}`;
      ctx.fillText('品牌信任完好无损', W - 110, 266);
      ctx.restore();

      // Left: Young Buffett observing behind counter
      drawCutout('buffett_young', lerp(-140, 275, enter), 860, 540, t, 0.01, false, 8);

      // Right: Custom Halftone 1960s Cash Register + Hand Presenting Credit Card!
      drawCutout('prop_steakhouse', lerp(1240, 745, enter), 665, 520, t, -0.02, false, 23);

      // Floating "+1 AMEX" mini tally pops while counting!
      if (t >= 43.3 && t <= 47.0) {
        const pulse = ((t - 43.3) * 2.4) % 1.0;
        ctx.save();
        ctx.globalAlpha = 1 - pulse;
        ctx.translate(765, 430 - pulse * 75);
        rr(-82, -26, 164, 52, 8); ctx.fillStyle = EMERALD; ctx.fill();
        ctx.fillStyle = CREAM; ctx.font = `900 26px ${FONT_MONO}`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
        ctx.fillText('+1 AMEX ✓', 0, 2);
        ctx.restore();
      }

      // Massive 40% All-In Bet Slip at 47.18s ("押上四成仓位")!
      drawRubberStamp(735, 960, '押上四成仓位', '40% BET · 3× IN 2 YRS', 47.18, t, -0.06, RED, 'rgba(243,236,224,0.97)', 0.96);
    }
  }

  // =========================================================================
  // ACT 05 (48.50–61.80s): 1965 SPITE BUY OF BERKSHIRE LOOM -> MUNGER MOAT ENGINE
  // =========================================================================
  function renderAct05(t, sc) {
    if (t < sc.chapter_card_end) {
      drawChapterCard('04', '1965', '伯克希尔与芒格', t - sc.start);
      return;
    }
    drawBg(FOREST, true);
    const lt = t - sc.chapter_card_end;
    const j = stopJitter(t, 10);

    // BEAT 5A (48.92–55.45s): The 12.5¢ Grudge Buy of Berkshire Textile Mill (prop_loom!)
    if (t < 55.60) {
      const fadeOut = 1 - smooth(55.20, 55.60, t);
      const pop = easeOutBack(clamp(lt / 0.42, 0, 1));
      ctx.save(); ctx.globalAlpha = fadeOut;
      drawTopTag('NEW BEDFORD, MASS · 1965', MUSTARD, INK);

      // Price betrayal comparison card at top!
      rr(72, 125, W - 144, 178, 14); ctx.fillStyle = PAPER; ctx.fill(); ctx.strokeStyle = INK; ctx.lineWidth = 4; ctx.stroke();
      ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
      ctx.fillStyle = '#5E584E'; ctx.font = `800 22px ${FONT_MONO}`;
      ctx.fillText('BERKSHIRE HATHAWAY TENDER OFFER', W * 0.5, 164);
      ctx.fillStyle = INK; ctx.font = `900 54px ${FONT_MONO}`;
      ctx.fillText('$11.50   →   $11.375', W * 0.5, 224);
      ctx.fillStyle = RED; ctx.font = `900 26px ${FONT_ZH}`;
      ctx.fillText('老板临时少报 12.5 美分 · 巴菲特直接买下整座纺织厂！', W * 0.5, 276);

      // Center Antique Halftone Textile Weaving Loom!
      drawCutout('prop_loom', W * 0.5, 735, 595 * pop, t, -0.01, false, 24, fadeOut);
      ctx.restore();

      if (t < 55.30) {
        drawRubberStamp(735, 510, '赌气买下', 'DYING TEXTILE MILL', 52.35, t, 0.09, RED, 'rgba(243,236,224,0.96)', 0.96);
      }
    }

    // BEAT 5B (55.35–61.80s): Charlie Munger Awakening -> 4-Node Moat Engine!
    if (t >= 55.35) {
      const enter = easeOutCubic(clamp((t - 55.35) / 0.45, 0, 1));
      const lt2 = t - 55.35;
      const moatLit = smooth(59.95, 60.45, t);
      const wx = W * 0.5, wy = 468;
      const wheelAng = lt2 * (moatLit > 0.3 ? 0.58 : 0.24);

      ctx.save(); ctx.globalAlpha = enter;
      ctx.translate(wx, wy);
      drawGear(0, 0, 194, 24, wheelAng * 0.5, 'rgba(232,185,36,0.16)', GOLD);
      ctx.strokeStyle = GOLD; ctx.lineWidth = 3.5; ctx.setLineDash([10, 8]);
      ctx.beginPath(); ctx.arc(0, 0, 206, 0, Math.PI * 2); ctx.stroke();
      ctx.setLineDash([]);

      ctx.beginPath(); ctx.arc(0, 0, 86, 0, Math.PI * 2);
      ctx.fillStyle = moatLit > 0.3 ? MUSTARD : PAPER; ctx.fill();
      ctx.strokeStyle = INK; ctx.lineWidth = 4.5; ctx.stroke();
      ctx.fillStyle = INK; ctx.font = `900 30px ${FONT_ZH}`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
      ctx.fillText('伯克希尔', 0, -11);
      ctx.fillStyle = RED; ctx.font = `800 16px ${FONT_MONO}`;
      ctx.fillText('MOAT ENGINE', 0, 20);

      const moats = [
        { lbl: '可口可乐', sub: 'BRAND', col: RED },
        { lbl: '保险浮存金', sub: 'FLOAT', col: NAVY },
        { lbl: '喜诗糖果', sub: 'PRICING', col: '#6D4428' },
        { lbl: '苹果生态', sub: 'LOCK-IN', col: '#25262B' },
      ];
      moats.forEach((m, i) => {
        const a = wheelAng + (i / 4) * Math.PI * 2 - Math.PI * 0.25;
        const mx = Math.cos(a) * 198, my = Math.sin(a) * 198;
        ctx.save(); ctx.translate(mx + j.dx * 0.4, my + j.dy * 0.4);
        ctx.shadowColor = 'rgba(0,0,0,0.35)'; ctx.shadowBlur = 14; ctx.shadowOffsetY = 7;
        ctx.beginPath(); ctx.arc(0, 0, 66, 0, Math.PI * 2);
        ctx.fillStyle = moatLit > 0.3 ? CREAM : PAPER; ctx.fill();
        ctx.shadowColor = 'transparent';
        ctx.strokeStyle = moatLit > 0.3 ? GOLD : INK; ctx.lineWidth = moatLit > 0.3 ? 5 : 3.5; ctx.stroke();
        ctx.fillStyle = m.col; ctx.font = `900 22px ${FONT_ZH}`; ctx.fillText(m.lbl, 0, -6);
        ctx.fillStyle = '#5B564D'; ctx.font = `700 13px ${FONT_MONO}`; ctx.fillText(m.sub, 0, 19);
        ctx.restore();
      });
      ctx.restore();

      // Tossed "✕ 捡烟蒂" card flying off-left on 57.06s
      if (t >= 56.9 && t <= 59.4) {
        const outU = smooth(57.2, 59.2, t);
        ctx.save();
        ctx.translate(lerp(235, -240, outU), lerp(655, 725, outU));
        ctx.rotate(-0.18 - outU * 0.9);
        rr(-110, -44, 220, 88, 8); ctx.fillStyle = '#B8B2A6'; ctx.fill(); ctx.strokeStyle = INK; ctx.lineWidth = 3; ctx.stroke();
        ctx.fillStyle = '#4A4741'; ctx.font = `900 28px ${FONT_ZH}`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
        ctx.fillText('✕ 捡烟蒂', 0, 0);
        ctx.restore();
      }

      const dy = lerp(280, 0, enter);
      drawCutout('buffett_munger', W * 0.5, 968 + dy, 430, t, 0.0, false, 6);
      drawRubberStamp(W * 0.5, 114, '只买护城河', 'BUFFETT × MUNGER', 60.16, t, -0.04, MUSTARD, 'rgba(18,36,63,0.95)', 0.86);
    }
  }

  // =========================================================================
  // ACT 06 (61.80–74.15s): 1988 COCA-COLA · $1B BET -> $776M ANNUAL DIVIDEND!
  // =========================================================================
  function renderAct06(t, sc) {
    if (t < sc.chapter_card_end) {
      drawChapterCard('05', '1988', '重仓可口可乐', t - sc.start);
      return;
    }
    drawBg(COKE_RED, true);
    const lt = t - sc.chapter_card_end;
    const j = stopJitter(t, 12);

    drawTopTag('COCA-COLA (KO) · 1988 — 2025', MUSTARD, INK);

    // Left Hero: Vintage 6-Pack Glass Coke Crate Cutout!
    const crateX = lerp(-180, 295, easeOutCubic(clamp(lt / 0.48, 0, 1)));
    drawCutout('prop_coke_crate', crateX, 495, 435, t, -0.03, false, 25);

    // Right Top: Archival Buy-and-Hold Ledger Card
    const cardPop = easeOutBack(clamp((lt - 0.15) / 0.42, 0, 1));
    ctx.save();
    ctx.translate(765 + j.dx * 0.4, 415 + j.dy * 0.4); ctx.scale(cardPop, cardPop);
    rr(-225, -210, 450, 420, 14); ctx.fillStyle = PAPER; ctx.fill(); ctx.strokeStyle = INK; ctx.lineWidth = 4; ctx.stroke();
    ctx.fillStyle = INK; ctx.font = `800 20px ${FONT_MONO}`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.fillText('BERKSHIRE LEDGER · KO', 0, -166);
    ctx.strokeStyle = 'rgba(23,23,24,0.20)'; ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(-185, -138); ctx.lineTo(185, -138); ctx.stroke();

    const rows = [
      ['1988 投入成本', '$1.3B', INK],
      ['持有时长', '37 年', RED],
      ['卖出股数', '0 股', EMERALD],
      ['现今持股市值', '$25B+', NAVY],
    ];
    rows.forEach(([k, v, c], idx) => {
      const yy = -90 + idx * 78;
      ctx.fillStyle = '#555049'; ctx.font = `700 22px ${FONT_ZH}`; ctx.textAlign = 'left';
      ctx.fillText(k, -182, yy);
      ctx.fillStyle = c; ctx.font = `900 36px ${FONT_MONO}`; ctx.textAlign = 'right';
      ctx.fillText(v, 182, yy);
    });
    ctx.restore();

    // Bottom Center: Live Growing Cash Dividend Bar Chart (illuminates strongly after 68.14s!)
    const divU = smooth(67.80, 72.20, t);
    ctx.save();
    rr(68, 745, W - 136, 405, 16);
    ctx.fillStyle = 'rgba(243,236,224,0.95)'; ctx.fill();
    ctx.strokeStyle = INK; ctx.lineWidth = 4; ctx.stroke();

    ctx.fillStyle = INK; ctx.font = `900 26px ${FONT_ZH}`; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
    ctx.fillText('每年现金分红滚雪球（美元）', 106, 792);
    ctx.fillStyle = RED; ctx.font = `800 22px ${FONT_MONO}`; ctx.textAlign = 'right';
    ctx.fillText('ANNUAL CASH DIVIDEND', W - 106, 792);

    const bars = [
      { yr: '1994', val: '$75M', h: 52 },
      { yr: '2004', val: '$200M', h: 98 },
      { yr: '2014', val: '$488M', h: 168 },
      { yr: '2025', val: '$776M+', h: 242 },
    ];
    const baseLineY = 1090;
    bars.forEach((b, i) => {
      const bu = clamp((divU * 1.45 - i * 0.16) / 0.42, 0.15, 1.0);
      const bx = 148 + i * 212;
      const bw = 132;
      const bh = b.h * easeOutCubic(bu);
      rr(bx, baseLineY - bh, bw, bh, 8);
      ctx.fillStyle = i === 3 ? MUSTARD : (i === 2 ? RED : NAVY); ctx.fill();
      ctx.strokeStyle = INK; ctx.lineWidth = 3; ctx.stroke();
      ctx.fillStyle = INK; ctx.font = `900 26px ${FONT_MONO}`; ctx.textAlign = 'center';
      ctx.fillText(b.val, bx + bw * 0.5, baseLineY - bh - 22);
      ctx.fillStyle = '#555049'; ctx.font = `800 20px ${FONT_MONO}`;
      ctx.fillText(b.yr, bx + bw * 0.5, baseLineY + 26);
    });
    ctx.restore();

    // Giant Stamp on "一年赚回本金" (71.74s)!
    drawRubberStamp(280, 888, '一年分红 ≈ 回本', '37 YRS · 0 SOLD', 71.74, t, -0.06, RED, 'rgba(243,236,224,0.97)', 0.78);
  }

  // =========================================================================
  // ACT 07 (74.15–92.45s): 1999 MOCKED COVER -> -78% CRASH -> 2008 $5B CHECK & NYT!
  // =========================================================================
  function renderAct07(t, sc) {
    if (t < sc.chapter_card_end) {
      drawChapterCard('06', '1999–2008', '群嘲与逆行', t - sc.start);
      return;
    }
    const lt = t - sc.chapter_card_end;
    const j = stopJitter(t, 13);

    // BEAT 7A (74.57–82.55s): Dec 1999 Magazine Cover Mockery ("What's Wrong, Warren?") -> NASDAQ -78% Rip!
    if (t < 82.60) {
      const fadeOut = 1 - smooth(82.25, 82.60, t);
      const pop = easeOutBack(clamp(lt / 0.38, 0, 1));
      drawBg(NAVY, true);
      ctx.save(); ctx.globalAlpha = fadeOut;
      drawTopTag('DOT-COM BUBBLE · DEC 1999', RED, CREAM);

      // Vintage Barron's-Inspired Magazine Cover Frame!
      ctx.save();
      ctx.translate(W * 0.5 + j.dx * 0.4, 650 + j.dy * 0.4);
      ctx.rotate(-0.015); ctx.scale(pop, pop);
      ctx.shadowColor = 'rgba(0,0,0,0.48)'; ctx.shadowBlur = 28; ctx.shadowOffsetY = 16;
      rr(-345, -455, 690, 910, 10); ctx.fillStyle = PAPER; ctx.fill();
      ctx.shadowColor = 'transparent'; ctx.strokeStyle = INK; ctx.lineWidth = 5; ctx.stroke();

      // Magazine Masthead
      ctx.fillStyle = INK; ctx.fillRect(-325, -435, 650, 104);
      ctx.fillStyle = CREAM; ctx.font = `900 66px ${FONT_SERIF}`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
      ctx.fillText("BARRON'S", 0, -384);
      ctx.fillStyle = MUSTARD; ctx.font = `700 18px ${FONT_MONO}`;
      ctx.fillText('DECEMBER 27, 1999  ·  WALL STREET WEEKLY', 0, -342);

      // Cover Headline
      ctx.fillStyle = RED; ctx.font = `900 44px ${FONT_SERIF}`;
      ctx.fillText("WHAT'S WRONG, WARREN?", 0, -262);
      ctx.fillStyle = INK; ctx.font = `900 32px ${FONT_ZH}`;
      ctx.fillText('「互联网时代，巴菲特已经过时了？」', 0, -206);

      // Framed Buffett Vignette on Magazine Cover
      rr(-245, -155, 490, 560, 8); ctx.fillStyle = '#25354B'; ctx.fill(); ctx.strokeStyle = INK; ctx.lineWidth = 3.5; ctx.stroke();
      ctx.save();
      rr(-245, -155, 490, 560, 8); ctx.clip();
      drawCutout('buffett_elder', 0, 165, 560, t, 0, false, 14, fadeOut);
      ctx.restore();
      ctx.restore();

      // Mockery stamp at 78.55s ("过时老头")
      if (t >= 78.55 && t < 80.15) {
        drawRubberStamp(695, 935, '过时老头？', 'DOT-COM MANIA', 78.55, t, -0.10, RED, 'rgba(243,236,224,0.96)', 0.95);
      }

      // 6 MONTHS LATER: NASDAQ -78% CRASH TEAR SLASHING ACROSS COVER AT 80.11s!
      if (t >= 80.05) {
        const cu = easeOutBack(clamp((t - 80.05) / 0.30, 0, 1));
        ctx.save();
        ctx.translate(W * 0.5, 650); ctx.rotate(-0.08); ctx.scale(cu, cu);
        ctx.shadowColor = 'rgba(0,0,0,0.45)'; ctx.shadowBlur = 24; ctx.shadowOffsetY = 12;
        rr(-430, -135, 860, 270, 14); ctx.fillStyle = RED; ctx.fill();
        ctx.shadowColor = 'transparent'; ctx.strokeStyle = MUSTARD; ctx.lineWidth = 6; ctx.stroke();
        ctx.fillStyle = MUSTARD; ctx.font = `900 104px ${FONT_MONO}`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
        ctx.fillText('NASDAQ −78%', 0, -24);
        ctx.fillStyle = CREAM; ctx.font = `900 34px ${FONT_ZH}`;
        ctx.fillText('半年后互联网泡沫彻底崩盘 · 全场鸦雀无声', 0, 68);
        ctx.restore();
      }
      ctx.restore();
      return;
    }

    // BEAT 7B (82.53–92.45s): 2008 DIAGONAL SPLIT (WALL STREET PANIC VS $5B CHECK & NYT OP-ED)
    // TOP HALF: Deep Navy Panic
    ctx.save();
    ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(W, 0); ctx.lineTo(W, 560); ctx.lineTo(0, 680); ctx.closePath(); ctx.clip();
    drawBg(NAVY, true);
    ctx.strokeStyle = 'rgba(229, 77, 46, 0.58)'; ctx.lineWidth = 8;
    ctx.beginPath();
    [[40,120],[210,190],[360,155],[520,315],[700,275],[860,445],[1050,535]].forEach(([px, py], i) => {
      const sh = Math.sin(t * 24 + i) * 5;
      i === 0 ? ctx.moveTo(px, py + sh) : ctx.lineTo(px, py + sh);
    });
    ctx.stroke();

    const p1 = easeOutBack(clamp((t - 82.65) / 0.35, 0, 1));
    ctx.save(); ctx.translate(310, 215); ctx.scale(p1, p1);
    drawNewspaperCard(0, 0, 440, 142, '2008 雷曼兄弟破产', 'WALL STREET COLLAPSE · PANIC', -0.07, RED);
    ctx.restore();

    const p2 = easeOutBack(clamp((t - 83.85) / 0.35, 0, 1));
    ctx.save(); ctx.translate(740, 385); ctx.scale(p2, p2);
    drawNewspaperCard(0, 0, 440, 142, '华尔街恐慌大逃亡', 'S&P 500 −56% · FEAR INDEX', 0.06, RED);
    ctx.restore();
    ctx.restore();

    // BOTTOM HALF: Warm Vermilion Omaha Desk
    ctx.save();
    ctx.beginPath(); ctx.moveTo(0, 680); ctx.lineTo(W, 560); ctx.lineTo(W, H); ctx.lineTo(0, H); ctx.closePath(); ctx.clip();
    drawBg(RED, true);

    drawCutout('buffett_young', 270, 940, 465, t, -0.02, false, 8);

    // $5,000,000,000 Check (87.27s)
    if (t >= 86.4) {
      const u = easeOutBack(clamp((t - 86.4) / 0.40, 0, 1));
      ctx.save();
      ctx.translate(680 + j.dx * 0.4, 865 + j.dy * 0.4); ctx.rotate(-0.03); ctx.scale(u, u);
      ctx.shadowColor = 'rgba(0,0,0,0.38)'; ctx.shadowBlur = 20; ctx.shadowOffsetY = 10;
      rr(-295, -110, 590, 220, 10); ctx.fillStyle = '#F7F1E1'; ctx.fill();
      ctx.shadowColor = 'transparent'; ctx.strokeStyle = NAVY; ctx.lineWidth = 4.5; ctx.stroke();
      ctx.fillStyle = NAVY; ctx.font = `700 18px ${FONT_MONO}`; ctx.textAlign = 'left';
      ctx.fillText('GOLDMAN SACHS PREFERRED · OCT 2008', -264, -68);
      ctx.fillStyle = INK; ctx.font = `900 52px ${FONT_MONO}`; ctx.textAlign = 'center';
      ctx.fillText('$5,000,000,000', 0, 8);
      ctx.fillStyle = '#5C574E'; ctx.font = `italic 21px ${FONT_SERIF}`;
      ctx.fillText('Signed: Warren E. Buffett', 86, 68);
      ctx.restore();
    }

    // New York Times Op-Ed Clipping popping underneath check at 89.64s ("我正在买入美国")!
    if (t >= 89.55) {
      const nu = easeOutBack(clamp((t - 89.55) / 0.34, 0, 1));
      ctx.save();
      ctx.translate(675, 1082); ctx.rotate(0.02); ctx.scale(nu, nu);
      ctx.shadowColor = 'rgba(0,0,0,0.38)'; ctx.shadowBlur = 18; ctx.shadowOffsetY = 8;
      rr(-305, -72, 610, 144, 10); ctx.fillStyle = INK; ctx.fill();
      ctx.shadowColor = 'transparent'; ctx.strokeStyle = MUSTARD; ctx.lineWidth = 4; ctx.stroke();
      ctx.fillStyle = MUSTARD; ctx.font = `700 18px ${FONT_SERIF}`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
      ctx.fillText('THE NEW YORK TIMES · OP-ED · OCT 16, 2008', 0, -34);
      ctx.fillStyle = CREAM; ctx.font = `900 38px ${FONT_ZH}`;
      ctx.fillText('“我正在买入美国。”', 0, 22);
      ctx.restore();
    }
    ctx.restore();

    // Diagonal Divider + VS Medallion
    ctx.save();
    ctx.strokeStyle = PAPER; ctx.lineWidth = 16;
    ctx.beginPath(); ctx.moveTo(-20, 682); ctx.lineTo(W + 20, 558); ctx.stroke();
    ctx.strokeStyle = INK; ctx.lineWidth = 3.5;
    ctx.beginPath(); ctx.moveTo(-20, 674); ctx.lineTo(W + 20, 550); ctx.moveTo(-20, 690); ctx.lineTo(W + 20, 566); ctx.stroke();
    ctx.translate(W * 0.5, 620);
    ctx.beginPath(); ctx.arc(0, 0, 56, 0, Math.PI * 2);
    ctx.fillStyle = MUSTARD; ctx.fill(); ctx.strokeStyle = INK; ctx.lineWidth = 4.5; ctx.stroke();
    ctx.fillStyle = INK; ctx.font = `900 38px ${FONT_MONO}`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.fillText('VS', 0, 2);
    ctx.restore();

    drawRubberStamp(810, 725, '反手买入', 'BE GREEDY', 88.03, t, -0.10, RED, 'rgba(243,236,224,0.96)', 0.88);
  }

  // =========================================================================
  // ACT 08 (92.45–106.29s): 2016 · AGE 86 APPLE BREAKTHROUGH ($100B+ RECORD!)
  // =========================================================================
  function renderAct08(t, sc) {
    if (t < sc.chapter_card_end) {
      drawChapterCard('07', '2016', '86岁重仓苹果', t - sc.start);
      return;
    }
    drawBg(OBSIDIAN, true);
    const lt = t - sc.chapter_card_end;
    const j = stopJitter(t, 15);

    drawTopTag('APPLE INC. (AAPL) · 2016 — 2024', MUSTARD, INK);

    // Left Hero: Vintage Halftone Suit-Cuff Hand Holding Smartphone!
    const phoneY = lerp(1550, 745, easeOutCubic(clamp(lt / 0.52, 0, 1)));
    drawCutout('prop_smartphone', 280, phoneY, 640, t, -0.02, false, 26);

    // Top-Left Crossed-Out Myth Tag ("不懂科技？") at 93.4..96.4s -> transforms to AGE 86 badge!
    if (t < 95.60) {
      const p = easeOutBack(clamp((t - 93.15) / 0.35, 0, 1));
      ctx.save(); ctx.translate(745, 315); ctx.scale(p, p);
      rr(-225, -75, 450, 150, 12); ctx.fillStyle = '#2B2F3A'; ctx.fill(); ctx.strokeStyle = RED; ctx.lineWidth = 4; ctx.stroke();
      ctx.fillStyle = CREAM; ctx.font = `900 46px ${FONT_ZH}`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
      ctx.fillText('“他不懂科技？”', 0, -10);
      ctx.fillStyle = RED; ctx.font = `800 20px ${FONT_MONO}`;
      ctx.fillText('WALL STREET MYTH', 0, 42);
      // Red strikethrough slashing across at 94.8s
      if (t >= 94.6) {
        const su = smooth(94.6, 95.1, t);
        ctx.strokeStyle = RED; ctx.lineWidth = 10; ctx.beginPath();
        ctx.moveTo(-200, 50); ctx.lineTo(lerp(-200, 200, su), lerp(50, -50, su)); ctx.stroke();
      }
      ctx.restore();
    } else {
      const p = easeOutBack(clamp((t - 95.60) / 0.36, 0, 1));
      ctx.save(); ctx.translate(745, 295); ctx.scale(p, p);
      rr(-235, -88, 470, 176, 14); ctx.fillStyle = MUSTARD; ctx.fill(); ctx.strokeStyle = INK; ctx.lineWidth = 4; ctx.stroke();
      ctx.fillStyle = INK; ctx.font = `900 50px ${FONT_ZH}`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
      ctx.fillText('86 岁终极破圈', 0, -24);
      ctx.fillStyle = RED; ctx.font = `800 26px ${FONT_ZH}`;
      ctx.fillText('不是手机 · 是消费品护城河', 0, 36);
      ctx.restore();
    }

    // 3 Ecosystem Moat Cards (97.17s -> 101.7s) OR Giant $100B+ Profit Bar (101.7s -> end)!
    if (t >= 96.9 && t < 101.85) {
      const fadeOut = 1 - smooth(101.55, 101.85, t);
      const pills = [
        { t0: 97.10, title: '全球 10 亿+ 活跃设备', sub: 'UNMATCHED ECOSYSTEM LOCK-IN' },
        { t0: 98.60, title: '超高品牌黏性与定价权', sub: 'CONSUMER BRAND MOAT' },
        { t0: 99.90, title: '持续回购 · 现金奶牛', sub: 'BERKSHIRE #1 HOLDING' },
      ];
      pills.forEach((pl, idx) => {
        if (t < pl.t0) return;
        const u = easeOutBack(clamp((t - pl.t0) / 0.34, 0, 1));
        ctx.save();
        ctx.globalAlpha = fadeOut;
        ctx.translate(745 + j.dx * 0.3, 520 + idx * 165); ctx.scale(u, u);
        rr(-235, -62, 470, 124, 12); ctx.fillStyle = PAPER; ctx.fill(); ctx.strokeStyle = GOLD; ctx.lineWidth = 3.5; ctx.stroke();
        ctx.fillStyle = INK; ctx.font = `900 32px ${FONT_ZH}`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
        ctx.fillText(pl.title, 0, -14);
        ctx.fillStyle = '#5B564D'; ctx.font = `700 16px ${FONT_MONO}`;
        ctx.fillText(pl.sub, 0, 28);
        ctx.restore();
      });
    }

    // BEAT 8B (101.70–106.29s): Giant +$100,000,000,000 Profit Explosion!
    if (t >= 101.70) {
      const bu = smooth(101.75, 104.20, t);
      ctx.save();
      rr(505, 435, 500, 685, 16); ctx.fillStyle = 'rgba(243,236,224,0.95)'; ctx.fill();
      ctx.strokeStyle = GOLD; ctx.lineWidth = 4; ctx.stroke();

      ctx.fillStyle = INK; ctx.font = `800 22px ${FONT_MONO}`; ctx.textAlign = 'center';
      ctx.fillText('APPLE INVESTMENT RETURN', 755, 480);

      // Cost bar vs Profit bar
      const baseY = 1045;
      // Cost: $35B
      rr(570, baseY - 120, 145, 120, 8); ctx.fillStyle = NAVY; ctx.fill(); ctx.strokeStyle = INK; ctx.lineWidth = 3; ctx.stroke();
      ctx.fillStyle = NAVY; ctx.font = `900 30px ${FONT_MONO}`; ctx.fillText('$35B', 642, baseY - 142);
      ctx.fillStyle = '#555'; ctx.font = `800 22px ${FONT_ZH}`; ctx.fillText('投入成本', 642, baseY + 34);

      // Profit: +$100B+
      const ph = lerp(60, 440, easeOutCubic(bu));
      rr(765, baseY - ph, 170, ph, 10); ctx.fillStyle = RED; ctx.fill(); ctx.strokeStyle = INK; ctx.lineWidth = 3.5; ctx.stroke();
      ctx.fillStyle = RED; ctx.font = `900 42px ${FONT_MONO}`; ctx.fillText('+$100B+', 850, baseY - ph - 26);
      ctx.fillStyle = INK; ctx.font = `900 24px ${FONT_ZH}`; ctx.fillText('单笔狂赚', 850, baseY + 34);
      ctx.restore();

      drawRubberStamp(315, 1025, '人类单笔投资纪录', 'GREATEST TRADE EVER', 104.31, t, -0.05, MUSTARD, 'rgba(18,36,63,0.96)', 0.82);
    }
  }

  // =========================================================================
  // ACT 09 (106.29–118.41s): 99% AFTER AGE 50 & 55,000x EXPONENTIAL SNOWBALL
  // =========================================================================
  function renderAct09(t, sc) {
    if (t < sc.chapter_card_end) {
      drawChapterCard('08', 'COMPOUND', '复利的真相', t - sc.start);
      return;
    }
    const rocket = smooth(116.50, 117.10, t);
    drawBg(rocket > 0.5 ? NAVY : MUSTARD, true);
    const lt = t - sc.chapter_card_end;
    const j = stopJitter(t, 11);

    const gx = 72, gy = 90, gw = 936, gh = 1055;
    ctx.save();
    rr(gx, gy, gw, gh, 18);
    ctx.fillStyle = rocket > 0.5 ? 'rgba(243,236,224,0.06)' : 'rgba(243,236,224,0.90)';
    ctx.fill();
    ctx.strokeStyle = rocket > 0.5 ? 'rgba(243,236,224,0.28)' : INK;
    ctx.lineWidth = 4; ctx.stroke();

    ctx.fillStyle = rocket > 0.5 ? MUSTARD : INK;
    ctx.font = `800 24px ${FONT_MONO}`; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
    ctx.fillText('BERKSHIRE HATHAWAY · COMPOUNDING CURVE', gx + 38, gy + 48);
    ctx.fillStyle = rocket > 0.5 ? 'rgba(250,245,232,0.72)' : 'rgba(23,23,24,0.58)';
    ctx.font = `700 22px ${FONT_ZH}`; ctx.textAlign = 'right';
    ctx.fillText('1965 — 2025', gx + gw - 38, gy + 48);

    ctx.strokeStyle = rocket > 0.5 ? 'rgba(255,255,255,0.10)' : 'rgba(23,23,24,0.10)';
    ctx.lineWidth = 1.5;
    for (let i = 1; i < 6; i++) {
      const yy = gy + (gh / 6) * i;
      ctx.beginPath(); ctx.moveTo(gx + 24, yy); ctx.lineTo(gx + gw - 24, yy); ctx.stroke();
    }

    const uPre = smooth(107.0, 113.1, t) * 0.48;
    const uPost = smooth(113.1, 117.6, t) * 0.52;
    const prog = clamp(uPre + uPost, 0.02, 1.0);

    const x0 = gx + 54, x1 = gx + gw - 58;
    const yBase = gy + gh - 96, yTop = gy + 205;
    const curveY = (u) => yBase - Math.pow(u, 4.4) * (yBase - yTop);

    ctx.beginPath();
    ctx.moveTo(x0, yBase);
    const steps = 80;
    let tipX = x0, tipY = yBase;
    for (let i = 0; i <= steps; i++) {
      const u = (i / steps) * prog;
      const px = lerp(x0, x1, u);
      const py = curveY(u);
      ctx.lineTo(px, py);
      tipX = px; tipY = py;
    }
    ctx.lineTo(tipX, yBase);
    ctx.closePath();
    ctx.fillStyle = rocket > 0.5 ? 'rgba(232,185,36,0.26)' : 'rgba(186,42,30,0.16)';
    ctx.fill();

    ctx.beginPath();
    for (let i = 0; i <= steps; i++) {
      const u = (i / steps) * prog;
      const px = lerp(x0, x1, u);
      const py = curveY(u);
      i === 0 ? ctx.moveTo(px, py) : ctx.lineTo(px, py);
    }
    ctx.strokeStyle = rocket > 0.5 ? MUSTARD : RED;
    ctx.lineWidth = 11; ctx.lineCap = 'round'; ctx.stroke();

    const x50 = lerp(x0, x1, 0.48);
    ctx.save();
    ctx.strokeStyle = rocket > 0.5 ? 'rgba(255,255,255,0.45)' : 'rgba(18,36,63,0.55)';
    ctx.setLineDash([10, 8]); ctx.lineWidth = 3;
    ctx.beginPath(); ctx.moveTo(x50, gy + 90); ctx.lineTo(x50, yBase + 14); ctx.stroke();
    ctx.setLineDash([]);
    ctx.fillStyle = rocket > 0.5 ? CREAM : NAVY;
    ctx.font = `800 24px ${FONT_ZH}`; ctx.textAlign = 'center';
    ctx.fillText('50 岁分水岭', x50, yBase + 48);
    ctx.fillText('11 岁', x0 + 18, yBase + 48);
    ctx.fillText('95 岁', x1 - 18, yBase + 48);
    ctx.restore();

    const sbR = lerp(18, 62, Math.pow(prog, 2.2));
    ctx.save();
    ctx.translate(tipX + j.dx * 0.4, tipY - sbR * 0.7 + j.dy * 0.4);
    ctx.rotate(lt * 4.5);
    ctx.shadowColor = 'rgba(0,0,0,0.30)'; ctx.shadowBlur = 16; ctx.shadowOffsetY = 8;
    ctx.beginPath(); ctx.arc(0, 0, sbR, 0, Math.PI * 2);
    ctx.fillStyle = PAPER; ctx.fill();
    ctx.shadowColor = 'transparent';
    ctx.strokeStyle = INK; ctx.lineWidth = 4; ctx.stroke();
    ctx.strokeStyle = 'rgba(23,23,24,0.35)'; ctx.lineWidth = 2.5;
    ctx.beginPath(); ctx.arc(0, 0, sbR * 0.58, 0.2, 2.4); ctx.stroke();
    ctx.beginPath(); ctx.arc(0, 0, sbR * 0.30, 3.2, 5.4); ctx.stroke();
    ctx.restore();

    if (t >= 110.90) {
      const p1 = easeOutBack(clamp((t - 110.90) / 0.34, 0, 1));
      ctx.save();
      ctx.translate(gx + 265, gy + 245); ctx.scale(p1, p1);
      rr(-208, -98, 416, 196, 14);
      ctx.fillStyle = NAVY; ctx.fill(); ctx.strokeStyle = MUSTARD; ctx.lineWidth = 4; ctx.stroke();
      ctx.fillStyle = MUSTARD; ctx.font = `900 90px ${FONT_MONO}`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
      ctx.fillText('99%', 0, -22);
      ctx.fillStyle = CREAM; ctx.font = `800 28px ${FONT_ZH}`;
      ctx.fillText('财富在 50 岁以后滚出', 0, 54);
      ctx.restore();
    }

    if (t >= 117.10) {
      const p2 = easeOutBack(clamp((t - 117.10) / 0.32, 0, 1));
      ctx.save();
      ctx.translate(W * 0.5, gy + 540); ctx.scale(p2, p2);
      rr(-355, -125, 710, 250, 18);
      ctx.fillStyle = RED; ctx.fill(); ctx.strokeStyle = MUSTARD; ctx.lineWidth = 6; ctx.stroke();
      ctx.fillStyle = MUSTARD; ctx.font = `900 124px ${FONT_MONO}`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
      ctx.fillText('55,000×', 0, -22);
      ctx.fillStyle = CREAM; ctx.font = `800 32px ${FONT_ZH}`;
      ctx.fillText('伯克希尔 60 年累计涨幅 · 年化 ~20%', 0, 68);
      ctx.restore();
    }
    ctx.restore();
  }

  // =========================================================================
  // ACT 10 (118.41–139.00s): 2025 · HOUSE, MCDONALD'S $2.61/$3.17, 99% PLEDGE & "时间"
  // =========================================================================
  function renderAct10(t, sc) {
    drawBg(PAPER, false);
    const lt = t - sc.start;

    ctx.strokeStyle = INK; ctx.lineWidth = 4;
    ctx.strokeRect(42, 54, W - 84, H - 108);
    ctx.lineWidth = 1.5;
    ctx.strokeRect(52, 64, W - 104, H - 128);

    ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.fillStyle = INK; ctx.font = `900 42px ${FONT_SERIF}`;
    ctx.fillText('THE OMAHA EDITION', W * 0.5, 108);
    ctx.strokeStyle = INK; ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(80, 140); ctx.lineTo(W - 80, 140); ctx.stroke();
    ctx.fillStyle = '#5E584E'; ctx.font = `700 19px ${FONT_MONO}`;
    ctx.fillText('WARREN E. BUFFETT   ·   1930 — 2025   ·   AGE 95', W * 0.5, 164);
    ctx.beginPath(); ctx.moveTo(80, 188); ctx.lineTo(W - 80, 188); ctx.stroke();

    // Soft fade of side vignette cutouts right before final "时间" seal lands at 136.0s!
    const preFade = 1 - smooth(135.30, 135.95, t);

    // Beat 10A (119.5–122.6s): Passing the Baton ribbon
    if (t >= 119.5 && t < 123.0) {
      const a = smooth(119.5, 120.0, t) * (1 - smooth(122.4, 123.0, t));
      ctx.save(); ctx.globalAlpha = a;
      rr(W * 0.5 - 275, 250, 550, 118, 12); ctx.fillStyle = NAVY; ctx.fill(); ctx.strokeStyle = GOLD; ctx.lineWidth = 3.5; ctx.stroke();
      ctx.fillStyle = MUSTARD; ctx.font = `900 38px ${FONT_ZH}`;
      ctx.fillText('95 岁正式交棒伯克希尔', W * 0.5, 294);
      ctx.fillStyle = CREAM; ctx.font = `700 19px ${FONT_MONO}`;
      ctx.fillText('60 YEARS AT THE HELM · 1965—2025', W * 0.5, 340);
      ctx.restore();
    }

    // Beat 10B (122.53s): Left Custom Halftone 1958 Omaha House Sticker!
    if (t >= 122.4 && preFade > 0.01) {
      const a = smooth(122.4, 123.0, t) * preFade;
      drawCutout('prop_omaha_house', 275, 345, 225, t, -0.02, false, 27, a);
      ctx.save(); ctx.globalAlpha = a;
      rr(102, 468, 346, 56, 8); ctx.fillStyle = INK; ctx.fill();
      ctx.fillStyle = MUSTARD; ctx.font = `800 21px ${FONT_MONO}`;
      ctx.fillText('1958 HOUSE · $31,500', 275, 497);
      ctx.restore();
    }

    // Beat 10C (125.50s): Right Custom Halftone McDonald's Breakfast Bag Sticker ($2.61 vs $3.17)!
    if (t >= 125.4 && preFade > 0.01) {
      const a = smooth(125.4, 126.0, t) * preFade;
      drawCutout('prop_breakfast', 805, 340, 235, t, 0.02, false, 28, a);
      ctx.save(); ctx.globalAlpha = a;
      rr(612, 468, 386, 56, 8); ctx.fillStyle = RED; ctx.fill();
      ctx.fillStyle = CREAM; ctx.font = `900 22px ${FONT_ZH}`;
      ctx.fillText('跌买 $2.61  ·  涨买 $3.17', 805, 497);
      ctx.restore();
    }

    // 99% Philanthropy Pledge stamp (130.77s -> fades before "时间")
    if (t >= 130.70 && preFade > 0.01) {
      ctx.save(); ctx.globalAlpha = preFade;
      drawRubberStamp(W * 0.5, 360, '捐出 99% 财富', 'THE GIVING PLEDGE', 130.77, t, -0.04, FOREST, 'rgba(243,236,224,0.97)', 0.90);
      ctx.restore();
    }

    // Warm Smiling 95-Year-Old Buffett Halftone Cutout (Center-Bottom Hero!)
    const dy = lerp(190, 0, easeOutCubic(clamp(lt / 0.80, 0, 1)));
    drawCutout('buffett_elder', W * 0.5, 880 + dy, 570, t, 0.0, false, 14);

    // Monumental Finale Seal: "时间" slamming gracefully at 136.00s!
    if (t >= 135.95) {
      const p = easeOutBack(clamp((t - 135.95) / 0.36, 0, 1), 1.2);
      ctx.save();
      ctx.translate(W * 0.5, 355);
      ctx.scale(p, p);
      ctx.shadowColor = 'rgba(0,0,0,0.22)'; ctx.shadowBlur = 22; ctx.shadowOffsetY = 10;
      rr(-280, -124, 560, 248, 16); ctx.fillStyle = RED; ctx.fill();
      ctx.shadowColor = 'transparent'; ctx.strokeStyle = INK; ctx.lineWidth = 5; ctx.stroke();
      rr(-264, -108, 528, 216, 10); ctx.strokeStyle = MUSTARD; ctx.lineWidth = 2.5; ctx.stroke();
      ctx.fillStyle = CREAM; ctx.font = `900 144px ${FONT_ZH}`;
      ctx.fillText('时间', 0, -16);
      ctx.fillStyle = MUSTARD; ctx.font = `700 27px ${FONT_ZH}`;
      ctx.fillText('慢，才是最快的复利', 0, 80);
      ctx.restore();
    }
  }

  // --- Editorial Subtitle Bar (4:5 Safe Zone y=1232, Word-Synced Keyword Pop!) ---
  function drawSubtitle(t) {
    if (t > 136.8) return;
    let active = null;
    for (const c of CUES) {
      if (t >= c.t0 && t <= c.t1) { active = c; break; }
    }
    if (!active) return;

    const text = active.text;
    const hl = active.hl;
    const fi = smooth(active.t0, active.t0 + 0.07, t);
    const y = 1232;

    ctx.save();
    ctx.globalAlpha = fi;
    ctx.font = `900 42px ${FONT_ZH}`;
    ctx.textBaseline = 'middle';
    const fullW = ctx.measureText(text).width;
    const padX = 32, bw = Math.min(W - 72, fullW + padX * 2), bh = 76;

    ctx.shadowColor = 'rgba(0,0,0,0.36)'; ctx.shadowBlur = 16; ctx.shadowOffsetY = 6;
    rr(W * 0.5 - bw * 0.5, y - bh * 0.5, bw, bh, 13);
    ctx.fillStyle = 'rgba(18, 18, 20, 0.91)'; ctx.fill();
    ctx.shadowColor = 'transparent';
    ctx.strokeStyle = 'rgba(232, 185, 36, 0.60)'; ctx.lineWidth = 2.5; ctx.stroke();

    const idx = hl ? text.indexOf(hl) : -1;
    let curX = W * 0.5 - fullW * 0.5;
    ctx.textAlign = 'left';
    if (idx >= 0) {
      const pre = text.slice(0, idx);
      const mid = hl;
      const post = text.slice(idx + hl.length);
      ctx.fillStyle = CREAM; ctx.fillText(pre, curX, y + 2);
      curX += ctx.measureText(pre).width;
      ctx.fillStyle = MUSTARD; ctx.fillText(mid, curX, y + 2);
      curX += ctx.measureText(mid).width;
      ctx.fillStyle = CREAM; ctx.fillText(post, curX, y + 2);
    } else {
      ctx.fillStyle = CREAM; ctx.textAlign = 'center';
      ctx.fillText(text, W * 0.5, y + 2);
    }
    ctx.restore();
  }

  function drawTopBar(t) {
    const pct = clamp(t / TL.duration, 0, 1);
    ctx.save();
    ctx.fillStyle = 'rgba(18,18,20,0.35)';
    ctx.fillRect(0, 0, W, 8);
    ctx.fillStyle = MUSTARD;
    ctx.fillRect(0, 0, W * pct, 8);
    ctx.restore();
  }

  function renderFrame(frame) {
    const f = clamp(Math.floor(frame), 0, TOTAL_FRAMES - 1);
    const t = f / FPS;
    ctx.setTransform(1, 0, 0, 1, 0, 0);
    ctx.globalAlpha = 1.0;

    let sc = TL.scenes[TL.scenes.length - 1];
    for (const s of TL.scenes) {
      if (t < s.end) { sc = s; break; }
    }

    if (sc.id === '01') renderAct01(t);
    else if (sc.id === '02') renderAct02(t, sc);
    else if (sc.id === '03') renderAct03(t, sc);
    else if (sc.id === '04') renderAct04(t, sc);
    else if (sc.id === '05') renderAct05(t, sc);
    else if (sc.id === '06') renderAct06(t, sc);
    else if (sc.id === '07') renderAct07(t, sc);
    else if (sc.id === '08') renderAct08(t, sc);
    else if (sc.id === '09') renderAct09(t, sc);
    else renderAct10(t, sc);

    drawSubtitle(t);
    drawTopBar(t);
  }

  window.__RENDER_FRAME = renderFrame;
  window.renderFrame = renderFrame;
  window.setFrame = renderFrame;
  window.__TOTAL_FRAMES = TOTAL_FRAMES;
  window.addEventListener('load', () => renderFrame(400));
  renderFrame(400);
})();
</script>
</body>
</html>
'''

hidden_imgs = "".join(
    f'<img id="asset_{k}" src="{v}" alt="{k}" />' for k, v in assets_b64.items()
)
HTML = (
    HTML_TEMPLATE
    .replace("__HIDDEN_IMGS__", hidden_imgs)
    .replace("__TL_JSON__", json.dumps(tl, ensure_ascii=False))
    .replace("__CUES_JSON__", json.dumps(cues, ensure_ascii=False))
)

out_html = os.path.join(V2_DIR, "buffett_v2_4x5_60fps.html")
with open(out_html, "w", encoding="utf-8") as f:
    f.write(HTML)
print(f"Built {out_html} ({os.path.getsize(out_html) / 1024:.1f} KB, 1080x1350, {tl['total_frames']} frames / {tl['duration']}s)")
