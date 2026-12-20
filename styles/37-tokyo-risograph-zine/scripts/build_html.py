#!/usr/bin/env python3
"""
Builds self-contained X-native 4:5 (1080x1350 @ 60fps) Tokyo 2-Tone Risograph Zine Film:
"AI 踩下刹车：Anthropic 停训 6 周 × OpenAI 同步表态"

True 2-Drum Soy-Ink Physics:
- Warm unbleached Japanese cotton washi paper (#F6F1E5) with organic fiber grain
- ONLY 2 physical ink drums: Fluorescent Vermilion-Orange (#FF4A26) + Klein Cobalt Blue (#1338CE)
- Real Canvas `multiply` overprinting producing deep velvet indigo-plum shadows + live 12fps mechanical
  dual-drum registration micro-jitter across all 7 custom separated woodcut illustrations!
"""
import base64
import json
import os

BASE = os.path.dirname(os.path.abspath(__file__))
PLATES_DIR = os.path.join(BASE, "plates")
tl = json.load(open(os.path.join(BASE, "timeline.json"), encoding="utf-8"))

STEMS = [
    "riso_01_brake", "riso_02_calendar", "riso_03_engineers",
    "riso_04_loop", "riso_05_gauge", "riso_06_dilemma", "riso_07_horizon",
]
plates_b64 = {}
for st in STEMS:
    for drum in ("blue", "orange"):
        key = f"{st}_{drum}"
        p = os.path.join(PLATES_DIR, f"{key}.png")
        plates_b64[key] = "data:image/png;base64," + base64.b64encode(open(p, "rb").read()).decode("ascii")


def build_subtitle_cues(timeline):
    cues = []
    slices = {
        "01": [
            (0, 14, "就在这几天，硅谷发生了一件极其罕见的事", "极其罕见"),
            (14, 26, "过去两年疯了一样抢跑的两大 AI 巨头", "两大 AI 巨头"),
            (26, 37, "竟在同一天，集体给超级智能踩下了刹车", "踩下了刹车"),
        ],
        "02": [
            (0, 7, "先出手的，是 Anthropic 掌门人阿莫代伊", "Anthropic"),
            (7, 20, "主动把下一代前沿模型预训练推迟至少 6 周", "推迟至少 6 周"),
            (20, 26, "把超过 100 名核心能力工程师", "100 名核心"),
            (26, 37, "从冲刺部门抽调去加固安全与权重防线", "安全与权重防线"),
        ],
        "03": [
            (0, 10, "更狠的，是一项 14 天限速实验", "14 天限速"),
            (10, 25, "新模型训练完必须先冷静 14 天才能研发下一代", "冷静 14 天"),
            (25, 37, "切断 AI 自我递归加速的失控闭环", "失控闭环"),
            (37, 49, "并呼吁立法建立 60–90 天强制等待期", "60–90 天"),
        ],
        "04": [
            (0, 14, "仅几小时后，死对头 OpenAI 立刻发文呼应", "OpenAI"),
            (14, 28, "提出用「困惑度」等客观指标划定动态上限", "困惑度"),
            (28, 36, "甚至罕见表态：宁可不造超级智能", "宁可不造"),
            (36, 41, "也绝不交出人类控制权", "人类控制权"),
        ],
        "05": [
            (0, 6, "为什么死对头突然达成了共识？", "达成了共识"),
            (6, 13, "因为前沿 AI 早已陷入「囚徒困境」", "囚徒困境"),
            (13, 26, "只有一家主动减速，就会立刻被对手碾压出局", "被对手碾压出局"),
            (26, 35, "只有把安全护栏变成全行业统一规则", "全行业统一规则"),
            (35, 41, "冷静才不会变成商业自杀", "商业自杀"),
        ],
        "06": [
            (0, 11, "当模型进化速度超过人类监控的极限", "人类监控的极限"),
            (11, 24, "决定 AI 终局的，从来不是谁盖的高塔最高", "高塔最高"),
            (24, 33, "而是谁敢在失控之前，先踩下刹车", "先踩下刹车"),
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
<title>AI 踩下刹车 — 东京先锋双色孔版印刷 Zine (X 原生 4:5 1080×1350 @ 60fps)</title>
<style>
  * { margin: 0; padding: 0; box-sizing: border-box; }
  html, body {
    width: 1080px; height: 1350px; overflow: hidden; background: #F6F1E5;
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

  // --- STRICT 2-DRUM TOKYO RISOGRAPH PALETTE ---
  const WASHI   = '#F6F1E5'; // Unbleached Japanese cotton washi paper
  const BLUE    = '#1338CE'; // Drum B: International Klein Cobalt Blue
  const ORANGE  = '#FF4A26'; // Drum A: Fluorescent Vermilion Orange
  const OVERINK = '#171038'; // Deep velvet indigo-plum (for crisp legibility in inverted pills)

  const IMG = {};
  for (const st of ['riso_01_brake','riso_02_calendar','riso_03_engineers','riso_04_loop','riso_05_gauge','riso_06_dilemma','riso_07_horizon']) {
    IMG[st + '_blue'] = document.getElementById('asset_' + st + '_blue');
    IMG[st + '_orange'] = document.getElementById('asset_' + st + '_orange');
  }

  function mulberry32(a) {
    return function() {
      let t = a += 0x6D2B79F5;
      t = Math.imul(t ^ (t >>> 15), t | 1);
      t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }

  // Organic Japanese washi paper fiber + soy-ink speckle grain tile (256x256)
  const grainCan = document.createElement('canvas');
  grainCan.width = 256; grainCan.height = 256;
  const gctx = grainCan.getContext('2d');
  const gimg = gctx.createImageData(256, 256);
  const rand = mulberry32(202611);
  for (let i = 0; i < gimg.data.length; i += 4) {
    const v = Math.floor(rand() * 255);
    gimg.data[i] = v; gimg.data[i+1] = v; gimg.data[i+2] = v; gimg.data[i+3] = 17;
  }
  gctx.putImageData(gimg, 0, 0);
  // Subtle horizontal cotton paper fibers
  gctx.strokeStyle = 'rgba(120, 105, 85, 0.08)';
  gctx.lineWidth = 1;
  for (let f = 0; f < 26; f++) {
    const fx = rand() * 256, fy = rand() * 256;
    gctx.beginPath(); gctx.moveTo(fx, fy); gctx.lineTo(fx + 10 + rand() * 20, fy + (rand() - 0.5) * 4); gctx.stroke();
  }
  const grainPat = ctx.createPattern(grainCan, 'repeat');

  // Coarse Risograph halftone dot tile in Cobalt Blue (14%) & Fluo Orange (18%)
  function makeDotTile(rgba) {
    const c = document.createElement('canvas');
    c.width = 14; c.height = 14;
    const x = c.getContext('2d');
    x.fillStyle = rgba;
    x.beginPath(); x.arc(3.5, 3.5, 2.0, 0, Math.PI * 2); x.arc(10.5, 10.5, 2.0, 0, Math.PI * 2); x.fill();
    return ctx.createPattern(c, 'repeat');
  }
  const dotBlue   = makeDotTile('rgba(19, 56, 206, 0.16)');
  const dotOrange = makeDotTile('rgba(255, 74, 38, 0.22)');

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

  // 12fps authentic Riso MZ1090 dual-drum registration micro-jitter!
  function drumOffset(t, seed = 1) {
    const s = Math.floor(t * 12.0) + seed * 29;
    const h1 = Math.sin(s * 12.9898) * 43758.5453;
    const h2 = Math.sin(s * 78.233) * 43758.5453;
    return {
      dx: 4.5 + ((h1 - Math.floor(h1)) - 0.5) * 4.2,
      dy: -3.2 + ((h2 - Math.floor(h2)) - 0.5) * 4.2,
      jRot: ((h1 - Math.floor(h1)) - 0.5) * 0.012
    };
  }

  function drawWashiBase(t) {
    ctx.fillStyle = WASHI;
    ctx.fillRect(0, 0, W, H);
    ctx.fillStyle = grainPat;
    ctx.fillRect(0, 0, W, H);
  }

  // Draw crisp printshop crop/registration crosshairs & Tokyo zine marginalia
  function drawZineChrome(issueTag, jpSide, t) {
    ctx.save();
    // Corner registration crosshairs (⊕)
    const corners = [[34, 34], [W - 34, 34], [34, H - 34], [W - 34, H - 34]];
    ctx.strokeStyle = BLUE; ctx.lineWidth = 1.6;
    corners.forEach(([cx, cy]) => {
      ctx.beginPath(); ctx.arc(cx, cy, 8, 0, Math.PI * 2); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(cx - 14, cy); ctx.lineTo(cx + 14, cy); ctx.moveTo(cx, cy - 14); ctx.lineTo(cx, cy + 14); ctx.stroke();
    });

    // Top zine masthead rule
    ctx.fillStyle = BLUE; ctx.font = `800 17px ${FONT_MONO}`; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
    ctx.fillText(`RISO PRESS TOKYO · ${issueTag}`, 64, 38);
    ctx.fillStyle = ORANGE; ctx.textAlign = 'right';
    ctx.fillText('INK A: FLUO ORANGE  ×  INK B: COBALT', W - 64, 38);
    ctx.strokeStyle = BLUE; ctx.lineWidth = 2.5;
    ctx.beginPath(); ctx.moveTo(56, 60); ctx.lineTo(W - 56, 60); ctx.stroke();
    ctx.strokeStyle = ORANGE; ctx.lineWidth = 1.5;
    ctx.beginPath(); ctx.moveTo(56, 66); ctx.lineTo(W - 56, 66); ctx.stroke();

    // Vertical Japanese-zine marginalia along right border
    ctx.save();
    ctx.translate(W - 30, H * 0.48);
    ctx.rotate(Math.PI * 0.5);
    ctx.fillStyle = 'rgba(19, 56, 206, 0.58)';
    ctx.font = `800 15px ${FONT_MONO}`; ctx.textAlign = 'center';
    ctx.fillText(jpSide, 0, 0);
    ctx.restore();
    ctx.restore();
  }

  // True 2-Drum Multiply Overprint Artwork Renderer!
  function drawRisoArt(stem, cx, cy, targetH, t, rot = 0, seed = 1, alpha = 1.0, scaleMul = 1.0) {
    const imB = IMG[stem + '_blue'];
    const imO = IMG[stem + '_orange'];
    if (!imB || !imB.naturalWidth || alpha <= 0.01) return;
    const sc = (targetH / imB.naturalHeight) * scaleMul;
    const dw = imB.naturalWidth * sc;
    const dh = targetH * scaleMul;
    const off = drumOffset(t, seed);

    ctx.save();
    ctx.globalAlpha = alpha;
    ctx.globalCompositeOperation = 'multiply';
    ctx.translate(cx, cy);
    ctx.rotate(rot + off.jRot);

    // Drum A: Fluorescent Vermilion-Orange slightly misregistered!
    if (imO && imO.naturalWidth) {
      ctx.drawImage(imO, -dw * 0.5 + off.dx, -dh * 0.5 + off.dy, dw, dh);
    }
    // Drum B: Klein Cobalt Blue overprinted on top -> creates rich velvet indigo-plum!
    ctx.drawImage(imB, -dw * 0.5, -dh * 0.5, dw, dh);
    ctx.restore();
  }

  // Bold 2-Ink Overprint Zine Headline (Blue + offset Orange ghost)
  function drawRisoHeadline(text, x, y, size, align = 'left', t = 0) {
    const off = drumOffset(t, 5);
    ctx.save();
    ctx.globalCompositeOperation = 'multiply';
    ctx.font = `900 ${size}px ${FONT_ZH}`;
    ctx.textAlign = align; ctx.textBaseline = 'middle';
    ctx.fillStyle = ORANGE;
    ctx.fillText(text, x + off.dx * 0.65, y + off.dy * 0.65);
    ctx.fillStyle = BLUE;
    ctx.fillText(text, x, y);
    ctx.restore();
  }

  // Bold Overprint Stamp Box (Multiply ink block)
  function drawRisoStamp(cx, cy, mainTxt, subTxt, tHit, t, angle = -0.06, invertOrange = true, scMul = 1.0) {
    if (t < tHit) return;
    const dt = t - tHit;
    const u = clamp(dt / 0.16, 0, 1);
    const sc = lerp(1.9, 1.0, easeOutBack(u, 1.35)) * scMul;
    const off = drumOffset(t, 12);

    ctx.save();
    ctx.globalAlpha = clamp(dt / 0.06, 0, 1);
    ctx.translate(cx, cy);
    ctx.rotate(angle);
    ctx.scale(sc, sc);

    ctx.font = `900 44px ${FONT_ZH}`;
    const tw = Math.max(ctx.measureText(mainTxt).width, subTxt ? 210 : 110);
    const bw = tw + 56, bh = subTxt ? 104 : 74;

    // Offset ink shadow block using multiply
    ctx.save();
    ctx.globalCompositeOperation = 'multiply';
    ctx.fillStyle = invertOrange ? BLUE : ORANGE;
    rr(-bw * 0.5 + off.dx + 4, -bh * 0.5 + off.dy + 6, bw, bh, 6); ctx.fill();
    ctx.restore();

    // Primary crisp solid ink block
    rr(-bw * 0.5, -bh * 0.5, bw, bh, 6);
    ctx.fillStyle = invertOrange ? ORANGE : BLUE; ctx.fill();
    ctx.strokeStyle = WASHI; ctx.lineWidth = 3; ctx.stroke();

    ctx.fillStyle = WASHI; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.fillText(mainTxt, 0, subTxt ? -13 : 2);
    if (subTxt) {
      ctx.font = `800 18px ${FONT_MONO}`;
      ctx.fillText(subTxt, 0, 28);
    }
    ctx.restore();
  }

  // High-Voltage 0.36s Negative-Invert Risograph Flash Card between Acts!
  function drawRisoFlash(numStr, titleEn, titleZh, orangeBg, dt) {
    ctx.fillStyle = orangeBg ? ORANGE : BLUE;
    ctx.fillRect(0, 0, W, H);
    ctx.fillStyle = orangeBg ? dotBlue : dotOrange;
    ctx.fillRect(0, 0, W, H);
    ctx.fillStyle = grainPat;
    ctx.fillRect(0, 0, W, H);

    const sc = lerp(1.16, 1.0, easeOutCubic(clamp(dt / 0.22, 0, 1)));
    ctx.save();
    ctx.translate(W * 0.5, H * 0.46); ctx.scale(sc, sc);
    ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.fillStyle = WASHI; ctx.font = `900 280px ${FONT_MONO}`;
    ctx.fillText(numStr, 0, -40);
    rr(-320, 108, 640, 74, 6); ctx.fillStyle = orangeBg ? BLUE : ORANGE; ctx.fill();
    ctx.fillStyle = WASHI; ctx.font = `900 38px ${FONT_ZH}`;
    ctx.fillText(titleZh, 0, 146);
    ctx.fillStyle = WASHI; ctx.font = `800 20px ${FONT_MONO}`;
    ctx.fillText(titleEn, 0, 214);
    ctx.restore();
  }

  // =========================================================================
  // ACT 01 (0.00–10.72s): EMERGENCY BRAKE HAND · SAME-DAY FRONTIER HALT
  // =========================================================================
  function renderAct01(t) {
    drawWashiBase(t);
    drawZineChrome('NO. 01 / FRONTIER BRAKE', 'AI FRONTIER · 紧急刹车 · TOKYO RISO', t);

    // Giant graphic Fluorescent Orange Rising Sun Disc + Cobalt Halftone Band behind artwork (multiply!)
    const sunPop = easeOutCubic(clamp(t / 0.7, 0, 1));
    ctx.save();
    ctx.globalCompositeOperation = 'multiply';
    ctx.beginPath(); ctx.arc(W * 0.56, 650, 315 * sunPop, 0, Math.PI * 2);
    ctx.fillStyle = 'rgba(255, 74, 38, 0.28)'; ctx.fill();
    ctx.fillStyle = dotBlue;
    ctx.fillRect(56, 780, W - 112, 210);
    ctx.restore();

    // Giant Tokyo Poster Headline at top
    drawRisoHeadline('硅谷两大巨头', 64, 152, 74, 'left', t);
    drawRisoHeadline('同一天踩下刹车', 64, 240, 82, 'left', t);

    // Crisp Cobalt meta tag bar
    rr(64, 304, 520, 42, 4); ctx.fillStyle = BLUE; ctx.fill();
    ctx.fillStyle = WASHI; ctx.font = `800 20px ${FONT_MONO}`; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
    ctx.fillText('ANTHROPIC × OPENAI  ·  NOV 2026 SHOCK', 82, 326);

    // Hero 2-Drum Overprinted Woodcut: Hand Slamming Industrial Lever Brake!
    const artScale = lerp(0.88, 1.02, smooth(0.0, 9.6, t));
    const slamDip = t >= 9.55 ? Math.sin(clamp((t - 9.55) / 0.25, 0, 1) * Math.PI) * 18 : 0;
    drawRisoArt('riso_01_brake', W * 0.5, 745 + slamDip, 710, t, -0.02, 1, 1.0, artScale);

    // Dramatic Dual-Drum Brake Stamp at 9.57s ("踩下了刹车")
    drawRisoStamp(745, 455, '紧急刹车', 'SAME-DAY FRONTIER HALT', 9.57, t, -0.09, true, 1.0);
  }

  // =========================================================================
  // ACT 02 (10.72–25.98s): 2 BEATS — 6-WEEK PAUSE -> 100+ ENGINEERS MARCH!
  // =========================================================================
  function renderAct02(t, sc) {
    if (t < sc.flash_end) {
      drawRisoFlash('01', 'ANTHROPIC · DARIO AMODEI', '主动停训 6 周', false, t - sc.start);
      return;
    }
    drawWashiBase(t);
    drawZineChrome('NO. 02 / ANTHROPIC PAUSE', 'DARIO AMODEI · 六周推迟 · 百人转调', t);

    // BEAT 2A (11.08–19.85s): Chained Neural Tower + Flipped Calendar (6-Week Pretraining Delay!)
    if (t < 19.95) {
      const fade = 1 - smooth(19.55, 19.95, t);
      ctx.save(); ctx.globalAlpha = fade;

      // Bold Cobalt geometric backdrop block
      ctx.save();
      ctx.globalCompositeOperation = 'multiply';
      ctx.fillStyle = dotOrange; ctx.fillRect(56, 360, W - 112, 460);
      ctx.fillStyle = 'rgba(19, 56, 206, 0.14)'; ctx.fillRect(110, 420, 860, 560);
      ctx.restore();

      drawRisoHeadline('Anthropic 先出手', 64, 144, 68, 'left', t);
      rr(64, 204, 620, 44, 4); ctx.fillStyle = ORANGE; ctx.fill();
      ctx.fillStyle = WASHI; ctx.font = `900 24px ${FONT_ZH}`; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
      ctx.fillText('CEO 阿莫代伊：下一代前沿模型预训练推迟至少 6 周', 82, 227);

      // Hero 2-Drum Art: Chained Monolith & Giant Calendar!
      const sc1 = lerp(0.94, 1.04, smooth(11.1, 19.6, t));
      drawRisoArt('riso_02_calendar', W * 0.5, 695, 725, t, 0.0, 2, fade, sc1);

      // Giant Calendar Countdown Callout at 18.23s ("推迟至少六周")
      drawRisoStamp(295, 425, '推迟 6 周', 'NOV → JAN DELAY', 18.23, t, -0.07, false, 0.98);
      ctx.restore();
      return;
    }

    // BEAT 2B (19.85–25.98s): 100+ Core Engineers Marching Across Bridge to Safety Vault!
    const enter = smooth(19.85, 20.25, t);
    ctx.save(); ctx.globalAlpha = enter;

    ctx.save();
    ctx.globalCompositeOperation = 'multiply';
    ctx.fillStyle = dotBlue; ctx.fillRect(56, 375, W - 112, 340);
    ctx.beginPath(); ctx.arc(820, 540, 230, 0, Math.PI * 2);
    ctx.fillStyle = 'rgba(255, 74, 38, 0.24)'; ctx.fill();
    ctx.restore();

    drawRisoHeadline('100+ 核心工程师', 64, 144, 72, 'left', t);
    drawRisoHeadline('集体转调安全防线', 64, 228, 72, 'left', t);

    // Hero 2-Drum Art: Engineers Carrying Shields Marching to Vault Fortress!
    const panX = lerp(40, -15, smooth(19.85, 25.8, t));
    drawRisoArt('riso_03_engineers', W * 0.5 + panX, 710, 675, t, 0.0, 3, enter, 1.02);

    // Overprint Security Badge at 23.99s ("加固安全与权重防线")
    drawRisoStamp(735, 1020, '权重安全防线', '100+ CORE ENGINEERS', 23.99, t, -0.05, true, 0.94);
    ctx.restore();
  }

  // =========================================================================
  // ACT 03 (25.98–41.57s): 14-DAY COOLING-OFF LOOP SLICE + 60–90 DAYS LAW
  // =========================================================================
  function renderAct03(t, sc) {
    if (t < sc.flash_end) {
      drawRisoFlash('02', '14-DAY SPEED LIMIT', '切断递归闭环', true, t - sc.start);
      return;
    }
    drawWashiBase(t);
    drawZineChrome('NO. 03 / RECURSIVE LOOP', '14 DAYS COOLING OFF · 切断 AI 递归', t);

    // Graphic Rotating Risograph Halftone Clock Ring behind Escher hands!
    const spin = t < 35.2 ? t * 1.4 : (35.2 * 1.4 + Math.min(0.4, (t - 35.2) * 0.15));
    ctx.save();
    ctx.globalCompositeOperation = 'multiply';
    ctx.translate(W * 0.5, 680);
    ctx.rotate(spin);
    ctx.strokeStyle = 'rgba(255, 74, 38, 0.42)'; ctx.lineWidth = 28; ctx.setLineDash([28, 22]);
    ctx.beginPath(); ctx.arc(0, 0, 365, 0, Math.PI * 2); ctx.stroke();
    ctx.setLineDash([]);
    ctx.restore();

    drawRisoHeadline('14 天限速实验', 64, 144, 76, 'left', t);
    rr(64, 206, 560, 42, 4); ctx.fillStyle = BLUE; ctx.fill();
    ctx.fillStyle = WASHI; ctx.font = `800 20px ${FONT_MONO}`; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
    ctx.fillText('DISRUPTING RECURSIVE SELF-IMPROVEMENT (RSI)', 82, 228);

    // Hero 2-Drum Art: Escher Robot Hands Sliced by Scissor-Gate Barrier!
    const sc3 = lerp(0.95, 1.05, smooth(26.4, 41.2, t));
    drawRisoArt('riso_04_loop', W * 0.5, 685, 690, t, 0.0, 4, 1.0, sc3);

    // Stamp 1: "冷静 14 天" at 30.82s
    drawRisoStamp(265, 395, '冷静 14 天', 'INTERNAL SPEED LIMIT', 30.82, t, -0.08, true, 0.92);

    // Stamp 2: "60–90 天立法等待期" at 38.61s!
    drawRisoStamp(725, 1020, '60–90 天立法', 'MANDATORY WAIT LAW', 38.61, t, 0.05, false, 0.94);
  }

  // =========================================================================
  // ACT 04 (41.57–57.19s): OPENAI RESPONSE · EYE/CALIPER & HUMAN CONTROL QUOTE
  // =========================================================================
  function renderAct04(t, sc) {
    if (t < sc.flash_end) {
      drawRisoFlash('03', 'OPENAI · ALTMAN & BROCKMAN', '困惑度动态上限', false, t - sc.start);
      return;
    }
    drawWashiBase(t);
    drawZineChrome('NO. 04 / OPENAI ECHO', 'PERPLEXITY · 困惑度 · 人类控制权', t);

    // Asymmetric Cobalt + Orange halftone architectural blocks
    ctx.save();
    ctx.globalCompositeOperation = 'multiply';
    ctx.fillStyle = dotBlue; ctx.fillRect(56, 330, 480, 620);
    ctx.fillStyle = 'rgba(255, 74, 38, 0.20)'; ctx.fillRect(460, 440, 560, 440);
    ctx.restore();

    drawRisoHeadline('几小时后 OpenAI 跟进', 64, 144, 68, 'left', t);
    rr(64, 204, 580, 44, 4); ctx.fillStyle = ORANGE; ctx.fill();
    ctx.fillStyle = WASHI; ctx.font = `900 22px ${FONT_ZH}`; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
    ctx.fillText('奥特曼 & 布罗克曼：用「困惑度」划定能力上限', 82, 227);

    // Hero 2-Drum Art: Giant Human Eye Peering Through Magnifying Lens at Brain Inside Caliper!
    const sc4 = lerp(0.96, 1.05, smooth(42.0, 56.8, t));
    drawRisoArt('riso_05_gauge', W * 0.5, 650, 655, t, -0.01, 5, 1.0, sc4);

    // Perplexity Metric Badge at 48.07s
    drawRisoStamp(785, 390, '困惑度上限', 'PERPLEXITY METRIC', 48.07, t, 0.07, false, 0.90);

    // Bold Zine Pull-Quote Block slamming cleanly below eye at 53.40s ("宁可不造超级智能，也绝不交出人类控制权")
    if (t >= 53.35) {
      const q = easeOutBack(clamp((t - 53.35) / 0.34, 0, 1));
      ctx.save();
      ctx.translate(W * 0.5, 1055); ctx.scale(q, q);
      // Offset orange multiply shadow
      ctx.save(); ctx.globalCompositeOperation = 'multiply';
      rr(-450 + 8, -74 + 8, 900, 148, 8); ctx.fillStyle = ORANGE; ctx.fill();
      ctx.restore();
      rr(-450, -74, 900, 148, 8); ctx.fillStyle = BLUE; ctx.fill();
      ctx.strokeStyle = WASHI; ctx.lineWidth = 3; ctx.stroke();
      ctx.fillStyle = WASHI; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
      ctx.font = `900 35px ${FONT_ZH}`;
      ctx.fillText('“宁可不造超级智能，也绝不交出人类控制权。”', 0, -14);
      ctx.fillStyle = 'rgba(246,241,229,0.82)'; ctx.font = `800 17px ${FONT_MONO}`;
      ctx.fillText('SAM ALTMAN & GREG BROCKMAN  ·  OPENAI BLOG', 0, 36);
      ctx.restore();
    }
  }

  // =========================================================================
  // ACT 05 (57.19–72.65s): PRISONER'S DILEMMA CLIFF SPRINT -> SHARED RULES
  // =========================================================================
  function renderAct05(t, sc) {
    if (t < sc.flash_end) {
      drawRisoFlash('04', "PRISONER'S DILEMMA", '囚徒困境与统一红线', true, t - sc.start);
      return;
    }
    drawWashiBase(t);
    drawZineChrome('NO. 05 / GAME THEORY', '囚徒困境 · 行业统一规则 · SHARED GUARDRAILS', t);

    // Bold diagonal Orange/Blue graphic danger stripes behind cliff runners!
    ctx.save();
    ctx.globalCompositeOperation = 'multiply';
    ctx.fillStyle = dotOrange;
    ctx.beginPath(); ctx.moveTo(56, 360); ctx.lineTo(W - 56, 290); ctx.lineTo(W - 56, 860); ctx.lineTo(56, 930); ctx.closePath(); ctx.fill();
    ctx.restore();

    drawRisoHeadline('AI 竞赛的囚徒困境', 64, 144, 72, 'left', t);
    rr(64, 206, 560, 42, 4); ctx.fillStyle = BLUE; ctx.fill();
    ctx.fillStyle = WASHI; ctx.font = `800 20px ${FONT_MONO}`; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
    ctx.fillText('RACE TO THE CLIFF  ·  WHY RIVALS ALIGNED', 82, 228);

    // Hero 2-Drum Art: Two Rival Suit Runners Sprinting Neck-and-Neck to Cliff Edge!
    const runShift = lerp(-24, 28, smooth(57.6, 68.5, t));
    drawRisoArt('riso_06_dilemma', W * 0.5 + runShift, 685, 675, t, 0.0, 6, 1.0, 1.04);

    // Stamp 1 (63.72s): Unilateral Slowdown = Suicide!
    if (t < 68.40) {
      drawRisoStamp(320, 1020, '单边减速＝出局', 'UNILATERAL SUICIDE', 63.72, t, -0.05, true, 0.94);
    } else {
      // Stamp 2 (68.40s): Shared Industry Rule locks over BOTH!
      drawRisoStamp(W * 0.5, 1025, '全行业统一安全红线', 'SHARED INDUSTRY GUARDRAIL', 68.40, t, -0.02, false, 1.02);
    }
  }

  // =========================================================================
  // ACT 06 (72.65–85.50s): POETIC TOKYO ZINE BACK-COVER FINALE (ECLIPSE MONOLITH)
  // =========================================================================
  function renderAct06(t, sc) {
    drawWashiBase(t);
    drawZineChrome('FINAL / BACK COVER', 'THE FRONTIER PACE · 2026 · 終局', t);

    // Giant glowing Fluorescent Orange halo right behind the eclipse sun!
    const glow = smooth(72.7, 75.5, t);
    ctx.save();
    ctx.globalCompositeOperation = 'multiply';
    ctx.beginPath(); ctx.arc(365, 645, 225 * glow, 0, Math.PI * 2);
    ctx.fillStyle = 'rgba(255, 74, 38, 0.34)'; ctx.fill();
    ctx.restore();

    // Poetic Zine Closing Typography at Top
    drawRisoHeadline('决定 AI 终局的', W * 0.5, 146, 66, 'center', t);

    const line2 = smooth(77.8, 79.0, t);
    ctx.save(); ctx.globalAlpha = clamp(0.25 + 0.75 * line2, 0, 1);
    ctx.fillStyle = BLUE; ctx.font = `900 46px ${FONT_ZH}`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.fillText('从来不是谁盖的高塔最高', W * 0.5, 226);
    ctx.restore();

    if (t >= 80.7) {
      const p = easeOutBack(clamp((t - 80.7) / 0.36, 0, 1));
      ctx.save(); ctx.translate(W * 0.5, 316); ctx.scale(p, p);
      rr(-440, -44, 880, 88, 6); ctx.fillStyle = ORANGE; ctx.fill();
      ctx.fillStyle = WASHI; ctx.font = `900 44px ${FONT_ZH}`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
      ctx.fillText('而是谁敢在失控前，先踩下刹车。', 0, 2);
      ctx.restore();
    }

    // Hero 2-Drum Art: Lone Human Figure Facing Colossal Monolith Under Eclipse Sun!
    const sc6 = lerp(0.98, 1.05, smooth(72.7, 85.5, t));
    drawRisoArt('riso_07_horizon', W * 0.5, 790, 740, t, 0.0, 7, 1.0, sc6);
  }

  // --- Bold 2-Ink Risograph Subtitle Bar (4:5 Safe Zone y = 1232, Word-Synced Pop!) ---
  function drawSubtitle(t) {
    if (t > 83.2) return;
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
    ctx.font = `900 40px ${FONT_ZH}`;
    ctx.textBaseline = 'middle';
    const fullW = ctx.measureText(text).width;
    const padX = 32, bw = Math.min(W - 68, fullW + padX * 2), bh = 74;

    // Offset Fluorescent Orange drop block (authentic Riso print!)
    ctx.fillStyle = ORANGE;
    rr(W * 0.5 - bw * 0.5 + 6, y - bh * 0.5 + 6, bw, bh, 8); ctx.fill();

    // Deep Velvet Indigo-Cobalt primary bar
    rr(W * 0.5 - bw * 0.5, y - bh * 0.5, bw, bh, 8);
    ctx.fillStyle = OVERINK; ctx.fill();
    ctx.strokeStyle = BLUE; ctx.lineWidth = 2.5; ctx.stroke();

    const idx = hl ? text.indexOf(hl) : -1;
    let curX = W * 0.5 - fullW * 0.5;
    ctx.textAlign = 'left';
    if (idx >= 0) {
      const pre = text.slice(0, idx), mid = hl, post = text.slice(idx + hl.length);
      ctx.fillStyle = WASHI; ctx.fillText(pre, curX, y + 2);
      curX += ctx.measureText(pre).width;
      ctx.fillStyle = '#FF7448'; ctx.fillText(mid, curX, y + 2);
      curX += ctx.measureText(mid).width;
      ctx.fillStyle = WASHI; ctx.fillText(post, curX, y + 2);
    } else {
      ctx.fillStyle = WASHI; ctx.textAlign = 'center';
      ctx.fillText(text, W * 0.5, y + 2);
    }
    ctx.restore();
  }

  function drawTopProgress(t) {
    ctx.fillStyle = 'rgba(19, 56, 206, 0.16)'; ctx.fillRect(0, 0, W, 7);
    ctx.fillStyle = ORANGE; ctx.fillRect(0, 0, W * clamp(t / TL.duration, 0, 1), 7);
  }

  function renderFrame(frame) {
    const f = clamp(Math.floor(frame), 0, TOTAL_FRAMES - 1);
    const t = f / FPS;
    ctx.setTransform(1, 0, 0, 1, 0, 0);
    ctx.globalAlpha = 1.0;
    ctx.globalCompositeOperation = 'source-over';

    let sc = TL.scenes[TL.scenes.length - 1];
    for (const s of TL.scenes) {
      if (t < s.end) { sc = s; break; }
    }

    if (sc.id === '01') renderAct01(t);
    else if (sc.id === '02') renderAct02(t, sc);
    else if (sc.id === '03') renderAct03(t, sc);
    else if (sc.id === '04') renderAct04(t, sc);
    else if (sc.id === '05') renderAct05(t, sc);
    else renderAct06(t, sc);

    drawSubtitle(t);
    drawTopProgress(t);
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
    f'<img id="asset_{k}" src="{v}" alt="{k}" />' for k, v in plates_b64.items()
)
HTML = (
    HTML_TEMPLATE
    .replace("__HIDDEN_IMGS__", hidden_imgs)
    .replace("__TL_JSON__", json.dumps(tl, ensure_ascii=False))
    .replace("__CUES_JSON__", json.dumps(cues, ensure_ascii=False))
)

out_html = os.path.join(BASE, "ai_brake_riso_4x5_60fps.html")
with open(out_html, "w", encoding="utf-8") as f:
    f.write(HTML)
print(f"Built {out_html} ({os.path.getsize(out_html) / 1024:.1f} KB, 1080x1350, {tl['total_frames']} frames / {tl['duration']}s)")
