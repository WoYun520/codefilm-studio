#!/usr/bin/env python3
"""
Builds self-contained X-native 4:5 (1080x1350 @ 60fps) Investigative Dossier & Red-Thread Corkboard Film:
"大空头档案：一个人如何看穿 10 万亿骗局" (Michael Burry & The 2008 Financial Crisis)

Architecture:
- ONE continuous 3600x3600 dark walnut/corkboard investigative wall with real overhead warm desk-lamp cone
- Smooth documentary camera gliding between 7 physical evidence stations + breathtaking full-board red-yarn web pullback!
- 6 moody 35mm documentary Polaroid photographs pinned with 3D metallic pushpins & translucent tape
- Braided catenary red yarn shooting live from pin to pin with physical gravity sag & cast shadows
- Yellow highlighter sweeps, black redacted-bar reveals, manila folders, SEC prospectuses, CDO pyramids,
  ISDA contracts, investor faxes, Lehman collapse clippings, and word-synced documentary subtitles!
"""
import base64
import json
import os

BASE = os.path.dirname(os.path.abspath(__file__))
tl = json.load(open(os.path.join(BASE, "timeline.json"), encoding="utf-8"))

PHOTO_NAMES = [
    "photo_burry", "photo_houses", "photo_wallst",
    "photo_contract", "photo_stress", "photo_lehman",
]
photos_b64 = {}
for name in PHOTO_NAMES:
    p = os.path.join(BASE, "photos", f"{name}.jpg")
    photos_b64[name] = "data:image/jpeg;base64," + base64.b64encode(open(p, "rb").read()).decode("ascii")


def build_subtitle_cues(timeline):
    cues = []
    # Exact token slices verified from bigshort_dossier/timeline.json!
    slices = {
        "01": [
            (0, 9, "2005 年，全世界都相信美国房价不会跌", "不会跌"),
            (9, 18, "只有一个穿 T 恤的独眼神经科医生", "独眼神经科医生"),
            (18, 25, "在昏暗的办公室里，翻开一本", "昏暗的办公室"),
            (25, 35, "700 页没人愿意看的贷款清单", "700 页"),
        ],
        "02": [
            (0, 4, "他叫迈克尔·伯里", "迈克尔·伯里"),
            (4, 10, "华尔街只看亮眼的收益率", "收益率"),
            (10, 19, "他却一页一页查到底层借款人", "底层借款人"),
            (19, 31, "塞满了零首付、无收入证明的次级房贷", "零首付、无收入"),
            (31, 35, "违约率正在疯狂飙升", "疯狂飙升"),
        ],
        "03": [
            (0, 4, "更荒唐的是", "更荒唐"),
            (4, 13, "华尔街把垃圾房贷放进金融搅拌机", "垃圾房贷"),
            (13, 23, "花钱让评级机构盖上最高级 AAA 印章", "AAA 印章"),
            (23, 30, "再卖给全球的养老金和银行", "养老金和银行"),
        ],
        "04": [
            (0, 7, "伯里决定做空整个美国房市", "做空整个美国房市"),
            (7, 15, "可当时市场上根本没有这种工具", "没有这种工具"),
            (15, 21, "他直接走进高盛和德银", "高盛和德银"),
            (21, 31, "要求专门定制信用违约互换合约", "信用违约互换"),
            (31, 38, "华尔街高管当场笑出了声", "当场笑出了声"),
            (38, 45, "觉得他是在免费送钱", "免费送钱"),
        ],
        "05": [
            (0, 9, "但接下来两年，房价居然还在涨", "居然还在涨"),
            (9, 18, "他每个月都要倒贴巨额保费", "巨额保费"),
            (18, 28, "投资人集体发疯，寄来律师函逼他平仓", "律师函逼他平仓"),
            (28, 37, "他顶着全世界骂声，直接冻结赎回", "冻结赎回"),
            (37, 43, "独自扛了整整 700 天", "700 天"),
        ],
        "06": [
            (0, 4, "直到 2008 年 9 月 15 日", "2008 年 9 月 15 日"),
            (4, 7, "多米诺骨牌轰然倒塌", "轰然倒塌"),
            (7, 13, "百年巨头雷曼兄弟宣布破产", "雷曼兄弟破产"),
            (13, 16, "全球股市腰斩", "股市腰斩"),
            (16, 21, "10 万亿美元财富瞬间蒸发", "10 万亿美元"),
        ],
        "07": [
            (0, 12, "风暴过后，那张被嘲笑的对赌合约", "被嘲笑的对赌合约"),
            (12, 19, "替他个人净赚 1 亿美元", "1 亿美元"),
            (19, 25, "替投资人狂赚 7 亿美元", "7 亿美元"),
            (25, 30, "净回报高达 489%", "489%"),
            (30, 35, "泡沫最疯狂的时候", "最疯狂的时候"),
            (35, 43, "真相其实一直躺在公开文件里", "公开文件里"),
            (43, 48, "只是没人愿意翻开", "没人愿意翻开"),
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
<title>大空头档案：红线线索墙 (X 原生 4:5 1080×1350 @ 60fps)</title>
<style>
  * { margin: 0; padding: 0; box-sizing: border-box; }
  html, body {
    width: 1080px; height: 1350px; overflow: hidden; background: #14100C;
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

  const FONT_ZH = '"PingFang SC", "Hiragino Sans GB", -apple-system, sans-serif';
  const FONT_SERIF = 'Georgia, "Songti SC", "STSong", serif';
  const FONT_MONO = '"SF Mono", ui-monospace, Menlo, monospace';
  const FONT_HAND = '"Bradley Hand", "Marker Felt", "Kaiti SC", "STKaiti", cursive';

  // --- Dark Investigative War-Room Palette (ZERO overlap with yellow magazine collage!) ---
  const CORK_DARK  = '#231A12';
  const PAPER_AGED = '#EFE7D6';
  const MANILA     = '#D8BF92';
  const MANILA_D   = '#B99C6B';
  const POLAROID   = '#F2EFE6';
  const INK        = '#1A1816';
  const CRIMSON    = '#C42121';
  const YARN_HI    = '#E64942';
  const AMBER      = '#F4BE46';
  const HIGHLIGHT  = 'rgba(246, 206, 44, 0.44)';
  const TAPE       = 'rgba(235, 224, 195, 0.48)';
  const EMERALD    = '#2AA66B';

  const IMG = {};
  for (const k of ['photo_burry','photo_houses','photo_wallst','photo_contract','photo_stress','photo_lehman']) {
    IMG[k] = document.getElementById('asset_' + k);
  }

  function mulberry32(a) {
    return function() {
      let t = a += 0x6D2B79F5;
      t = Math.imul(t ^ (t >>> 15), t | 1);
      t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }

  // Procedural rich tactile corkboard weave tile (512x512)
  const corkCan = document.createElement('canvas');
  corkCan.width = 512; corkCan.height = 512;
  const cctx = corkCan.getContext('2d');
  cctx.fillStyle = '#2A1F16';
  cctx.fillRect(0, 0, 512, 512);
  const crand = mulberry32(2008);
  for (let i = 0; i < 12000; i++) {
    const x = crand() * 512, y = crand() * 512;
    const sz = 1 + crand() * 3.5;
    const v = crand();
    cctx.fillStyle = v > 0.65 ? 'rgba(92,66,42,0.28)' : (v > 0.30 ? 'rgba(18,12,8,0.34)' : 'rgba(135,98,64,0.16)');
    cctx.fillRect(x, y, sz, sz * (0.6 + crand() * 0.8));
  }
  // Subtle woven reference hairlines on corkboard
  cctx.strokeStyle = 'rgba(255,225,180,0.035)';
  cctx.lineWidth = 1;
  for (let g = 0; g < 512; g += 64) {
    cctx.beginPath(); cctx.moveTo(g, 0); cctx.lineTo(g, 512); cctx.stroke();
    cctx.beginPath(); cctx.moveTo(0, g); cctx.lineTo(512, g); cctx.stroke();
  }
  const corkPat = ctx.createPattern(corkCan, 'repeat');

  // Subtle 35mm film grain overlay tile (256x256)
  const grainCan = document.createElement('canvas');
  grainCan.width = 256; grainCan.height = 256;
  const gctx = grainCan.getContext('2d');
  const gimg = gctx.createImageData(256, 256);
  const grand = mulberry32(915);
  for (let i = 0; i < gimg.data.length; i += 4) {
    const v = Math.floor(grand() * 255);
    gimg.data[i] = v; gimg.data[i+1] = v; gimg.data[i+2] = v; gimg.data[i+3] = 15;
  }
  gctx.putImageData(gimg, 0, 0);
  const grainPat = ctx.createPattern(grainCan, 'repeat');

  // Floating dust motes under the warm tungsten desk lamp
  const DUST = [];
  const drand = mulberry32(489);
  for (let i = 0; i < 42; i++) {
    DUST.push({
      x: drand() * W, y: drand() * H,
      r: 1.0 + drand() * 2.2,
      vx: (drand() - 0.5) * 14, vy: -4 - drand() * 10,
      ph: drand() * Math.PI * 2
    });
  }

  const clamp = (x, a, b) => Math.max(a, Math.min(b, x));
  const lerp = (a, b, t) => a + (b - a) * t;
  const smooth = (a, b, x) => { const t = clamp((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t); };
  const easeOutCubic = x => 1 - Math.pow(1 - clamp(x, 0, 1), 3);
  const easeOutBack = (x, s = 1.45) => { const t = clamp(x, 0, 1) - 1; return 1 + (s + 1) * t * t * t + s * t * t; };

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

  // --- PHYSICAL EVIDENCE PRIMITIVES ---

  function drawPushpin(x, y, col = '#C82222') {
    ctx.save();
    // Directional cast shadow onto corkboard
    ctx.fillStyle = 'rgba(0,0,0,0.52)';
    ctx.beginPath(); ctx.ellipse(x + 7, y + 9, 13, 10, 0.3, 0, Math.PI * 2); ctx.fill();
    // Outer metallic collar
    ctx.beginPath(); ctx.arc(x, y, 13, 0, Math.PI * 2);
    ctx.fillStyle = col; ctx.fill();
    ctx.strokeStyle = 'rgba(0,0,0,0.45)'; ctx.lineWidth = 1.8; ctx.stroke();
    // Specular plastic/metal top highlight
    const g = ctx.createRadialGradient(x - 4, y - 4, 1, x, y, 13);
    g.addColorStop(0, 'rgba(255,255,255,0.75)');
    g.addColorStop(0.45, 'rgba(255,255,255,0.08)');
    g.addColorStop(1, 'rgba(0,0,0,0.35)');
    ctx.fillStyle = g;
    ctx.beginPath(); ctx.arc(x, y, 13, 0, Math.PI * 2); ctx.fill();
    ctx.restore();
  }

  function drawTapeStrip(cx, cy, w, h, rot) {
    ctx.save();
    ctx.translate(cx, cy); ctx.rotate(rot);
    ctx.fillStyle = TAPE;
    ctx.fillRect(-w * 0.5, -h * 0.5, w, h);
    ctx.strokeStyle = 'rgba(255,255,255,0.16)'; ctx.lineWidth = 1;
    ctx.strokeRect(-w * 0.5, -h * 0.5, w, h);
    ctx.restore();
  }

  function drawPolaroid(imgKey, cx, cy, size, caption, rot, pinCol = '#C82222', tapeCorner = false) {
    const im = IMG[imgKey];
    const pad = Math.round(size * 0.065);
    const bot = Math.round(size * 0.22);
    const fw = size + pad * 2;
    const fh = size + pad + bot;

    ctx.save();
    ctx.translate(cx, cy);
    ctx.rotate(rot);
    // Deep warm drop shadow on corkboard
    ctx.shadowColor = 'rgba(0,0,0,0.62)';
    ctx.shadowBlur = 32;
    ctx.shadowOffsetX = 10;
    ctx.shadowOffsetY = 18;
    ctx.fillStyle = POLAROID;
    ctx.fillRect(-fw * 0.5, -fh * 0.5, fw, fh);
    ctx.shadowColor = 'transparent';
    ctx.strokeStyle = 'rgba(30,24,18,0.18)'; ctx.lineWidth = 1.5;
    ctx.strokeRect(-fw * 0.5, -fh * 0.5, fw, fh);

    // Subtle aged paper vignette on Polaroid border
    if (im && im.naturalWidth) {
      ctx.drawImage(im, -size * 0.5, -fh * 0.5 + pad, size, size);
      // Photo inner recessed hairline
      ctx.strokeStyle = 'rgba(0,0,0,0.28)'; ctx.lineWidth = 1.5;
      ctx.strokeRect(-size * 0.5, -fh * 0.5 + pad, size, size);
    }

    // Handwritten dark Sharpie caption on Polaroid chin
    ctx.fillStyle = '#22201E';
    ctx.font = `700 ${Math.round(size * 0.072)}px ${FONT_HAND}`;
    ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.fillText(caption, 0, fh * 0.5 - bot * 0.48);

    if (tapeCorner) {
      drawTapeStrip(-fw * 0.42, -fh * 0.44, 78, 26, -0.58);
      drawTapeStrip(fw * 0.42, fh * 0.44, 78, 26, -0.58);
    }
    if (pinCol) {
      drawPushpin(0, -fh * 0.5 + 16, pinCol);
    }
    ctx.restore();
  }

  function drawHighlighter(x, y, w, h, prog, col = HIGHLIGHT) {
    const p = clamp(prog, 0, 1);
    if (p <= 0.005) return;
    ctx.save();
    ctx.fillStyle = col;
    const cw = w * easeOutCubic(p);
    ctx.beginPath();
    ctx.moveTo(x, y + 2);
    ctx.lineTo(x + cw, y);
    ctx.lineTo(x + cw - 5, y + h);
    ctx.lineTo(x - 3, y + h - 1);
    ctx.closePath();
    ctx.fill();
    ctx.restore();
  }

  function drawRedactedReveal(x, y, w, h, revealProg) {
    // Black censorship bar that retracts right-to-left (or shrinks cleanly) when revealed!
    const p = clamp(revealProg, 0, 1);
    if (p >= 0.995) return;
    const rw = w * (1 - easeOutCubic(p));
    ctx.save();
    ctx.fillStyle = '#151311';
    ctx.fillRect(x + (w - rw), y, rw, h);
    ctx.restore();
  }

  function drawForensicStamp(cx, cy, text, sub, tHit, t, angle = -0.10, col = CRIMSON, scaleMul = 1.0) {
    if (t < tHit) return;
    const dt = t - tHit;
    const u = clamp(dt / 0.16, 0, 1);
    const sc = lerp(1.9, 1.0, easeOutBack(u, 1.3)) * scaleMul;
    ctx.save();
    ctx.globalAlpha = clamp(dt / 0.06, 0, 1) * 0.92;
    ctx.translate(cx, cy);
    ctx.rotate(angle);
    ctx.scale(sc, sc);
    ctx.font = `900 44px ${FONT_ZH}`;
    const tw = Math.max(ctx.measureText(text).width, sub ? 185 : 100);
    const bw = tw + 52, bh = sub ? 96 : 68;
    rr(-bw * 0.5, -bh * 0.5, bw, bh, 8);
    ctx.fillStyle = 'rgba(239, 231, 214, 0.92)'; ctx.fill();
    ctx.strokeStyle = col; ctx.lineWidth = 5; ctx.stroke();
    rr(-bw * 0.5 + 7, -bh * 0.5 + 7, bw - 14, bh - 14, 4);
    ctx.lineWidth = 1.8; ctx.stroke();
    ctx.fillStyle = col; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.fillText(text, 0, sub ? -12 : 1);
    if (sub) {
      ctx.font = `800 17px ${FONT_MONO}`;
      ctx.fillText(sub, 0, 27);
    }
    ctx.restore();
  }

  // Physical catenary braided red yarn connecting two corkboard pushpins!
  function drawRedYarn(x1, y1, x2, y2, prog) {
    const p = clamp(prog, 0, 1);
    if (p <= 0.005) return;
    const dx = x2 - x1, dy = y2 - y1;
    const dist = Math.hypot(dx, dy);
    const sag = Math.min(115, dist * 0.075);
    const mx = (x1 + x2) * 0.5;
    const my = (y1 + y2) * 0.5 + sag;

    const ex = lerp(x1, x2, easeOutCubic(p));
    const ey = lerp(y1, y2, easeOutCubic(p));
    const steps = 40;

    function ptAt(u) {
      const a = 1 - u;
      return [
        a * a * x1 + 2 * a * u * mx + u * u * x2,
        a * a * y1 + 2 * a * u * my + u * u * y2
      ];
    }

    const uMax = easeOutCubic(p);
    // 1. Displaced dark shadow cast on corkboard beneath hanging yarn
    ctx.save();
    ctx.strokeStyle = 'rgba(0, 0, 0, 0.48)';
    ctx.lineWidth = 7; ctx.lineCap = 'round';
    ctx.beginPath();
    for (let i = 0; i <= steps; i++) {
      const u = (i / steps) * uMax;
      const [px, py] = ptAt(u);
      const shOff = 12 + Math.sin(u * Math.PI) * 16;
      i === 0 ? ctx.moveTo(px + 8, py + shOff) : ctx.lineTo(px + 8, py + shOff);
    }
    ctx.stroke();

    // 2. Deep crimson wool yarn base
    ctx.strokeStyle = '#A81818';
    ctx.lineWidth = 6.5;
    ctx.beginPath();
    for (let i = 0; i <= steps; i++) {
      const u = (i / steps) * uMax;
      const [px, py] = ptAt(u);
      i === 0 ? ctx.moveTo(px, py) : ctx.lineTo(px, py);
    }
    ctx.stroke();

    // 3. Braided fiber highlight twist along the yarn
    ctx.strokeStyle = YARN_HI;
    ctx.lineWidth = 2.4; ctx.setLineDash([7, 7]);
    ctx.beginPath();
    for (let i = 0; i <= steps; i++) {
      const u = (i / steps) * uMax;
      const [px, py] = ptAt(u);
      i === 0 ? ctx.moveTo(px, py - 1) : ctx.lineTo(px, py - 1);
    }
    ctx.stroke();
    ctx.setLineDash([]);
    ctx.restore();
  }

  // --- WORLD EVIDENCE STATIONS ON THE 3600x3600 CORKBOARD ---
  // Each station sits cleanly in its own physical zone so the full-board pullback looks like a real detective web!
  const PINS = {
    s1: [1800, 330],
    s2: [860,  960],
    s3: [2740, 960],
    s4: [860,  1880],
    s5: [2740, 1880],
    s6: [1800, 2600],
    s7: [1800, 3860],
  };

  function drawStation01(t) {
    // STATION 01 (center 1800, 620): Manila Case Folder + Burry Polaroid + 700-Page Binder Memo
    const cx = 1800, cy = 620;
    ctx.save();
    // Manila Folder Tab & Body (Left-Center)
    ctx.save();
    ctx.translate(cx, cy + 180); ctx.rotate(-0.015);
    ctx.shadowColor = 'rgba(0,0,0,0.55)'; ctx.shadowBlur = 30; ctx.shadowOffsetY = 16;
    // Folder tab
    rr(-410, -305, 290, 56, 10); ctx.fillStyle = MANILA_D; ctx.fill();
    rr(-410, -260, 820, 520, 12); ctx.fillStyle = MANILA; ctx.fill();
    ctx.shadowColor = 'transparent';
    ctx.strokeStyle = 'rgba(60,42,20,0.32)'; ctx.lineWidth = 2.5; ctx.stroke();
    // Tab label
    ctx.fillStyle = INK; ctx.font = `900 22px ${FONT_MONO}`; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
    ctx.fillText('CASE #2008-MB', -386, -280);

    // Cream typed dossier sheet clipped inside folder
    rr(-382, -230, 764, 462, 6); ctx.fillStyle = PAPER_AGED; ctx.fill();
    ctx.strokeStyle = 'rgba(30,24,18,0.22)'; ctx.lineWidth = 1.5; ctx.stroke();

    // Subtle vintage coffee-ring stain on paper corner
    ctx.strokeStyle = 'rgba(110, 68, 32, 0.16)'; ctx.lineWidth = 5;
    ctx.beginPath(); ctx.arc(215, 175, 58, 0, Math.PI * 2); ctx.stroke();

    ctx.fillStyle = CRIMSON; ctx.font = `800 18px ${FONT_MONO}`;
    ctx.fillText('CONFIDENTIAL FINANCIAL INVESTIGATION · 2005', -348, -192);
    ctx.fillStyle = INK; ctx.font = `900 44px ${FONT_ZH}`;
    ctx.fillText('大空头档案：10 万亿骗局', -348, -132);

    // Yellow highlighter sweeps over key text right on spoken cues!
    drawHighlighter(-352, -74, 525, 38, smooth(5.5, 6.9, t));
    drawHighlighter(-352, 4, 560, 38, smooth(9.2, 11.4, t));

    ctx.fillStyle = '#2A2622'; ctx.font = `700 26px ${FONT_ZH}`;
    ctx.fillText('嫌疑关键人：独眼神经科医生 · 迈克尔·伯里', -348, -54);
    ctx.fillText('核心突破口：700 页没人愿意翻开的贷款清单', -348, 24);

    ctx.fillStyle = '#5B5349'; ctx.font = `600 20px ${FONT_MONO}`;
    ctx.fillText('FUND: SCION CAPITAL LLC (CUPERTINO, CA)', -348, 92);
    ctx.fillText('CONSENSUS 2005: "HOUSING NEVER GOES DOWN"', -348, 134);
    ctx.fillText('STATUS: READING RAW MORTGAGE PROSPECTUS...', -348, 176);
    ctx.restore();

    // Polaroid #1: Solitary Burry in dark office (Top-Right overlapping folder edge)
    drawPolaroid('photo_burry', cx + 215, cy - 285, 280, 'Scion Office, 2005', 0.05, '#C82222', true);
    // Anchor top pushpin for Station 1
    drawPushpin(PINS.s1[0], PINS.s1[1], '#D9A726');
    ctx.restore();
  }

  function drawStation02(t) {
    // STATION 02 (center 860, 1280): SEC Mortgage Prospectus + NINJA Loans + Empty Houses Polaroid
    const cx = 860, cy = 1280;
    ctx.save();
    // Printed SEC Mortgage Pool Prospectus Memo
    ctx.save();
    ctx.translate(cx, cy + 185); ctx.rotate(0.012);
    ctx.shadowColor = 'rgba(0,0,0,0.58)'; ctx.shadowBlur = 28; ctx.shadowOffsetY = 16;
    rr(-420, -290, 840, 580, 8); ctx.fillStyle = PAPER_AGED; ctx.fill();
    ctx.shadowColor = 'transparent'; ctx.strokeStyle = 'rgba(30,24,18,0.25)'; ctx.lineWidth = 2; ctx.stroke();

    ctx.fillStyle = INK; ctx.fillRect(-390, -262, 780, 48);
    ctx.fillStyle = AMBER; ctx.font = `800 20px ${FONT_MONO}`; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
    ctx.fillText('SEC FILING · MBS POOL #ABX-HE-06-2 (PAGE 412 / 700)', -370, -238);

    // Table header
    ctx.fillStyle = '#554E45'; ctx.font = `800 18px ${FONT_MONO}`;
    ctx.fillText('BORROWER AUDIT', -378, -172);
    ctx.fillText('DOWN PAYMENT', -24, -172);
    ctx.fillText('INCOME CHECK', 185, -172);
    ctx.strokeStyle = INK; ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(-385, -150); ctx.lineTo(385, -150); ctx.stroke();

    // Yellow highlighter sweeps on "零首付、无收入证明" (20.4s)
    drawHighlighter(-385, -124, 760, 42, smooth(20.2, 21.8, t));
    drawHighlighter(-385, -52, 760, 42, smooth(21.2, 22.8, t));

    const rows = [
      ['#04819  加州郊区炒房客', '0% 零首付', 'NONE 无证明'],
      ['#04820  佛州空置联排别墅', '0% 零首付', 'STATED 虚报'],
      ['#04821  内华达浮动利率贷', '2% 极低首付', 'DEFAULT 违约'],
    ];
    rows.forEach((r, idx) => {
      const yy = -102 + idx * 72;
      ctx.fillStyle = INK; ctx.font = `700 23px ${FONT_ZH}`;
      ctx.fillText(r[0], -378, yy);
      ctx.fillStyle = CRIMSON; ctx.font = `900 23px ${FONT_ZH}`;
      ctx.fillText(r[1], -24, yy);
      ctx.fillText(r[2], 185, yy);
    });

    // Live Delinquency Spike Mini-Chart inside bottom of prospectus!
    const spk = smooth(22.8, 24.7, t);
    ctx.fillStyle = '#25201B'; ctx.fillRect(-378, 102, 756, 152);
    ctx.fillStyle = AMBER; ctx.font = `800 17px ${FONT_MONO}`;
    ctx.fillText('SUBPRIME DELINQUENCY RATE (2005 → 2007)', -356, 128);
    ctx.strokeStyle = CRIMSON; ctx.lineWidth = 6; ctx.lineCap = 'round';
    ctx.beginPath();
    const dpts = [[-350,230],[-200,224],[-60,212],[80,185],[210,152],[345,126]];
    const nS = Math.max(2, Math.floor(spk * (dpts.length - 1)) + 2);
    dpts.slice(0, Math.min(nS, dpts.length)).forEach(([px, py], i) => i === 0 ? ctx.moveTo(px, py) : ctx.lineTo(px, py));
    ctx.stroke();
    ctx.restore();

    // Polaroid #2: Empty Suburban California Houses with FOR SALE sign
    drawPolaroid('photo_houses', cx + 220, cy - 290, 275, 'Empty Suburbs, CA', -0.06, '#C82222', false);

    // Stamp on "飙升" (24.38s)
    drawForensicStamp(cx - 175, cy - 255, '违约率飙升', 'NINJA SUBPRIME', 24.38, t, -0.08, CRIMSON, 0.94);
    drawPushpin(PINS.s2[0], PINS.s2[1], '#C82222');
    ctx.restore();
  }

  function drawStation03(t) {
    // STATION 03 (center 2740, 1280): Wall Street CDO Alchemy (Garbage BBB- -> AAA!) + Redacted Reveal
    const cx = 2740, cy = 1280;
    ctx.save();
    // Wall Street Polaroid #3 pinned upper-left
    drawPolaroid('photo_wallst', cx - 225, cy - 285, 275, 'Wall St. Banks, NY', -0.05, '#C82222', true);

    // CDO Alchemy Evidence Diagram Sheet pinned center-bottom
    ctx.save();
    ctx.translate(cx, cy + 185); ctx.rotate(-0.012);
    ctx.shadowColor = 'rgba(0,0,0,0.58)'; ctx.shadowBlur = 28; ctx.shadowOffsetY = 16;
    rr(-420, -285, 840, 570, 8); ctx.fillStyle = PAPER_AGED; ctx.fill();
    ctx.shadowColor = 'transparent'; ctx.strokeStyle = 'rgba(30,24,18,0.28)'; ctx.lineWidth = 2; ctx.stroke();

    ctx.fillStyle = '#2A2622'; ctx.font = `800 19px ${FONT_MONO}`; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
    ctx.fillText('EXHIBIT B · CDO RATING ALCHEMY DIAGRAM', -385, -245);

    // 3-Stage Alchemy Flow: Garbage Loans -> Financial Blender -> AAA Stamp!
    // Left Box: BBB- Trash Mortgages
    rr(-385, -195, 225, 240, 8); ctx.fillStyle = '#2D2520'; ctx.fill(); ctx.strokeStyle = CRIMSON; ctx.lineWidth = 3; ctx.stroke();
    ctx.fillStyle = '#E85C52'; ctx.font = `900 38px ${FONT_MONO}`; ctx.textAlign = 'center';
    ctx.fillText('BBB−', -272, -135);
    ctx.fillStyle = PAPER_AGED; ctx.font = `800 24px ${FONT_ZH}`;
    ctx.fillText('成千上万笔', -272, -65);
    ctx.fillText('垃圾次贷', -272, -25);

    // Arrow 1
    ctx.fillStyle = INK; ctx.font = `900 42px ${FONT_MONO}`; ctx.fillText('→', -126, -75);

    // Center Box: CDO Blender
    rr(-90, -195, 210, 240, 8); ctx.fillStyle = MANILA; ctx.fill(); ctx.strokeStyle = INK; ctx.lineWidth = 3.5; ctx.stroke();
    ctx.fillStyle = INK; ctx.font = `900 32px ${FONT_ZH}`; ctx.fillText('金融搅拌机', 15, -125);
    ctx.fillStyle = CRIMSON; ctx.font = `900 24px ${FONT_MONO}`; ctx.fillText('CDO / CDO²', 15, -68);
    ctx.fillStyle = '#4B433A'; ctx.font = `700 20px ${FONT_ZH}`; ctx.fillText('多层切片打包', 15, -10);

    // Arrow 2
    ctx.fillStyle = INK; ctx.font = `900 42px ${FONT_MONO}`; ctx.fillText('→', 154, -75);

    // Right Box: Fake AAA Rating!
    const aaaLit = smooth(32.3, 32.9, t);
    rr(188, -195, 200, 240, 8);
    ctx.fillStyle = aaaLit > 0.3 ? '#1A3E2A' : '#3A3530'; ctx.fill();
    ctx.strokeStyle = AMBER; ctx.lineWidth = 4; ctx.stroke();
    ctx.fillStyle = AMBER; ctx.font = `900 62px ${FONT_MONO}`; ctx.fillText('AAA', 288, -105);
    ctx.fillStyle = PAPER_AGED; ctx.font = `800 22px ${FONT_ZH}`; ctx.fillText('“最高信用评级”', 288, -22);

    // Secret Redacted Line that PEELS BACK right when narrator says "花钱让评级机构" (30.44s)!
    ctx.textAlign = 'left';
    ctx.fillStyle = CRIMSON; ctx.font = `900 30px ${FONT_ZH}`;
    ctx.fillText('内幕记录：华尔街花钱买通评级机构盖章，转卖全球养老金', -382, 128);
    drawRedactedReveal(-385, 102, 770, 52, smooth(30.40, 31.65, t));

    ctx.fillStyle = '#554E45'; ctx.font = `700 19px ${FONT_MONO}`;
    ctx.fillText('BUYERS: GLOBAL PENSION FUNDS · EUROPEAN BANKS · RETIREES', -382, 212);
    ctx.restore();

    // Massive AAA Fraud Stamp at 32.61s ("三A印章")
    drawForensicStamp(cx + 195, cy - 255, 'AAA 假评级', 'PAID TO STAMP', 32.61, t, 0.07, CRIMSON, 0.94);
    drawPushpin(PINS.s3[0], PINS.s3[1], '#C82222');
    ctx.restore();
  }

  function drawStation04(t) {
    // STATION 04 (center 860, 2200): ISDA Credit Default Swap Contract + Brass Pen Polaroid + Wall St Laughs
    const cx = 860, cy = 2200;
    ctx.save();
    // Official ISDA Contract Legal Document
    ctx.save();
    ctx.translate(cx, cy + 185); ctx.rotate(-0.012);
    ctx.shadowColor = 'rgba(0,0,0,0.60)'; ctx.shadowBlur = 30; ctx.shadowOffsetY = 16;
    rr(-420, -305, 840, 610, 8); ctx.fillStyle = PAPER_AGED; ctx.fill();
    ctx.shadowColor = 'transparent'; ctx.strokeStyle = INK; ctx.lineWidth = 2.5; ctx.stroke();
    rr(-404, -289, 808, 578, 4); ctx.strokeStyle = 'rgba(30,24,18,0.25)'; ctx.lineWidth = 1.5; ctx.stroke();

    ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.fillStyle = INK; ctx.font = `900 24px ${FONT_SERIF}`;
    ctx.fillText('ISDA MASTER AGREEMENT · CREDIT DEFAULT SWAP', 0, -242);
    ctx.strokeStyle = INK; ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(-360, -214); ctx.lineTo(360, -214); ctx.stroke();

    ctx.textAlign = 'left';
    drawHighlighter(-364, -182, 700, 42, smooth(42.0, 44.5, t));
    drawHighlighter(-364, -108, 725, 42, smooth(44.6, 46.6, t));

    ctx.fillStyle = INK; ctx.font = `800 26px ${FONT_ZH}`;
    ctx.fillText('对赌对手方：高盛 (Goldman Sachs) · 德意志银行', -358, -160);
    ctx.fillText('定制衍生品：信用违约互换合约 (CDS · 做空次贷)', -358, -86);

    // Giant Notional Value Box
    rr(-358, -28, 716, 138, 10); ctx.fillStyle = '#1D1916'; ctx.fill(); ctx.strokeStyle = AMBER; ctx.lineWidth = 3; ctx.stroke();
    ctx.textAlign = 'center';
    ctx.fillStyle = AMBER; ctx.font = `900 66px ${FONT_MONO}`;
    ctx.fillText('$1,300,000,000', 0, 24);
    ctx.fillStyle = PAPER_AGED; ctx.font = `700 20px ${FONT_MONO}`;
    ctx.fillText('NOTIONAL SHORT EXPOSURE · SCION CAPITAL (2005)', 0, 82);

    ctx.textAlign = 'left'; ctx.fillStyle = '#4A433B'; ctx.font = `italic 26px ${FONT_SERIF}`;
    ctx.fillText('Signed: Michael J. Burry, M.D.', -358, 195);
    ctx.fillStyle = CRIMSON; ctx.font = `800 20px ${FONT_MONO}`;
    ctx.fillText('BANK EXEC REACTION: "FREE MONEY FOR US!"', -358, 245);
    ctx.restore();

    // Polaroid #4: Fountain Pen on Contract pinned upper-right
    drawPolaroid('photo_contract', cx + 220, cy - 295, 275, 'Goldman CDS Deal', 0.05, '#D9A726', false);

    // Stamp on "笑出了声" (48.28s)
    drawForensicStamp(cx - 175, cy - 260, '华尔街笑出声', '"FREE MONEY?"', 48.28, t, -0.08, CRIMSON, 0.94);
    drawPushpin(PINS.s4[0], PINS.s4[1], '#C82222');
    ctx.restore();
  }

  function drawStation05(t) {
    // STATION 05 (center 2740, 2200): 700 Days of Hell · Bleeding Premiums & Angry Investor Faxes!
    const cx = 2740, cy = 2200;
    ctx.save();
    // Polaroid #5: Late-night messy stressed office pinned upper-left
    drawPolaroid('photo_stress', cx - 225, cy - 290, 275, '700 Sleepless Nights', -0.05, '#C82222', true);

    // Angry Investor Fax / Legal Threat Stack + Bleeding Cashflow Ledger
    ctx.save();
    ctx.translate(cx, cy + 185); ctx.rotate(0.012);
    ctx.shadowColor = 'rgba(0,0,0,0.60)'; ctx.shadowBlur = 30; ctx.shadowOffsetY = 16;
    rr(-420, -290, 840, 580, 8); ctx.fillStyle = '#F5EFE2'; ctx.fill();
    ctx.shadowColor = 'transparent'; ctx.strokeStyle = INK; ctx.lineWidth = 2.5; ctx.stroke();

    // Red Urgent Fax Top Bar
    ctx.fillStyle = CRIMSON; ctx.fillRect(-400, -270, 800, 52);
    ctx.fillStyle = PAPER_AGED; ctx.font = `900 22px ${FONT_MONO}`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.fillText('URGENT INVESTOR FAX · DEMAND FOR REDEMPTION (2006–2007)', 0, -244);

    // Bleeding Premium Counter ticking down!
    const bleedU = smooth(54.2, 62.0, t);
    const bleedM = Math.round(lerp(12, 85, bleedU));
    rr(-378, -195, 756, 150, 10); ctx.fillStyle = '#1E1514'; ctx.fill(); ctx.strokeStyle = CRIMSON; ctx.lineWidth = 3; ctx.stroke();
    ctx.textAlign = 'left';
    ctx.fillStyle = '#E85C52'; ctx.font = `900 58px ${FONT_MONO}`;
    ctx.fillText(`−$${bleedM},000,000`, -348, -128);
    ctx.fillStyle = AMBER; ctx.font = `800 26px ${FONT_ZH}`; ctx.textAlign = 'right';
    ctx.fillText('持续倒贴保费流血', 348, -138);
    ctx.fillStyle = 'rgba(242,239,230,0.75)'; ctx.font = `700 18px ${FONT_MONO}`;
    ctx.fillText('UNREALIZED LOSS: −19.2%', 348, -94);

    // Angry Investor Quotes with Yellow Highlighter on Lawyer Letters!
    ctx.textAlign = 'left';
    drawHighlighter(-378, 12, 740, 42, smooth(57.2, 59.4, t), 'rgba(218, 56, 48, 0.25)');
    ctx.fillStyle = INK; ctx.font = `800 27px ${FONT_ZH}`;
    ctx.fillText('“你疯了吗？房价还在涨！立刻平仓把钱还给我们！”', -372, 34);
    ctx.fillStyle = '#554E45'; ctx.font = `700 20px ${FONT_MONO}`;
    ctx.fillText('LAWSUIT THREATS RECEIVED: 14 · INVESTOR CALLS: NONSTOP', -372, 98);

    // Burry's Cold Handwritten Whiteboard Counter-Note
    rr(-378, 140, 756, 114, 10); ctx.fillStyle = '#24201C'; ctx.fill(); ctx.strokeStyle = AMBER; ctx.lineWidth = 2.5; ctx.stroke();
    ctx.fillStyle = AMBER; ctx.font = `900 32px ${FONT_ZH}`; ctx.textAlign = 'center';
    ctx.fillText('伯里回击：启动侧袋条款 · 冻结全部赎回！', 0, 180);
    ctx.fillStyle = PAPER_AGED; ctx.font = `700 19px ${FONT_MONO}`;
    ctx.fillText('SIDE-POCKET ACTIVATED · HOLDING FOR 700 DAYS', 0, 224);
    ctx.restore();

    // Stamp on "冻结赎回" (62.01s)
    drawForensicStamp(cx + 195, cy - 260, '孤军死扛 700 天', 'REDEMPTIONS FROZEN', 62.01, t, 0.07, CRIMSON, 0.92);
    drawPushpin(PINS.s5[0], PINS.s5[1], '#C82222');
    ctx.restore();
  }

  function drawStation06(t) {
    // STATION 06 (center 1800, 2920): 2008.09.15 Lehman Collapse + $10 Trillion Vaporized!
    const cx = 1800, cy = 2920;
    ctx.save();
    // Archival Front Page Newspaper Clipping
    ctx.save();
    ctx.translate(cx, cy + 175); ctx.rotate(-0.012);
    ctx.shadowColor = 'rgba(0,0,0,0.68)'; ctx.shadowBlur = 34; ctx.shadowOffsetY = 18;
    rr(-445, -280, 890, 560, 8); ctx.fillStyle = '#ECE4D2'; ctx.fill();
    ctx.shadowColor = 'transparent'; ctx.strokeStyle = INK; ctx.lineWidth = 3.5; ctx.stroke();

    ctx.fillStyle = INK; ctx.fillRect(-425, -260, 850, 72);
    ctx.fillStyle = PAPER_AGED; ctx.font = `900 38px ${FONT_SERIF}`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.fillText('THE WALL STREET JOURNAL · EXTRA', 0, -224);

    ctx.fillStyle = CRIMSON; ctx.font = `900 22px ${FONT_MONO}`;
    ctx.fillText('MONDAY, SEPTEMBER 15, 2008  ·  HISTORIC COLLAPSE', 0, -158);
    ctx.fillStyle = INK; ctx.font = `900 54px ${FONT_ZH}`;
    ctx.fillText('百年巨头雷曼兄弟宣布破产', 0, -96);

    // Jagged Red Crash Polyline + $10 Trillion Impact Block
    const crashU = smooth(68.8, 74.5, t);
    rr(-400, -34, 800, 282, 10); ctx.fillStyle = '#181312'; ctx.fill(); ctx.strokeStyle = CRIMSON; ctx.lineWidth = 3.5; ctx.stroke();

    ctx.strokeStyle = CRIMSON; ctx.lineWidth = 9; ctx.lineCap = 'round'; ctx.lineJoin = 'round';
    ctx.beginPath();
    const lpts = [[-360,12],[-220,28],[-100,20],[30,115],[160,102],[280,198],[375,222]];
    const nL = Math.max(2, Math.floor(crashU * (lpts.length - 1)) + 2);
    lpts.slice(0, Math.min(nL, lpts.length)).forEach(([px, py], i) => i === 0 ? ctx.moveTo(px, py) : ctx.lineTo(px, py));
    ctx.stroke();

    if (t >= 73.6) {
      const pop = easeOutBack(clamp((t - 73.6) / 0.34, 0, 1));
      ctx.save(); ctx.translate(0, 108); ctx.scale(pop, pop);
      ctx.fillStyle = AMBER; ctx.font = `900 56px ${FONT_MONO}`;
      ctx.fillText('−$10,000,000,000,000', 0, -22);
      ctx.fillStyle = PAPER_AGED; ctx.font = `900 32px ${FONT_ZH}`;
      ctx.fillText('全球十万亿美元财富瞬间蒸发', 0, 52);
      ctx.restore();
    }
    ctx.restore();

    // Polaroid #6: Bankers Walking Out With Cardboard Boxes pinned top-right!
    drawPolaroid('photo_lehman', cx + 225, cy - 295, 275, 'Lehman Bros, Sep 2008', 0.05, '#C82222', false);

    drawForensicStamp(cx - 195, cy - 265, '多米诺倒塌', 'BANKRUPTCY · $613B', 71.92, t, -0.08, CRIMSON, 0.94);
    drawPushpin(PINS.s6[0], PINS.s6[1], '#C82222');
    ctx.restore();
  }

  function drawStation07Epilogue(t) {
    // STATION 07 (center 1800, 3440): Final Case-Closed Truth Card!
    const cx = 1800, cy = 4120;
    ctx.save();
    ctx.translate(cx, cy);
    ctx.shadowColor = 'rgba(0,0,0,0.68)'; ctx.shadowBlur = 34; ctx.shadowOffsetY = 18;
    rr(-445, -275, 890, 550, 10); ctx.fillStyle = PAPER_AGED; ctx.fill();
    ctx.shadowColor = 'transparent'; ctx.strokeStyle = INK; ctx.lineWidth = 3.5; ctx.stroke();
    rr(-428, -258, 856, 516, 6); ctx.strokeStyle = 'rgba(30,24,18,0.22)'; ctx.lineWidth = 1.5; ctx.stroke();

    ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.fillStyle = CRIMSON; ctx.font = `900 24px ${FONT_MONO}`;
    ctx.fillText('CASE FILE #2008-MB  ·  FINAL VERDICT', 0, -205);
    ctx.strokeStyle = INK; ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(-360, -172); ctx.lineTo(360, -172); ctx.stroke();

    // Sweeping Yellow Highlighter across the closing truth right on spoken words (88.9..92.6s)!
    drawHighlighter(-345, -48, 690, 58, smooth(88.8, 90.8, t));
    drawHighlighter(-260, 40, 520, 58, smooth(91.1, 92.6, t));

    ctx.fillStyle = '#4B443B'; ctx.font = `800 32px ${FONT_ZH}`;
    ctx.fillText('泡沫最疯狂的时候，', 0, -104);
    ctx.fillStyle = INK; ctx.font = `900 48px ${FONT_ZH}`;
    ctx.fillText('真相其实一直躺在公开文件里', 0, -18);
    ctx.fillStyle = CRIMSON; ctx.font = `900 46px ${FONT_ZH}`;
    ctx.fillText('—— 只是没人愿意翻开。', 0, 70);

    ctx.fillStyle = '#5B5349'; ctx.font = `700 20px ${FONT_MONO}`;
    ctx.fillText('SCION CAPITAL · +489.3% NET RETURN · 2000–2008', 0, 195);
    drawPushpin(0, -250, '#D9A726');
    ctx.restore();
  }

  // --- CONTINUOUS DOCUMENTARY CAMERA CHOREOGRAPHY ---
  // Smoothly glides between stations on the giant 3600x3600 corkboard + dramatic full-web pullback at Act 07!
  const KEYFRAMES = [
    { t: 0.00,  x: 1800, y: 620,  z: 1.00, r: 0.000 },  // Station 01: Burry Case File
    { t: 12.25, x: 1800, y: 635,  z: 1.04, r: -0.006 },
    { t: 12.90, x: 860,  y: 1280, z: 1.00, r: 0.008 },  // Station 02: MBS Prospectus & Empty Houses
    { t: 25.05, x: 865,  y: 1300, z: 1.04, r: 0.002 },
    { t: 25.68, x: 2740, y: 1280, z: 1.00, r: -0.008 }, // Station 03: CDO Garbage -> AAA Alchemy
    { t: 35.60, x: 2740, y: 1295, z: 1.04, r: -0.002 },
    { t: 36.24, x: 860,  y: 2200, z: 1.00, r: 0.007 },  // Station 04: Goldman ISDA $1.3B CDS Contract
    { t: 50.95, x: 860,  y: 2215, z: 1.04, r: 0.001 },
    { t: 51.60, x: 2740, y: 2200, z: 1.00, r: -0.007 }, // Station 05: 700 Days of Hell & Frozen Redemptions
    { t: 64.86, x: 2740, y: 2215, z: 1.04, r: -0.001 },
    { t: 65.51, x: 1800, y: 2920, z: 0.98, r: 0.005 },  // Station 06: 2008.09.15 Lehman Collapse
    { t: 76.20, x: 1800, y: 2940, z: 1.03, r: 0.000 },
    { t: 77.45, x: 1800, y: 1760, z: 0.34, r: 0.000 },  // BREATHTAKING FULL-BOARD RED-YARN WEB PULLBACK!
    { t: 86.70, x: 1800, y: 1760, z: 0.36, r: 0.000 },
    { t: 87.65, x: 1800, y: 4120, z: 1.00, r: 0.000 },  // Station 07: Case Closed Final Truth Card
    { t: 95.50, x: 1800, y: 4120, z: 1.03, r: 0.000 },
  ];

  function getCamera(t) {
    if (t <= KEYFRAMES[0].t) return KEYFRAMES[0];
    for (let i = 0; i < KEYFRAMES.length - 1; i++) {
      const a = KEYFRAMES[i], b = KEYFRAMES[i + 1];
      if (t <= b.t) {
        const raw = clamp((t - a.t) / Math.max(0.001, b.t - a.t), 0, 1);
        const u = raw * raw * (3 - 2 * raw);
        // Subtle zoom-out breath during fast camera flights between stations!
        const isFlight = (b.t - a.t) < 1.5 && Math.hypot(b.x - a.x, b.y - a.y) > 400;
        const zDip = isFlight ? -Math.sin(u * Math.PI) * 0.18 : 0;
        return {
          x: lerp(a.x, b.x, u),
          y: lerp(a.y, b.y, u),
          z: lerp(a.z, b.z, u) + zDip,
          r: lerp(a.r, b.r, u)
        };
      }
    }
    return KEYFRAMES[KEYFRAMES.length - 1];
  }

  // --- SCREEN-SPACE OVERLAYS (TUNGSTEN LAMP CONE, DUST MOTES, PULLBACK LEDGER, HUD, SUBTITLES) ---

  function drawPullbackLedgerOverlay(t) {
    // Appears smoothly during the breathtaking full-board red-yarn web pullback (77.5..86.9s)!
    if (t < 77.4 || t > 87.3) return;
    const a = smooth(77.5, 78.3, t) * (1 - smooth(86.4, 87.2, t));
    if (a <= 0.01) return;

    ctx.save();
    ctx.globalAlpha = a;
    // Center floating dark forensic dossier card over the glowing red-yarn web
    const bx = W * 0.5, by = 640;
    ctx.shadowColor = 'rgba(0,0,0,0.75)'; ctx.shadowBlur = 40; ctx.shadowOffsetY = 18;
    rr(bx - 395, by - 230, 790, 460, 16);
    ctx.fillStyle = 'rgba(16, 12, 10, 0.88)'; ctx.fill();
    ctx.shadowColor = 'transparent';
    ctx.strokeStyle = AMBER; ctx.lineWidth = 3.5; ctx.stroke();

    ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.fillStyle = CRIMSON; ctx.font = `900 22px ${FONT_MONO}`;
    ctx.fillText('SCION CAPITAL · FINAL AUDIT · 2008', bx, by - 185);
    ctx.fillStyle = PAPER_AGED; ctx.font = `900 42px ${FONT_ZH}`;
    ctx.fillText('大空头终极清算单', bx, by - 132);

    // 3 Staggered Forensic Payout Counters synced to exact spoken words!
    const items = [
      { t0: 80.7, lbl: '个人净赚', val: '+$100,000,000', col: AMBER, y: by - 42 },
      { t0: 82.6, lbl: '投资人狂赚', val: '+$700,000,000', col: EMERALD, y: by + 52 },
      { t0: 84.8, lbl: '基金净回报', val: '+489%', col: '#F55A4E', y: by + 148 },
    ];
    items.forEach((it) => {
      if (t < it.t0) return;
      const p = easeOutBack(clamp((t - it.t0) / 0.34, 0, 1));
      ctx.save(); ctx.translate(bx, it.y); ctx.scale(p, p);
      rr(-345, -38, 690, 76, 10); ctx.fillStyle = 'rgba(255,255,255,0.06)'; ctx.fill();
      ctx.fillStyle = PAPER_AGED; ctx.font = `800 30px ${FONT_ZH}`; ctx.textAlign = 'left';
      ctx.fillText(it.lbl, -315, 2);
      ctx.fillStyle = it.col; ctx.font = `900 50px ${FONT_MONO}`; ctx.textAlign = 'right';
      ctx.fillText(it.val, 315, 2);
      ctx.restore();
    });
    ctx.restore();
  }

  function drawLampAndAtmosphere(t) {
    // 1. Warm overhead detective desk-lamp spotlight cone + deep moody edge vignette
    const lx = W * 0.5 + Math.sin(t * 0.35) * 45;
    const ly = H * 0.42 + Math.cos(t * 0.25) * 28;
    const warm = ctx.createRadialGradient(lx, ly, 80, W * 0.5, H * 0.48, 920);
    warm.addColorStop(0, 'rgba(255, 200, 120, 0.11)');
    warm.addColorStop(0.55, 'rgba(0, 0, 0, 0.06)');
    warm.addColorStop(1, 'rgba(6, 4, 3, 0.66)');
    ctx.fillStyle = warm;
    ctx.fillRect(0, 0, W, H);

    // 2. Drifting tungsten dust motes
    ctx.save();
    for (const d of DUST) {
      const px = ((d.x + d.vx * t) % W + W) % W;
      const py = ((d.y + d.vy * t) % H + H) % H;
      const al = 0.12 + 0.16 * (0.5 + 0.5 * Math.sin(t * 1.8 + d.ph));
      ctx.fillStyle = `rgba(255, 218, 152, ${al.toFixed(3)})`;
      ctx.beginPath(); ctx.arc(px, py, d.r, 0, Math.PI * 2); ctx.fill();
    }
    ctx.restore();

    // 3. Fine 35mm documentary film grain
    ctx.fillStyle = grainPat;
    ctx.fillRect(0, 0, W, H);
  }

  function drawDetectiveHUD(t) {
    // Minimalist documentary REC / Case File timecode top bar
    const mins = String(Math.floor(t / 60)).padStart(2, '0');
    const secs = String(Math.floor(t % 60)).padStart(2, '0');
    const fr   = String(Math.floor((t * 60) % 60)).padStart(2, '0');

    ctx.save();
    // Thin progress thread along very top edge
    ctx.fillStyle = 'rgba(0,0,0,0.5)'; ctx.fillRect(0, 0, W, 6);
    ctx.fillStyle = CRIMSON; ctx.fillRect(0, 0, W * clamp(t / TL.duration, 0, 1), 6);

    // Top-left subtle classified dossier stamp
    rr(38, 28, 305, 38, 6); ctx.fillStyle = 'rgba(14, 11, 9, 0.72)'; ctx.fill();
    ctx.strokeStyle = 'rgba(244, 190, 70, 0.35)'; ctx.lineWidth = 1.5; ctx.stroke();
    ctx.fillStyle = Math.floor(t * 2) % 2 === 0 ? CRIMSON : '#661414';
    ctx.beginPath(); ctx.arc(58, 47, 6, 0, Math.PI * 2); ctx.fill();
    ctx.fillStyle = 'rgba(239, 231, 214, 0.88)';
    ctx.font = `700 17px ${FONT_MONO}`; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
    ctx.fillText(`CASE #2008-MB · ${mins}:${secs}:${fr}`, 74, 48);
    ctx.restore();
  }

  function drawSubtitle(t) {
    if (t > 93.0) return;
    let active = null;
    for (const c of CUES) {
      if (t >= c.t0 && t <= c.t1) { active = c; break; }
    }
    if (!active) return;

    const text = active.text;
    const hl = active.hl;
    const fi = smooth(active.t0, active.t0 + 0.08, t);
    const y = 1236;

    ctx.save();
    ctx.globalAlpha = fi;
    ctx.font = `800 41px ${FONT_ZH}`;
    ctx.textBaseline = 'middle';
    const fullW = ctx.measureText(text).width;
    const padX = 32, bw = Math.min(W - 68, fullW + padX * 2), bh = 74;

    ctx.shadowColor = 'rgba(0,0,0,0.55)'; ctx.shadowBlur = 18; ctx.shadowOffsetY = 6;
    rr(W * 0.5 - bw * 0.5, y - bh * 0.5, bw, bh, 10);
    ctx.fillStyle = 'rgba(12, 10, 9, 0.86)'; ctx.fill();
    ctx.shadowColor = 'transparent';
    ctx.strokeStyle = 'rgba(244, 190, 70, 0.42)'; ctx.lineWidth = 1.8; ctx.stroke();

    const idx = hl ? text.indexOf(hl) : -1;
    let curX = W * 0.5 - fullW * 0.5;
    ctx.textAlign = 'left';
    if (idx >= 0) {
      const pre = text.slice(0, idx), mid = hl, post = text.slice(idx + hl.length);
      ctx.fillStyle = PAPER_AGED; ctx.fillText(pre, curX, y + 2);
      curX += ctx.measureText(pre).width;
      ctx.fillStyle = AMBER; ctx.fillText(mid, curX, y + 2);
      curX += ctx.measureText(mid).width;
      ctx.fillStyle = PAPER_AGED; ctx.fillText(post, curX, y + 2);
    } else {
      ctx.fillStyle = PAPER_AGED; ctx.textAlign = 'center';
      ctx.fillText(text, W * 0.5, y + 2);
    }
    ctx.restore();
  }

  function renderFrame(frame) {
    const f = clamp(Math.floor(frame), 0, TOTAL_FRAMES - 1);
    const t = f / FPS;
    ctx.setTransform(1, 0, 0, 1, 0, 0);
    ctx.globalAlpha = 1.0;

    // Fill outer matte walnut dark frame
    ctx.fillStyle = '#14100C';
    ctx.fillRect(0, 0, W, H);

    const cam = getCamera(t);

    // --- WORLD-SPACE TRANSFORM (CONTINUOUS 3600x3600 CORKBOARD!) ---
    ctx.save();
    ctx.translate(W * 0.5, H * 0.47);
    ctx.scale(cam.z, cam.z);
    ctx.rotate(cam.r);
    ctx.translate(-cam.x, -cam.y);

    // Giant continuous corkboard surface (-600..4200 so pullback never shows empty edge)
    ctx.fillStyle = corkPat;
    ctx.fillRect(-600, -400, 4800, 5400);

    // Subtle dark walnut corkboard perimeter frame visible during wide pullback!
    ctx.strokeStyle = '#3C2A1B'; ctx.lineWidth = 44;
    ctx.strokeRect(180, 140, 3240, 4420);

    // Draw all 7 physical evidence stations pinned to the corkboard!
    drawStation01(t);
    drawStation02(t);
    drawStation03(t);
    drawStation04(t);
    drawStation05(t);
    drawStation06(t);
    drawStation07Epilogue(t);

    // --- LIVE CATENARY RED YARN NETWORK CONNECTING THE CONSPIRACY ---
    // Each yarn zips taut right as the camera glides to the next evidence station!
    drawRedYarn(PINS.s1[0], PINS.s1[1], PINS.s2[0], PINS.s2[1], smooth(12.25, 12.90, t));
    drawRedYarn(PINS.s2[0], PINS.s2[1], PINS.s3[0], PINS.s3[1], smooth(25.05, 25.68, t));
    drawRedYarn(PINS.s3[0], PINS.s3[1], PINS.s4[0], PINS.s4[1], smooth(35.60, 36.24, t));
    drawRedYarn(PINS.s4[0], PINS.s4[1], PINS.s5[0], PINS.s5[1], smooth(50.95, 51.60, t));
    drawRedYarn(PINS.s5[0], PINS.s5[1], PINS.s6[0], PINS.s6[1], smooth(64.86, 65.51, t));
    // Cross-web conspiracy threads firing during the dramatic full-board pullback!
    drawRedYarn(PINS.s1[0], PINS.s1[1], PINS.s3[0], PINS.s3[1], smooth(76.4, 77.6, t));
    drawRedYarn(PINS.s2[0], PINS.s2[1], PINS.s6[0], PINS.s6[1], smooth(76.7, 78.0, t));
    drawRedYarn(PINS.s3[0], PINS.s3[1], PINS.s6[0], PINS.s6[1], smooth(77.0, 78.3, t));
    drawRedYarn(PINS.s6[0], PINS.s6[1], PINS.s7[0], PINS.s7[1], smooth(86.8, 87.6, t));

    ctx.restore();

    // --- SCREEN-SPACE CINEMA LIGHTING, OVERLAYS & SUBTITLES ---
    drawLampAndAtmosphere(t);
    drawPullbackLedgerOverlay(t);
    drawDetectiveHUD(t);
    drawSubtitle(t);
  }

  window.__RENDER_FRAME = renderFrame;
  window.renderFrame = renderFrame;
  window.setFrame = renderFrame;
  window.__TOTAL_FRAMES = TOTAL_FRAMES;
  window.addEventListener('load', () => renderFrame(500));
  renderFrame(500);
})();
</script>
</body>
</html>
'''

hidden_imgs = "".join(
    f'<img id="asset_{k}" src="{v}" alt="{k}" />' for k, v in photos_b64.items()
)
HTML = (
    HTML_TEMPLATE
    .replace("__HIDDEN_IMGS__", hidden_imgs)
    .replace("__TL_JSON__", json.dumps(tl, ensure_ascii=False))
    .replace("__CUES_JSON__", json.dumps(cues, ensure_ascii=False))
)

out_html = os.path.join(BASE, "bigshort_dossier_4x5_60fps.html")
with open(out_html, "w", encoding="utf-8") as f:
    f.write(HTML)
print(f"Built {out_html} ({os.path.getsize(out_html) / 1024:.1f} KB, 1080x1350, {tl['total_frames']} frames / {tl['duration']}s)")
