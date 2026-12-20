#!/usr/bin/env python3
"""
AI 个人工作档案 — Continuity● UI-Driven Editorial Edition v4 (Palette #053 杏白红蓝 · BUCK × Vox 6:3:1).
Visual Language (Strict 3-Color Gallery Discipline from User's Catalog #053):
  - 60% Cream Apricot (#FDF0D5) light editorial ground + crisp #FFFBF2 elevated cards + #F3E0B8 recessed trays
  - 30% Deep Prussian Navy (#003049) structural ink, borders, and Deep Ocean Darkroom (#002235 / #003049 cards)
  - 10% Chili Vermilion (#D62828 / #F26A63 on darkroom / #FDE8E6 soft wash) single-accent motion focus
  - ZERO neon SaaS black-blue, ZERO black+yellow+green traffic lights, ZERO muddy brown, ZERO sterile gray!
"""
import base64
import json
import os

BASE = os.path.dirname(os.path.abspath(__file__))
ICON_DIR = os.path.expanduser("~/Downloads/snow-video/skills/snow-video/assets/icons")
IP_DIR = os.path.expanduser("~/Downloads/snow-video/skills/snow-video/assets/ip")

IP_LIST = [
    ("think",  "pose-think.png"),
    ("point",  "pose-point.png"),
    ("eureka", "pose-eureka.png"),
    ("shrug",  "pose-shrug.png"),
    ("cheer",  "pose-cheer.png"),
]

ICON_LIST = [
    ("claude", "Claude", "claude.svg"),
    ("chatgpt", "ChatGPT", "chatgpt.svg"),
    ("cursor", "Cursor", "cursor.svg"),
    ("antigravity", "Antigravity", "antigravity.png"),
    ("gemini", "Gemini", "gemini.svg"),
    ("deepseek", "DeepSeek", "deepseek.svg"),
    ("kimi", "Kimi", "kimi.svg"),
    ("trae", "Trae", "trae.svg"),
    ("manus", "Manus", "manus.svg"),
    ("windsurf", "Windsurf", "windsurf.svg"),
    ("github", "GitHub", "github.svg"),
    ("copilot", "Copilot", "copilot.svg"),
]


def load_icon_data_uri(fname, base_dir=ICON_DIR):
    p = os.path.join(base_dir, fname)
    with open(p, "rb") as f:
        b64 = base64.b64encode(f.read()).decode("ascii")
    mime = "image/svg+xml" if fname.endswith(".svg") else "image/png"
    return f"data:{mime};base64,{b64}"


HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<title>AI 个人工作档案 — Continuity● #053 杏白红蓝</title>
<style>
  * { margin: 0; padding: 0; box-sizing: border-box; }
  html, body { width: 1920px; height: 1080px; overflow: hidden; background: #FDF0D5; }
  canvas { display: block; width: 1920px; height: 1080px; }
</style>
</head>
<body>
<canvas id="c" width="1920" height="1080"></canvas>
<div style="display:none">
__ICON_IMGS__
__IP_IMGS__
</div>
<script>
const TL = __TIMELINE_JSON__;
const ICON_META = __ICON_META__;
const IP_KEYS = ['think', 'point', 'eureka', 'shrug', 'cheer'];
const W = 1920, H = 1080;
const canvas = document.getElementById('c');
const ctx = canvas.getContext('2d');

// Offscreen canvas for 5.1 Real-Time Liquid Glass Optical Lens
const glassSrc = document.createElement('canvas');
glassSrc.width = W;
glassSrc.height = H;
const gCtx = glassSrc.getContext('2d');

const ICONS = {};
ICON_META.forEach(m => { ICONS[m.id] = document.getElementById('ic_' + m.id); });
const IPS = {};
IP_KEYS.forEach(k => { IPS[k] = document.getElementById('ip_' + k); });

const FONT_ZH = '"PingFang SC", "Hiragino Sans GB", "Noto Sans CJK SC", -apple-system, sans-serif';
const FONT_EN = '"SF Pro Display", "Inter", -apple-system, BlinkMacSystemFont, sans-serif';
const FONT_MONO = '"SF Mono", "JetBrains Mono", "Menlo", monospace';

// --- Strict 6:3:1 Gallery Palette: #053 杏白红蓝 (米杏白 #FDF0D5 · 深海藏青 #003049 · 辣椒红 #D62828) ---
const PAL = {
  paper:       '#FDF0D5',  // 60% Cream Apricot editorial ground
  paperWarm:   '#F3E0B8',  // Recessed tray / subtle warm cream surface
  card:        '#FFFBF2',  // Crisp warm archival card
  ink:         '#003049',  // 30% Deep Prussian Navy primary ink
  inkBorder:   '#003049',  // Razor-sharp structural navy ink border
  inkMid:      '#2B536A',  // Secondary Prussian navy tonal step
  inkMuted:    '#385E73',  // Muted body ink
  inkFaint:    '#6A899B',  // Faint caption / divider ink
  inkMist:     '#A8BECA',  // Soft navy mist for low bars
  cream:       '#FDF0D5',  // Cream highlight ink on dark Prussian scenes
  creamCard:   '#FFFBF2',  // Bright warm white ink on dark scenes
  gold:        '#FDF0D5',  // Unified cream highlight inside dark ink pills (zero stray yellow!)
  copper:      '#D62828',  // 10% Chili Vermilion unified accent
  copperWash:  '#FDE8E6',
  emerald:     '#D62828',  // Strict 3-color discipline: unify action/hero highlight in Chili Red
  emeraldLt:   '#F26A63',  // Luminous coral-chili on Deep Prussian darkroom
  emeraldWash: '#FDE8E6',
  crimson:     '#D62828',  // Chili Vermilion
  crimsonLt:   '#F26A63',
  crimsonWash: '#FDE8E6',
  obsidian:    '#002235',  // Deep Prussian Navy Darkroom (NEVER dead black!)
  obsCard:     '#003049',  // Prussian Navy elevated dark card
  obsChrome:   '#001B2B',  // Deepest navy IDE titlebar
};

// --- Physics & Math ---
const clamp = (x, a, b) => Math.max(a, Math.min(b, x));
const lerp = (a, b, t) => a + (b - a) * t;
const smoothstep = (a, b, x) => {
  const t = clamp((x - a) / (b - a || 1e-6), 0, 1);
  return t * t * (3 - 2 * t);
};
const easeOutQuart = t => 1 - Math.pow(1 - clamp(t, 0, 1), 4);
const easeInOutCubic = t => {
  t = clamp(t, 0, 1);
  return t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;
};
function easeSpring(t, zeta = 0.68, omega = 10.5) {
  t = clamp(t, 0, 1);
  if (t <= 0) return 0;
  if (t >= 1) return 1;
  const wd = omega * Math.sqrt(Math.max(0.01, 1 - zeta * zeta));
  const val = 1 - Math.exp(-zeta * omega * t) * (Math.cos(wd * t) + (zeta * omega / wd) * Math.sin(wd * t));
  const endVal = 1 - Math.exp(-zeta * omega) * (Math.cos(wd) + (zeta * omega / wd) * Math.sin(wd));
  return val / (endVal || 1);
}

function rrect(c, x, y, w, h, r) {
  r = Math.max(0, Math.min(r, w / 2, h / 2));
  c.beginPath();
  c.moveTo(x + r, y);
  c.arcTo(x + w, y, x + w, y + h, r);
  c.arcTo(x + w, y + h, x, y + h, r);
  c.arcTo(x, y + h, x, y, r);
  c.arcTo(x, y, x + w, y, r);
  c.closePath();
}

// Crisp Editorial Ink-Bordered Card (Light: #FFFFFF + 1.8px #1C212B border + gentle shadow | Dark: #101217 + crisp bevel)
function drawElevatedCard(c, x, y, w, h, r, dark = false, accent = null, fillOverride = null) {
  c.save();
  c.shadowColor = dark ? 'rgba(0,12,22,0.62)' : 'rgba(0,48,73,0.08)';
  c.shadowBlur = dark ? 40 : 20;
  c.shadowOffsetY = dark ? 16 : 8;
  rrect(c, x, y, w, h, r);
  c.fillStyle = fillOverride || (dark ? PAL.obsCard : PAL.card);
  c.fill();
  c.restore();

  c.save();
  rrect(c, x, y, w, h, r);
  c.strokeStyle = accent || (dark ? 'rgba(253,240,213,0.22)' : PAL.inkBorder);
  c.lineWidth = dark ? 1.5 : 1.9;
  c.stroke();
  c.restore();
}

function drawPill(c, x, y, text, opts = {}) {
  const {
    font = `700 16px ${FONT_ZH}`,
    bg = PAL.ink,
    color = '#FFFFFF',
    border = null,
    padX = 18,
    h = 36,
    dot = null,
    center = false,
  } = opts;
  c.save();
  c.font = font;
  const tw = c.measureText(text).width;
  const dotW = dot ? 16 : 0;
  const w = tw + padX * 2 + dotW;
  const px = center ? x - w / 2 : x;
  rrect(c, px, y, w, h, h / 2);
  c.fillStyle = bg;
  c.fill();
  if (border) {
    c.strokeStyle = border;
    c.lineWidth = 1.5;
    c.stroke();
  }
  if (dot) {
    c.beginPath();
    c.arc(px + padX + 4, y + h / 2, 4.5, 0, Math.PI * 2);
    c.fillStyle = dot;
    c.fill();
  }
  c.fillStyle = color;
  c.textAlign = 'left';
  c.textBaseline = 'middle';
  c.fillText(text, px + padX + dotW, y + h / 2 + 0.5);
  c.restore();
  return w;
}

// Signature Dual-Badge Dark Pill (Exact SUOHA_AI img_5/img_6 Top Badge Aesthetic: Ink Pill + Amber-Gold Inner Tag!)
function drawEditorialHeaderPill(c, x, y, leftTxt, rightTxt, center = false) {
  c.save();
  c.font = `700 16px ${FONT_ZH}`;
  const lw = c.measureText(leftTxt).width;
  const rw = c.measureText(rightTxt).width;
  const innerW = rw + 24;
  const totalW = 22 + lw + 14 + innerW + 8;
  const px = center ? x - totalW / 2 : x;
  const h = 44;

  rrect(c, px, y, totalW, h, h / 2);
  c.fillStyle = PAL.ink; c.fill();

  c.fillStyle = PAL.cream;
  c.textAlign = 'left'; c.textBaseline = 'middle';
  c.fillText(leftTxt, px + 22, y + h / 2 + 0.5);

  const rx = px + 22 + lw + 14;
  rrect(c, rx, y + 6, innerW, h - 12, (h - 12) / 2);
  c.fillStyle = PAL.crimson; c.fill();
  c.fillStyle = PAL.creamCard;
  c.textAlign = 'center';
  c.fillText(rightTxt, rx + innerW / 2, y + h / 2 + 0.5);
  c.restore();
  return totalW;
}

function drawIconTile(c, iconId, cx, cy, sz, opts = {}) {
  const { dark = false, glow = null, label = null, labelAlpha = 0 } = opts;
  const x = cx - sz / 2, y = cy - sz / 2;
  const r = sz * 0.24;
  c.save();
  c.shadowColor = glow || (dark ? 'rgba(0,12,22,0.58)' : 'rgba(0,48,73,0.10)');
  c.shadowBlur = glow ? 22 : 12;
  c.shadowOffsetY = 5;
  rrect(c, x, y, sz, sz, r);
  c.fillStyle = dark ? PAL.obsChrome : PAL.card;
  c.fill();
  c.restore();

  c.save();
  rrect(c, x, y, sz, sz, r);
  c.strokeStyle = dark ? 'rgba(253,240,213,0.22)' : PAL.inkBorder;
  c.lineWidth = dark ? 1.4 : 1.7;
  c.stroke();
  const img = ICONS[iconId];
  if (img && img.complete && img.naturalWidth > 0) {
    const pad = sz * 0.20;
    const isz = sz - pad * 2;
    if (dark) {
      rrect(c, x + pad - 5, y + pad - 5, isz + 10, isz + 10, r * 0.55);
      c.fillStyle = PAL.creamCard;
      c.fill();
    }
    c.drawImage(img, x + pad, y + pad, isz, isz);
  }
  if (label && labelAlpha > 0.02) {
    c.globalAlpha = labelAlpha;
    drawPill(c, cx, y - 38, label, {
      bg: dark ? PAL.cream : PAL.ink,
      color: dark ? PAL.ink : PAL.creamCard,
      font: `700 13px ${FONT_EN}`,
      h: 28, padX: 14, center: true,
    });
  }
  c.restore();
}

function drawCursor(c, x, y, scale = 1.0, click = 0) {
  c.save();
  c.translate(x, y);
  const s = scale * (1 - 0.14 * click);
  c.scale(s, s);
  if (click > 0.05) {
    c.beginPath();
    c.arc(0, 0, 12 + click * 24, 0, Math.PI * 2);
    c.strokeStyle = `rgba(14, 124, 80, ${(1 - click) * 0.75})`;
    c.lineWidth = 2.6;
    c.stroke();
  }
  c.shadowColor = 'rgba(0,0,0,0.32)';
  c.shadowBlur = 10; c.shadowOffsetY = 4;
  c.beginPath();
  c.moveTo(0, 0);
  c.lineTo(0, 26);
  c.lineTo(6.8, 20.5);
  c.lineTo(12, 31);
  c.lineTo(16, 29);
  c.lineTo(10.8, 18.6);
  c.lineTo(19, 18.6);
  c.closePath();
  c.fillStyle = PAL.ink; c.fill();
  c.lineWidth = 2.0; c.strokeStyle = '#FFFFFF'; c.stroke();
  c.restore();
}

// Signature Chili Vermilion Archive Folder with Prussian Ink Outline (#053)
function drawFolderIcon(c, x, y, w, h, dark = false) {
  c.save();
  rrect(c, x, y, w * 0.44, h * 0.34, 9);
  c.fillStyle = '#A81C1C'; c.fill();
  c.strokeStyle = dark ? 'rgba(253,240,213,0.34)' : PAL.inkBorder; c.lineWidth = 1.8; c.stroke();

  // Crisp cream pages peeking inside
  rrect(c, x + w * 0.10, y + h * 0.06, w * 0.80, h * 0.34, 6);
  c.fillStyle = PAL.creamCard; c.fill();
  c.strokeStyle = PAL.inkBorder; c.lineWidth = 1.4; c.stroke();

  rrect(c, x, y + h * 0.22, w, h * 0.78, 14);
  const g = c.createLinearGradient(x, y + h * 0.22, x, y + h);
  g.addColorStop(0, '#E03B38');
  g.addColorStop(1, '#B81E1E');
  c.fillStyle = g; c.fill();
  c.strokeStyle = dark ? 'rgba(253,240,213,0.36)' : PAL.inkBorder; c.lineWidth = 2.0; c.stroke();

  // Crisp cream index label plate
  rrect(c, x + w * 0.16, y + h * 0.46, w * 0.68, h * 0.34, 6);
  c.fillStyle = PAL.creamCard; c.fill();
  c.fillStyle = PAL.ink;
  rrect(c, x + w * 0.24, y + h * 0.56, w * 0.46, 5, 2.5); c.fill();
  c.fillStyle = PAL.crimson;
  rrect(c, x + w * 0.24, y + h * 0.67, w * 0.30, 4.5, 2); c.fill();
  c.restore();
}

// --- Personal IP Sticker Character with 60fps Spring Physics, Breathing Bob & Speech Bubble ---
function drawIpSticker(c, pose, cx, bottomY, height, t, opts = {}) {
  const {
    enterP = 1,
    alpha = 1,
    flipX = false,
    bubble = null,
    bubbleBg = PAL.ink,
    bubbleColor = PAL.creamCard,
    bubbleBorder = null,
    bubbleOffsetX = 0,
    bubbleOffsetY = -14,
    phase = 0,
  } = opts;
  const img = IPS[pose];
  if (!img || !img.complete || img.naturalWidth === 0 || enterP <= 0.01 || alpha <= 0.01) return;

  const asp = img.naturalWidth / img.naturalHeight;
  const drawH = height;
  const drawW = drawH * asp;

  // Alive 60fps breathing bob + gentle pendulum sway + spring pop-in
  const bobY = Math.sin(t * 2.7 + phase) * 4.5;
  const swayRad = Math.sin(t * 1.9 + phase) * 0.026 + (1 - enterP) * (flipX ? 0.14 : -0.14);
  const sc = lerp(0.62, 1.0, enterP);
  const dropY = (1 - enterP) * 34;

  c.save();
  c.globalAlpha = clamp(alpha * clamp(enterP * 1.6, 0, 1), 0, 1);
  c.translate(cx, bottomY + bobY + dropY);
  c.rotate(swayRad);
  c.scale(flipX ? -sc : sc, sc);
  c.drawImage(img, -drawW / 2, -drawH, drawW, drawH);
  c.restore();

  if (bubble && enterP > 0.55) {
    const ba = clamp((enterP - 0.55) / 0.35, 0, 1) * alpha;
    const bx = cx + bubbleOffsetX;
    const by = bottomY - drawH + bobY + bubbleOffsetY - 36;
    c.save();
    c.globalAlpha = ba;
    drawPill(c, bx, by, bubble, {
      bg: bubbleBg,
      color: bubbleColor,
      border: bubbleBorder,
      font: `800 16px ${FONT_ZH}`,
      h: 36,
      padX: 16,
      center: true,
    });
    if (Math.abs(bubbleOffsetX) < 40) {
      c.beginPath();
      c.moveTo(bx - 7, by + 35);
      c.lineTo(bx + 7, by + 35);
      c.lineTo(bx, by + 44);
      c.closePath();
      c.fillStyle = bubbleBg;
      c.fill();
    }
    c.restore();
  }
}

// --- Backgrounds: #053 Cream Apricot (#FDF0D5) & Deep Prussian Navy Darkroom (#002235) ---
function drawLightStudioBg(c) {
  c.fillStyle = PAL.paper;
  c.fillRect(0, 0, W, H);
  // Subtle Prussian architectural dot grid
  c.fillStyle = 'rgba(0, 48, 73, 0.075)';
  for (let gx = 20; gx < W; gx += 32) {
    for (let gy = 20; gy < H; gy += 32) {
      c.fillRect(gx, gy, 1.4, 1.4);
    }
  }
}

function drawDarkTheaterBg(c, t, mood = 'crimson') {
  c.fillStyle = PAL.obsidian;
  c.fillRect(0, 0, W, H);
  const g1 = c.createRadialGradient(
    W * (0.5 + 0.04 * Math.sin(t * 0.4)), H * 0.44, 24, W * 0.5, H * 0.46, 780
  );
  if (mood === 'crimson') {
    g1.addColorStop(0, 'rgba(214, 40, 40, 0.28)');
    g1.addColorStop(0.55, 'rgba(253, 240, 213, 0.05)');
  } else {
    g1.addColorStop(0, 'rgba(0, 74, 112, 0.45)');
    g1.addColorStop(0.55, 'rgba(214, 40, 40, 0.08)');
  }
  g1.addColorStop(1, 'rgba(0, 34, 53, 0)');
  c.fillStyle = g1; c.fillRect(0, 0, W, H);

  // Subtle cream architectural blueprint grid on deep Prussian ocean
  c.strokeStyle = 'rgba(253, 240, 213, 0.045)'; c.lineWidth = 1;
  for (let gx = 0; gx < W; gx += 64) { c.beginPath(); c.moveTo(gx, 0); c.lineTo(gx, H); c.stroke(); }
  for (let gy = 0; gy < H; gy += 64) { c.beginPath(); c.moveTo(0, gy); c.lineTo(W, gy); c.stroke(); }
}

// --- Top Editorial Header Bar with 1.7 Elastic Shared Tab Capsule ---
function drawTopHeader(c, t, dark) {
  const barH = 82;
  c.save();
  const showBar = smoothstep(23.9, 24.8, t);
  c.fillStyle = dark ? 'rgba(0, 34, 53, 0.92)' : 'rgba(253, 240, 213, 0.95)';
  c.fillRect(0, 0, W, barH);
  c.fillStyle = dark ? 'rgba(253, 240, 213, 0.16)' : PAL.inkBorder;
  c.fillRect(0, barH - 1.5, W, 1.5);

  // Left crisp brand badge
  drawPill(c, 52, 23, '雪瑜AI · my-ai-profile/', {
    bg: dark ? PAL.obsCard : PAL.ink,
    color: PAL.creamCard,
    border: dark ? 'rgba(253,240,213,0.26)' : null,
    dot: PAL.crimson,
    font: `700 15px ${FONT_ZH}`, h: 36, padX: 16,
  });

  // Center 4-Chapter 1.7 Elastic Shared Tab Capsule
  if (showBar > 0.01) {
    c.save();
    c.globalAlpha = showBar;
    const chaps = TL.chapters;
    const tabW = 218;
    const trackW = tabW * chaps.length + 12;
    const trackX = (W - trackW) / 2;
    const trackY = 18, trackH = 46;

    rrect(c, trackX, trackY, trackW, trackH, 23);
    c.fillStyle = dark ? PAL.obsCard : PAL.card; c.fill();
    c.strokeStyle = dark ? 'rgba(253,240,213,0.22)' : PAL.inkBorder;
    c.lineWidth = 1.6; c.stroke();

    let actIdx = 0;
    for (let i = 0; i < chaps.length; i++) {
      if (t >= chaps[i].start) actIdx = i;
    }
    let smoothPos = actIdx;
    if (actIdx > 0) {
      const dt = t - chaps[actIdx].start;
      if (dt < 0.55) smoothPos = lerp(actIdx - 1, actIdx, easeSpring(dt / 0.55, 0.70, 10.8));
    }
    const pillX = trackX + 6 + smoothPos * tabW;
    const stretch = Math.abs(smoothPos - Math.round(smoothPos)) * 20;

    rrect(c, pillX - stretch * 0.5, trackY + 4, tabW + stretch, trackH - 8, 19);
    c.fillStyle = dark ? PAL.crimson : PAL.ink; c.fill();

    chaps.forEach((ch, idx) => {
      const cx = trackX + 6 + idx * tabW + tabW / 2;
      const isAct = (idx === actIdx);
      c.font = `${isAct ? 700 : 600} 15px ${FONT_ZH}`;
      c.fillStyle = isAct
        ? PAL.creamCard
        : (dark ? 'rgba(253,240,213,0.62)' : PAL.inkMuted);
      c.textAlign = 'center'; c.textBaseline = 'middle';
      c.fillText(`${ch.num} ${ch.label}`, cx, trackY + trackH / 2 + 0.5);
    });
    c.restore();
  }

  // Right timecode
  const mm = String(Math.floor(t / 60)).padStart(2, '0');
  const ss = String(Math.floor(t % 60)).padStart(2, '0');
  c.font = `700 15px ${FONT_MONO}`;
  c.fillStyle = dark ? 'rgba(253,240,213,0.74)' : PAL.ink;
  c.textAlign = 'right'; c.textBaseline = 'middle';
  c.fillText(`${mm}:${ss} / 01:50`, W - 54, barH / 2 + 1);

  // Crisp Emerald/Gold Progress Bar
  c.fillStyle = dark ? PAL.crimsonLt : PAL.emerald;
  c.fillRect(0, barH - 3, W * clamp(t / TL.total_dur, 0, 1), 3);
  c.restore();
}

// --- Bilingual Bottom Subtitles (Crisp Editorial Print Bar) ---
function drawSubtitles(c, t, dark) {
  let cap = null;
  for (const cp of TL.captions) {
    if (t >= cp.start - 0.12 && t <= cp.end + 0.25) { cap = cp; break; }
  }
  if (!cap) return;

  const alpha = Math.min(
    smoothstep(cap.start - 0.12, cap.start + 0.12, t),
    1 - smoothstep(cap.end + 0.05, cap.end + 0.25, t)
  );
  if (alpha <= 0.01) return;

  let zhText = cap.text;
  if (zhText.length > 27) {
    const parts = zhText.split(/(?<=[，。：、])/).filter(Boolean);
    if (parts.length >= 2) {
      let half1 = '', half2 = '';
      for (const p of parts) {
        if ((half1 + p).length <= zhText.length * 0.58 || half1.length === 0) half1 += p;
        else half2 += p;
      }
      const u = clamp((t - cap.start) / Math.max(0.2, cap.end - cap.start), 0, 1);
      zhText = (u < (half1.length / zhText.length) ? half1 : half2).replace(/[，。：、]$/, '');
    }
  } else {
    zhText = zhText.replace(/[，。：、]$/, '');
  }

  c.save();
  c.globalAlpha = alpha;
  c.font = `700 32px ${FONT_ZH}`;
  const zhW = c.measureText(zhText).width;
  c.font = `500 18px ${FONT_EN}`;
  const enW = c.measureText(cap.en).width;
  const pillW = Math.min(1700, Math.max(zhW, enW) + 86);
  const pillH = 100;
  const px = (W - pillW) / 2, py = 948;

  c.shadowColor = dark ? 'rgba(0,12,22,0.62)' : 'rgba(0,48,73,0.09)';
  c.shadowBlur = 18; c.shadowOffsetY = 6;
  rrect(c, px, py, pillW, pillH, 20);
  c.fillStyle = dark ? 'rgba(0, 48, 73, 0.94)' : PAL.card;
  c.fill();
  c.shadowColor = 'transparent';
  c.strokeStyle = dark ? 'rgba(253,240,213,0.26)' : PAL.inkBorder;
  c.lineWidth = dark ? 1.5 : 1.8; c.stroke();

  c.font = `700 32px ${FONT_ZH}`;
  c.textAlign = 'left'; c.textBaseline = 'middle';
  const hi = cap.highlight || '';
  const startX = (W - zhW) / 2;
  const zhY = py + 35;
  let spans = [{ text: zhText, hi: false }];
  if (hi && zhText.includes(hi)) {
    const parts = zhText.split(hi);
    spans = [];
    parts.forEach((p, i) => {
      if (p) spans.push({ text: p, hi: false });
      if (i < parts.length - 1) spans.push({ text: hi, hi: true });
    });
  }
  let curX = startX;
  for (const sp of spans) {
    const sw = c.measureText(sp.text).width;
    if (sp.hi) {
      rrect(c, curX - 5, zhY - 20, sw + 10, 40, 8);
      c.fillStyle = dark ? 'rgba(214,40,40,0.30)' : PAL.crimsonWash;
      c.fill();
      c.fillStyle = dark ? PAL.crimsonLt : PAL.crimson;
    } else {
      c.fillStyle = dark ? PAL.cream : PAL.ink;
    }
    c.fillText(sp.text, curX, zhY);
    curX += sw;
  }

  c.font = `500 17px ${FONT_EN}`;
  c.fillStyle = dark ? 'rgba(253,240,213,0.72)' : PAL.inkMuted;
  c.textAlign = 'center';
  c.fillText(cap.en, W / 2, py + 75);
  c.restore();
}

// --- 5.2 Fluted Glass Curtain Wipe (#053 Cream / Prussian / Chili prism) ---
function drawFlutedWipe(c, p) {
  const bandW = 520;
  const cx = lerp(-bandW, W + bandW, easeInOutCubic(p));
  const fluteW = 24;
  c.save();
  for (let x = cx - bandW / 2; x < cx + bandW / 2; x += fluteW) {
    if (x + fluteW < 0 || x > W) continue;
    const dn = Math.abs((x - cx) / (bandW / 2));
    const a = (1 - dn * dn) * 0.85;
    const g = c.createLinearGradient(x, 0, x + fluteW, 0);
    g.addColorStop(0.0, `rgba(253,240,213,${a * 0.55})`);
    g.addColorStop(0.35, `rgba(214,40,40,${a * 0.16})`);
    g.addColorStop(0.75, `rgba(0,48,73,${a * 0.68})`);
    g.addColorStop(1.0, `rgba(253,240,213,${a * 0.32})`);
    c.fillStyle = g;
    c.fillRect(x, 0, fluteW, H);
  }
  c.restore();
}

// ============================================================================
// CONTINUITY● 60FPS SCENES (CRISP EDITORIAL PRINT × PITCH-OBSIDIAN CLIMAX)
// ============================================================================

// --- ACT 0.1 (0.00–4.49s): Crisp Editorial Hero + 3.4 Gaussian Magnification Dock ---
function drawIntroB1(c, t) {
  const ent1 = easeSpring(clamp(t / 0.75, 0, 1), 0.74, 10.5);
  const ent2 = easeSpring(clamp((t - 0.18) / 0.78, 0, 1), 0.72, 10.2);

  c.save();
  drawEditorialHeaderPill(c, W / 2, 152 + (1 - ent1) * 18, '今天我们学', '跨模型通用工作流', true);

  c.textAlign = 'center'; c.textBaseline = 'top';
  c.font = `900 96px ${FONT_ZH}`;
  c.fillStyle = PAL.ink;
  c.fillText('AI 个人工作档案', W / 2, 232 + (1 - ent1) * 28);

  c.font = `500 28px ${FONT_ZH}`;
  c.fillStyle = PAL.inkMuted;
  c.fillText('不用背超长提示词，一个文件夹让所有 AI 工具一秒认出你', W / 2, 356 + (1 - ent2) * 20);

  // Crisp Ink-Bordered 3.4 Gaussian Magnification Dock carrying 12 REAL Official AI Icons
  const dockY = 634 + (1 - ent2) * 44;
  const spacing = 112;
  const n = ICON_META.length;
  const startX = W / 2 - ((n - 1) * spacing) / 2;
  const sweepU = easeInOutCubic(clamp((t - 0.55) / 3.4, 0, 1));
  const mouseX = lerp(startX - 40, startX + (n - 1) * spacing + 40, sweepU);
  const sigma = 148;

  const trayW = 1480, trayH = 122;
  drawElevatedCard(c, (W - trayW) / 2, dockY - 46, trayW, trayH, 32, false);

  let bestIdx = -1, bestG = 0;
  ICON_META.forEach((m, i) => {
    const d = (startX + i * spacing) - mouseX;
    const g = Math.exp(-(d * d) / (2 * sigma * sigma));
    if (g > bestG) { bestG = g; bestIdx = i; }
  });

  ICON_META.forEach((m, i) => {
    const bx = startX + i * spacing;
    const d = bx - mouseX;
    const g = Math.exp(-(d * d) / (2 * sigma * sigma));
    const scale = 1.0 + 0.68 * g;
    const sz = 74 * scale;
    const liftY = g * 50;
    const ix = bx + Math.sign(d) * Math.min(Math.abs(d), 22) * g * 0.22;
    const iy = dockY + 14 - liftY;
    drawIconTile(c, m.id, ix, iy, sz, {
      dark: false,
      label: (i === bestIdx && bestG > 0.78) ? m.label : null,
      labelAlpha: clamp((bestG - 0.78) / 0.18, 0, 1),
    });
  });

  drawCursor(c, mouseX, dockY + 34, 1.08, 0);

  // Personal IP peeking cheerfully on the right of Hero Title, pointing right at it!
  const ipEnt = easeSpring(clamp((t - 0.32) / 0.72, 0, 1), 0.66, 10.5);
  drawIpSticker(c, 'point', 1585, 452, 232, t, {
    enterP: ipEnt,
    bubble: '一招搞定!',
    bubbleBg: PAL.crimson,
    bubbleColor: PAL.creamCard,
    phase: 0.4,
  });
  c.restore();
}

// --- ACT 0.2 (4.49–11.37s): Amber-Gold Folder Hero + Crisp Elastic Wires + Ink Dynamic Island ---
function drawIntroB2(c, t) {
  const lt = t - 4.486;
  const ent = easeSpring(clamp(lt / 0.75, 0, 1), 0.70, 10.2);

  c.save();
  // Top 2.1 Auto-Height Dynamic Island
  const islP = easeSpring(clamp((lt - 0.65) / 0.65, 0, 1), 0.65, 10.5);
  const iw = lerp(180, 540, islP), ih = lerp(48, 64, islP);
  rrect(c, (W - iw) / 2, 122, iw, ih, ih / 2);
  c.fillStyle = PAL.ink; c.fill();

  c.save();
  rrect(c, (W - iw) / 2, 122, iw, ih, ih / 2); c.clip();
  const islA = smoothstep(0.90, 1.25, lt);
  c.globalAlpha = islA;
  c.beginPath(); c.arc((W - iw) / 2 + 34, 122 + ih / 2, 7, 0, Math.PI * 2);
  c.fillStyle = PAL.emeraldLt; c.fill();
  c.font = `700 20px ${FONT_ZH}`; c.fillStyle = '#FFFFFF';
  c.textAlign = 'left'; c.textBaseline = 'middle';
  c.fillText('my-ai-profile/  ·  跨电脑跨模型一秒进入状态', (W - iw) / 2 + 54, 122 + ih / 2 + 1);
  c.restore();

  const cx = W / 2, cy = 492 + (1 - ent) * 34;
  const fw = 456, fh = 292;
  const wireP = easeSpring(clamp((lt - 0.35) / 0.85, 0, 1), 0.72, 9.5);
  const nodes = [
    { side: -1, x: 264, y: 360, title: '公司电脑 · MacBook', sub: 'Claude · Cursor', icon: 'claude', col: PAL.emerald },
    { side: -1, x: 264, y: 618, title: '桌面端工作站', sub: 'ChatGPT · Antigravity', icon: 'antigravity', col: PAL.copper },
    { side: 1, x: 1656, y: 360, title: '家用电脑 · Desktop', sub: 'Gemini · DeepSeek', icon: 'gemini', col: PAL.emerald },
    { side: 1, x: 1656, y: 618, title: '任何新 AI 工具', sub: '打开即同步上下文', icon: 'cursor', col: PAL.ink },
  ];

  nodes.forEach((nd, i) => {
    const p0x = cx + nd.side * (fw / 2);
    const p0y = cy + (i % 2 === 0 ? -44 : 44);
    const p3x = nd.side === -1 ? nd.x + 170 : nd.x - 170;
    const p3y = nd.y;
    const dx = Math.abs(p3x - p0x) * 0.52;

    c.save();
    c.globalAlpha = wireP;
    c.strokeStyle = 'rgba(20, 25, 35, 0.24)'; c.lineWidth = 2.6;
    c.beginPath(); c.moveTo(p0x, p0y);
    c.bezierCurveTo(p0x + nd.side * dx, p0y, p3x - nd.side * dx, p3y, p3x, p3y);
    c.stroke();

    const pu = (t * 0.72 + i * 0.25) % 1;
    const inv = 1 - pu;
    const px = inv*inv*inv*p0x + 3*inv*inv*pu*(p0x+nd.side*dx) + 3*inv*pu*pu*(p3x-nd.side*dx) + pu*pu*pu*p3x;
    const py = inv*inv*inv*p0y + 3*inv*inv*pu*p0y + 3*inv*pu*pu*p3y + pu*pu*pu*p3y;
    c.beginPath(); c.arc(px, py, 6.2, 0, Math.PI * 2);
    c.fillStyle = nd.col; c.fill();
    c.restore();

    const ne = easeSpring(clamp((lt - 0.25 - i * 0.08) / 0.7, 0, 1), 0.72, 10);
    const nw = 340, nh = 114;
    const nx = nd.x - nw / 2, ny = nd.y - nh / 2 + (1 - ne) * 24;
    drawElevatedCard(c, nx, ny, nw, nh, 20, false);
    drawIconTile(c, nd.icon, nx + 54, ny + nh / 2, 66, { dark: false });
    c.font = `700 20px ${FONT_ZH}`; c.fillStyle = PAL.ink;
    c.textAlign = 'left'; c.textBaseline = 'top';
    c.fillText(nd.title, nx + 104, ny + 28);
    c.font = `500 15px ${FONT_EN}`; c.fillStyle = PAL.inkMuted;
    c.fillText(nd.sub, nx + 104, ny + 62);
  });

  drawElevatedCard(c, cx - fw / 2, cy - fh / 2, fw, fh, 26, false);
  drawFolderIcon(c, cx - 56, cy - 104, 112, 92, false);
  c.font = `800 32px ${FONT_MONO}`; c.fillStyle = PAL.ink;
  c.textAlign = 'center'; c.textBaseline = 'top';
  c.fillText('my-ai-profile/', cx, cy + 16);
  drawPill(c, cx, cy + 72, '3 份纯文本 Markdown · 永不绑死平台', {
    bg: PAL.emeraldWash, color: PAL.emerald, border: 'rgba(14,124,80,0.32)',
    font: `700 16px ${FONT_ZH}`, h: 36, padX: 20, center: true,
  });
  c.restore();
}

// --- ACT 0.3 (11.37–17.41s): 1.5 Zero-Redraw Chart Expand (Crisp Editorial Emerald & Amber Bars!) ---
function drawIntroB3(c, t) {
  const lt = t - 11.369;
  const exp = easeSpring(clamp((lt - 0.55) / 1.05, 0, 1), 0.70, 9.6);

  c.save();
  c.textAlign = 'center'; c.textBaseline = 'top';
  c.font = `900 56px ${FONT_ZH}`; c.fillStyle = PAL.ink;
  c.fillText('一件小事，收益很长久', W / 2, 132);
  c.font = `500 22px ${FONT_ZH}`; c.fillStyle = PAL.inkMuted;
  c.fillText('花 3 分钟建一次，后面几年持续省下大量重复返工', W / 2, 208);

  const bw = lerp(520, 1320, exp);
  const bh = lerp(196, 560, exp);
  const bx = (W - bw) / 2;
  const by = 280 + (580 - bh) / 2;
  drawElevatedCard(c, bx, by, bw, bh, lerp(22, 26, exp), false);

  c.textAlign = 'left';
  drawPill(c, bx + 34, by + 28, '投入仅 3 分钟 · 长期复利回报', {
    bg: PAL.copperWash, color: PAL.copper, border: 'rgba(180,83,9,0.28)',
    font: `700 16px ${FONT_ZH}`, h: 36, padX: 18,
  });
  const hrNum = Math.round(lerp(3, 128, easeOutQuart(clamp((lt - 0.6) / 1.8, 0, 1))));
  c.font = `800 ${Math.round(lerp(30, 42, exp))}px ${FONT_EN}`;
  c.fillStyle = PAL.emerald; c.textAlign = 'right';
  c.fillText(`+${hrNum}h 省下时间`, bx + bw - 36, by + 24);
  c.textAlign = 'left';

  const gridA = clamp((exp - 0.45) / 0.45, 0, 1);
  if (gridA > 0.02) {
    c.save(); c.globalAlpha = gridA;
    for (let g = 0; g < 4; g++) {
      const gy = by + 135 + g * 88;
      c.strokeStyle = 'rgba(20,25,35,0.08)'; c.lineWidth = 1.2;
      c.beginPath(); c.moveTo(bx + 48, gy); c.lineTo(bx + bw - 48, gy); c.stroke();
    }
    c.restore();
  }

  const months = ['M1','M2','M3','M4','M5','M6','M7','M8','M9','M10','M11','M12'];
  const vals = [0.14, 0.21, 0.29, 0.37, 0.46, 0.55, 0.64, 0.72, 0.80, 0.87, 0.94, 1.00];
  const areaX = bx + 54, areaW = bw - 108;
  const barBottom = by + bh - lerp(30, 68, exp);
  const maxH = lerp(66, 338, exp);

  vals.forEach((v, i) => {
    const slotW = areaW / 12;
    const wBar = slotW * 0.60;
    const xBar = areaX + i * slotW + (slotW - wBar) / 2;
    const hBar = v * maxH;
    rrect(c, xBar, barBottom - hBar, wBar, hBar, lerp(5, 10, exp));
    c.fillStyle = i === 11 ? PAL.crimson : (i === 0 ? PAL.crimson : (i >= 8 ? PAL.ink : (i >= 4 ? PAL.inkMid : PAL.inkMist)));
    c.fill();
    c.strokeStyle = PAL.inkBorder; c.lineWidth = 1.2; c.stroke();

    if (gridA > 0.04) {
      c.save(); c.globalAlpha = gridA;
      c.font = `700 14px ${FONT_MONO}`; c.fillStyle = PAL.inkMuted; c.textAlign = 'center';
      c.fillText(months[i], xBar + wBar / 2, barBottom + 18);
      if (i === 0) {
        c.fillStyle = PAL.copper; c.font = `700 13px ${FONT_ZH}`;
        c.fillText('建档3分', xBar + wBar / 2, barBottom - hBar - 24);
      } else if (i === 11) {
        c.fillStyle = PAL.emerald; c.font = `800 14px ${FONT_ZH}`;
        c.fillText('越用越懂你', xBar + wBar / 2, barBottom - hBar - 26);
      }
      c.restore();
    }
  });

  // Snow IP cheering beside the rising +128h Chili-Red climax bar!
  const ipCheer = easeSpring(clamp((lt - 1.15) / 0.70, 0, 1), 0.64, 10.8);
  drawIpSticker(c, 'cheer', 1768, 856, 242, t, {
    enterP: ipCheer,
    bubble: '3分钟换省心',
    bubbleBg: PAL.ink,
    bubbleColor: PAL.cream,
    phase: 1.2,
  });
  c.restore();
}

// --- ACT 0.4 (17.41–25.58s): 3 Editorial Agenda Cards -> FLIP-Fly UP into Top 1.7 Elastic Chapter Bar! ---
function drawIntroB4(c, t) {
  const lt = t - 17.407;
  const dockP = easeSpring(clamp((t - 23.65) / 1.15, 0, 1), 0.74, 9.8);
  const titleA = clamp(1 - (t - 23.5) / 0.45, 0, 1);

  c.save();
  if (titleA > 0.01) {
    c.save(); c.globalAlpha = titleA;
    c.textAlign = 'center'; c.textBaseline = 'top';
    c.font = `900 58px ${FONT_ZH}`; c.fillStyle = PAL.ink;
    c.fillText('两分钟 · 带你看清三个问题', W / 2, 162);
    c.font = `500 22px ${FONT_ZH}`; c.fillStyle = PAL.inkMuted;
    c.fillText('从失忆病根到落地搭建，一步到位', W / 2, 240);
    // Snow IP thinking beside the 3-question agenda header (fades cleanly as cards dock!)
    const ipThink = easeSpring(clamp((lt - 0.25) / 0.65, 0, 1), 0.68, 10.2);
    drawIpSticker(c, 'think', 1525, 314, 178, t, {
      enterP: ipThink,
      alpha: titleA,
      bubble: '三个问题?',
      bubbleBg: PAL.ink,
      bubbleColor: PAL.cream,
      bubbleOffsetX: 118,
      bubbleOffsetY: 72,
      phase: 2.1,
    });
    c.restore();
  }

  const items = [
    { num: 'STEP 01 · 失忆痛点', title: '为什么对话总失忆？', sub1: '换个工具或开新窗口，', sub2: '调教半天的默契瞬间清零', col: PAL.ink, wash: PAL.paperWarm, out: '产物：看清上下文断层病根' },
    { num: 'STEP 02 · 结构反转', title: '三层档案差在哪？', sub1: '拆成按需翻阅的活页结构，', sub2: '告别大段失焦的提示词', col: PAL.ink, wash: PAL.paperWarm, out: '产物：按需读取的 3 层架构' },
    { num: 'STEP 03 · 极速落地', title: '怎么三步搭起来？', sub1: '3 份纯文本 Markdown，', sub2: '从 500 字砍到 12 字引用', col: PAL.crimson, wash: PAL.crimsonWash, out: '产物：可长期复用的本地档案' },
  ];

  const tabW = 218;
  const trackX = (W - (tabW * 4 + 12)) / 2;

  items.forEach((it, idx) => {
    const ent = easeSpring(clamp((lt - idx * 0.48) / 0.72, 0, 1), 0.72, 10.5);
    const sx = 148 + idx * 556, sy = 334 + (1 - ent) * 40;
    const sw = 516, sh = 428;
    const dx = trackX + 6 + idx * tabW, dy = 22, dw = tabW, dh = 38;

    const x = lerp(sx, dx, dockP);
    const y = lerp(sy, dy, dockP);
    const w = lerp(sw, dw, dockP);
    const h = lerp(sh, dh, dockP);
    const r = lerp(24, 19, dockP);
    const cardA = clamp(1 - (dockP - 0.65) / 0.35, 0, 1);
    if (cardA <= 0.01) return;

    c.save();
    c.globalAlpha = clamp(lt / 0.3, 0, 1) * cardA;
    drawElevatedCard(c, x, y, w, h, r, false);
    const bodyA = clamp(1 - dockP / 0.32, 0, 1);
    if (bodyA > 0.02) {
      c.globalAlpha *= bodyA;
      drawPill(c, x + 32, y + 34, it.num, {
        bg: it.col, color: '#FFFFFF', font: `800 15px ${FONT_ZH}`, h: 36, padX: 18,
      });

      c.textAlign = 'left'; c.textBaseline = 'top';
      c.font = `800 34px ${FONT_ZH}`; c.fillStyle = PAL.ink;
      c.fillText(it.title, x + 32, y + 108);
      c.font = `500 20px ${FONT_ZH}`; c.fillStyle = PAL.inkMuted;
      c.fillText(it.sub1, x + 32, y + 174);
      c.fillText(it.sub2, x + 32, y + 210);

      // Signature bottom output capsule (exact SUOHA_AI img_6 card footer style!)
      rrect(c, x + 32, y + 334, w - 64, 58, 14);
      c.fillStyle = it.wash; c.fill();
      c.strokeStyle = PAL.inkBorder; c.lineWidth = 1.4; c.stroke();
      c.font = `700 17px ${FONT_ZH}`; c.fillStyle = PAL.ink;
      c.textAlign = 'center'; c.textBaseline = 'middle';
      c.fillText(it.out, x + w / 2, y + 363);
    }
    c.restore();
  });
  c.restore();
}

// --- ACT 1 (25.58–39.26s): Crisp Editorial Chat Workspace -> Magnetic Click -> Crimson RESET! ---
function drawCh1Reset(c, t) {
  const lt = t - 25.575;
  const ent = easeSpring(clamp(lt / 0.72, 0, 1), 0.74, 10.5);

  const isReset = t >= 33.55;
  const resetAge = Math.max(0, t - 33.55);
  const shakeX = isReset && resetAge < 0.35 ? Math.sin(resetAge * 58) * Math.exp(-resetAge * 12) * 14 : 0;

  c.save();
  const wx = 180 + shakeX, wy = 134 + (1 - ent) * 28, ww = 1560, wh = 754;
  drawElevatedCard(c, wx, wy, ww, wh, 24, false, isReset ? PAL.crimson : PAL.inkBorder);

  // Crisp Chrome Header
  rrect(c, wx, wy, ww, 66, 24);
  c.fillStyle = PAL.paperWarm; c.fill();
  c.fillRect(wx, wy + 40, ww, 26);
  c.fillStyle = PAL.inkBorder; c.fillRect(wx, wy + 65, ww, 1.6);
  [PAL.inkFaint, PAL.inkFaint, PAL.inkFaint].forEach((col, i) => {
    c.beginPath(); c.arc(wx + 32 + i * 22, wy + 33, 6.0, 0, Math.PI * 2); c.fillStyle = col; c.fill();
  });
  c.font = `700 18px ${FONT_ZH}`; c.fillStyle = PAL.ink;
  c.textAlign = 'left'; c.textBaseline = 'middle';
  c.fillText(isReset ? 'AI 对话窗口 · 全新会话 #02' : 'AI 对话窗口 · 调教了一个月的会话 #01', wx + 114, wy + 33);

  const btnX = wx + ww - 270, btnY = wy + 13, btnW = 242, btnH = 40;
  const curMove = smoothstep(32.15, 33.30, t);
  const curX = lerp(wx + ww * 0.45, btnX + btnW * 0.55, curMove);
  const curY = lerp(wy + 460, btnY + btnH * 0.55, curMove);
  const clickPulse = (t >= 33.32 && t <= 33.68) ? Math.sin(((t - 33.32) / 0.36) * Math.PI) : 0;

  let pullX = 0, pullY = 0;
  const dBtn = Math.hypot(curX - (btnX + btnW / 2), curY - (btnY + btnH / 2));
  if (t >= 32.1 && dBtn < 160) {
    const f = (1 - dBtn / 160) * 0.16;
    pullX = (curX - (btnX + btnW / 2)) * f;
    pullY = (curY - (btnY + btnH / 2)) * f;
  }
  c.save();
  c.translate(btnX + btnW / 2 + pullX, btnY + btnH / 2 + pullY);
  const bs = 1 - 0.06 * clickPulse;
  c.scale(bs, bs);
  rrect(c, -btnW / 2, -btnH / 2, btnW, btnH, 12);
  c.fillStyle = isReset ? PAL.crimson : PAL.ink; c.fill();
  c.font = `700 15px ${FONT_ZH}`; c.fillStyle = '#FFFFFF';
  c.textAlign = 'center'; c.textBaseline = 'middle';
  c.fillText('+ 切换工具 / 新开窗口', 0, 1);
  c.restore();

  const ctxLevel = isReset
    ? lerp(0.96, 0.0, easeOutQuart(clamp(resetAge / 0.45, 0, 1)))
    : lerp(0.18, 0.96, smoothstep(26.0, 31.8, t));

  c.font = `700 15px ${FONT_ZH}`; c.fillStyle = isReset ? PAL.crimson : PAL.ink;
  c.textAlign = 'left'; c.textBaseline = 'top';
  c.fillText(`当前窗口默契度：${Math.round(ctxLevel * 100)}%`, wx + 44, wy + 92);
  rrect(c, wx + 256, wy + 96, ww - 300, 14, 7);
  c.fillStyle = PAL.paperWarm; c.fill();
  c.strokeStyle = PAL.inkBorder; c.lineWidth = 1.2; c.stroke();
  rrect(c, wx + 256, wy + 96, (ww - 300) * ctxLevel, 14, 7);
  c.fillStyle = isReset ? PAL.crimson : PAL.ink; c.fill();

  const chatA = isReset ? clamp(1 - resetAge / 0.25, 0, 1) : 1;
  if (chatA > 0.02) {
    c.save(); c.globalAlpha = chatA;
    const msgs = [
      { at: 26.1, who: 'user', text: '记住：我是独立开发者，写文章要短平快、讲人话，别写教科书腔。' },
      { at: 27.6, who: 'ai',   text: '好的！已记住你的独立开发者风格与短平快节奏。' },
      { at: 28.9, who: 'user', text: '代码规范：严禁随意改动数据结构，禁用「赋能 / 抓手 / 闭环」等空话。' },
      { at: 30.3, who: 'ai',   text: '收到！所有输出会严格遵循结论先行、零套话原则。' },
      { at: 31.4, who: 'user', text: '还有配色要高对比克制，不要荧光蓝塑料感，每次先给最直接的方案。' },
    ];
    msgs.forEach((m, i) => {
      const mp = easeSpring(clamp((t - m.at) / 0.55, 0, 1), 0.76, 10.5);
      if (mp <= 0.01) return;
      const my = wy + 152 + i * 104 + (1 - mp) * 24;
      const isU = m.who === 'user';
      const mw = isU ? 960 : 760;
      const mx = isU ? wx + ww - mw - 54 : wx + 54;
      c.save(); c.globalAlpha *= clamp((t - m.at) / 0.22, 0, 1);
      rrect(c, mx, my, mw, 78, 18);
      c.fillStyle = isU ? PAL.ink : PAL.paperWarm; c.fill();
      c.strokeStyle = isU ? PAL.ink : 'rgba(0,48,73,0.22)';
      c.lineWidth = 1.5; c.stroke();
      c.font = `${isU ? 700 : 500} 21px ${FONT_ZH}`;
      c.fillStyle = isU ? PAL.creamCard : PAL.ink;
      c.textAlign = 'left'; c.textBaseline = 'middle';
      c.fillText(m.text, mx + 28, my + 39);
      c.restore();
    });
    c.restore();
  }

  if (isReset) {
    const ra = smoothstep(0.28, 0.65, resetAge);
    const islP = easeSpring(clamp((resetAge - 0.08) / 0.55, 0, 1), 0.62, 10.5);
    c.save(); c.globalAlpha = ra;
    const ex = wx + (ww - 740) / 2, ey = wy + 306;
    drawElevatedCard(c, ex, ey, 740, 294, 24, false, PAL.crimson, PAL.crimsonWash);
    drawPill(c, wx + ww / 2, ey + 34, 'CONTEXT RESET · 0%', {
      bg: PAL.crimson, color: '#FFFFFF', font: `800 16px ${FONT_MONO}`, h: 36, padX: 20, center: true,
    });
    c.font = `900 54px ${FONT_ZH}`; c.fillStyle = PAL.crimson;
    c.textAlign = 'center'; c.textBaseline = 'top';
    c.fillText('默契直接一键归零', wx + ww / 2, ey + 96);
    c.font = `600 22px ${FONT_ZH}`; c.fillStyle = PAL.ink;
    c.fillText('前面调教半天的偏好与禁忌，新窗口一句都不记得', wx + ww / 2, ey + 178);
    c.restore();

    const iw = lerp(180, 540, islP), ih = lerp(46, 60, islP);
    rrect(c, (W - iw) / 2, wy + 150, iw, ih, ih / 2);
    c.fillStyle = PAL.ink; c.fill();
    c.strokeStyle = PAL.crimson; c.lineWidth = 2; c.stroke();
    if (islP > 0.55) {
      c.save(); c.globalAlpha = clamp((islP - 0.55) / 0.35, 0, 1);
      c.font = `700 19px ${FONT_ZH}`; c.fillStyle = '#FFFFFF';
      c.textAlign = 'center'; c.textBaseline = 'middle';
      c.fillText('⚠ 检测到切换工具 · 历史上下文已清空', W / 2, wy + 150 + ih / 2 + 1);
      c.restore();
    }
  }

  if (t >= 32.0) drawCursor(c, curX, curY, 1.12, clickPulse);

  // Personal IP reacting live to Chat Reset! (point -> LIVE SPRING SWAP to shrug on click!)
  if (isReset) {
    const shEnt = easeSpring(clamp((resetAge - 0.12) / 0.55, 0, 1), 0.60, 11.2);
    drawIpSticker(c, 'shrug', 1812, 886, 178, t, {
      enterP: shEnt,
      bubble: '又失忆了…',
      bubbleBg: PAL.crimson,
      bubbleColor: PAL.creamCard,
      phase: 3.1,
    });
  } else {
    const ptEnt = easeSpring(clamp((lt - 0.35) / 0.65, 0, 1), 0.70, 10.2);
    drawIpSticker(c, 'point', 1812, 886, 176, t, {
      enterP: ptEnt,
      bubble: '调教得很顺',
      bubbleBg: PAL.ink,
      bubbleColor: PAL.cream,
      phase: 3.1,
    });
  }
  c.restore();
}

// --- ACT 1.2 (39.26–45.04s, PITCH-OBSIDIAN CRIMSON CLIMAX): 5.1 Live Liquid Glass Lens! ---
function drawCh1SpotDark(c, t) {
  const lt = t - 39.261;
  gCtx.clearRect(0, 0, W, H);
  drawDarkTheaterBg(gCtx, t, 'crimson');

  // Dramatic Chili-Vermilion climax spotlight on Deep Prussian Navy (#053)
  const b1 = gCtx.createRadialGradient(W * 0.50, 466, 30, W * 0.50, 466, 460);
  b1.addColorStop(0, 'rgba(214, 40, 40, 0.34)');
  b1.addColorStop(0.6, 'rgba(214, 40, 40, 0.09)');
  b1.addColorStop(1, 'rgba(0, 34, 53, 0)');
  gCtx.fillStyle = b1; gCtx.fillRect(0, 0, W, H);

  drawPill(gCtx, W / 2, 266, 'ROOT CAUSE · 真正的病根', {
    bg: PAL.crimson, color: PAL.creamCard,
    font: `800 16px ${FONT_MONO}`, h: 38, padX: 24, center: true,
  });

  gCtx.font = `900 96px ${FONT_ZH}`;
  gCtx.fillStyle = PAL.cream;
  gCtx.textAlign = 'center'; gCtx.textBaseline = 'middle';
  gCtx.fillText('经验全锁在别人的对话框里', W / 2, 466);

  gCtx.font = `500 32px ${FONT_ZH}`;
  gCtx.fillStyle = 'rgba(253,240,213,0.80)';
  gCtx.fillText('问题从来不在提示词不够长，而在你的记忆没有脱离聊天框', W / 2, 606);

  const lockTags = ['ChatGPT 历史锁死', 'Claude 窗口隔离', '换新工具从零开始'];
  lockTags.forEach((tg, i) => {
    drawPill(gCtx, W / 2 - 330 + i * 330, 696, tg, {
      bg: PAL.obsCard, color: PAL.cream, border: 'rgba(214,40,40,0.55)',
      font: `600 17px ${FONT_ZH}`, h: 42, padX: 22, center: true,
    });
  });

  c.drawImage(glassSrc, 0, 0);

  // LIVE 5.1 CRYSTAL LIQUID GLASS PILL LENS (Cream & Chili optical edge sheen)
  const sweep = easeInOutCubic(clamp((lt - 0.35) / 4.4, 0, 1));
  const lx = lerp(520, 1380, sweep);
  const ly = 466 + 14 * Math.sin(t * 2.1);
  const lw = 430, lh = 196, lr = 98;

  c.save();
  c.shadowColor = 'rgba(0,12,22,0.72)'; c.shadowBlur = 42; c.shadowOffsetY = 24;
  rrect(c, lx - lw / 2, ly - lh / 2, lw, lh, lr);
  c.fillStyle = 'rgba(253,240,213,0.04)'; c.fill();
  c.restore();

  c.save();
  rrect(c, lx - lw / 2, ly - lh / 2, lw, lh, lr);
  c.clip();
  const mag = 1.25;
  c.drawImage(
    glassSrc,
    lx - lw / (2 * mag), ly - lh / (2 * mag), lw / mag, lh / mag,
    lx - lw / 2, ly - lh / 2, lw, lh
  );
  c.save();
  c.globalAlpha = 0.14;
  c.globalCompositeOperation = 'screen';
  c.drawImage(
    glassSrc,
    lx - lw / (2 * 1.28) - 3, ly - lh / (2 * 1.28), lw / 1.28, lh / 1.28,
    lx - lw / 2, ly - lh / 2, lw, lh
  );
  c.restore();

  const lg = c.createLinearGradient(lx - lw / 2, ly - lh / 2, lx + lw / 2, ly + lh / 2);
  lg.addColorStop(0.0, 'rgba(253,240,213,0.28)');
  lg.addColorStop(0.32, 'rgba(214,40,40,0.10)');
  lg.addColorStop(0.75, 'rgba(253,240,213,0.03)');
  lg.addColorStop(1.0, 'rgba(253,240,213,0.24)');
  c.fillStyle = lg;
  c.fillRect(lx - lw / 2, ly - lh / 2, lw, lh);

  rrect(c, lx - lw / 2 + 4, ly - lh / 2 + 4, lw - 8, lh - 8, lr - 4);
  c.strokeStyle = 'rgba(214,40,40,0.52)'; c.lineWidth = 4; c.stroke();
  rrect(c, lx - lw / 2 + 7, ly - lh / 2 + 7, lw - 14, lh - 14, lr - 7);
  c.strokeStyle = 'rgba(253,240,213,0.44)'; c.lineWidth = 3; c.stroke();
  c.restore();

  rrect(c, lx - lw / 2, ly - lh / 2, lw, lh, lr);
  c.strokeStyle = 'rgba(253,240,213,0.92)'; c.lineWidth = 2.4; c.stroke();
}

// --- ACT 2.1 & 2.2 (45.04–59.47s): 8.1 Dieter Rams Physical Toggle -> 1.2 FLIP 1-to-3 Split! ---
function drawCh2ToggleSplit(c, t) {
  const flipP = easeSpring(clamp((t - 52.35) / 0.72, 0, 1), 0.62, 10.8);
  const splitP = easeSpring(clamp((t - 52.50) / 0.85, 0, 1), 0.70, 9.8);

  c.save();
  const bx = (W - 780) / 2, by = 118, bw = 780, bh = 124;
  drawElevatedCard(c, bx, by, bw, bh, 24, false);

  c.font = `800 22px ${FONT_ZH}`;
  c.fillStyle = flipP < 0.5 ? PAL.crimson : PAL.inkFaint;
  c.textAlign = 'right'; c.textBaseline = 'middle';
  c.fillText('一大段超长提示词', W / 2 - 128, by + bh / 2);

  c.fillStyle = flipP >= 0.5 ? PAL.emerald : PAL.inkFaint;
  c.textAlign = 'left';
  c.fillText('三层活页文件夹', W / 2 + 128, by + bh / 2);

  const slW = 192, slH = 66, slX = W / 2 - slW / 2, slY = by + (bh - slH) / 2;
  rrect(c, slX, slY, slW, slH, 16);
  c.fillStyle = PAL.ink; c.fill();
  const thW = 84, thH = 54;
  const thX = slX + 6 + flipP * (slW - thW - 12), thY = slY + 6;
  rrect(c, thX, thY, thW, thH, 12);
  c.fillStyle = '#FFFFFF'; c.fill();
  rrect(c, thX + thW / 2 - 2, thY + 15, 4, 24, 2);
  c.fillStyle = PAL.inkMuted; c.fill();

  c.beginPath(); c.arc(W / 2 + 114, by + bh / 2, 5.5, 0, Math.PI * 2);
  c.fillStyle = flipP > 0.5 ? PAL.emerald : '#CBD5E1'; c.fill();

  if (t >= 51.2 && t <= 53.6) {
    const cm = smoothstep(51.2, 52.25, t);
    const curX = lerp(W / 2 - 220, thX + thW / 2, cm);
    const curY = lerp(by + 210, thY + thH / 2, cm);
    const cl = (t >= 52.20 && t <= 52.55) ? Math.sin(((t - 52.20) / 0.35) * Math.PI) : 0;
    const ca = 1 - smoothstep(53.0, 53.6, t);
    c.save(); c.globalAlpha = ca;
    drawCursor(c, curX, curY, 1.12, cl);
    c.restore();
  }

  const oldA = clamp(1 - splitP / 0.35, 0, 1);
  const newA = clamp((splitP - 0.45) / 0.48, 0, 1);

  if (splitP < 0.02) {
    const mx = 360, my = 290, mw = 1200, mh = 580;
    drawElevatedCard(c, mx, my, mw, mh, 24, false, PAL.crimson);
    drawPill(c, mx + 34, my + 28, '⚠ 一句塞满规则的超长提示词（500+ 字）', {
      bg: PAL.crimson, color: '#FFFFFF', font: `700 17px ${FONT_ZH}`, h: 36, padX: 20,
    });
    const wallLines = [
      '你是一个资深技术博主，面向开发者和职场人，说话口语聊天感，多用短句，禁止使用「赋能、抓手、闭环、综上所述」',
      '每次写方案先给核心结论再展开原因，不要写废话铺垫，不要使用黑蓝塑料感渐变当默认背景，底部字幕必须保留安全区，',
      '还有我平时写代码用 TypeScript 和 Python，记住上次你帮我改排版时字体太小了下次别犯，另外如果我换了话题记得',
      '保持专业但不要端着，输出优先给可直接复制的模板，千万别编造没有核对过的数据和年份，总结控制在三点以内……',
    ];
    c.font = `500 21px ${FONT_ZH}`; c.fillStyle = PAL.ink;
    c.textAlign = 'left'; c.textBaseline = 'top';
    wallLines.forEach((ln, i) => {
      rrect(c, mx + 34, my + 98 + i * 74, mw - 68, 56, 12);
      c.fillStyle = i % 2 === 0 ? PAL.crimsonWash : PAL.paperWarm; c.fill();
      c.fillStyle = PAL.ink;
      c.fillText(ln, mx + 52, my + 114 + i * 74);
    });
    const attP = smoothstep(46.0, 50.8, t);
    rrect(c, mx + 34, my + 422, mw - 68, 114, 16);
    c.fillStyle = PAL.crimsonWash; c.fill();
    c.strokeStyle = PAL.crimson; c.lineWidth = 1.5; c.stroke();
    c.font = `800 22px ${FONT_ZH}`; c.fillStyle = PAL.crimson;
    c.fillText('模型注意力衰减曲线 · 信息越堆越糊，根本抓不住重点', mx + 62, my + 446);
    rrect(c, mx + 62, my + 492, mw - 124, 18, 9);
    c.fillStyle = '#FFFFFF'; c.fill();
    rrect(c, mx + 62, my + 492, (mw - 124) * lerp(0.85, 0.22, attP), 18, 9);
    c.fillStyle = PAL.crimson; c.fill();

    // Snow IP shrugging helplessly beside the chaotic 500-word prompt wall!
    const shWall = easeSpring(clamp((t - 45.45) / 0.65, 0, 1), 0.66, 10.5);
    drawIpSticker(c, 'shrug', 1732, 796, 236, t, {
      enterP: shWall,
      bubble: '太乱抓不住!',
      bubbleBg: PAL.crimson,
      bubbleColor: PAL.creamCard,
      phase: 4.2,
    });
  } else {
    const cards = [
      {
        file: '01_identity.md', zh: '第一层 · 身份卡', badgeBg: PAL.ink, col: PAL.ink, wash: PAL.paperWarm,
        bullets: ['你是谁：角色定位与专业背景', '给谁看：目标读者与阅读场景', '怎么说：语气、节奏与口头禅'],
      },
      {
        file: '02_rules.md', zh: '第二层 · 规则表', badgeBg: PAL.ink, col: PAL.ink, wash: PAL.paperWarm,
        bullets: ['结构红线：直接先给结论', '格式铁律：短句 + 要点分明', '绝对禁用：赋能 / 抓手 / 套话'],
      },
      {
        file: '03_memory.md', zh: '第三层 · 避坑录', badgeBg: PAL.crimson, col: PAL.crimson, wash: PAL.crimsonWash,
        bullets: ['动态追加：每次返工记一行', '长期进化：同一坑绝不踩两次', '按需读取：模型只翻当前所需'],
      },
    ];
    cards.forEach((cd, i) => {
      const dstX = 112 + i * 578, dstY = 300, dstW = 540, dstH = 568;
      const srcX = 360 + i * 400, srcY = 290, srcW = 400, srcH = 580;
      const cx = lerp(srcX, dstX, splitP);
      const cy = lerp(srcY, dstY, splitP);
      const cw = lerp(srcW, dstW, splitP);
      const ch = lerp(srcH, dstH, splitP);

      drawElevatedCard(c, cx, cy, cw, ch, 24, false);
      if (oldA > 0.02) {
        c.save(); c.globalAlpha = oldA;
        c.fillStyle = PAL.paperWarm;
        for (let k = 0; k < 5; k++) { rrect(c, cx + 28, cy + 84 + k * 66, cw - 56, 26, 8); c.fill(); }
        c.restore();
      }
      if (newA > 0.02) {
        c.save(); c.globalAlpha = newA;
        drawPill(c, cx + 32, cy + 32, cd.file, {
          bg: cd.badgeBg, color: '#FFFFFF', font: `800 17px ${FONT_MONO}`, h: 38, padX: 18,
        });
        c.textAlign = 'left'; c.textBaseline = 'top';
        c.font = `900 34px ${FONT_ZH}`; c.fillStyle = PAL.ink;
        c.fillText(cd.zh, cx + 32, cy + 98 + (1 - newA) * 12);

        c.fillStyle = 'rgba(20,25,35,0.12)';
        c.fillRect(cx + 32, cy + 162, cw - 64, 1.5);

        cd.bullets.forEach((b, bi) => {
          const by2 = cy + 196 + bi * 106;
          rrect(c, cx + 32, by2, cw - 64, 82, 14);
          c.fillStyle = cd.wash; c.fill();
          c.strokeStyle = 'rgba(20,25,35,0.14)'; c.lineWidth = 1.2; c.stroke();
          c.beginPath(); c.arc(cx + 56, by2 + 41, 6, 0, Math.PI * 2);
          c.fillStyle = cd.col; c.fill();
          c.font = `600 20px ${FONT_ZH}`; c.fillStyle = PAL.ink;
          c.textAlign = 'left'; c.textBaseline = 'middle';
          c.fillText(b, cx + 78, by2 + 41);
        });
        c.restore();
      }
    });

    // Live Eureka pop-in right beside the flipped Braun switch once 1-to-3 split completes!
    const euEnt = easeSpring(clamp((t - 52.85) / 0.65, 0, 1), 0.62, 10.8);
    drawIpSticker(c, 'eureka', 1520, 286, 174, t, {
      enterP: euEnt,
      bubble: '💡 拆成三层!',
      bubbleBg: PAL.ink,
      bubbleColor: PAL.cream,
      bubbleOffsetX: 126,
      bubbleOffsetY: 66,
      phase: 4.9,
    });
  }
  c.restore();
}

// --- ACT 2.3 (59.47–66.46s, PITCH OBSIDIAN × EMERALD/GOLD): 8-Agent Hub + Real Official Icons ---
function drawCh2HubDark(c, t) {
  const lt = t - 59.474;
  const ent = easeSpring(clamp(lt / 0.85, 0, 1), 0.72, 9.8);

  c.save();
  const cx = W / 2, cy = 496;
  const hubW = 420, hubH = 264;

  const agents = [
    { side: -1, row: 0, id: 'claude',      label: 'Claude',      col: PAL.gold },
    { side: -1, row: 1, id: 'chatgpt',     label: 'ChatGPT',     col: PAL.emeraldLt },
    { side: -1, row: 2, id: 'antigravity', label: 'Antigravity', col: PAL.gold },
    { side: -1, row: 3, id: 'cursor',      label: 'Cursor',      col: PAL.emeraldLt },
    { side:  1, row: 0, id: 'gemini',      label: 'Gemini',      col: PAL.gold },
    { side:  1, row: 1, id: 'deepseek',    label: 'DeepSeek',    col: PAL.emeraldLt },
    { side:  1, row: 2, id: 'kimi',        label: 'Kimi',        col: PAL.gold },
    { side:  1, row: 3, id: 'windsurf',    label: 'Windsurf',    col: PAL.emeraldLt },
  ];

  [210, 360].forEach(rad => {
    c.beginPath(); c.arc(cx, cy, rad, 0, Math.PI * 2);
    c.strokeStyle = 'rgba(255,255,255,0.06)'; c.lineWidth = 1.4;
    c.setLineDash([6, 8]); c.stroke(); c.setLineDash([]);
  });

  agents.forEach((ag, i) => {
    const ae = easeSpring(clamp((lt - 0.12 - (i % 4) * 0.08) / 0.75, 0, 1), 0.72, 10.2);
    const ax = ag.side === -1 ? 268 : 1652;
    const ay = 204 + ag.row * 194 + (1 - ae) * 26;
    const nw = 324, nh = 122;

    const p0x = cx + ag.side * (hubW / 2);
    const p0y = cy + (ag.row - 1.5) * 44;
    const p3x = ag.side === -1 ? ax + nw / 2 : ax - nw / 2;
    const p3y = ay;
    const dx = Math.abs(p3x - p0x) * 0.56;

    c.save();
    c.globalAlpha = ae;
    const wg = c.createLinearGradient(p0x, p0y, p3x, p3y);
    wg.addColorStop(0, PAL.gold); wg.addColorStop(1, ag.col);
    c.strokeStyle = wg; c.lineWidth = 2.8;
    c.beginPath(); c.moveTo(p0x, p0y);
    c.bezierCurveTo(p0x + ag.side * dx, p0y, p3x - ag.side * dx, p3y, p3x, p3y);
    c.stroke();

    const pu = (t * 0.85 + i * 0.17) % 1;
    const inv = 1 - pu;
    const px = inv*inv*inv*p0x + 3*inv*inv*pu*(p0x+ag.side*dx) + 3*inv*pu*pu*(p3x-ag.side*dx) + pu*pu*pu*p3x;
    const py = inv*inv*inv*p0y + 3*inv*inv*pu*p0y + 3*inv*pu*pu*p3y + pu*pu*pu*p3y;
    c.shadowColor = ag.col; c.shadowBlur = 14;
    c.beginPath(); c.arc(px, py, 5.8, 0, Math.PI * 2);
    c.fillStyle = '#FFFFFF'; c.fill();
    c.restore();

    drawElevatedCard(c, ax - nw / 2, ay - nh / 2, nw, nh, 20, true, 'rgba(253,240,213,0.22)');
    drawIconTile(c, ag.id, ax - nw / 2 + 56, ay, 70, { dark: true });
    c.font = `700 22px ${FONT_EN}`; c.fillStyle = PAL.cream;
    c.textAlign = 'left'; c.textBaseline = 'top';
    c.fillText(ag.label, ax - nw / 2 + 108, ay - 30);
    c.font = `700 14px ${FONT_ZH}`; c.fillStyle = PAL.crimsonLt;
    c.fillText('✓ 精准认出你', ax - nw / 2 + 108, ay + 6);
  });

  c.save();
  c.shadowColor = 'rgba(214,40,40,0.32)'; c.shadowBlur = 46;
  drawElevatedCard(c, cx - hubW / 2, cy - hubH / 2 + (1 - ent) * 24, hubW, hubH, 26, true, PAL.cream);
  c.restore();
  drawFolderIcon(c, cx - 50, cy - 94 + (1 - ent) * 24, 100, 82, true);
  c.font = `800 30px ${FONT_MONO}`; c.fillStyle = PAL.cream;
  c.textAlign = 'center'; c.textBaseline = 'top';
  c.fillText('my-ai-profile/', cx, cy + 16 + (1 - ent) * 24);
  drawPill(c, cx, cy + 68 + (1 - ent) * 24, '本地同一份目录 · 跨平台实时同步', {
    bg: PAL.cream, color: PAL.ink, font: `800 15px ${FONT_ZH}`, h: 34, padX: 18, center: true,
  });
  c.restore();
}

// --- ACT 3.1–3.3 (66.46–88.30s, PITCH-OBSIDIAN EDITORIAL IDE): 1.7 Elastic Tabs + 9.4 Diff + Live Append ---
function drawCh3Editor(c, t) {
  const lt = t - 66.457;
  const ent = easeSpring(clamp(lt / 0.65, 0, 1), 0.74, 10.5);

  let tabIdx = 0, tabLocalT = t - 66.457;
  if (t >= 81.51) { tabIdx = 2; tabLocalT = t - 81.51; }
  else if (t >= 74.437) { tabIdx = 1; tabLocalT = t - 74.437; }

  let smoothTab = tabIdx;
  if (tabIdx > 0 && tabLocalT < 0.50) {
    smoothTab = lerp(tabIdx - 1, tabIdx, easeSpring(tabLocalT / 0.50, 0.68, 11.2));
  }

  c.save();
  const wx = 120, wy = 126 + (1 - ent) * 26, ww = 1680, wh = 768;
  drawElevatedCard(c, wx, wy, ww, wh, 24, true, 'rgba(253,240,213,0.24)');

  rrect(c, wx, wy, ww, 68, 24);
  c.fillStyle = PAL.obsChrome; c.fill();
  c.fillRect(wx, wy + 40, ww, 28);
  c.fillStyle = 'rgba(253,240,213,0.14)'; c.fillRect(wx, wy + 67, ww, 1);
  ['rgba(253,240,213,0.34)', 'rgba(253,240,213,0.34)', 'rgba(253,240,213,0.34)'].forEach((col, i) => {
    c.beginPath(); c.arc(wx + 32 + i * 20, wy + 34, 5.5, 0, Math.PI * 2); c.fillStyle = col; c.fill();
  });

  const tabs = [
    { file: '01_identity.md', col: PAL.cream },
    { file: '02_rules.md',    col: PAL.crimsonLt },
    { file: '03_memory.md',   col: PAL.crimsonLt },
  ];
  const tabW = 266, tabStartX = wx + 116;
  const activeX = tabStartX + smoothTab * tabW;
  const tabStretch = Math.abs(smoothTab - Math.round(smoothTab)) * 18;
  rrect(c, activeX - tabStretch * 0.5, wy + 12, tabW - 10 + tabStretch, 44, 14);
  c.fillStyle = 'rgba(253,240,213,0.10)'; c.fill();
  c.strokeStyle = tabs[tabIdx].col; c.lineWidth = 1.8; c.stroke();

  tabs.forEach((tb, i) => {
    const tx = tabStartX + i * tabW;
    const isAct = (i === tabIdx);
    c.beginPath(); c.arc(tx + 24, wy + 34, 5, 0, Math.PI * 2);
    c.fillStyle = isAct ? tb.col : 'rgba(253,240,213,0.28)'; c.fill();
    c.font = `${isAct ? 700 : 500} 17px ${FONT_MONO}`;
    c.fillStyle = isAct ? PAL.creamCard : 'rgba(253,240,213,0.52)';
    c.textAlign = 'left'; c.textBaseline = 'middle';
    c.fillText(tb.file, tx + 40, wy + 34);
  });

  const metaRight = [
    '01_identity.md · 只定人设与说话语气',
    '02_rules.md · 把最烦的禁忌写死',
    '03_memory.md · 每次返工末尾追加 1 行',
  ][tabIdx];
  drawPill(c, wx + ww - 384, wy + 17, metaRight, {
    bg: 'rgba(253,240,213,0.08)', color: tabs[tabIdx].col, border: 'rgba(253,240,213,0.20)',
    font: `700 14px ${FONT_ZH}`, h: 34, padX: 18,
  });

  const sbW = 290;
  c.fillStyle = 'rgba(0,22,36,0.38)';
  c.fillRect(wx, wy + 68, sbW, wh - 68);
  c.fillStyle = 'rgba(253,240,213,0.12)';
  c.fillRect(wx + sbW, wy + 68, 1, wh - 68);

  c.font = `700 14px ${FONT_MONO}`; c.fillStyle = 'rgba(253,240,213,0.52)';
  c.textAlign = 'left'; c.textBaseline = 'top';
  c.fillText('EXPLORER', wx + 28, wy + 96);
  c.font = `700 18px ${FONT_MONO}`; c.fillStyle = PAL.crimsonLt;
  c.fillText('▾ my-ai-profile/', wx + 28, wy + 136);

  tabs.forEach((tb, i) => {
    const fy = wy + 186 + i * 56;
    if (i === tabIdx) {
      rrect(c, wx + 18, fy - 8, sbW - 36, 44, 10);
      c.fillStyle = 'rgba(253,240,213,0.11)'; c.fill();
    }
    c.font = `${i === tabIdx ? 700 : 500} 17px ${FONT_MONO}`;
    c.fillStyle = i === tabIdx ? PAL.creamCard : 'rgba(253,240,213,0.52)';
    c.fillText(`  ${tb.file}`, wx + 32, fy + 4);
  });

  // Living Snow IP Companion tucked cleanly inside the open lower-left IDE Explorer sidebar!
  let idePose = 'point', ideBub = '先定好人设', ideBubBg = PAL.cream, ideBubCol = PAL.ink, ideSwapT = tabLocalT;
  if (tabIdx === 1) {
    if (tabLocalT > 4.4) {
      idePose = 'cheer'; ideBub = '规则锁死 ✓'; ideBubBg = PAL.crimson; ideBubCol = PAL.creamCard; ideSwapT = tabLocalT - 4.4;
    } else {
      idePose = 'think'; ideBub = '把禁忌写死'; ideBubBg = PAL.cream; ideBubCol = PAL.ink;
    }
  } else if (tabIdx === 2) {
    idePose = 'eureka'; ideBub = '💡 越用越懂你'; ideBubBg = PAL.crimson; ideBubCol = PAL.creamCard;
  }
  const ideIpEnt = easeSpring(clamp(ideSwapT / 0.52, 0, 1), 0.64, 10.8);
  drawIpSticker(c, idePose, wx + sbW / 2, wy + wh - 46, 212, t, {
    enterP: ideIpEnt,
    flipX: true,  // flipped so his pointing finger aims RIGHT at the live editor code!
    bubble: ideBub,
    bubbleBg: ideBubBg,
    bubbleColor: ideBubCol,
    phase: 5.5 + tabIdx,
  });

  const ex = wx + sbW + 56, ey = wy + 108, ew = ww - sbW - 112;
  const contentA = smoothstep(0.08, 0.34, tabLocalT);
  c.save(); c.globalAlpha = contentA;

  if (tabIdx === 0) {
    c.font = `800 32px ${FONT_ZH}`; c.fillStyle = PAL.cream;
    c.fillText('# 01 身份卡 · Identity', ex, ey);
    const rows = [
      { at: 0.4, k: '角色定位：', v: 'AI 与效率工具硬核科普创作者 / 独立开发者' },
      { at: 1.5, k: '目标读者：', v: '想用 AI 真正提效的开发者与职场实干派' },
      { at: 2.6, k: '说话语气：', v: '口语聊天感，多用短句，克制专业，拒绝端着' },
      { at: 3.7, k: '默认输出：', v: '优先给可复制落地的步骤与真实案例，不讲空道理' },
    ];
    rows.forEach((r, i) => {
      const rp = easeSpring(clamp((tabLocalT - r.at) / 0.55, 0, 1), 0.78, 10.5);
      if (rp <= 0.01) return;
      const ry = ey + 82 + i * 108 + (1 - rp) * 18;
      rrect(c, ex, ry, ew, 84, 14);
      c.fillStyle = 'rgba(253,240,213,0.08)'; c.fill();
      c.strokeStyle = 'rgba(253,240,213,0.26)'; c.lineWidth = 1.3; c.stroke();
      c.font = `700 22px ${FONT_ZH}`; c.fillStyle = PAL.crimsonLt;
      c.fillText(`-  ${r.k}`, ex + 26, ry + 28);
      c.font = `500 22px ${FONT_ZH}`; c.fillStyle = PAL.creamCard;
      c.fillText(r.v, ex + 168, ry + 28);
    });
  } else if (tabIdx === 1) {
    c.font = `800 32px ${FONT_ZH}`; c.fillStyle = PAL.cream;
    c.fillText('# 02 规则表 · Hard Rules', ex, ey);

    const diffLines = [
      { kind: 'del', text: '-  写长段背景铺垫，频繁使用「赋能 / 抓手 / 闭环 / 综上所述」' },
      { kind: 'del', text: '-  没核实就编造统计数字，堆砌廉价模板套话' },
      { kind: 'add', at: 0.6, text: '+  结构红线：直接先给最终结论，再分点展开底层逻辑' },
      { kind: 'add', at: 1.7, text: '+  绝对禁用词：赋能、抓手、闭环、颠覆、综上所述、不可否认' },
      { kind: 'add', at: 2.8, text: '+  事实底线：绝不虚构数据或年份，不确定的信息明确标出' },
      { kind: 'add', at: 3.9, text: '+  视觉留白：长图与速查卡保持充足呼吸感，手机小屏一眼能读' },
    ];
    let curY = ey + 78;
    const collapseDel = smoothstep(4.2, 5.1, tabLocalT);
    diffLines.forEach(dl => {
      const rh = 72;
      if (dl.kind === 'del') {
        if (collapseDel > 0.98) return;
        const hh = rh * (1 - collapseDel);
        c.save(); c.globalAlpha *= (1 - collapseDel);
        rrect(c, ex, curY, ew, hh - 10, 12);
        c.fillStyle = 'rgba(214,40,40,0.24)'; c.fill();
        c.fillStyle = PAL.crimson; c.fillRect(ex, curY, 5, hh - 10);
        c.font = `500 20px ${FONT_ZH}`; c.fillStyle = '#F9B3B0';
        c.fillText(dl.text, ex + 24, curY + 20);
        c.restore();
        curY += hh;
      } else {
        const p = clamp((tabLocalT - dl.at) / 0.75, 0, 1);
        if (p <= 0.01) return;
        const chCount = Math.floor(dl.text.length * p);
        rrect(c, ex, curY, ew, rh - 10, 12);
        c.fillStyle = 'rgba(253,240,213,0.11)'; c.fill();
        c.fillStyle = PAL.cream; c.fillRect(ex, curY, 5, rh - 10);
        c.font = `600 21px ${FONT_ZH}`; c.fillStyle = PAL.creamCard;
        c.fillText(dl.text.slice(0, chCount), ex + 24, curY + 20);
        curY += rh;
      }
    });
    if (tabLocalT > 4.4) {
      drawPill(c, ex + ew - 210, wy + wh - 86, '✓ Rules Locked ⌘⏎', {
        bg: PAL.cream, color: PAL.ink, font: `800 15px ${FONT_MONO}`, h: 38, padX: 20,
      });
    }
  } else {
    c.font = `800 32px ${FONT_ZH}`; c.fillStyle = PAL.cream;
    c.fillText('# 03 避坑录 · Living Memory', ex, ey);
    const oldLogs = [
      { date: '[11.28]', text: '拒绝模糊低对比与荧光蓝塑料感，保持高反差三色精排版结构。' },
      { date: '[11.30]', text: '底部双语字幕下方必须留足安全区，避免和播放器进度条打架。' },
      { date: '[12.01]', text: '代码示例禁止省略 import 和关键常量，直接给完整可运行版本。' },
    ];
    oldLogs.forEach((lg, i) => {
      const ly2 = ey + 84 + i * 92;
      rrect(c, ex, ly2, ew, 72, 12);
      c.fillStyle = 'rgba(253,240,213,0.06)'; c.fill();
      c.font = `700 19px ${FONT_MONO}`; c.fillStyle = 'rgba(253,240,213,0.62)';
      c.fillText(lg.date, ex + 24, ly2 + 24);
      c.font = `500 20px ${FONT_ZH}`; c.fillStyle = PAL.cream;
      c.fillText(lg.text, ex + 132, ly2 + 23);
    });

    const appP = clamp((tabLocalT - 1.35) / 1.85, 0, 1);
    if (appP > 0.01) {
      const lyNew = ey + 84 + 3 * 92 + 12;
      const newText = '每次改完顺手在末尾追加 1 行教训：先给结论，再写细节，绝不重复踩坑！';
      const typed = newText.slice(0, Math.floor(newText.length * appP));
      c.save();
      c.shadowColor = 'rgba(214,40,40,0.34)'; c.shadowBlur = 24;
      rrect(c, ex, lyNew, ew, 94, 14);
      c.fillStyle = 'rgba(214,40,40,0.18)'; c.fill();
      c.strokeStyle = PAL.crimsonLt; c.lineWidth = 2; c.stroke();
      c.restore();

      c.font = `700 20px ${FONT_MONO}`; c.fillStyle = PAL.crimsonLt;
      c.fillText('+ [12.03]', ex + 24, lyNew + 34);
      c.font = `700 22px ${FONT_ZH}`; c.fillStyle = PAL.creamCard;
      c.fillText(typed, ex + 154, lyNew + 33);
      if (Math.floor(t * 3) % 2 === 0 || appP < 1) {
        const tw = c.measureText(typed).width;
        c.fillStyle = PAL.crimsonLt; c.fillRect(ex + 158 + tw, lyNew + 32, 11, 28);
      }
      drawPill(c, ex + ew - 252, lyNew - 20, '✦ LIVE APPEND · 越用越聪明', {
        bg: PAL.crimson, color: PAL.creamCard, font: `800 14px ${FONT_ZH}`, h: 32, padX: 16,
      });
    }
  }
  c.restore();
  c.restore();
}

// --- ACT 3.4 (88.30–95.17s, CRISP EDITORIAL IVORY): Tactile Ceramic Split-Flap (500 -> 012) ---
function drawCh3Odometer(c, t) {
  const lt = t - 88.30;
  const rollP = easeOutQuart(clamp((lt - 0.55) / 2.2, 0, 1));
  const curWords = Math.round(lerp(500, 12, rollP));
  const digits = String(curWords).padStart(3, '0');

  c.save();
  const cx = 180, cy = 134, cw = 1560, ch = 398;
  drawElevatedCard(c, cx, cy, cw, ch, 26, false);

  c.font = `800 22px ${FONT_ZH}`; c.fillStyle = PAL.ink;
  c.textAlign = 'left'; c.textBaseline = 'top';
  c.fillText('每次新开对话 · 背景上下文输入对比', cx + 46, cy + 36);

  const savedA = smoothstep(2.4, 3.0, lt);
  if (savedA > 0.02) {
    c.save(); c.globalAlpha = savedA;
    drawPill(c, cx + cw - 294, cy + 30, '✓ 省下 97.6% 重复打字', {
      bg: PAL.emerald, color: '#FFFFFF', font: `800 17px ${FONT_ZH}`, h: 40, padX: 20,
    });
    c.restore();
  }

  // Crisp Light-Ivory Editorial Recessed Mechanical Tray with Sharp Ink Border!
  const ox = cx + 88, oy = cy + 106, ow = cw - 176, oh = 232;
  rrect(c, ox, oy, ow, oh, 20);
  c.fillStyle = PAL.paperWarm; c.fill();
  c.strokeStyle = PAL.inkBorder; c.lineWidth = 1.8; c.stroke();

  drawPill(c, ox + 46, oy + oh / 2 - 26, rollP > 0.85 ? 'TARGET · 精简后' : 'BEFORE · 传统贴法', {
    bg: rollP > 0.85 ? PAL.emerald : PAL.ink,
    color: '#FFFFFF',
    font: `800 18px ${FONT_ZH}`, h: 52, padX: 24,
  });

  // 3 Crisp Warm-Cream Mechanical Split-Flap Tiles with Prussian Ink Border + Hinge Pins
  for (let d = 0; d < 3; d++) {
    const dx = ox + 356 + d * 150, dy = oy + 28, dw = 128, dh = 176;
    c.save();
    c.shadowColor = 'rgba(0,48,73,0.14)'; c.shadowBlur = 12; c.shadowOffsetY = 6;
    rrect(c, dx, dy, dw, dh, 16);
    c.fillStyle = PAL.card; c.fill();
    c.restore();

    rrect(c, dx, dy, dw, dh, 16);
    c.strokeStyle = PAL.inkBorder; c.lineWidth = 2.0; c.stroke();

    // Mechanical split midline + hinge pins
    c.fillStyle = 'rgba(0,48,73,0.18)'; c.fillRect(dx + 6, dy + dh / 2 - 1, dw - 12, 2);
    c.fillStyle = PAL.ink;
    rrect(c, dx + 2, dy + dh / 2 - 10, 6, 20, 3); c.fill();
    rrect(c, dx + dw - 8, dy + dh / 2 - 10, 6, 20, 3); c.fill();

    c.font = `900 106px ${FONT_MONO}`;
    c.fillStyle = rollP > 0.85 ? PAL.emerald : PAL.ink;
    c.textAlign = 'center'; c.textBaseline = 'middle';
    c.fillText(digits[d], dx + dw / 2, dy + dh / 2 + 4);
  }

  c.font = `900 42px ${FONT_ZH}`; c.fillStyle = PAL.ink;
  c.textAlign = 'left'; c.textBaseline = 'middle';
  c.fillText('字 / 每次开新窗', ox + 846, oy + oh / 2);

  // BOTTOM: Crisp Input Bar with Ink + Amber-Gold `@my-ai-profile/` Chip
  const ix = 180, iy = 564, iw = 1560, ih = 308;
  drawElevatedCard(c, ix, iy, iw, ih, 24, false);
  c.font = `700 18px ${FONT_ZH}`; c.fillStyle = PAL.emerald;
  c.textAlign = 'left'; c.textBaseline = 'top';
  c.fillText('现在新开任意 AI 对话，只需要输入一行：', ix + 46, iy + 36);

  rrect(c, ix + 46, iy + 92, iw - 92, 116, 20);
  c.fillStyle = PAL.paperWarm; c.fill();
  c.strokeStyle = PAL.inkBorder; c.lineWidth = 2.0; c.stroke();

  c.font = `800 32px ${FONT_ZH}`; c.fillStyle = PAL.ink;
  c.textAlign = 'left'; c.textBaseline = 'middle';
  c.fillText('请先读取', ix + 80, iy + 150);

  const chipP = easeSpring(clamp((lt - 1.6) / 0.65, 0, 1), 0.66, 10.5);
  c.save();
  c.translate(ix + 240, iy + 150);
  c.scale(0.85 + 0.15 * chipP, 0.85 + 0.15 * chipP);
  drawPill(c, 0, -30, '@my-ai-profile/', {
    bg: PAL.ink, color: PAL.gold, font: `800 30px ${FONT_MONO}`, h: 60, padX: 28,
  });
  c.restore();

  const okA = smoothstep(2.6, 3.2, lt);
  if (okA > 0.02) {
    c.save(); c.globalAlpha = okA;
    drawPill(c, ix + iw - 426, iy + 124, '✓ 3 份档案已加载 · 12ms', {
      bg: PAL.emeraldWash, color: PAL.emerald, border: PAL.emerald,
      font: `700 19px ${FONT_ZH}`, h: 52, padX: 24,
    });
    c.restore();
  }

  c.font = `500 18px ${FONT_ZH}`; c.fillStyle = PAL.inkMuted;
  c.fillText('身份卡 + 规则表 + 避坑录同步生效，换任何模型、开任何新窗口都能一秒接上状态', ix + 46, iy + 240);

  // Personal IP reacting live as 500 rolls down to 012! (think -> LIVE SWAP to cheer!)
  if (rollP > 0.85) {
    const chEnt = easeSpring(clamp((lt - 2.35) / 0.55, 0, 1), 0.60, 11.0);
    drawIpSticker(c, 'cheer', 1824, 526, 176, t, {
      enterP: chEnt,
      bubble: '省 97.6%!',
      bubbleBg: PAL.crimson,
      bubbleColor: PAL.creamCard,
      phase: 6.4,
    });
  } else {
    const thEnt = easeSpring(clamp((lt - 0.20) / 0.55, 0, 1), 0.68, 10.2);
    drawIpSticker(c, 'think', 1824, 526, 172, t, {
      enterP: thEnt,
      bubble: '砍到多少字?',
      bubbleBg: PAL.ink,
      bubbleColor: PAL.cream,
      phase: 6.4,
    });
  }
  c.restore();
}

// --- ACT 4.1 (95.17–103.24s, CRISP EDITORIAL PRINT — SCREENSHOT HOLD!): 1-Page Cheat Sheet ---
function drawCh4CheatSheet(c, t) {
  const lt = t - 95.174;
  c.save();
  c.font = `900 42px ${FONT_ZH}`; c.fillStyle = PAL.ink;
  c.textAlign = 'left'; c.textBaseline = 'top';
  c.fillText('AI 个人工作档案 · 一页速查表', 84, 108);
  drawPill(c, 1490, 110, '📌 建议暂停截屏或收藏备用', {
    bg: PAL.crimson, color: '#FFFFFF', font: `800 17px ${FONT_ZH}`, h: 42, padX: 22,
  });

  drawElevatedCard(c, 84, 172, 1752, 98, 20, false);
  drawFolderIcon(c, 114, 192, 62, 54, false);
  c.font = `800 28px ${FONT_MONO}`; c.fillStyle = PAL.ink;
  c.fillText('my-ai-profile/', 198, 194);
  c.font = `500 18px ${FONT_ZH}`; c.fillStyle = PAL.inkMuted;
  c.fillText('放在桌面或云同步盘里，通用于 ChatGPT / Claude / Cursor / Antigravity / Gemini', 198, 232);
  drawPill(c, 1484, 200, '3 分钟搭好 · 长期复用', {
    bg: PAL.emeraldWash, color: PAL.emerald, border: PAL.emerald,
    font: `700 16px ${FONT_ZH}`, h: 38, padX: 20,
  });

  const cols = [
    {
      file: '01_identity.md', title: '身份卡 · Identity', badgeBg: PAL.ink, col: PAL.ink, wash: PAL.paperWarm,
      desc: '解决「AI 不知道你是谁」',
      items: ['你是谁：职业角色与核心领域', '给谁看：受众特征与阅读目的', '怎么说：语气、口语感与句式偏好', '写 5 行即可，半年改一次'],
    },
    {
      file: '02_rules.md', title: '规则表 · Hard Rules', badgeBg: PAL.ink, col: PAL.ink, wash: PAL.paperWarm,
      desc: '解决「AI 满嘴套话不听话」',
      items: ['结构要求：直接先给结论再展开', '禁用词表：拉黑赋能/抓手/闭环', '格式规范：分点清晰、字数边界', '事实红线：不编造数据与年份'],
    },
    {
      file: '03_memory.md', title: '避坑录 · Living Memory', badgeBg: PAL.crimson, col: PAL.crimson, wash: PAL.crimsonWash,
      desc: '解决「同一个坑反复踩」',
      items: ['触发时机：每次返工修改之后', '记录方式：末尾顺手追加 1 行', '带上日期：[12.03] + 具体教训', '最值钱：用得越久模型越懂你'],
    },
  ];
  cols.forEach((cd, i) => {
    const ent = easeSpring(clamp((lt - i * 0.12) / 0.65, 0, 1), 0.78, 10.5);
    const ex = 84 + i * 594, ey = 296 + (1 - ent) * 18, ew = 564, eh = 488;
    drawElevatedCard(c, ex, ey, ew, eh, 22, false);
    drawPill(c, ex + 30, ey + 28, cd.file, {
      bg: cd.badgeBg, color: '#FFFFFF', font: `800 17px ${FONT_MONO}`, h: 38, padX: 18,
    });
    c.textAlign = 'left'; c.textBaseline = 'top';
    c.font = `900 30px ${FONT_ZH}`; c.fillStyle = PAL.ink;
    c.fillText(cd.title, ex + 30, ey + 86);
    c.font = `700 17px ${FONT_ZH}`; c.fillStyle = cd.col;
    c.fillText(cd.desc, ex + 30, ey + 132);
    c.fillStyle = 'rgba(20,25,35,0.12)';
    c.fillRect(ex + 30, ey + 172, ew - 60, 1.5);

    cd.items.forEach((it, bi) => {
      const by2 = ey + 196 + bi * 66;
      rrect(c, ex + 30, by2, ew - 60, 52, 12);
      c.fillStyle = cd.wash; c.fill();
      c.beginPath(); c.arc(ex + 52, by2 + 26, 5, 0, Math.PI * 2);
      c.fillStyle = cd.col; c.fill();
      c.font = `600 19px ${FONT_ZH}`; c.fillStyle = PAL.ink;
      c.textAlign = 'left'; c.textBaseline = 'middle';
      c.fillText(it, ex + 72, by2 + 26);
    });
  });

  // Bottom Prussian Navy + Cream + Chili Editorial Strip (#053)
  rrect(c, 84, 810, 1752, 86, 18);
  c.fillStyle = PAL.ink; c.fill();
  c.font = `800 22px ${FONT_ZH}`; c.fillStyle = PAL.cream;
  c.textAlign = 'left'; c.textBaseline = 'middle';
  c.fillText('日常使用口诀：', 118, 853);
  c.font = `600 22px ${FONT_ZH}`; c.fillStyle = PAL.creamCard;
  c.fillText('每次新开任何 AI 对话，第一句只发：', 292, 853);
  drawPill(c, 696, 828, '请先读取 @my-ai-profile/', {
    bg: PAL.crimson, color: PAL.creamCard, font: `800 21px ${FONT_MONO}`, h: 50, padX: 24,
  });
  c.font = `700 19px ${FONT_ZH}`; c.fillStyle = PAL.cream;
  c.textAlign = 'right';
  c.fillText('500 字自我介绍 → 12 字目录引用', 1800, 853);
  c.restore();
}

// --- ACT 4.2 (103.24–110.60s, CRISP EDITORIAL PRINT): Magnetic Cursor + Morphing Follow Card ---
function drawCh4Cta(c, t) {
  const lt = t - 103.241;
  const ent = easeSpring(clamp(lt / 0.72, 0, 1), 0.74, 10.5);

  c.save();
  const lx = 136, ly = 196 + (1 - ent) * 26, lw = 824, lh = 620;
  drawElevatedCard(c, lx, ly, lw, lh, 26, false);
  drawEditorialHeaderPill(c, lx + 44, ly + 44, 'ONE FOLDER', 'EVERY AI TOOL', false);

  c.font = `900 54px ${FONT_ZH}`; c.fillStyle = PAL.ink;
  c.textAlign = 'left'; c.textBaseline = 'top';
  c.fillText('一次建好 3 份文档', lx + 44, ly + 122);
  c.fillStyle = PAL.emerald;
  c.fillText('跨所有 AI 长期复用', lx + 44, ly + 196);

  c.font = `500 22px ${FONT_ZH}`; c.fillStyle = PAL.inkMuted;
  c.fillText('身份卡 + 规则表 + 避坑录，把默契留在你自己桌面。', lx + 44, ly + 292);

  ['claude', 'chatgpt', 'cursor', 'antigravity', 'gemini', 'deepseek'].forEach((id, i) => {
    drawIconTile(c, id, lx + 82 + i * 114, ly + 416, 76, { dark: false });
  });

  drawPill(c, lx + 44, ly + 524, '👍 点赞支持   ·   ⭐ 收藏备用   ·   📤 转发给同事', {
    bg: PAL.paperWarm, color: PAL.ink, border: PAL.inkBorder,
    font: `700 18px ${FONT_ZH}`, h: 48, padX: 24,
  });

  const rx = 1004, ry = 196 + (1 - ent) * 32, rw = 780, rh = 620;
  drawElevatedCard(c, rx, ry, rw, rh, 26, false);

  const clicked = lt >= 3.20;
  const avX = rx + rw / 2, avY = ry + 132;
  const avR = 76;
  c.save();
  c.beginPath(); c.arc(avX, avY, avR, 0, Math.PI * 2);
  c.fillStyle = PAL.paper; c.fill();
  c.save();
  c.beginPath(); c.arc(avX, avY, avR - 3, 0, Math.PI * 2); c.clip();
  const avImg = IPS[clicked ? 'cheer' : 'point'];
  if (avImg && avImg.complete && avImg.naturalWidth > 0) {
    const bob = Math.sin(t * 2.8) * 3.5;
    const hImg = avR * 2.08;
    const wImg = hImg * (avImg.naturalWidth / avImg.naturalHeight);
    c.drawImage(avImg, avX - wImg / 2, avY - avR + 4 + bob, wImg, hImg);
  }
  c.restore();
  c.beginPath(); c.arc(avX, avY, avR, 0, Math.PI * 2);
  c.strokeStyle = clicked ? PAL.crimson : PAL.ink; c.lineWidth = 4.5; c.stroke();
  c.restore();

  c.font = `900 42px ${FONT_ZH}`; c.fillStyle = PAL.ink;
  c.textAlign = 'center'; c.textBaseline = 'top';
  c.fillText('雪瑜AI', avX, ry + 224);
  c.font = `500 22px ${FONT_ZH}`; c.fillStyle = PAL.inkMuted;
  c.fillText('下期继续拆解：真实可落地的 AI 工作流', avX, ry + 286);

  const btnCX = avX, btnCY = ry + 412;
  const curMove = smoothstep(1.6, 3.05, lt);
  const curX = lerp(rx + 120, btnCX + 26, curMove);
  const curY = lerp(ry + 540, btnCY + 14, curMove);
  const clickPulse = (lt >= 3.08 && lt <= 3.44) ? Math.sin(((lt - 3.08) / 0.36) * Math.PI) : 0;
  const morphP = easeSpring(clamp((lt - 3.20) / 0.55, 0, 1), 0.64, 10.5);

  let pullX = 0, pullY = 0;
  const dB = Math.hypot(curX - btnCX, curY - btnCY);
  if (!clicked && dB < 160) {
    const f = (1 - dB / 160) * 0.18;
    pullX = (curX - btnCX) * f;
    pullY = (curY - btnCY) * f;
  }

  const bw = lerp(296, 344, morphP), bh = 78;
  c.save();
  c.translate(btnCX + pullX, btnCY + pullY);
  const sc = 1 - 0.06 * clickPulse;
  c.scale(sc, sc);
  rrect(c, -bw / 2, -bh / 2, bw, bh, bh / 2);
  c.fillStyle = clicked ? PAL.emerald : PAL.ink; c.fill();
  c.strokeStyle = PAL.inkBorder; c.lineWidth = 2; c.stroke();
  c.font = `800 26px ${FONT_ZH}`; c.fillStyle = '#FFFFFF';
  c.textAlign = 'center'; c.textBaseline = 'middle';
  c.fillText(clicked ? '✓ 已关注 · 雪瑜AI' : '+ 关注 雪瑜AI', 0, 1);
  c.restore();

  if (clicked && lt < 5.2) {
    const cfP = clamp((lt - 3.20) / 1.1, 0, 1);
    const cols = [PAL.crimson, PAL.ink, PAL.crimsonLt, PAL.inkMid, PAL.paperWarm];
    for (let k = 0; k < 12; k++) {
      const ang = (k / 12) * Math.PI * 2 + 0.2;
      const rad = 54 + easeOutQuart(cfP) * 145;
      c.save();
      c.globalAlpha = (1 - cfP) * 0.9;
      c.beginPath();
      c.arc(btnCX + Math.cos(ang) * rad, btnCY + Math.sin(ang) * rad * 0.65, 5.5, 0, Math.PI * 2);
      c.fillStyle = cols[k % cols.length]; c.fill();
      c.restore();
    }
  }

  c.font = `500 17px ${FONT_ZH}`; c.fillStyle = PAL.inkFaint;
  c.textAlign = 'center';
  c.fillText('我们下期见 · See you in the next workflow', avX, ry + 536);

  if (lt >= 1.4) drawCursor(c, curX, curY, 1.12, clickPulse);
  c.restore();
}

// --- Master Deterministic Frame Dispatcher ---
function renderFrame(t) {
  const isDark = (t >= 39.261 && t < 45.041) || (t >= 59.474 && t < 88.30);

  if (isDark) {
    drawDarkTheaterBg(ctx, t, t < 45.041 ? 'crimson' : 'emerald');
  } else {
    drawLightStudioBg(ctx);
  }

  if (t < 4.486)       drawIntroB1(ctx, t);
  else if (t < 11.369) drawIntroB2(ctx, t);
  else if (t < 17.407) drawIntroB3(ctx, t);
  else if (t < 25.575) drawIntroB4(ctx, t);
  else if (t < 39.261) drawCh1Reset(ctx, t);
  else if (t < 45.041) drawCh1SpotDark(ctx, t);
  else if (t < 59.474) drawCh2ToggleSplit(ctx, t);
  else if (t < 66.457) drawCh2HubDark(ctx, t);
  else if (t < 88.300) drawCh3Editor(ctx, t);
  else if (t < 95.174) drawCh3Odometer(ctx, t);
  else if (t < 103.241) drawCh4CheatSheet(ctx, t);
  else                 drawCh4Cta(ctx, t);

  drawTopHeader(ctx, t, isDark);
  drawSubtitles(ctx, t, isDark);

  const wipes = [39.261, 45.041, 59.474, 88.300, 95.174];
  for (const wt of wipes) {
    if (t >= wt - 0.14 && t <= wt + 0.30) {
      drawFlutedWipe(ctx, (t - (wt - 0.14)) / 0.44);
    }
  }

  if (t < 0.25) {
    ctx.fillStyle = `rgba(253,240,213,${1 - t / 0.25})`;
    ctx.fillRect(0, 0, W, H);
  } else if (t > TL.total_dur - 0.45) {
    ctx.fillStyle = `rgba(253,240,213,${clamp((t - (TL.total_dur - 0.45)) / 0.45, 0, 1)})`;
    ctx.fillRect(0, 0, W, H);
  }
}

window.setFrame = function(f) { renderFrame(f / 60.0); };
window.seekTo = function(sec) { renderFrame(sec); };
window.TOTAL_FRAMES = TL.total_frames;

window.addEventListener('load', () => { renderFrame(0.0); });
</script>
</body>
</html>
"""


def main():
    with open(os.path.join(BASE, "timeline.json"), encoding="utf-8") as f:
        tl = json.load(f)

    icon_imgs = []
    icon_meta = []
    for iid, label, fname in ICON_LIST:
        uri = load_icon_data_uri(fname, ICON_DIR)
        icon_imgs.append(f'  <img id="ic_{iid}" src="{uri}" />')
        icon_meta.append({"id": iid, "label": label})

    ip_imgs = []
    for pid, fname in IP_LIST:
        uri = load_icon_data_uri(fname, IP_DIR)
        ip_imgs.append(f'  <img id="ip_{pid}" src="{uri}" />')

    html = HTML_TEMPLATE
    html = html.replace("__ICON_IMGS__", "\n".join(icon_imgs))
    html = html.replace("__IP_IMGS__", "\n".join(ip_imgs))
    html = html.replace("__ICON_META__", json.dumps(icon_meta, ensure_ascii=False))
    html = html.replace("__TIMELINE_JSON__", json.dumps(tl, ensure_ascii=False))

    out_path = os.path.join(BASE, "ai_profile_continuity_1080p60.html")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"Wrote {out_path} ({os.path.getsize(out_path) // 1024} KB) | {tl['total_frames']} frames ({tl['total_dur']}s)")


if __name__ == "__main__":
    main()
