#!/usr/bin/env python3
"""
Build Flagship 1920x1080 @ 60fps Bilibili/YouTube Tech-Design Film:
"AI 写的界面为什么一眼假？拆解开源 60fps 动效系统 Continuity●"
Dual-World Engine (Warm Editorial Dot-Grid Paper <-> Framer Pitch-Black Optical Theater)
with 6 embedded real Continuity-Craft museum screenshots + 18 bespoke 60fps interactive Canvas scenes.
"""
import base64
import json
import os

BASE = os.path.dirname(os.path.abspath(__file__))
ASSETS_DIR = os.path.join(BASE, "assets_opt")


def load_b64(fname):
    with open(os.path.join(ASSETS_DIR, fname), "rb") as f:
        return "data:image/jpeg;base64," + base64.b64encode(f.read()).decode("ascii")


HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<title>Continuity● Flagship 1080p60 Explainer</title>
<style>
  * { margin: 0; padding: 0; box-sizing: border-box; }
  html, body { width: 1920px; height: 1080px; overflow: hidden; background: #050608; }
  canvas { display: block; width: 1920px; height: 1080px; }
</style>
</head>
<body>
<canvas id="c" width="1920" height="1080"></canvas>
<div style="display:none">
  <img id="img_hero" src="__IMG_HERO__" />
  <img id="img_optics_spread" src="__IMG_OPTICS_SPREAD__" />
  <img id="img_studio" src="__IMG_STUDIO__" />
  <img id="img_hardware" src="__IMG_HARDWARE__" />
  <img id="img_wall6x6" src="__IMG_WALL6X6__" />
  <img id="img_playground" src="__IMG_PLAYGROUND__" />
  <img id="img_split_compare" src="__IMG_SPLIT_COMPARE__" />
</div>
<script>
const TL = __TIMELINE_JSON__;
const W = 1920, H = 1080;
const canvas = document.getElementById('c');
const ctx = canvas.getContext('2d');

// Preload offscreen canvas for live 5.1 Optical Liquid Glass refraction
const lensSrcCanvas = document.createElement('canvas');
lensSrcCanvas.width = 1020;
lensSrcCanvas.height = 640;
const lensSrcCtx = lensSrcCanvas.getContext('2d');

// Preload offscreen canvas for live 5.2 Fluted Ribbed Glass
const fluteSrcCanvas = document.createElement('canvas');
fluteSrcCanvas.width = 820;
fluteSrcCanvas.height = 650;
const fluteSrcCtx = fluteSrcCanvas.getContext('2d');

const IMGS = {
  hero: document.getElementById('img_hero'),
  optics_spread: document.getElementById('img_optics_spread'),
  studio: document.getElementById('img_studio'),
  hardware: document.getElementById('img_hardware'),
  wall6x6: document.getElementById('img_wall6x6'),
  playground: document.getElementById('img_playground'),
  split_compare: document.getElementById('img_split_compare'),
};

const FONT_ZH = '"PingFang SC", "Hiragino Sans GB", "Noto Sans CJK SC", -apple-system, sans-serif';
const FONT_EN = '"SF Pro Display", "Inter", -apple-system, BlinkMacSystemFont, sans-serif';
const FONT_MONO = '"SF Mono", "JetBrains Mono", "Menlo", monospace';

// --- Math & Physics Helpers ---
const clamp = (x, a, b) => Math.max(a, Math.min(b, x));
const lerp = (a, b, t) => a + (b - a) * t;
const smoothstep = (a, b, x) => {
  const t = clamp((x - a) / (b - a), 0, 1);
  return t * t * (3 - 2 * t);
};
const easeOutCubic = t => 1 - Math.pow(1 - clamp(t, 0, 1), 3);
const easeOutQuart = t => 1 - Math.pow(1 - clamp(t, 0, 1), 4);
const easeInOutCubic = t => {
  t = clamp(t, 0, 1);
  return t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;
};
// True damped harmonic spring (zeta=0.68, omega=10.5 -> subtle crisp overshoot)
function easeSpring(t, zeta = 0.68, omega = 10.5) {
  t = clamp(t, 0, 1);
  if (t <= 0) return 0;
  if (t >= 1) return 1;
  const wd = omega * Math.sqrt(Math.max(0.01, 1 - zeta * zeta));
  const val = 1 - Math.exp(-zeta * omega * t) * (Math.cos(wd * t) + (zeta * omega / wd) * Math.sin(wd * t));
  // Normalize smoothly near t=1
  const endVal = 1 - Math.exp(-zeta * omega) * (Math.cos(wd) + (zeta * omega / wd) * Math.sin(wd));
  return val / (endVal || 1);
}

function rrect(c, x, y, w, h, r) {
  r = Math.min(r, w / 2, h / 2);
  if (r < 0) r = 0;
  c.beginPath();
  c.moveTo(x + r, y);
  c.arcTo(x + w, y, x + w, y + h, r);
  c.arcTo(x + w, y + h, x, y + h, r);
  c.arcTo(x, y + h, x, y, r);
  c.arcTo(x, y, x + w, y, r);
  c.closePath();
}

function drawPill(c, x, y, text, opts = {}) {
  const {
    font = `600 18px ${FONT_EN}`,
    bg = '#0B0D12',
    color = '#FFFFFF',
    border = null,
    padX = 16,
    h = 34,
    dot = null,
  } = opts;
  c.save();
  c.font = font;
  const tw = c.measureText(text).width;
  const dotW = dot ? 16 : 0;
  const w = tw + padX * 2 + dotW;
  rrect(c, x, y, w, h, h / 2);
  c.fillStyle = bg;
  c.fill();
  if (border) {
    c.strokeStyle = border;
    c.lineWidth = 1.2;
    c.stroke();
  }
  if (dot) {
    c.beginPath();
    c.arc(x + padX + 4, y + h / 2, 4.5, 0, Math.PI * 2);
    c.fillStyle = dot;
    c.fill();
  }
  c.fillStyle = color;
  c.textAlign = 'left';
  c.textBaseline = 'middle';
  c.fillText(text, x + padX + dotW, y + h / 2 + 0.5);
  c.restore();
  return w;
}

function drawCursor(c, x, y, scale = 1.0, click = 0) {
  c.save();
  c.translate(x, y);
  const s = scale * (1 - 0.14 * click);
  c.scale(s, s);
  if (click > 0.05) {
    c.beginPath();
    c.arc(0, 0, 12 + click * 22, 0, Math.PI * 2);
    c.strokeStyle = `rgba(0, 132, 255, ${(1 - click) * 0.65})`;
    c.lineWidth = 2.5;
    c.stroke();
  }
  c.shadowColor = 'rgba(0,0,0,0.32)';
  c.shadowBlur = 10;
  c.shadowOffsetY = 4;
  c.beginPath();
  c.moveTo(0, 0);
  c.lineTo(0, 26);
  c.lineTo(6.8, 20.5);
  c.lineTo(12, 31);
  c.lineTo(16, 29);
  c.lineTo(10.8, 18.6);
  c.lineTo(19, 18.6);
  c.closePath();
  c.fillStyle = '#0B0D12';
  c.fill();
  c.lineWidth = 2.0;
  c.strokeStyle = '#FFFFFF';
  c.stroke();
  c.restore();
}

function drawElevatedCard(c, x, y, w, h, r, dark = false, accent = null) {
  c.save();
  c.shadowColor = dark ? 'rgba(0,0,0,0.65)' : 'rgba(15,23,42,0.09)';
  c.shadowBlur = dark ? 44 : 28;
  c.shadowOffsetY = dark ? 18 : 12;
  rrect(c, x, y, w, h, r);
  c.fillStyle = dark ? '#0D1017' : '#FFFFFF';
  c.fill();
  c.restore();

  c.save();
  rrect(c, x, y, w, h, r);
  c.strokeStyle = accent || (dark ? 'rgba(255,255,255,0.11)' : 'rgba(15,23,42,0.08)');
  c.lineWidth = 1.4;
  c.stroke();
  // Specular top bevel
  c.beginPath();
  c.moveTo(x + r, y + 0.7);
  c.lineTo(x + w - r, y + 0.7);
  c.strokeStyle = dark ? 'rgba(255,255,255,0.18)' : 'rgba(255,255,255,0.95)';
  c.lineWidth = 1.2;
  c.stroke();
  c.restore();
}

function drawMacScreenshot(c, img, x, y, w, h, opts = {}) {
  const {
    dark = true,
    title = 'woyun520.github.io/continuity-craft',
    zoom = 1.0,
    panX = 0.0,
    panY = 0.0,
    r = 22,
    chromeH = 38,
    glow = null,
  } = opts;
  c.save();
  if (glow) {
    c.shadowColor = glow;
    c.shadowBlur = 55;
    c.shadowOffsetY = 18;
  } else {
    c.shadowColor = dark ? 'rgba(0,0,0,0.72)' : 'rgba(15,23,42,0.14)';
    c.shadowBlur = 46;
    c.shadowOffsetY = 20;
  }
  rrect(c, x, y, w, h, r);
  c.fillStyle = dark ? '#0E1118' : '#FFFFFF';
  c.fill();
  c.restore();

  c.save();
  rrect(c, x, y, w, h, r);
  c.clip();

  // Chrome bar
  c.fillStyle = dark ? '#141822' : '#F4F5F7';
  c.fillRect(x, y, w, chromeH);
  c.fillStyle = dark ? 'rgba(255,255,255,0.08)' : 'rgba(15,23,42,0.08)';
  c.fillRect(x, y + chromeH - 1, w, 1);

  // Traffic lights
  const dots = ['#FF5F57', '#FEBC2E', '#28C840'];
  dots.forEach((col, i) => {
    c.beginPath();
    c.arc(x + 20 + i * 18, y + chromeH / 2, 5.2, 0, Math.PI * 2);
    c.fillStyle = col;
    c.fill();
  });

  // URL pill
  c.font = `500 13px ${FONT_MONO}`;
  c.fillStyle = dark ? 'rgba(255,255,255,0.52)' : '#64748B';
  c.textAlign = 'center';
  c.textBaseline = 'middle';
  c.fillText(title, x + w / 2, y + chromeH / 2 + 0.5);

  // Image area with cover + zoom + pan
  const vx = x, vy = y + chromeH, vw = w, vh = h - chromeH;
  c.save();
  c.beginPath();
  c.rect(vx, vy, vw, vh);
  c.clip();
  if (img && img.complete && img.naturalWidth > 0) {
    const iw = img.naturalWidth, ih = img.naturalHeight;
    const baseScale = Math.max(vw / iw, vh / ih) * zoom;
    const dw = iw * baseScale, dh = ih * baseScale;
    const dx = vx + (vw - dw) / 2 + panX * (vw - dw) * 0.5;
    const dy = vy + (vh - dh) / 2 + panY * (vh - dh) * 0.5;
    c.drawImage(img, dx, dy, dw, dh);
  }
  c.restore();
  c.restore();

  // Outer crisp border
  c.save();
  rrect(c, x, y, w, h, r);
  c.strokeStyle = dark ? 'rgba(255,255,255,0.16)' : 'rgba(15,23,42,0.12)';
  c.lineWidth = 1.4;
  c.stroke();
  c.restore();
}

// --- Background Renderers ---
function drawLightEditorialBg(c, t) {
  c.fillStyle = '#F8F7F4';
  c.fillRect(0, 0, W, H);
  // Subtle warm radial vignette
  const rg = c.createRadialGradient(W * 0.5, H * 0.45, 180, W * 0.5, H * 0.5, 1200);
  rg.addColorStop(0, 'rgba(255,255,255,0.55)');
  rg.addColorStop(1, 'rgba(226,222,213,0.32)');
  c.fillStyle = rg;
  c.fillRect(0, 0, W, H);
  // Crisp architectural 28px dot grid
  c.fillStyle = 'rgba(15, 23, 42, 0.085)';
  const step = 28;
  for (let gx = 20; gx < W; gx += step) {
    for (let gy = 20; gy < H; gy += step) {
      c.fillRect(gx, gy, 1.5, 1.5);
    }
  }
}

function drawDarkTheaterBg(c, t, accentHue = 'blue') {
  c.fillStyle = '#050608';
  c.fillRect(0, 0, W, H);
  // Subtle ambient studio aura
  const g1 = c.createRadialGradient(
    W * (0.28 + 0.04 * Math.sin(t * 0.35)),
    H * (0.32 + 0.03 * Math.cos(t * 0.28)),
    20, W * 0.3, H * 0.35, 760
  );
  if (accentHue === 'crimson') {
    g1.addColorStop(0, 'rgba(215, 25, 33, 0.14)');
    g1.addColorStop(1, 'rgba(5, 6, 8, 0)');
  } else if (accentHue === 'violet') {
    g1.addColorStop(0, 'rgba(124, 58, 237, 0.16)');
    g1.addColorStop(1, 'rgba(5, 6, 8, 0)');
  } else {
    g1.addColorStop(0, 'rgba(0, 122, 255, 0.14)');
    g1.addColorStop(1, 'rgba(5, 6, 8, 0)');
  }
  c.fillStyle = g1;
  c.fillRect(0, 0, W, H);

  const g2 = c.createRadialGradient(W * 0.78, H * 0.68, 20, W * 0.78, H * 0.68, 680);
  g2.addColorStop(0, 'rgba(16, 185, 129, 0.08)');
  g2.addColorStop(1, 'rgba(5, 6, 8, 0)');
  c.fillStyle = g2;
  c.fillRect(0, 0, W, H);

  // Subtle precision dark dot grid
  c.fillStyle = 'rgba(255, 255, 255, 0.045)';
  const step = 36;
  for (let gx = 18; gx < W; gx += step) {
    for (let gy = 18; gy < H; gy += step) {
      c.fillRect(gx, gy, 1.3, 1.3);
    }
  }
}

// --- Top 6-Chapter Elastic Shared Capsule Header (Study 1.7 Live!) ---
function drawTopHeader(c, t, activeChap, smoothChapPos, dark) {
  const barH = 82;
  c.save();
  // Translucent header strip
  c.fillStyle = dark ? 'rgba(8, 10, 14, 0.86)' : 'rgba(248, 247, 244, 0.88)';
  c.fillRect(0, 0, W, barH);
  c.fillStyle = dark ? 'rgba(255,255,255,0.08)' : 'rgba(15,23,42,0.08)';
  c.fillRect(0, barH - 1, W, 1);

  // Brand mark left: Continuity●
  c.font = `700 24px ${FONT_EN}`;
  c.fillStyle = dark ? '#F8FAFC' : '#0B0D12';
  c.textAlign = 'left';
  c.textBaseline = 'middle';
  c.fillText('Continuity', 56, barH / 2 + 1);
  const bw = c.measureText('Continuity').width;
  const pulse = 0.88 + 0.12 * Math.sin(t * 3.8);
  c.beginPath();
  c.arc(56 + bw + 11, barH / 2 + 1, 6.2 * pulse, 0, Math.PI * 2);
  c.fillStyle = '#E53935';
  c.fill();

  // Center 6-Chapter Elastic Capsule Track
  const chaps = TL.chapters;
  const tabW = 166;
  const trackW = tabW * chaps.length + 12;
  const trackX = (W - trackW) / 2;
  const trackY = 18;
  const trackH = 46;

  rrect(c, trackX, trackY, trackW, trackH, 23);
  c.fillStyle = dark ? 'rgba(255,255,255,0.055)' : 'rgba(15,23,42,0.05)';
  c.fill();
  c.strokeStyle = dark ? 'rgba(255,255,255,0.10)' : 'rgba(15,23,42,0.08)';
  c.lineWidth = 1;
  c.stroke();

  // Elastic Shared Active Pill (Study 1.7)
  const pillX = trackX + 6 + smoothChapPos * tabW;
  const velStretch = Math.abs(smoothChapPos - Math.round(smoothChapPos)) * 18;
  c.save();
  c.shadowColor = dark ? 'rgba(0, 122, 255, 0.35)' : 'rgba(0, 82, 255, 0.18)';
  c.shadowBlur = 16;
  c.shadowOffsetY = 3;
  rrect(c, pillX - velStretch * 0.5, trackY + 4, tabW + velStretch, trackH - 8, 19);
  c.fillStyle = dark ? '#F8FAFC' : '#0B0D12';
  c.fill();
  c.restore();

  // Chapter labels
  chaps.forEach((ch, idx) => {
    const cx = trackX + 6 + idx * tabW + tabW / 2;
    const isAct = (idx === activeChap);
    c.font = `${isAct ? 700 : 500} 16px ${FONT_ZH}`;
    c.fillStyle = isAct
      ? (dark ? '#0B0D12' : '#FFFFFF')
      : (dark ? 'rgba(255,255,255,0.52)' : '#64748B');
    c.textAlign = 'center';
    c.textBaseline = 'middle';
    c.fillText(`${ch.num} ${ch.label}`, cx, trackY + trackH / 2 + 0.5);
  });

  // Right timecode & 60fps pill
  const mm = String(Math.floor(t / 60)).padStart(2, '0');
  const ss = String(Math.floor(t % 60)).padStart(2, '0');
  const tmm = String(Math.floor(TL.total_dur / 60)).padStart(2, '0');
  const tss = String(Math.floor(TL.total_dur % 60)).padStart(2, '0');
  c.font = `600 15px ${FONT_MONO}`;
  c.fillStyle = dark ? 'rgba(255,255,255,0.58)' : '#475569';
  c.textAlign = 'right';
  c.fillText(`${mm}:${ss} / ${tmm}:${tss}  ·  60 FPS`, W - 56, barH / 2 + 1);

  // Razor-thin continuous progress bar along bottom edge of header
  const prog = clamp(t / TL.total_dur, 0, 1);
  c.fillStyle = dark ? '#38BDF8' : '#0052FF';
  c.fillRect(0, barH - 2.5, W * prog, 2.5);
  c.restore();
}

// --- Bilingual Clause-Synced Bottom Subtitles (Safe Zone y=932..1056) ---
function splitZhClauses(text) {
  const raw = text.split(/([，。！？；：])/).filter(Boolean);
  const clauses = [];
  let cur = '';
  for (let i = 0; i < raw.length; i++) {
    const piece = raw[i];
    if (/^[，。！？；：]$/.test(piece)) {
      cur += piece;
      if (cur.trim().length >= 9) {
        clauses.push(cur.trim());
        cur = '';
      }
    } else {
      if (cur.length + piece.length > 25 && cur.length > 0) {
        clauses.push(cur.trim());
        cur = piece;
      } else {
        cur += piece;
      }
    }
  }
  if (cur.trim()) clauses.push(cur.trim());
  return clauses.length ? clauses : [text];
}

function drawSubtitles(c, t, seg, dark) {
  if (!seg) return;
  if (t < seg.start - 0.08 || t > seg.end + 0.28) return;

  // Determine active Chinese clause based on progress through segment
  const clauses = splitZhClauses(seg.vo_text);
  const totalLen = clauses.reduce((s, x) => s + x.length, 0);
  const u = clamp((t - seg.start) / Math.max(0.2, seg.dur), 0, 0.999);
  let targetChars = u * totalLen;
  let activeClause = clauses[0];
  let acc = 0;
  for (const cl of clauses) {
    acc += cl.length;
    if (targetChars <= acc) {
      activeClause = cl;
      break;
    }
  }
  // Remove trailing comma/period for cleaner subtitle aesthetic
  const cleanZh = activeClause.replace(/[，。；：]$/, '');

  const alpha = Math.min(
    smoothstep(seg.start - 0.08, seg.start + 0.14, t),
    1 - smoothstep(seg.end + 0.08, seg.end + 0.28, t)
  );
  if (alpha <= 0.01) return;

  c.save();
  c.globalAlpha = alpha;

  // Measure text to size clean frosted subtitle capsule
  c.font = `700 32px ${FONT_ZH}`;
  const zhW = c.measureText(cleanZh).width;
  c.font = `500 18px ${FONT_EN}`;
  const enW = c.measureText(seg.en_sub).width;
  const pillW = Math.min(1680, Math.max(zhW, enW) + 84);
  const pillH = 104;
  const px = (W - pillW) / 2;
  const py = 944;

  // Frosted editorial pill
  c.shadowColor = dark ? 'rgba(0,0,0,0.60)' : 'rgba(15,23,42,0.10)';
  c.shadowBlur = 24;
  c.shadowOffsetY = 8;
  rrect(c, px, py, pillW, pillH, 24);
  c.fillStyle = dark ? 'rgba(12, 15, 22, 0.88)' : 'rgba(255, 255, 255, 0.92)';
  c.fill();
  c.shadowColor = 'transparent';
  c.strokeStyle = dark ? 'rgba(255,255,255,0.13)' : 'rgba(15,23,42,0.09)';
  c.lineWidth = 1.2;
  c.stroke();

  // Render Chinese line with keyword highlight
  c.font = `700 32px ${FONT_ZH}`;
  c.textAlign = 'left';
  c.textBaseline = 'middle';
  const kws = seg.keywords || [];
  const startX = (W - zhW) / 2;
  const zhY = py + 36;

  // Build spans for keyword coloring
  let spans = [{ text: cleanZh, hi: false }];
  for (const kw of kws) {
    if (!kw) continue;
    const next = [];
    for (const sp of spans) {
      if (sp.hi || !sp.text.includes(kw)) {
        next.push(sp);
      } else {
        const parts = sp.text.split(kw);
        parts.forEach((p, idx) => {
          if (p) next.push({ text: p, hi: false });
          if (idx < parts.length - 1) next.push({ text: kw, hi: true });
        });
      }
    }
    spans = next;
  }

  let curX = startX;
  for (const sp of spans) {
    const sw = c.measureText(sp.text).width;
    if (sp.hi) {
      rrect(c, curX - 5, zhY - 21, sw + 10, 42, 9);
      c.fillStyle = dark ? 'rgba(56, 189, 248, 0.18)' : 'rgba(0, 82, 255, 0.10)';
      c.fill();
      c.fillStyle = dark ? '#38BDF8' : '#0052FF';
    } else {
      c.fillStyle = dark ? '#F8FAFC' : '#0B0D12';
    }
    c.fillText(sp.text, curX, zhY);
    curX += sw;
  }

  // English line underneath
  c.font = `500 18px ${FONT_EN}`;
  c.fillStyle = dark ? 'rgba(203, 213, 225, 0.78)' : '#525B6B';
  c.textAlign = 'center';
  c.fillText(seg.en_sub, W / 2, py + 78);

  c.restore();
}

// ============================================================================
// 18 BESPOKE 60FPS INTERACTIVE SCENES
// ============================================================================

// --- S01: HOOK (Dark Framer Optical Theater + Real Hero Screenshot) ---
function drawS01Hook(c, t, u, dur) {
  const ent = easeSpring(clamp(u * 3.8, 0, 1));
  const ent2 = easeSpring(clamp((u - 0.14) * 3.5, 0, 1));
  const ent3 = easeSpring(clamp((u - 0.28) * 3.2, 0, 1));

  // Left editorial column
  const lx = 84;
  c.save();
  c.globalAlpha = clamp(u * 4.5, 0, 1);
  drawPill(c, lx, 160 + (1 - ent) * 18, 'OPEN-SOURCE 60FPS MOTION SYSTEM', {
    bg: 'rgba(255,255,255,0.07)',
    color: '#E2E8F0',
    border: 'rgba(255,255,255,0.16)',
    dot: '#E53935',
    font: `600 15px ${FONT_MONO}`,
    h: 36,
  });

  // Giant bold headline
  c.font = `800 66px ${FONT_ZH}`;
  c.fillStyle = '#FFFFFF';
  c.textAlign = 'left';
  c.textBaseline = 'top';
  c.fillText('为什么 AI 写的界面', lx, 226 + (1 - ent) * 26);

  const grad = c.createLinearGradient(lx, 310, lx + 560, 390);
  grad.addColorStop(0, '#38BDF8');
  grad.addColorStop(1, '#818CF8');
  c.fillStyle = grad;
  c.fillText('总是一眼假？', lx, 314 + (1 - ent2) * 26);

  c.font = `400 24px ${FONT_ZH}`;
  c.fillStyle = 'rgba(226, 232, 240, 0.72)';
  c.fillText('深度拆解开源动效标本馆 Continuity●', lx, 424 + (1 - ent2) * 20);
  c.font = `500 18px ${FONT_EN}`;
  c.fillStyle = 'rgba(148, 163, 184, 0.72)';
  c.fillText('Physics · Optics · Hardware · AI Agent Native UI', lx, 464 + (1 - ent2) * 20);

  // 3 live glass metric cards
  const metrics = [
    { v: '09', k: '大动效篇章', en: 'EDITIONS', col: '#38BDF8' },
    { v: '56', k: '项 60fps 标本', en: 'STUDIES', col: '#10B981' },
    { v: '0', k: '第三方依赖', en: 'ZERO DEPS', col: '#F59E0B' },
  ];
  metrics.forEach((m, i) => {
    const me = easeSpring(clamp((u - 0.22 - i * 0.08) * 3.5, 0, 1));
    const mx = lx + i * 218;
    const my = 540 + (1 - me) * 32;
    drawElevatedCard(c, mx, my, 200, 146, 20, true, 'rgba(255,255,255,0.12)');
    c.font = `700 46px ${FONT_EN}`;
    c.fillStyle = m.col;
    c.textAlign = 'left';
    c.textBaseline = 'top';
    c.fillText(m.v, mx + 22, my + 22);
    c.font = `700 18px ${FONT_ZH}`;
    c.fillStyle = '#F8FAFC';
    c.fillText(m.k, mx + 22, my + 82);
    c.font = `600 12px ${FONT_MONO}`;
    c.fillStyle = 'rgba(148,163,184,0.7)';
    c.fillText(m.en, mx + 22, my + 112);
  });

  // Repo URL chip
  drawPill(c, lx, 732 + (1 - ent3) * 18, 'github.com/WoYun520/continuity-craft', {
    bg: 'rgba(56,189,248,0.12)',
    color: '#7DD3FC',
    border: 'rgba(56,189,248,0.32)',
    font: `600 16px ${FONT_MONO}`,
    h: 42,
    padX: 20,
  });
  c.restore();

  // Right: Real Continuity● Hero Museum Screenshot in Luxury Obsidian Viewport
  const rx = 788 + (1 - ent2) * 56;
  const ry = 152;
  const rw = 1052;
  const rh = 696;
  drawMacScreenshot(c, IMGS.hero, rx, ry, rw, rh, {
    dark: true,
    title: 'woyun520.github.io/continuity-craft — Interactive Specimen Monograph',
    zoom: 1.02 + 0.05 * u,
    panX: -0.08 + 0.16 * u,
    panY: 0.0,
    glow: 'rgba(56, 189, 248, 0.22)',
  });
}

// --- S02: THREE SINS OF DEFAULT AI UI (Light Editorial Live Audit) ---
function drawS02ThreeSins(c, t, u, dur) {
  // Header title
  c.save();
  c.font = `800 44px ${FONT_ZH}`;
  c.fillStyle = '#0B0D12';
  c.textAlign = 'left';
  c.textBaseline = 'top';
  c.fillText('AI 界面的三个致命破绽', 84, 122);
  drawPill(c, 594, 127, 'DEFAULT AI AUDIT · 3 FATAL TELLS', {
    bg: 'rgba(229,57,53,0.10)',
    color: '#DC2626',
    border: 'rgba(229,57,53,0.28)',
    font: `600 14px ${FONT_MONO}`,
    h: 34,
  });

  const cw = 556, ch = 664, gap = 36;
  const startX = 84, cy = 200;

  // Card 1: 0ms Hard Cut
  const e1 = easeSpring(clamp(u * 4.0, 0, 1));
  drawElevatedCard(c, startX, cy + (1 - e1) * 32, cw, ch, 26, false);
  drawPill(c, startX + 26, cy + 26 + (1 - e1) * 32, '01 · 硬切瞬移  0ms HARD CUT', {
    bg: '#FEE2E2', color: '#DC2626', font: `700 15px ${FONT_ZH}`, h: 32,
  });
  c.font = `700 28px ${FONT_ZH}`;
  c.fillStyle = '#0B0D12';
  c.fillText('状态切换零过渡', startX + 26, cy + 78 + (1 - e1) * 32);
  c.font = `400 18px ${FONT_ZH}`;
  c.fillStyle = '#64748B';
  c.fillText('弹窗凭空闪现，眼睛每点一次都丢失锚点', startX + 26, cy + 118 + (1 - e1) * 32);

  // Live blinking 0ms modal demo inside Card 1
  const d1x = startX + 28, d1y = cy + 170 + (1 - e1) * 32, d1w = cw - 56, d1h = 370;
  rrect(c, d1x, d1y, d1w, d1h, 18);
  c.fillStyle = '#F1F5F9';
  c.fill();
  const isPopOpen = Math.floor(t * 1.15) % 2 === 1;
  // Underlying cards
  for (let i = 0; i < 3; i++) {
    rrect(c, d1x + 24, d1y + 28 + i * 102, d1w - 48, 82, 12);
    c.fillStyle = '#FFFFFF';
    c.fill();
    c.fillStyle = '#CBD5E1';
    rrect(c, d1x + 42, d1y + 46 + i * 102, 150, 14, 7); c.fill();
    rrect(c, d1x + 42, d1y + 72 + i * 102, 240, 10, 5); c.fill();
  }
  if (isPopOpen) {
    rrect(c, d1x, d1y, d1w, d1h, 18);
    c.fillStyle = 'rgba(15, 23, 42, 0.45)';
    c.fill();
    rrect(c, d1x + 68, d1y + 76, d1w - 136, 210, 14);
    c.fillStyle = '#FFFFFF';
    c.fill();
    c.strokeStyle = '#EF4444';
    c.lineWidth = 3;
    c.stroke();
    c.font = `700 22px ${FONT_ZH}`;
    c.fillStyle = '#DC2626';
    c.textAlign = 'center';
    c.fillText('⚠ 0ms 瞬间弹窗！', d1x + d1w / 2, d1y + 150);
    c.font = `500 15px ${FONT_MONO}`;
    c.fillStyle = '#64748B';
    c.fillText('display: none -> block', d1x + d1w / 2, d1y + 195);
    c.textAlign = 'left';
  }
  c.font = `600 16px ${FONT_MONO}`;
  c.fillStyle = '#DC2626';
  c.fillText('❌ 视觉连续性：0%  ·  无空间来源', startX + 28, cy + 580 + (1 - e1) * 32);

  // Card 2: Layout Thrash Reflow
  const x2 = startX + cw + gap;
  const e2 = easeSpring(clamp((u - 0.16) * 3.8, 0, 1));
  drawElevatedCard(c, x2, cy + (1 - e2) * 32, cw, ch, 26, false);
  drawPill(c, x2 + 26, cy + 26 + (1 - e2) * 32, '02 · 布局重排  LAYOUT THRASH', {
    bg: '#FEF3C7', color: '#D97706', font: `700 15px ${FONT_ZH}`, h: 32,
  });
  c.font = `700 28px ${FONT_ZH}`;
  c.fillStyle = '#0B0D12';
  c.fillText('强改宽高触发掉帧', x2 + 26, cy + 78 + (1 - e2) * 32);
  c.font = `400 18px ${FONT_ZH}`;
  c.fillStyle = '#64748B';
  c.fillText('每帧重算 DOM 布局，滚轮与动画明显卡顿', x2 + 26, cy + 118 + (1 - e2) * 32);

  const d2x = x2 + 28, d2y = cy + 170 + (1 - e2) * 32, d2w = cw - 56, d2h = 370;
  rrect(c, d2x, d2y, d2w, d2h, 18);
  c.fillStyle = '#0F172A';
  c.fill();
  // Live stuttering width/height box + red reflow bars
  const jitter = Math.floor((0.5 + 0.5 * Math.sin(t * 3.2)) * 8) / 8; // stepped janky 24fps feel!
  const bw2 = 160 + jitter * 190;
  rrect(c, d2x + 30, d2y + 34, bw2, 86, 10);
  c.fillStyle = 'rgba(239, 68, 68, 0.25)';
  c.fill();
  c.strokeStyle = '#EF4444';
  c.lineWidth = 2;
  c.setLineDash([6, 4]);
  c.stroke();
  c.setLineDash([]);
  c.font = `600 14px ${FONT_MONO}`;
  c.fillStyle = '#FCA5A5';
  c.fillText(`width: ${Math.round(bw2)}px (REFLOW!)`, d2x + 44, d2y + 72);

  // Frame-time bar profiler with red spikes
  c.font = `600 12px ${FONT_MONO}`;
  c.fillStyle = '#94A3B8';
  c.fillText('MAIN THREAD (16.6ms)', d2x + 26, d2y + 159);
  c.strokeStyle = 'rgba(16,185,129,0.5)';
  c.beginPath(); c.moveTo(d2x + 30, d2y + 275); c.lineTo(d2x + d2w - 30, d2y + 275); c.stroke();
  for (let b = 0; b < 28; b++) {
    const ph = ((b + Math.floor(t * 14)) % 7 === 0 || (b + Math.floor(t * 14)) % 11 === 0);
    const bh = ph ? 115 + 30 * Math.sin(b * 3.1) : 28 + 14 * Math.sin(b * 1.7);
    c.fillStyle = ph ? '#EF4444' : '#38BDF8';
    rrect(c, d2x + 30 + b * 15.5, d2y + 332 - bh, 11, bh, 3);
    c.fill();
  }
  c.font = `700 16px ${FONT_MONO}`;
  c.fillStyle = '#F87171';
  c.textAlign = 'right';
  c.fillText('24 FPS · DROPPED', d2x + d2w - 26, d2y + 157);
  c.textAlign = 'left';
  c.font = `600 16px ${FONT_MONO}`;
  c.fillStyle = '#D97706';
  c.fillText('❌ 触发布局重排：width / height / top', x2 + 28, cy + 580 + (1 - e2) * 32);

  // Card 3: Cheap Nested Gray Boxes + Robotic Ease
  const x3 = startX + (cw + gap) * 2;
  const e3 = easeSpring(clamp((u - 0.34) * 3.8, 0, 1));
  drawElevatedCard(c, x3, cy + (1 - e3) * 32, cw, ch, 26, false);
  drawPill(c, x3 + 26, cy + 26 + (1 - e3) * 32, '03 · 塑料堆砌  NESTED SLOP', {
    bg: '#F3E8FF', color: '#7C3AED', font: `700 15px ${FONT_ZH}`, h: 32,
  });
  c.font = `700 28px ${FONT_ZH}`;
  c.fillStyle = '#0B0D12';
  c.fillText('灰框套白框 + 机械缓动', x3 + 26, cy + 78 + (1 - e3) * 32);
  c.font = `400 18px ${FONT_ZH}`;
  c.fillStyle = '#64748B';
  c.fillText('廉价圆角嵌套、死板线性条，毫无真实材质感', x3 + 26, cy + 118 + (1 - e3) * 32);

  const d3x = x3 + 28, d3y = cy + 170 + (1 - e3) * 32, d3w = cw - 56, d3h = 370;
  // Deliberately ugly gray-box-inside-white-box example
  rrect(c, d3x, d3y, d3w, d3h, 12);
  c.fillStyle = '#E5E7EB';
  c.fill();
  c.strokeStyle = '#9CA3AF'; c.lineWidth = 2; c.stroke();
  rrect(c, d3x + 24, d3y + 24, d3w - 48, d3h - 48, 12);
  c.fillStyle = '#FFFFFF';
  c.fill();
  c.strokeStyle = '#D1D5DB'; c.lineWidth = 2; c.stroke();
  rrect(c, d3x + 50, d3y + 52, d3w - 100, 124, 12);
  c.fillStyle = '#F3F4F6';
  c.fill();
  c.strokeStyle = '#9CA3AF'; c.lineWidth = 1.5; c.stroke();

  c.font = `600 17px ${FONT_ZH}`;
  c.fillStyle = '#4B5563';
  c.fillText('Generic AI Card Wrapper', d3x + 74, d3y + 84);
  // Stiff linear robot slider
  const linU = (t * 0.65) % 1;
  rrect(c, d3x + 74, d3y + 124, d3w - 148, 16, 4);
  c.fillStyle = '#D1D5DB'; c.fill();
  rrect(c, d3x + 74, d3y + 124, (d3w - 148) * linU, 16, 4);
  c.fillStyle = '#6366F1'; c.fill();

  // Red diagonal audit stamp
  c.save();
  c.translate(d3x + d3w / 2, d3y + 262);
  c.rotate(-0.08);
  rrect(c, -155, -28, 310, 56, 10);
  c.fillStyle = 'rgba(239, 68, 68, 0.12)'; c.fill();
  c.strokeStyle = '#EF4444'; c.lineWidth = 2.5; c.stroke();
  c.font = `800 22px ${FONT_ZH}`;
  c.fillStyle = '#DC2626';
  c.textAlign = 'center';
  c.textBaseline = 'middle';
  c.fillText('非同心圆角 · 线性硬停', 0, 1);
  c.restore();

  c.font = `600 16px ${FONT_MONO}`;
  c.fillStyle = '#7C3AED';
  c.fillText('❌ 视觉层级混乱 · 廉价 Demo 质感', x3 + 28, cy + 580 + (1 - e3) * 32);
  c.restore();
}

// --- S03: ROOT CAUSE OBSIDIAN REVEAL (Dark Theater) ---
function drawS03RootCause(c, t, u, dur) {
  const e1 = easeSpring(clamp(u * 3.5, 0, 1));
  const e2 = easeSpring(clamp((u - 0.22) * 3.2, 0, 1));

  c.save();
  c.textAlign = 'center';
  c.textBaseline = 'top';
  drawPill(c, W / 2 - 155, 138, 'THE REAL DIFFERENCE', {
    bg: 'rgba(56,189,248,0.12)',
    color: '#38BDF8',
    border: 'rgba(56,189,248,0.32)',
    font: `700 14px ${FONT_MONO}`,
    h: 34,
    padX: 28,
  });

  c.font = `800 68px ${FONT_ZH}`;
  c.fillStyle = '#FFFFFF';
  c.fillText('真正缺失的，是物理连续性', W / 2, 198 + (1 - e1) * 24);

  c.font = `500 24px ${FONT_EN}`;
  c.fillStyle = 'rgba(148,163,184,0.85)';
  c.fillText('Static screenshots lie. Craft lives in the 300ms between State A and State B.', W / 2, 286 + (1 - e1) * 18);

  // Live Trajectory Comparison Arena (x=140..1780, y=365..845)
  const bx = 140, by = 365, bw = 1640, bh = 470;
  drawElevatedCard(c, bx, by + (1 - e2) * 28, bw, bh, 28, true, 'rgba(255,255,255,0.12)');

  const trackL = bx + 280, trackR = bx + bw - 140;
  const cycle = (t * 0.55) % 2; // 0..1 forward, 1..2 back
  const dir = cycle < 1 ? 1 : 0;
  const localT = cycle < 1 ? cycle : cycle - 1;

  // Row 1: Default AI Discontinuous Teleport
  const y1 = by + 135 + (1 - e2) * 28;
  c.textAlign = 'left';
  c.font = `700 22px ${FONT_EN}`;
  c.fillStyle = '#F87171';
  c.fillText('DEFAULT AI', bx + 54, y1 - 24);
  c.font = `500 15px ${FONT_MONO}`;
  c.fillStyle = 'rgba(248,113,113,0.72)';
  c.fillText('0ms Teleport · Zero Continuity', bx + 54, y1 + 8);

  // Dashed broken track
  c.strokeStyle = 'rgba(248,113,113,0.28)';
  c.lineWidth = 3;
  c.setLineDash([10, 12]);
  c.beginPath(); c.moveTo(trackL, y1); c.lineTo(trackR, y1); c.stroke();
  c.setLineDash([]);

  // Endpoints
  [trackL, trackR].forEach((px, idx) => {
    c.beginPath(); c.arc(px, y1, 14, 0, Math.PI * 2);
    c.strokeStyle = 'rgba(255,255,255,0.22)'; c.lineWidth = 2; c.stroke();
    c.font = `600 13px ${FONT_MONO}`;
    c.fillStyle = 'rgba(255,255,255,0.45)';
    c.textAlign = 'center';
    c.fillText(idx === 0 ? 'STATE A' : 'STATE B', px, y1 + 32);
  });

  // Abrupt jumping red dot
  const badX = dir === 1 ? (localT > 0.35 ? trackR : trackL) : (localT > 0.35 ? trackL : trackR);
  c.beginPath(); c.arc(badX, y1, 22, 0, Math.PI * 2);
  c.fillStyle = '#EF4444'; c.fill();
  c.font = `700 14px ${FONT_MONO}`;
  c.fillStyle = '#FCA5A5';
  c.textAlign = 'center';
  c.fillText('DISCONTINUOUS JUMP', (trackL + trackR) / 2, y1 - 36);

  // Divider
  c.fillStyle = 'rgba(255,255,255,0.08)';
  c.fillRect(bx + 48, by + 235 + (1 - e2) * 28, bw - 96, 1);

  // Row 2: Continuity● Silky Fluid Spring Trajectory
  const y2 = by + 340 + (1 - e2) * 28;
  c.textAlign = 'left';
  c.font = `700 24px ${FONT_EN}`;
  c.fillStyle = '#FFFFFF';
  c.fillText('Continuity●', bx + 54, y2 - 26);
  c.font = `500 15px ${FONT_MONO}`;
  c.fillStyle = '#38BDF8';
  c.fillText('60fps Damped Spring · Trackable', bx + 54, y2 + 8);

  // Smooth glowing spring arc track
  const springP = easeSpring(clamp(localT / 0.78, 0, 1), 0.64, 10.2);
  const goodU = dir === 1 ? springP : (1 - springP);
  const goodX = lerp(trackL, trackR, goodU);

  c.strokeStyle = 'rgba(56, 189, 248, 0.25)';
  c.lineWidth = 4;
  c.beginPath(); c.moveTo(trackL, y2); c.lineTo(trackR, y2); c.stroke();

  // Motion trail smears (physical momentum!)
  for (let k = 8; k >= 1; k--) {
    const pastT = clamp((localT - k * 0.022) / 0.78, 0, 1);
    const pastP = easeSpring(pastT, 0.64, 10.2);
    const px = lerp(trackL, trackR, dir === 1 ? pastP : (1 - pastP));
    c.beginPath();
    c.arc(px, y2, 22 - k * 1.4, 0, Math.PI * 2);
    c.fillStyle = `rgba(56, 189, 248, ${(9 - k) * 0.055})`;
    c.fill();
  }

  // Luminous orb
  c.save();
  c.shadowColor = '#38BDF8';
  c.shadowBlur = 32;
  c.beginPath(); c.arc(goodX, y2, 24, 0, Math.PI * 2);
  c.fillStyle = '#38BDF8';
  c.fill();
  c.beginPath(); c.arc(goodX - 6, y2 - 6, 7, 0, Math.PI * 2);
  c.fillStyle = 'rgba(255,255,255,0.75)';
  c.fill();
  c.restore();

  [trackL, trackR].forEach((px, idx) => {
    c.font = `600 13px ${FONT_MONO}`;
    c.fillStyle = 'rgba(56,189,248,0.72)';
    c.textAlign = 'center';
    c.fillText(idx === 0 ? 'STATE A' : 'STATE B', px, y2 + 36);
  });

  c.font = `700 15px ${FONT_MONO}`;
  c.fillStyle = '#10B981';
  c.fillText('✓ VELOCITY CONTINUOUS · INTERRUPTIBLE · GPU 60.0 FPS', (trackL + trackR) / 2, y2 - 44);
  c.restore();
}

// --- S04: LAW 1 — GPU-ONLY & SPRING PHYSICS OSCILLOSCOPE (Light Editorial) ---
function drawS04Law1Spring(c, t, u, dur) {
  c.save();
  drawPill(c, 84, 122, 'PHYSICAL LAW 01 / 03', {
    bg: '#EFF6FF', color: '#0052FF', border: 'rgba(0,82,255,0.22)', font: `700 14px ${FONT_MONO}`, h: 32,
  });
  c.font = `800 44px ${FONT_ZH}`;
  c.fillStyle = '#0B0D12';
  c.textAlign = 'left';
  c.textBaseline = 'top';
  c.fillText('铁律一：零重排弹簧物理', 324, 114);

  // Left Large Oscilloscope Card (1060 x 690)
  const ox = 84, oy = 186, ow = 1076, oh = 696;
  drawElevatedCard(c, ox, oy, ow, oh, 26, false);

  c.font = `700 24px ${FONT_ZH}`;
  c.fillStyle = '#0B0D12';
  c.fillText('实时运动曲线示波器 · Interruptible Spring vs Ease', ox + 34, oy + 30);

  // Legend
  c.fillStyle = '#0052FF'; c.fillRect(ox + 34, oy + 76, 22, 4);
  c.font = `600 15px ${FONT_MONO}`; c.fillStyle = '#0052FF';
  c.fillText('Continuity● Spring (ζ=0.65, ω=11.0)', ox + 66, oy + 70);
  c.fillStyle = '#94A3B8'; c.fillRect(ox + 440, oy + 76, 22, 4);
  c.fillStyle = '#64748B';
  c.fillText('Default AI (CSS ease-in-out)', ox + 472, oy + 70);

  // Plot region
  const gx = ox + 56, gy = oy + 124, gw = ow - 112, gh = 330;
  rrect(c, gx, gy, gw, gh, 16);
  c.fillStyle = '#F8FAFC';
  c.fill();
  c.strokeStyle = '#E2E8F0'; c.lineWidth = 1.2; c.stroke();

  // Horizontal grid lines (0%, 50%, 100% target)
  [0.2, 0.55, 0.85].forEach((f, i) => {
    const yy = gy + gh * f;
    c.strokeStyle = i === 0 ? 'rgba(0,82,255,0.28)' : 'rgba(15,23,42,0.06)';
    c.setLineDash(i === 0 ? [6, 6] : []);
    c.beginPath(); c.moveTo(gx + 16, yy); c.lineTo(gx + gw - 16, yy); c.stroke();
    c.setLineDash([]);
  });

  const yBase = gy + gh * 0.85;
  const yTarget = gy + gh * 0.20;
  const amp = yBase - yTarget;

  // Draw Default AI dashed curve
  c.beginPath();
  for (let i = 0; i <= 120; i++) {
    const p = i / 120;
    const xx = gx + 24 + p * (gw - 48);
    // Mid-flight click reversal at p = 0.58!
    let val;
    if (p < 0.58) val = easeInOutCubic(p / 0.58);
    else val = 1 - easeInOutCubic((p - 0.58) / 0.42);
    const yy = yBase - val * amp;
    if (i === 0) c.moveTo(xx, yy); else c.lineTo(xx, yy);
  }
  c.strokeStyle = '#94A3B8';
  c.lineWidth = 3;
  c.setLineDash([8, 6]);
  c.stroke();
  c.setLineDash([]);

  // Draw Continuity● Spring curve (smooth velocity handoff at reversal!)
  c.beginPath();
  for (let i = 0; i <= 160; i++) {
    const p = i / 160;
    const xx = gx + 24 + p * (gw - 48);
    let val;
    if (p < 0.58) {
      val = easeSpring(p / 0.58, 0.62, 10.5);
    } else {
      const rp = (p - 0.58) / 0.42;
      val = (1 - easeSpring(rp, 0.65, 10.5));
    }
    const yy = yBase - val * amp;
    if (i === 0) c.moveTo(xx, yy); else c.lineTo(xx, yy);
  }
  c.strokeStyle = '#0052FF';
  c.lineWidth = 4.5;
  c.stroke();

  // Mid-flight reversal marker
  const revX = gx + 24 + 0.58 * (gw - 48);
  c.strokeStyle = '#E53935'; c.lineWidth = 1.6; c.setLineDash([4, 4]);
  c.beginPath(); c.moveTo(revX, gy + 16); c.lineTo(revX, gy + gh - 16); c.stroke();
  c.setLineDash([]);
  drawPill(c, revX - 88, gy + 14, '中途反向点击 REVERSAL', {
    bg: '#FEE2E2', color: '#DC2626', font: `700 12px ${FONT_ZH}`, h: 26, padX: 12,
  });

  // Live animated playhead across curve
  const playU = (t * 0.24) % 1;
  const playX = gx + 24 + playU * (gw - 48);
  const valBad = playU < 0.58 ? easeInOutCubic(playU / 0.58) : 1 - easeInOutCubic((playU - 0.58) / 0.42);
  const valGood = playU < 0.58 ? easeSpring(playU / 0.58, 0.62, 10.5) : 1 - easeSpring((playU - 0.58) / 0.42, 0.65, 10.5);

  c.strokeStyle = 'rgba(0,82,255,0.28)'; c.lineWidth = 2;
  c.beginPath(); c.moveTo(playX, gy + 10); c.lineTo(playX, gy + gh - 10); c.stroke();

  c.beginPath(); c.arc(playX, yBase - valBad * amp, 7, 0, Math.PI * 2);
  c.fillStyle = '#94A3B8'; c.fill();
  c.beginPath(); c.arc(playX, yBase - valGood * amp, 10, 0, Math.PI * 2);
  c.fillStyle = '#0052FF'; c.fill();
  c.strokeStyle = '#FFFFFF'; c.lineWidth = 3; c.stroke();

  // Live physical moving beads underneath plot
  const bTrackL = gx + 170, bTrackR = gx + gw - 40;
  // Track 1: ease
  c.font = `600 15px ${FONT_MONO}`; c.fillStyle = '#64748B';
  c.fillText('EASE-IN-OUT', gx + 10, oy + 506);
  rrect(c, bTrackL, oy + 508, bTrackR - bTrackL, 12, 6);
  c.fillStyle = '#E2E8F0'; c.fill();
  c.beginPath(); c.arc(lerp(bTrackL, bTrackR, valBad), oy + 514, 15, 0, Math.PI * 2);
  c.fillStyle = '#94A3B8'; c.fill();

  // Track 2: spring
  c.font = `700 15px ${FONT_MONO}`; c.fillStyle = '#0052FF';
  c.fillText('SPRING 60FPS', gx + 10, oy + 576);
  rrect(c, bTrackL, oy + 578, bTrackR - bTrackL, 12, 6);
  c.fillStyle = '#DBEAFE'; c.fill();
  c.save();
  c.shadowColor = 'rgba(0,82,255,0.4)'; c.shadowBlur = 14;
  c.beginPath(); c.arc(lerp(bTrackL, bTrackR, valGood), oy + 584, 17, 0, Math.PI * 2);
  c.fillStyle = '#0052FF'; c.fill();
  c.restore();

  // Formula strip
  rrect(c, gx, oy + 626, gw, 44, 12);
  c.fillStyle = '#F1F5F9'; c.fill();
  c.font = `600 15px ${FONT_MONO}`; c.fillStyle = '#334155';
  c.fillText('F = -k · x - c · v    |    stiffness: 280 · damping: 24 · mass: 1.0', gx + 24, oy + 641);

  // Right Column: GPU Compositor Rule Card (640 x 696)
  const rx = 1196, ry = 186, rw = 640, rh = 696;
  drawElevatedCard(c, rx, ry, rw, rh, 26, false);

  c.font = `700 24px ${FONT_ZH}`; c.fillStyle = '#0B0D12';
  c.fillText('浏览器渲染管线铁律', rx + 34, ry + 32);
  c.font = `400 16px ${FONT_ZH}`; c.fillStyle = '#64748B';
  c.fillText('避开 CPU 布局与重绘，直通 GPU 合成线程', rx + 34, ry + 68);

  // Green GPU highway
  rrect(c, rx + 30, ry + 118, rw - 60, 240, 20);
  c.fillStyle = '#ECFDF5'; c.fill();
  c.strokeStyle = '#10B981'; c.lineWidth = 2; c.stroke();
  drawPill(c, rx + 52, ry + 140, '✓ GPU COMPOSITOR ONLY · 60 / 120 FPS', {
    bg: '#10B981', color: '#FFFFFF', font: `700 14px ${FONT_MONO}`, h: 30,
  });
  const okProps = ['transform: translate3d()', 'transform: scale()', 'opacity'];
  okProps.forEach((pr, i) => {
    rrect(c, rx + 52, ry + 188 + i * 48, rw - 104, 38, 10);
    c.fillStyle = '#FFFFFF'; c.fill();
    c.font = `600 17px ${FONT_MONO}`; c.fillStyle = '#065F46';
    c.fillText(pr, rx + 70, ry + 199 + i * 48);
  });

  // Red CPU forbidden zone
  rrect(c, rx + 30, ry + 390, rw - 60, 274, 20);
  c.fillStyle = '#FEF2F2'; c.fill();
  c.strokeStyle = '#EF4444'; c.lineWidth = 2; c.stroke();
  drawPill(c, rx + 52, ry + 412, '✕ STRICTLY FORBIDDEN · TRIGGERS REFLOW', {
    bg: '#EF4444', color: '#FFFFFF', font: `700 14px ${FONT_MONO}`, h: 30,
  });
  const badProps = ['width / height', 'top / left / margin', 'box-shadow anim', 'filter: blur() anim'];
  badProps.forEach((pr, i) => {
    rrect(c, rx + 52, ry + 460 + i * 46, rw - 104, 36, 10);
    c.fillStyle = '#FFFFFF'; c.fill();
    c.font = `600 16px ${FONT_MONO}`; c.fillStyle = '#991B1B';
    c.fillText(`✕  ${pr}`, rx + 70, ry + 470 + i * 46);
  });
  c.restore();
}

// --- S05: LAW 2 — ANTI-GHOSTING OPACITY WINDOW (Light Editorial) ---
function drawS05Law2Opacity(c, t, u, dur) {
  c.save();
  drawPill(c, 84, 122, 'PHYSICAL LAW 02 / 03', {
    bg: '#EFF6FF', color: '#0052FF', border: 'rgba(0,82,255,0.22)', font: `700 14px ${FONT_MONO}`, h: 32,
  });
  c.font = `800 44px ${FONT_ZH}`;
  c.fillStyle = '#0B0D12';
  c.textAlign = 'left';
  c.textBaseline = 'top';
  c.fillText('铁律二：防重影透明度错峰（0–30% / 50–100%）', 324, 114);

  // Synchronized scrub progress looping 0 -> 1 -> hold -> 0
  const cyc = (t * 0.28) % 1.4;
  const p = cyc <= 1.0 ? easeInOutCubic(cyc) : 1.0;

  // Left card: ❌ 50/50 Crossfade Ghosting
  const lx = 84, ty = 186, cw = 858, ch = 414;
  drawElevatedCard(c, lx, ty, cw, ch, 24, false, 'rgba(239,68,68,0.28)');
  drawPill(c, lx + 28, ty + 24, '✕ 常见错误：50/50 线性叠化（文字重影）', {
    bg: '#FEE2E2', color: '#DC2626', font: `700 16px ${FONT_ZH}`, h: 34,
  });

  // Morphing box inside left card (strictly clipped to container bounds!)
  const mW = lerp(380, 680, p), mH = lerp(136, 250, p);
  const mX = lx + (cw - mW) / 2, mY = ty + 84 + (300 - mH) / 2;
  drawElevatedCard(c, mX, mY, mW, mH, 20, false, '#E2E8F0');
  c.save();
  rrect(c, mX, mY, mW, mH, 20); c.clip();
  // Ghosting overlap: old opacity = 1-p, new opacity = p -> both ~0.5 in middle!
  c.save();
  c.globalAlpha = 1 - p;
  c.font = `700 25px ${FONT_ZH}`; c.fillStyle = '#0B0D12';
  c.fillText('项目摘要卡片 · Compact', mX + 26, mY + 34);
  c.font = `400 17px ${FONT_ZH}`; c.fillStyle = '#64748B';
  c.fillText('点击查看完整 GPU 性能分析报告...', mX + 26, mY + 76);
  c.restore();

  c.save();
  c.globalAlpha = p;
  c.font = `800 26px ${FONT_ZH}`; c.fillStyle = '#DC2626';
  c.fillText('详细诊断面板 · Expanded Detail', mX + 26, mY + 30);
  c.font = `500 17px ${FONT_ZH}`; c.fillStyle = '#334155';
  c.fillText('旧标题与新段落同时处于 50% 透明度，糊成一团重影！', mX + 26, mY + 78);
  c.restore();
  c.restore();

  if (p > 0.25 && p < 0.75) {
    drawPill(c, lx + cw - 250, ty + 24, '⚠ 重影冲突 GHOSTING', {
      bg: '#EF4444', color: '#FFFFFF', font: `700 14px ${FONT_ZH}`, h: 34,
    });
  }

  // Right card: ✓ Continuity● Staggered Window
  const rx = 978;
  drawElevatedCard(c, rx, ty, cw, ch, 24, false, 'rgba(0,82,255,0.28)');
  drawPill(c, rx + 28, ty + 24, '✓ Continuity● 错峰窗口（零重影）', {
    bg: '#DCFCE7', color: '#059669', font: `700 16px ${FONT_ZH}`, h: 34,
  });

  const sP = easeSpring(p, 0.72, 10.0);
  const rW = lerp(380, 680, sP), rH = lerp(136, 250, sP);
  const rX = rx + (cw - rW) / 2, rY = ty + 84 + (300 - rH) / 2;
  drawElevatedCard(c, rX, rY, rW, rH, 20, false, 'rgba(0,82,255,0.25)');
  c.save();
  rrect(c, rX, rY, rW, rH, 20); c.clip();

  // Old exits 0..0.30, Pure Morph 0.30..0.50, New enters 0.50..1.00
  const oldA = clamp(1 - p / 0.30, 0, 1);
  const newA = clamp((p - 0.50) / 0.45, 0, 1);
  if (oldA > 0.01) {
    c.save();
    c.globalAlpha = oldA;
    c.font = `700 25px ${FONT_ZH}`; c.fillStyle = '#0B0D12';
    c.fillText('项目摘要卡片 · Compact', rX + 26, rY + 34);
    c.font = `400 17px ${FONT_ZH}`; c.fillStyle = '#64748B';
    c.fillText('点击查看完整 GPU 性能分析报告...', rX + 26, rY + 76);
    c.restore();
  }
  if (newA > 0.01) {
    c.save();
    c.globalAlpha = newA;
    c.font = `800 26px ${FONT_ZH}`; c.fillStyle = '#0052FF';
    c.fillText('详细诊断面板 · Expanded Detail', rX + 26, rY + 30 + (1 - newA) * 10);
    c.font = `500 17px ${FONT_ZH}`; c.fillStyle = '#334155';
    c.fillText('容器先干净变形，再干脆呈现新内容 —— 零重影、极度利落！', rX + 26, rY + 78 + (1 - newA) * 10);
    rrect(c, rX + 26, rY + 132, rW - 52, 78, 12);
    c.fillStyle = '#EFF6FF'; c.fill();
    c.font = `600 14px ${FONT_MONO}`; c.fillStyle = '#0052FF';
    c.fillText('oldOpacity = 1 - clamp(t / 0.30)  |  newOpacity = clamp((t - 0.50) / 0.45)', rX + 40, rY + 162);
    c.restore();
  }
  c.restore();
  if (p >= 0.30 && p <= 0.50) {
    drawPill(c, rx + cw - 280, ty + 24, '✦ 纯容器形变留白区', {
      bg: '#0052FF', color: '#FFFFFF', font: `700 14px ${FONT_ZH}`, h: 34,
    });
  }

  // Bottom 3-Zone Interactive Timeline Visualizer
  const bx = 84, by = 626, bw = 1752, bh = 258;
  drawElevatedCard(c, bx, by, bw, bh, 24, false);
  c.font = `700 20px ${FONT_ZH}`; c.fillStyle = '#0B0D12';
  c.fillText('同步时间轴 · Staggered Opacity Choreography', bx + 34, by + 26);

  const tx0 = bx + 48, tw = bw - 96, ty0 = by + 78, th = 124;
  // Zone 1: 0-30%
  rrect(c, tx0, ty0, tw * 0.30 - 6, th, 14);
  c.fillStyle = 'rgba(239,68,68,0.09)'; c.fill();
  c.strokeStyle = 'rgba(239,68,68,0.35)'; c.lineWidth = 1.5; c.stroke();
  c.font = `700 18px ${FONT_ZH}`; c.fillStyle = '#DC2626';
  c.fillText('0% – 30% · 旧内容快速退场', tx0 + 22, ty0 + 22);
  c.font = `500 14px ${FONT_MONO}`; c.fillStyle = '#991B1B';
  c.fillText('opacity: 1 → 0 (fast exit)', tx0 + 22, ty0 + 54);

  // Zone 2: 30-50% Pure Morph Gap
  rrect(c, tx0 + tw * 0.30 + 6, ty0, tw * 0.20 - 12, th, 14);
  c.fillStyle = 'rgba(15,23,42,0.05)'; c.fill();
  c.strokeStyle = 'rgba(15,23,42,0.16)'; c.setLineDash([5, 5]); c.stroke(); c.setLineDash([]);
  c.font = `700 18px ${FONT_ZH}`; c.fillStyle = '#334155';
  c.fillText('30% – 50% · 留白形变', tx0 + tw * 0.30 + 24, ty0 + 22);
  c.font = `500 14px ${FONT_MONO}`; c.fillStyle = '#64748B';
  c.fillText('Zero text overlap', tx0 + tw * 0.30 + 24, ty0 + 54);

  // Zone 3: 50-100%
  rrect(c, tx0 + tw * 0.50 + 6, ty0, tw * 0.50 - 6, th, 14);
  c.fillStyle = 'rgba(0,82,255,0.08)'; c.fill();
  c.strokeStyle = 'rgba(0,82,255,0.35)'; c.lineWidth = 1.5; c.stroke();
  c.font = `700 18px ${FONT_ZH}`; c.fillStyle = '#0052FF';
  c.fillText('50% – 100% · 新内容干脆落位', tx0 + tw * 0.50 + 28, ty0 + 22);
  c.font = `500 14px ${FONT_MONO}`; c.fillStyle = '#1E40AF';
  c.fillText('opacity: 0 → 1 + translateY(8px → 0)', tx0 + tw * 0.50 + 28, ty0 + 54);

  // Live Vertical Scrubber
  const sx = tx0 + p * tw;
  c.strokeStyle = '#0052FF'; c.lineWidth = 3.5;
  c.beginPath(); c.moveTo(sx, ty0 - 12); c.lineTo(sx, ty0 + th + 14); c.stroke();
  c.beginPath(); c.arc(sx, ty0 - 12, 8, 0, Math.PI * 2);
  c.fillStyle = '#0052FF'; c.fill();
  c.font = `700 15px ${FONT_MONO}`; c.fillStyle = '#0052FF';
  c.textAlign = 'center';
  c.fillText(`t = ${Math.round(p * 100)}%`, sx, ty0 + th + 24);
  c.restore();
}

// --- S06: LAW 3 — CONCENTRIC CORNER RADII & OPTICAL ELEVATION (Light Editorial) ---
function drawS06Law3Geometry(c, t, u, dur) {
  c.save();
  drawPill(c, 84, 122, 'PHYSICAL LAW 03 / 03', {
    bg: '#EFF6FF', color: '#0052FF', border: 'rgba(0,82,255,0.22)', font: `700 14px ${FONT_MONO}`, h: 32,
  });
  c.font = `800 44px ${FONT_ZH}`;
  c.fillStyle = '#0B0D12';
  c.textAlign = 'left';
  c.textBaseline = 'top';
  c.fillText('铁律三：同心圆角几何与多层光学阴影', 324, 114);

  // Left: Zoomed Concentric Corner Blueprint (1060 x 696)
  const lx = 84, ly = 186, lw = 1060, lh = 696;
  drawElevatedCard(c, lx, ly, lw, lh, 26, false);

  c.font = `700 24px ${FONT_ZH}`; c.fillStyle = '#0B0D12';
  c.fillText('宏观圆角放大镜 · R_out = R_in + padding', lx + 34, ly + 28);

  // Sub-panel A: Bad Parallel Corners (R_out=56, R_in=56)
  const ax = lx + 36, ay = ly + 92, aw = 474, ah = 466;
  rrect(c, ax, ay, aw, ah, 20);
  c.fillStyle = '#FEF2F2'; c.fill();
  drawPill(c, ax + 22, ay + 20, '✕ 错误：内外相同圆角', {
    bg: '#EF4444', color: '#FFFFFF', font: `700 14px ${FONT_ZH}`, h: 30,
  });

  // Zoomed top-left corner mockup (BAD)
  const cx1 = ax + 78, cy1 = ay + 104;
  c.save();
  c.beginPath(); c.rect(ax + 24, ay + 74, aw - 48, 300); c.clip();
  rrect(c, cx1, cy1, 460, 360, 72);
  c.fillStyle = '#FFFFFF'; c.fill();
  c.strokeStyle = '#94A3B8'; c.lineWidth = 3; c.stroke();
  const pad = 42;
  rrect(c, cx1 + pad, cy1 + pad, 380, 280, 72); // SAME R=72 -> ugly pinched diagonal!
  c.fillStyle = '#FEE2E2'; c.fill();
  c.strokeStyle = '#EF4444'; c.lineWidth = 3; c.stroke();
  // Highlight pinched gap vs wide gap
  c.strokeStyle = '#DC2626'; c.lineWidth = 2.5;
  c.beginPath(); c.moveTo(cx1 + 21, cy1 + 21); c.lineTo(cx1 + pad + 21, cy1 + pad + 21); c.stroke();
  c.restore();

  c.font = `600 16px ${FONT_MONO}`; c.fillStyle = '#991B1B';
  c.fillText('R_out = 24px  ·  R_in = 24px', ax + 28, ay + 398);
  c.font = `400 16px ${FONT_ZH}`; c.fillStyle = '#7F1D1D';
  c.fillText('斜对角留白畸形膨胀，一眼廉价感', ax + 28, ay + 428);

  // Sub-panel B: Good Concentric Corners (R_out = R_in + pad)
  const bx2 = lx + 548, by2 = ly + 92;
  rrect(c, bx2, by2, aw, ah, 20);
  c.fillStyle = '#EFF6FF'; c.fill();
  drawPill(c, bx2 + 22, by2 + 20, '✓ 正确：严格同心圆角', {
    bg: '#0052FF', color: '#FFFFFF', font: `700 14px ${FONT_ZH}`, h: 30,
  });

  const cx2 = bx2 + 78, cy2 = by2 + 104;
  const animPad = 36 + 10 * Math.sin(t * 1.4);
  const rIn = 56;
  const rOut = rIn + animPad;
  c.save();
  c.beginPath(); c.rect(bx2 + 24, by2 + 74, aw - 48, 300); c.clip();
  rrect(c, cx2, cy2, 460, 360, rOut);
  c.fillStyle = '#FFFFFF'; c.fill();
  c.strokeStyle = '#0052FF'; c.lineWidth = 3.5; c.stroke();
  rrect(c, cx2 + animPad, cy2 + animPad, 380, 280, rIn);
  c.fillStyle = '#DBEAFE'; c.fill();
  c.strokeStyle = '#0284C7'; c.lineWidth = 3; c.stroke();

  // Shared geometric center crosshair!
  const centerX = cx2 + rOut, centerY = cy2 + rOut;
  c.strokeStyle = 'rgba(0,82,255,0.45)'; c.lineWidth = 1.6; c.setLineDash([5, 5]);
  c.beginPath(); c.moveTo(centerX, centerY); c.lineTo(centerX - rOut * 0.707, centerY - rOut * 0.707); c.stroke();
  c.beginPath(); c.moveTo(centerX, centerY); c.lineTo(centerX, cy2); c.stroke();
  c.beginPath(); c.moveTo(centerX, centerY); c.lineTo(cx2, centerY); c.stroke();
  c.setLineDash([]);
  c.beginPath(); c.arc(centerX, centerY, 6, 0, Math.PI * 2);
  c.fillStyle = '#0052FF'; c.fill();
  c.font = `700 13px ${FONT_MONO}`; c.fillStyle = '#0052FF';
  c.fillText('SHARED ORIGIN', centerX + 12, centerY - 6);
  c.restore();

  c.font = `600 16px ${FONT_MONO}`; c.fillStyle = '#0052FF';
  c.fillText(`R_out(${Math.round(rOut/3.2)}) = R_in(${Math.round(rIn/3.2)}) + pad(${Math.round(animPad/3.2)})`, bx2 + 28, by2 + 398);
  c.font = `400 16px ${FONT_ZH}`; c.fillStyle = '#1E3A8A';
  c.fillText('四边与对角厚度处处等距，光学顺眼', bx2 + 28, by2 + 428);

  // Formula bottom strip
  rrect(c, lx + 36, ly + 586, lw - 72, 76, 16);
  c.fillStyle = '#0B0D12'; c.fill();
  c.font = `700 19px ${FONT_MONO}`; c.fillStyle = '#38BDF8';
  c.textAlign = 'center';
  c.fillText('R_outer = R_inner + padding  ·  Apple HIG / Continuity● Geometry Standard', lx + lw / 2, ly + 615);
  c.textAlign = 'left';

  // Right: 3-Layer Optical Elevation Exploded Stack (656 x 696)
  const rx = 1180, ry = 186, rw = 656, rh = 696;
  drawElevatedCard(c, rx, ry, rw, rh, 26, false);
  c.font = `700 24px ${FONT_ZH}`; c.fillStyle = '#0B0D12';
  c.fillText('三层真实光学质感', rx + 34, ry + 28);
  c.font = `400 16px ${FONT_ZH}`; c.fillStyle = '#64748B';
  c.fillText('拒绝粗硬单层灰边框，让组件呼吸在画布上', rx + 34, ry + 64);

  // Live breathing exploded isometric card layers
  const exp = 0.5 + 0.5 * Math.sin(t * 1.15);
  const layers = [
    { name: 'Layer 1 · 漫反射环境影 Ambient', sub: '0 24px 48px rgba(15,23,42,0.08)', bg: 'rgba(15,23,42,0.07)', stroke: 'rgba(15,23,42,0.12)' },
    { name: 'Layer 2 · 接触硬影 Key Contact', sub: '0 2px 6px rgba(15,23,42,0.06)', bg: '#F8FAFC', stroke: 'rgba(15,23,42,0.15)' },
    { name: 'Layer 3 · 0.5px 顶部高光描边 Bevel', sub: 'inset 0 1px 0 rgba(255,255,255,0.9)', bg: '#FFFFFF', stroke: '#0052FF' },
  ];
  layers.forEach((lyItem, i) => {
    const yy = ry + 480 - i * (110 + exp * 28);
    c.save();
    c.shadowColor = i === 2 ? 'rgba(0,82,255,0.16)' : 'rgba(15,23,42,0.08)';
    c.shadowBlur = 24;
    c.shadowOffsetY = 12;
    rrect(c, rx + 58, yy, rw - 116, 114, 22);
    c.fillStyle = lyItem.bg; c.fill();
    c.restore();
    rrect(c, rx + 58, yy, rw - 116, 114, 22);
    c.strokeStyle = lyItem.stroke; c.lineWidth = i === 2 ? 2.2 : 1.4; c.stroke();
    c.font = `700 20px ${FONT_ZH}`; c.fillStyle = '#0B0D12';
    c.fillText(lyItem.name, rx + 84, yy + 28);
    c.font = `500 14px ${FONT_MONO}`; c.fillStyle = '#64748B';
    c.fillText(lyItem.sub, rx + 84, yy + 64);
  });
  c.restore();
}

// --- S07: 1.2 FLIP SHARED-ELEMENT CARD EXPAND LIVE SPLIT COMPARE (Light Editorial) ---
function drawS07FlipCompare(c, t, u, dur) {
  c.save();
  drawPill(c, 84, 120, 'STUDY 1.2 · SPATIAL CONTINUITY', {
    bg: '#EFF6FF', color: '#0052FF', border: 'rgba(0,82,255,0.22)', font: `700 14px ${FONT_MONO}`, h: 32,
  });
  c.font = `800 42px ${FONT_ZH}`; c.fillStyle = '#0B0D12';
  c.textAlign = 'left'; c.textBaseline = 'top';
  c.fillText('实战双屏对照：零毫秒弹窗 vs FLIP 共享元素展开', 402, 112);

  // Synced loop cycle (4.4s per loop)
  const loopT = (t % 4.4) / 4.4;
  // 0..0.18 cursor moves to card -> 0.20 click -> 0.22..0.52 open -> 0.52..0.72 hold -> 0.72..0.95 close
  let openProg = 0;
  if (loopT < 0.20) openProg = 0;
  else if (loopT < 0.52) openProg = easeSpring((loopT - 0.20) / 0.32, 0.72, 9.8);
  else if (loopT < 0.74) openProg = 1;
  else openProg = 1 - easeSpring((loopT - 0.74) / 0.22, 0.78, 9.8);

  const isHardOpen = (loopT >= 0.20 && loopT < 0.74);
  const clickPulse = loopT >= 0.18 && loopT < 0.26 ? (1 - (loopT - 0.18) / 0.08) : 0;

  const vw = 856, vh = 610, vy = 186;
  const panels = [
    { x: 84, bad: true, label: 'BEFORE · Default AI', tag: '0ms Hard Cut', accent: '#EF4444' },
    { x: 980, bad: false, label: 'AFTER · Continuity●', tag: '60fps FLIP Shared Element', accent: '#0052FF' },
  ];

  panels.forEach(pn => {
    drawElevatedCard(c, pn.x, vy, vw, vh, 24, false, pn.bad ? 'rgba(239,68,68,0.22)' : 'rgba(0,82,255,0.28)');
    // Header strip inside viewport
    rrect(c, pn.x, vy, vw, 56, 24);
    c.fillStyle = pn.bad ? '#FEF2F2' : '#EFF6FF'; c.fill();
    c.fillRect(pn.x, vy + 36, vw, 20);
    c.font = `700 18px ${FONT_EN}`; c.fillStyle = pn.bad ? '#DC2626' : '#0052FF';
    c.fillText(pn.label, pn.x + 28, vy + 18);
    drawPill(c, pn.x + vw - (pn.bad ? 166 : 254), vy + 12, pn.tag, {
      bg: '#FFFFFF', color: pn.accent, border: pn.bad ? 'rgba(239,68,68,0.3)' : 'rgba(0,82,255,0.3)',
      font: `600 13px ${FONT_MONO}`, h: 30, padX: 14,
    });

    // App grid canvas inside viewport
    const gx = pn.x + 32, gy = vy + 78, gw = vw - 64, gh = vh - 106;
    c.save();
    rrect(c, gx, gy, gw, gh, 18);
    c.fillStyle = '#F8FAFC'; c.fill();
    c.clip();

    // 2x2 grid of app cards (card index 0 is the target!)
    const cw = 368, ch = 222, cg = 22;
    const card0X = gx + 18, card0Y = gy + 18;
    const cards = [
      { title: 'Optical Engine v5', sub: 'WebGL2 SDF Shader · 60fps', col: '#0052FF', badge: 'LIVE' },
      { title: 'Audio Spatializer', sub: 'WebAudio 120 BPM Foley', col: '#10B981', badge: 'READY' },
      { title: 'Hardware Glyphs', sub: '17×17 LED Matrix Study', col: '#E53935', badge: '8.2' },
      { title: 'Agent Swarm UI', sub: 'Multi-node Topology', col: '#7C3AED', badge: '9.5' },
    ];
    cards.forEach((cd, idx) => {
      const colI = idx % 2, rowI = Math.floor(idx / 2);
      const cx = gx + 18 + colI * (cw + cg);
      const cy = gy + 18 + rowI * (ch + cg);
      if (!pn.bad && idx === 0 && openProg > 0.02) return; // Lifted out for FLIP!
      drawElevatedCard(c, cx, cy, cw, ch, 18, false);
      rrect(c, cx + 18, cy + 18, 44, 44, 12);
      c.fillStyle = cd.col; c.fill();
      c.font = `700 20px ${FONT_EN}`; c.fillStyle = '#0B0D12';
      c.fillText(cd.title, cx + 18, cy + 84);
      c.font = `400 15px ${FONT_EN}`; c.fillStyle = '#64748B';
      c.fillText(cd.sub, cx + 18, cy + 116);
      drawPill(c, cx + 18, cy + 164, cd.badge, {
        bg: '#F1F5F9', color: '#334155', font: `700 12px ${FONT_MONO}`, h: 26, padX: 12,
      });
    });

    // Backdrop dim
    const dimA = pn.bad ? (isHardOpen ? 0.42 : 0) : (openProg * 0.36);
    if (dimA > 0.01) {
      c.fillStyle = `rgba(15, 23, 42, ${dimA})`;
      c.fillRect(gx, gy, gw, gh);
    }

    // Expanded Card / Modal
    const destX = gx + 54, destY = gy + 36, destW = gw - 108, destH = gh - 72;
    if (pn.bad) {
      if (isHardOpen) {
        drawElevatedCard(c, destX, destY, destW, destH, 16, false, '#EF4444');
        c.font = `700 28px ${FONT_EN}`; c.fillStyle = '#0B0D12';
        c.fillText('Optical Engine v5', destX + 34, destY + 38);
        c.font = `500 18px ${FONT_ZH}`; c.fillStyle = '#DC2626';
        c.fillText('⚡ 0ms 凭空弹出：卡片与弹窗之间毫无空间联系', destX + 34, destY + 90);
        rrect(c, destX + 34, destY + 148, destW - 68, 220, 12);
        c.fillStyle = '#F1F5F9'; c.fill();
      }
    } else if (openProg > 0.005) {
      const fx = lerp(card0X, destX, openProg);
      const fy = lerp(card0Y, destY, openProg);
      const fw = lerp(cw, destW, openProg);
      const fh = lerp(ch, destH, openProg);
      const fr = lerp(18, 24, openProg);
      drawElevatedCard(c, fx, fy, fw, fh, fr, false, 'rgba(0,82,255,0.45)');
      // Shared icon smoothly scales & travels
      const icSz = lerp(44, 58, openProg);
      rrect(c, fx + lerp(18, 34, openProg), fy + lerp(18, 30, openProg), icSz, icSz, lerp(12, 16, openProg));
      c.fillStyle = '#0052FF'; c.fill();

      // Shared Title travels continuously!
      c.font = `700 ${Math.round(lerp(20, 30, openProg))}px ${FONT_EN}`;
      c.fillStyle = '#0B0D12';
      c.fillText('Optical Engine v5', fx + lerp(18, 112, openProg), fy + lerp(84, 34, openProg));

      // Staggered anti-ghosting body (only enters after 50%!)
      const bodyA = clamp((openProg - 0.45) / 0.48, 0, 1);
      if (bodyA > 0.01) {
        c.save();
        c.globalAlpha = bodyA;
        c.font = `500 18px ${FONT_ZH}`; c.fillStyle = '#0052FF';
        c.fillText('✓ 共享元素 FLIP：原卡片无缝生长为详情页，视线稳稳锁住', fx + 34, fy + 108);
        rrect(c, fx + 34, fy + 154, fw - 68, Math.max(40, fh - 190), 16);
        c.fillStyle = '#EFF6FF'; c.fill();
        c.font = `600 15px ${FONT_MONO}`; c.fillStyle = '#1E40AF';
        c.fillText('First -> Last -> Invert -> Play (transform-only GPU)', fx + 54, fy + 188);
        c.restore();
      }
    }

    // Synced cursor clicking target card
    const curX = lerp(gx + gw * 0.65, card0X + 180, smoothstep(0.0, 0.18, loopT));
    const curY = lerp(gy + gh * 0.72, card0Y + 115, smoothstep(0.0, 0.18, loopT));
    drawCursor(c, curX, curY, 1.0, clickPulse);
    c.restore();
  });

  // Shared live timeline scrubber underneath both viewports
  const scX = 84, scY = 824, scW = 1752, scH = 62;
  drawElevatedCard(c, scX, scY, scW, scH, 18, false);
  c.font = `700 15px ${FONT_MONO}`; c.fillStyle = '#0B0D12';
  c.fillText('SYNCED PLAYBACK', scX + 26, scY + 22);
  const trX = scX + 204, trW = scW - 350;
  rrect(c, trX, scY + 26, trW, 10, 5);
  c.fillStyle = '#E2E8F0'; c.fill();
  rrect(c, trX, scY + 26, trW * loopT, 10, 5);
  c.fillStyle = '#0052FF'; c.fill();
  c.beginPath(); c.arc(trX + trW * loopT, scY + 31, 10, 0, Math.PI * 2);
  c.fillStyle = '#FFFFFF'; c.fill();
  c.strokeStyle = '#0052FF'; c.lineWidth = 3.5; c.stroke();
  c.font = `600 15px ${FONT_MONO}`; c.fillStyle = '#475569';
  c.textAlign = 'right';
  c.fillText(`${(loopT * 4.4).toFixed(2)}s / 4.40s`, scX + scW - 24, scY + 22);
  c.restore();
}

// --- S08: 1.5 ZERO-REDRAW CHART EXPAND + 2.1 DYNAMIC ISLAND (Light Editorial) ---
function drawS08ChartIsland(c, t, u, dur) {
  c.save();
  drawPill(c, 84, 120, 'STUDIES 1.5 & 2.1 · HIGH-FREQUENCY UI', {
    bg: '#EFF6FF', color: '#0052FF', border: 'rgba(0,82,255,0.22)', font: `700 14px ${FONT_MONO}`, h: 32,
  });
  c.font = `800 42px ${FONT_ZH}`; c.fillStyle = '#0B0D12';
  c.textAlign = 'left'; c.textBaseline = 'top';
  c.fillText('零重绘图表展开  ×  自适应高度灵动岛', 460, 112);

  // LEFT STAGE: 1.5 Zero-Redraw Chart Expand
  const lx = 84, ly = 186, lw = 856, lh = 696;
  drawElevatedCard(c, lx, ly, lw, lh, 26, false);
  drawPill(c, lx + 28, ly + 26, '1.5 · ZERO-REDRAW CHART EXPAND', {
    bg: '#EFF6FF', color: '#0052FF', font: `700 14px ${FONT_MONO}`, h: 32,
  });

  const cLoop = (t * 0.24) % 1.4;
  const cExp = cLoop < 0.7 ? easeSpring(cLoop / 0.55, 0.70, 9.5) : 1 - easeSpring((cLoop - 0.85) / 0.50, 0.76, 9.5);
  const cp = clamp(cExp, 0, 1);

  const boxW = lerp(430, 760, cp);
  const boxH = lerp(176, 480, cp);
  const boxX = lx + (lw - boxW) / 2;
  const boxY = ly + 100 + (540 - boxH) / 2;
  drawElevatedCard(c, boxX, boxY, boxW, boxH, lerp(20, 26, cp), false, 'rgba(0,82,255,0.24)');

  c.font = `700 ${Math.round(lerp(18, 25, cp))}px ${FONT_ZH}`;
  c.fillStyle = '#0B0D12';
  c.fillText('GPU 帧率稳定性 · 7 Days', boxX + 28, boxY + 28);
  c.font = `800 ${Math.round(lerp(24, 34, cp))}px ${FONT_EN}`;
  c.fillStyle = '#0052FF';
  c.textAlign = 'right';
  c.fillText('99.4%', boxX + boxW - 28, boxY + 24);
  c.textAlign = 'left';

  // Gridlines fade in smoothly in second half
  const gridA = clamp((cp - 0.45) / 0.45, 0, 1);
  if (gridA > 0.02) {
    c.save(); c.globalAlpha = gridA;
    for (let g = 0; g < 4; g++) {
      const gy = boxY + 115 + g * 80;
      c.strokeStyle = 'rgba(15,23,42,0.07)'; c.lineWidth = 1;
      c.beginPath(); c.moveTo(boxX + 34, gy); c.lineTo(boxX + boxW - 34, gy); c.stroke();
    }
    c.restore();
  }

  // 7 Continuous Bars physically FLIP-expanding!
  const vals = [0.52, 0.68, 0.61, 0.84, 0.78, 0.92, 0.97];
  const days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'];
  const barAreaX = boxX + 42, barAreaW = boxW - 84;
  const barBottom = boxY + boxH - lerp(28, 56, cp);
  const maxBarH = lerp(64, 290, cp);
  vals.forEach((v, i) => {
    const slotW = barAreaW / 7;
    const bw = slotW * 0.62;
    const bx = barAreaX + i * slotW + (slotW - bw) / 2;
    const bh = v * maxBarH;
    rrect(c, bx, barBottom - bh, bw, bh, lerp(5, 10, cp));
    c.fillStyle = i === 6 ? '#0052FF' : (i >= 4 ? '#38BDF8' : '#CBD5E1');
    c.fill();
    if (gridA > 0.05) {
      c.save(); c.globalAlpha = gridA;
      c.font = `600 14px ${FONT_MONO}`; c.fillStyle = '#64748B'; c.textAlign = 'center';
      c.fillText(days[i], bx + bw / 2, barBottom + 18);
      c.fillStyle = i === 6 ? '#0052FF' : '#334155';
      c.fillText(`${Math.round(v * 60)}`, bx + bw / 2, barBottom - bh - 22);
      c.restore();
    }
  });
  c.textAlign = 'left';
  c.font = `500 16px ${FONT_ZH}`; c.fillStyle = '#64748B';
  c.fillText('柱条元素 DOM 零销毁重建，直接弹性拔高至完整视图', lx + 34, ly + lh - 46);

  // RIGHT STAGE: 2.1 Auto-Height Dynamic Island
  const rx = 980, ry = 186, rw = 856, rh = 696;
  drawElevatedCard(c, rx, ry, rw, rh, 26, false);
  drawPill(c, rx + 28, ry + 26, '2.1 · AUTO-HEIGHT DYNAMIC ISLAND', {
    bg: '#F3E8FF', color: '#7C3AED', font: `700 14px ${FONT_MONO}`, h: 32,
  });

  // Sleek iPhone-pro top bezel frame
  const phX = rx + 118, phY = ry + 108, phW = 620, phH = 510;
  drawElevatedCard(c, phX, phY, phW, phH, 48, false, 'rgba(15,23,42,0.14)');
  rrect(c, phX + 14, phY + 14, phW - 28, phH - 28, 38);
  c.fillStyle = '#F8FAFC'; c.fill();

  // 3-State Dynamic Island cycle (6s period)
  const stT = (t % 6.0);
  let iw, ih, ir, stateIdx;
  if (stT < 1.8) {
    stateIdx = 0;
    const p0 = easeSpring(clamp(stT / 0.55, 0, 1), 0.66, 10.5);
    iw = lerp(500, 200, p0); ih = lerp(176, 54, p0); ir = lerp(38, 27, p0);
  } else if (stT < 3.9) {
    stateIdx = 1;
    const p1 = easeSpring(clamp((stT - 1.8) / 0.55, 0, 1), 0.64, 10.5);
    iw = lerp(200, 386, p1); ih = lerp(54, 74, p1); ir = lerp(27, 37, p1);
  } else {
    stateIdx = 2;
    const p2 = easeSpring(clamp((stT - 3.9) / 0.55, 0, 1), 0.64, 10.0);
    iw = lerp(386, 500, p2); ih = lerp(74, 176, p2); ir = lerp(37, 38, p2);
  }
  const ix = phX + (phW - iw) / 2;
  const iy = phY + 34;

  c.save();
  c.shadowColor = 'rgba(0,0,0,0.34)'; c.shadowBlur = 32; c.shadowOffsetY = 14;
  rrect(c, ix, iy, iw, ih, ir);
  c.fillStyle = '#050608'; c.fill();
  c.restore();

  // Inner Dynamic Island Content
  c.save();
  rrect(c, ix, iy, iw, ih, ir);
  c.clip();
  if (stateIdx === 0) {
    // Idle pill: glowing camera dot + pulse
    c.beginPath(); c.arc(ix + iw - 32, iy + ih / 2, 7, 0, Math.PI * 2);
    c.fillStyle = '#10B981'; c.fill();
    c.font = `600 14px ${FONT_MONO}`; c.fillStyle = 'rgba(255,255,255,0.65)';
    c.fillText('IDLE · 60fps', ix + 24, iy + ih / 2 - 7);
  } else if (stateIdx === 1) {
    const a1 = smoothstep(2.05, 2.35, stT);
    c.globalAlpha = a1;
    // Waveform bars + timer
    for (let b = 0; b < 7; b++) {
      const hBar = 10 + 22 * Math.abs(Math.sin(t * 7.5 + b * 0.9));
      rrect(c, ix + 28 + b * 9, iy + ih / 2 - hBar / 2, 5, hBar, 2.5);
      c.fillStyle = '#38BDF8'; c.fill();
    }
    c.font = `600 17px ${FONT_ZH}`; c.fillStyle = '#FFFFFF';
    c.fillText('正在渲染 60fps 帧序列', ix + 106, iy + ih / 2 - 9);
    c.font = `700 16px ${FONT_MONO}`; c.fillStyle = '#38BDF8';
    c.textAlign = 'right';
    c.fillText('01:42', ix + iw - 26, iy + ih / 2 - 8);
    c.textAlign = 'left';
  } else {
    const a2 = smoothstep(4.15, 4.45, stT);
    c.globalAlpha = a2;
    c.beginPath(); c.arc(ix + 46, iy + 54, 22, 0, Math.PI * 2);
    c.fillStyle = 'rgba(16,185,129,0.22)'; c.fill();
    c.font = `700 22px ${FONT_EN}`; c.fillStyle = '#10B981';
    c.textAlign = 'center'; c.fillText('✓', ix + 46, iy + 43);
    c.textAlign = 'left';
    c.font = `700 21px ${FONT_ZH}`; c.fillStyle = '#FFFFFF';
    c.fillText('Continuity● 部署成功', ix + 84, iy + 32);
    c.font = `500 15px ${FONT_MONO}`; c.fillStyle = 'rgba(255,255,255,0.62)';
    c.fillText('Edge CDN · 38 Regions · 12ms', ix + 84, iy + 64);
    // Action pills inside island
    drawPill(c, ix + 28, iy + 114, '打开标本馆 Open Studio', {
      bg: '#FFFFFF', color: '#0B0D12', font: `700 15px ${FONT_ZH}`, h: 38, padX: 20,
    });
    drawPill(c, ix + 256, iy + 114, '复制 Skill', {
      bg: 'rgba(255,255,255,0.14)', color: '#FFFFFF', font: `600 15px ${FONT_ZH}`, h: 38, padX: 20,
    });
  }
  c.restore();

  // State indicator dots inside phone bottom
  const stNames = ['01 Idle', '02 Live Wave', '03 Rich Card'];
  stNames.forEach((sn, i) => {
    const sx = phX + 106 + i * 150;
    drawPill(c, sx, phY + phH - 82, sn, {
      bg: i === stateIdx ? '#0B0D12' : '#E2E8F0',
      color: i === stateIdx ? '#FFFFFF' : '#64748B',
      font: `600 13px ${FONT_MONO}`, h: 30, padX: 16,
    });
  });

  c.font = `500 16px ${FONT_ZH}`; c.fillStyle = '#64748B';
  c.fillText('宽高与圆角随内容量弹簧联动，状态切换如液滴自然呼吸', rx + 34, ry + lh - 46);
  c.restore();
}

// --- S09: 2.2 MORPH BUTTON + 3.3 MAGNETIC CURSOR + 3.4 GAUSSIAN DOCK (Light Editorial) ---
function drawS09MorphDock(c, t, u, dur) {
  c.save();
  drawPill(c, 84, 120, 'STUDIES 2.2 · 3.3 · 3.4 · TACTILE PHYSICS', {
    bg: '#FFF7ED', color: '#EA580C', border: 'rgba(234,88,12,0.26)', font: `700 14px ${FONT_MONO}`, h: 32,
  });
  c.font = `800 42px ${FONT_ZH}`; c.fillStyle = '#0B0D12';
  c.textAlign = 'left'; c.textBaseline = 'top';
  c.fillText('触感物理：磁吸变形按钮  ×  高斯放大程序坞', 470, 112);

  // TOP STAGE: 2.2 Morphing Action Button + 3.3 Magnetic Cursor
  const tx = 84, ty = 186, tw = 1752, th = 318;
  drawElevatedCard(c, tx, ty, tw, th, 26, false);
  drawPill(c, tx + 28, ty + 24, '2.2 & 3.3 · MAGNETIC PULL + IN-PLACE MORPH BUTTON', {
    bg: '#FFF7ED', color: '#EA580C', font: `700 14px ${FONT_MONO}`, h: 30,
  });

  const mLoop = (t % 4.8) / 4.8; // 0..0.28 approach + pull, 0.28..0.34 click, 0.34..0.62 spinner, 0.62..0.90 success, 0.90..1 reset
  const btnCX = tx + tw / 2, btnCY = ty + 178;
  // Cursor approaches from left-bottom
  let curX, curY, pullX = 0, pullY = 0, press = 0;
  if (mLoop < 0.28) {
    const a = easeInOutCubic(mLoop / 0.28);
    curX = lerp(btnCX - 260, btnCX + 24, a);
    curY = lerp(btnCY + 65, btnCY + 10, a);
  } else {
    curX = lerp(btnCX + 24, btnCX + 180, smoothstep(0.40, 0.65, mLoop));
    curY = lerp(btnCY + 10, btnCY + 58, smoothstep(0.40, 0.65, mLoop));
  }
  const dist = Math.hypot(curX - btnCX, curY - btnCY);
  if (dist < 170) {
    const f = (1 - dist / 170) * 0.24;
    pullX = (curX - btnCX) * f;
    pullY = (curY - btnCY) * f;
  }
  if (mLoop >= 0.27 && mLoop < 0.35) press = Math.sin(((mLoop - 0.27) / 0.08) * Math.PI);

  // Button geometry morphing across states
  let bw = 276, bh = 74, bg = '#0B0D12', label = 'Deploy to Production';
  if (mLoop >= 0.34 && mLoop < 0.62) {
    const p1 = easeSpring(clamp((mLoop - 0.34) / 0.14, 0, 1), 0.72, 11);
    bw = lerp(276, 74, p1);
    bg = '#0052FF';
    label = '';
  } else if (mLoop >= 0.62 && mLoop < 0.92) {
    const p2 = easeSpring(clamp((mLoop - 0.62) / 0.14, 0, 1), 0.66, 10.5);
    bw = lerp(74, 316, p2);
    bg = '#059669';
    label = '✓ Deployed in 1.2s';
  } else if (mLoop >= 0.92) {
    const p3 = easeSpring((mLoop - 0.92) / 0.08, 0.75, 10);
    bw = lerp(316, 276, p3);
    bg = '#0B0D12';
  }

  // Magnetic field rings
  if (dist < 170) {
    c.beginPath(); c.arc(btnCX + pullX, btnCY + pullY, 130, 0, Math.PI * 2);
    c.strokeStyle = 'rgba(234,88,12,0.16)'; c.lineWidth = 1.5; c.setLineDash([6, 6]); c.stroke(); c.setLineDash([]);
  }

  // Render button
  c.save();
  c.translate(btnCX + pullX, btnCY + pullY);
  const sc = 1 - 0.05 * press;
  c.scale(sc, sc);
  c.shadowColor = 'rgba(15,23,42,0.22)'; c.shadowBlur = 24; c.shadowOffsetY = 10;
  rrect(c, -bw / 2, -bh / 2, bw, bh, bh / 2);
  c.fillStyle = bg; c.fill();
  c.shadowColor = 'transparent';

  if (mLoop >= 0.34 && mLoop < 0.62) {
    // Smooth rotating GPU spinner
    c.strokeStyle = '#FFFFFF'; c.lineWidth = 4; c.lineCap = 'round';
    const ang = t * 9.0;
    c.beginPath(); c.arc(0, 0, 16, ang, ang + Math.PI * 1.45); c.stroke();
  } else {
    c.font = `700 22px ${FONT_EN}`; c.fillStyle = '#FFFFFF';
    c.textAlign = 'center'; c.textBaseline = 'middle';
    c.fillText(label, 0, 1);
  }
  c.restore();

  // State progress labels on sides
  c.font = `600 15px ${FONT_MONO}`; c.fillStyle = '#64748B'; c.textAlign = 'left';
  c.fillText(`MAGNETIC OFFSET: (${pullX.toFixed(1)}px, ${pullY.toFixed(1)}px)`, tx + 32, ty + th - 36);
  c.textAlign = 'right';
  c.fillText('IDLE → PULL → PRESS → SPINNER → SUCCESS', tx + tw - 32, ty + th - 36);
  c.textAlign = 'left';

  drawCursor(c, curX, curY, 1.08, press);

  // BOTTOM STAGE: 3.4 Gaussian Magnification Dock
  const dy = 532, dh = 352;
  drawElevatedCard(c, tx, dy, tw, dh, 26, false);
  drawPill(c, tx + 28, dy + 24, '3.4 · GAUSSIAN MAGNIFICATION DOCK   scale(d) = 1 + A · exp(-d² / 2σ²)', {
    bg: '#EFF6FF', color: '#0052FF', font: `700 14px ${FONT_MONO}`, h: 30,
  });

  // Sweeping cursor across 9 edition icons
  const dockIcons = [
    { k: '1.0', n: 'Spatial', col: '#0052FF' },
    { k: '2.0', n: 'State', col: '#7C3AED' },
    { k: '3.0', n: 'Tactile', col: '#EA580C' },
    { k: '4.0', n: 'Type', col: '#0D9F6E' },
    { k: '5.0', n: 'Optics', col: '#0284C7' },
    { k: '6.0', n: 'Audio', col: '#E11D48' },
    { k: '7.0', n: 'Desktop', col: '#4F46E5' },
    { k: '8.0', n: 'Hardware', col: '#1E293B' },
    { k: '9.0', n: 'Agent', col: '#059669' },
  ];
  const sweep = 0.5 + 0.48 * Math.sin(t * 1.15 - 0.6);
  const dockCenterY = dy + 236;
  const baseSpacing = 118;
  const dockLeft = tx + tw / 2 - ((dockIcons.length - 1) * baseSpacing) / 2;
  const mouseX = lerp(dockLeft - 50, dockLeft + (dockIcons.length - 1) * baseSpacing + 50, sweep);

  // Draw live subtle mathematical Gaussian curve behind the icons!
  const sigma = 155;
  c.beginPath();
  for (let gx = dockLeft - 140; gx <= dockLeft + 8 * baseSpacing + 140; gx += 8) {
    const d = gx - mouseX;
    const gVal = Math.exp(-(d * d) / (2 * sigma * sigma));
    const gy = dockCenterY - 40 - gVal * 108;
    if (gx === dockLeft - 140) c.moveTo(gx, gy); else c.lineTo(gx, gy);
  }
  c.strokeStyle = 'rgba(0,82,255,0.28)'; c.lineWidth = 2.5; c.setLineDash([7, 6]); c.stroke(); c.setLineDash([]);

  // Frosted Dock Tray
  const trayW = 1180, trayH = 104;
  rrect(c, (W - trayW) / 2, dockCenterY - 38, trayW, trayH, 32);
  c.fillStyle = 'rgba(241, 245, 249, 0.92)'; c.fill();
  c.strokeStyle = 'rgba(15, 23, 42, 0.10)'; c.lineWidth = 1.5; c.stroke();

  // Compute magnified positions
  dockIcons.forEach((ic, idx) => {
    const bx = dockLeft + idx * baseSpacing;
    const d = bx - mouseX;
    const g = Math.exp(-(d * d) / (2 * sigma * sigma));
    const scale = 1.0 + 0.72 * g;
    const sz = 68 * scale;
    const liftY = g * 46;
    const ix = bx + Math.sign(d) * Math.min(Math.abs(d), 22) * g * 0.25;
    const iy = dockCenterY + 12 - liftY - sz / 2;

    c.save();
    c.shadowColor = 'rgba(15,23,42,0.18)'; c.shadowBlur = 18 + g * 14; c.shadowOffsetY = 8 + g * 6;
    rrect(c, ix - sz / 2, iy, sz, sz, sz * 0.26);
    c.fillStyle = ic.col; c.fill();
    c.restore();

    // Inner glass top shine
    rrect(c, ix - sz / 2 + 2, iy + 2, sz - 4, sz * 0.42, sz * 0.22);
    c.fillStyle = 'rgba(255,255,255,0.20)'; c.fill();

    c.font = `800 ${Math.round(20 * scale)}px ${FONT_MONO}`;
    c.fillStyle = '#FFFFFF'; c.textAlign = 'center'; c.textBaseline = 'middle';
    c.fillText(ic.k, ix, iy + sz / 2 + 1);

    if (g > 0.80) {
      c.save(); c.globalAlpha = clamp((g - 0.80) / 0.18, 0, 1);
      c.font = `600 13px ${FONT_EN}`;
      const pillW = c.measureText(ic.n).width + 32;
      drawPill(c, ix - pillW / 2, iy - 38, ic.n, {
        bg: '#0B0D12', color: '#FFFFFF', font: `600 13px ${FONT_EN}`, h: 26, padX: 16,
      });
      c.restore();
    }
  });

  drawCursor(c, mouseX, dockCenterY + 24, 1.05, 0);
  c.restore();
}

// --- S10: EDITION 5.0 LIVE LIQUID GLASS REFRACTIVE LENS (Dark Optical Theater) ---
function drawS10OpticsLens(c, t, u, dur) {
  c.save();
  drawPill(c, 84, 118, 'EDITION 5.0 · REAL-TIME WEBGL2 OPTICS', {
    bg: 'rgba(56,189,248,0.14)', color: '#38BDF8', border: 'rgba(56,189,248,0.34)', font: `700 14px ${FONT_MONO}`, h: 32,
  });
  c.font = `800 42px ${FONT_ZH}`; c.fillStyle = '#FFFFFF';
  c.textAlign = 'left'; c.textBaseline = 'top';
  c.fillText('实时光学透镜：有向距离场折射与色散', 468, 110);

  // LEFT HERO: Live 60fps Optical Liquid Glass Pill refracting real crisp specimen background!
  const sx = 84, sy = 184, sw = 1020, sh = 640;
  // 1) Render base crisp specimen into offscreen lensSrcCanvas
  const sc = lensSrcCtx;
  sc.clearRect(0, 0, sw, sh);
  sc.fillStyle = '#F5F6F8';
  sc.fillRect(0, 0, sw, sh);
  // Subtle grid
  sc.strokeStyle = 'rgba(15,23,42,0.05)'; sc.lineWidth = 1;
  for (let gx = 0; gx < sw; gx += 40) { sc.beginPath(); sc.moveTo(gx, 0); sc.lineTo(gx, sh); sc.stroke(); }
  for (let gy = 0; gy < sh; gy += 40) { sc.beginPath(); sc.moveTo(0, gy); sc.lineTo(sw, gy); sc.stroke(); }

  // Soft pastel liquid aurora orbs behind typography (exact Continuity● 5.1 look!)
  const a1 = sc.createRadialGradient(340, 210, 20, 340, 210, 290);
  a1.addColorStop(0, 'rgba(56, 189, 248, 0.52)'); a1.addColorStop(1, 'rgba(56,189,248,0)');
  sc.fillStyle = a1; sc.fillRect(0, 0, sw, sh);
  const a2 = sc.createRadialGradient(680, 390, 20, 680, 390, 300);
  a2.addColorStop(0, 'rgba(251, 146, 60, 0.45)'); a2.addColorStop(1, 'rgba(251,146,60,0)');
  sc.fillStyle = a2; sc.fillRect(0, 0, sw, sh);

  sc.font = `700 20px ${FONT_MONO}`; sc.fillStyle = '#334155';
  sc.textAlign = 'left'; sc.textBaseline = 'top';
  sc.fillText('OPTICAL STUDY 05.1 · GLSL ES 3.00', 58, 54);
  sc.font = `800 128px ${FONT_EN}`; sc.fillStyle = '#0B0D12';
  sc.fillText('Refraction', 54, 198);
  sc.font = `500 36px ${FONT_EN}`; sc.fillStyle = '#475569';
  sc.fillText('Convex SDF · RGB Dispersion · Fresnel', 58, 366);

  // 5 signature color swatches
  const swatches = ['#0B0D12', '#2563EB', '#10B981', '#F59E0B', '#EF4444'];
  swatches.forEach((col, i) => {
    rrect(sc, 58 + i * 98, 456, 78, 22, 11);
    sc.fillStyle = col; sc.fill();
  });

  // Draw offscreen specimen onto main canvas inside obsidian theater frame
  c.save();
  c.shadowColor = 'rgba(56,189,248,0.20)'; c.shadowBlur = 44; c.shadowOffsetY = 18;
  rrect(c, sx, sy, sw, sh, 26);
  c.fillStyle = '#FFFFFF'; c.fill();
  c.restore();

  c.save();
  rrect(c, sx, sy, sw, sh, 26);
  c.clip();
  c.drawImage(lensSrcCanvas, sx, sy);

  // 2) Live Gliding Liquid Glass Lens Pill!
  const lx = 490 + 235 * Math.sin(t * 0.95);
  const ly = 286 + 54 * Math.cos(t * 0.72);
  const lw = 356, lh = 178, lr = 89;

  // Floating caustic shadow beneath lens
  c.save();
  c.shadowColor = 'rgba(15, 23, 42, 0.28)';
  c.shadowBlur = 34; c.shadowOffsetY = 22;
  rrect(c, sx + lx - lw / 2, sy + ly - lh / 2, lw, lh, lr);
  c.fillStyle = 'rgba(255,255,255,0.08)'; c.fill();
  c.restore();

  // Chromatic RGB Edge Dispersion + Convex 1.24x Magnification inside Pill Clip!
  c.save();
  rrect(c, sx + lx - lw / 2, sy + ly - lh / 2, lw, lh, lr);
  c.clip();

  // Base convex zoom
  const mag = 1.24;
  c.drawImage(
    lensSrcCanvas,
    lx - lw / (2 * mag), ly - lh / (2 * mag), lw / mag, lh / mag,
    sx + lx - lw / 2, sy + ly - lh / 2, lw, lh
  );

  // Subtle Red / Cyan chromatic edge shift along outer bevel ring
  c.save();
  c.globalAlpha = 0.24;
  c.globalCompositeOperation = 'multiply';
  c.drawImage(
    lensSrcCanvas,
    lx - lw / (2 * 1.32) - 8, ly - lh / (2 * 1.32), lw / 1.32, lh / 1.32,
    sx + lx - lw / 2, sy + ly - lh / 2, lw, lh
  );
  c.restore();

  // Internal curved glass caustic tint & rim glow
  const lg = c.createLinearGradient(sx + lx - lw / 2, sy + ly - lh / 2, sx + lx + lw / 2, sy + ly + lh / 2);
  lg.addColorStop(0, 'rgba(255,255,255,0.44)');
  lg.addColorStop(0.25, 'rgba(255,255,255,0.06)');
  lg.addColorStop(0.75, 'rgba(56,189,248,0.05)');
  lg.addColorStop(1, 'rgba(255,255,255,0.34)');
  c.fillStyle = lg;
  c.fillRect(sx + lx - lw / 2, sy + ly - lh / 2, lw, lh);

  // Dual directional chromatic rim ring
  rrect(c, sx + lx - lw / 2 + 4, sy + ly - lh / 2 + 4, lw - 8, lh - 8, lr - 4);
  c.strokeStyle = 'rgba(239, 68, 68, 0.32)'; c.lineWidth = 5; c.stroke();
  rrect(c, sx + lx - lw / 2 + 7, sy + ly - lh / 2 + 7, lw - 14, lh - 14, lr - 7);
  c.strokeStyle = 'rgba(56, 189, 248, 0.36)'; c.lineWidth = 4; c.stroke();
  c.restore();

  // Crisp Fresnel specular outer glass rim
  rrect(c, sx + lx - lw / 2, sy + ly - lh / 2, lw, lh, lr);
  c.strokeStyle = 'rgba(255,255,255,0.92)'; c.lineWidth = 2.6; c.stroke();

  // Subtle top specular highlight arc
  c.beginPath();
  c.moveTo(sx + lx - lw / 2 + lr, sy + ly - lh / 2 + 4);
  c.lineTo(sx + lx + lw / 2 - lr, sy + ly - lh / 2 + 4);
  c.strokeStyle = 'rgba(255,255,255,0.95)'; c.lineWidth = 3; c.stroke();

  // Floating badge inside stage
  drawPill(c, sx + sw - 196, sy + 24, 'LIVE SDF LENS', {
    bg: 'rgba(11,13,18,0.82)', color: '#FFFFFF', font: `700 13px ${FONT_MONO}`, h: 32, dot: '#38BDF8',
  });
  c.restore();

  // RIGHT PANEL: Real Optics Chapter Screenshot + GLSL Shader Recipe Card
  const rx = 1138, ry = 184, rw = 698;
  drawMacScreenshot(c, IMGS.optics_spread, rx, ry, rw, 424, {
    dark: true,
    title: 'Continuity● — Edition 5.0 Real-Time Optics',
    zoom: 1.06 + 0.04 * u,
    panX: -0.1,
    panY: -0.12 + 0.24 * u,
    r: 22,
  });

  drawElevatedCard(c, rx, ry + 448, rw, 244, 22, true, 'rgba(56,189,248,0.28)');
  c.font = `700 18px ${FONT_ZH}`; c.fillStyle = '#38BDF8';
  c.fillText('核心着色器公式 · GLSL ES 3.00', rx + 26, ry + 474);
  const codeLines = [
    'float d = sdRoundedBox(p, halfSize, radius);',
    'vec2  n = normalize(gradSDF(p));  // convex bevel normal',
    'float r = sampleBg(uv + n * 1.12 * refractAmt).r;',
    'float g = sampleBg(uv + n * 1.00 * refractAmt).g;',
    'float b = sampleBg(uv + n * 0.88 * refractAmt).b;',
  ];
  c.font = `500 14px ${FONT_MONO}`;
  codeLines.forEach((ln, i) => {
    c.fillStyle = i >= 2 ? '#7DD3FC' : '#CBD5E1';
    c.fillText(ln, rx + 26, ry + 514 + i * 30);
  });
  c.restore();
}

// --- S11: 5.2 FLUTED RIBBED GLASS + 5.3 ELASTIC NODE WIRE (Dark Optical Theater) ---
function drawS11FlutedWire(c, t, u, dur) {
  c.save();
  drawPill(c, 84, 118, 'STUDIES 5.2 & 5.3 · ARCHITECTURAL OPTICS', {
    bg: 'rgba(56,189,248,0.14)', color: '#38BDF8', border: 'rgba(56,189,248,0.34)', font: `700 14px ${FONT_MONO}`, h: 32,
  });
  c.font = `800 42px ${FONT_ZH}`; c.fillStyle = '#FFFFFF';
  c.textAlign = 'left'; c.textBaseline = 'top';
  c.fillText('长虹玻璃柱面折射  ×  弹性贝塞尔节点连线', 494, 110);

  // LEFT: Live 5.2 Fluted Ribbed Glass Curtain
  const fx = 84, fy = 186, fw = 820, fh = 650;
  const fc = fluteSrcCtx;
  fc.fillStyle = '#07090E'; fc.fillRect(0, 0, fw, fh);
  // Luminous glowing cobalt-orange sphere behind glass
  const orbX = fw * 0.48 + 42 * Math.sin(t * 0.85);
  const orbY = fh * 0.48 + 18 * Math.cos(t * 0.65);
  const og = fc.createRadialGradient(orbX, orbY, 12, orbX, orbY, 210);
  og.addColorStop(0, '#FB923C');
  og.addColorStop(0.36, '#EA580C');
  og.addColorStop(0.68, '#2563EB');
  og.addColorStop(1, 'rgba(37,99,235,0)');
  fc.fillStyle = og;
  fc.beginPath(); fc.arc(orbX, orbY, 220, 0, Math.PI * 2); fc.fill();

  fc.font = `800 108px ${FONT_EN}`; fc.fillStyle = '#FFFFFF';
  fc.textAlign = 'center'; fc.textBaseline = 'middle';
  fc.fillText('FLUTED', fw * 0.5, fh * 0.54);
  fc.font = `600 17px ${FONT_MONO}`; fc.fillStyle = 'rgba(255,255,255,0.72)';
  fc.fillText('ARCHITECTURAL RIBBED GLASS CURTAIN · 5.2', fw * 0.5, fh * 0.72);

  drawElevatedCard(c, fx, fy, fw, fh, 26, true, 'rgba(255,255,255,0.14)');
  c.save();
  rrect(c, fx, fy, fw, fh, 26); c.clip();
  c.drawImage(fluteSrcCanvas, fx, fy);

  // Sliding Fluted Ribbed Glass Panel from right across center!
  const splitX = fw * (0.46 + 0.24 * Math.sin(t * 0.75));
  const fluteW = 28;
  for (let x = splitX; x < fw; x += fluteW) {
    const rw = Math.min(fluteW, fw - x);
    // Cylindrical refraction: shift source slice horizontally + compress slightly
    const srcX = clamp(x - 16, 0, fw - rw);
    c.drawImage(fluteSrcCanvas, srcX, 0, rw * 0.78, fh, fx + x, fy, rw, fh);
    // Ribbed cylindrical glass shading & specular line
    const fg = c.createLinearGradient(fx + x, 0, fx + x + rw, 0);
    fg.addColorStop(0.0, 'rgba(255,255,255,0.22)');
    fg.addColorStop(0.18, 'rgba(255,255,255,0.03)');
    fg.addColorStop(0.55, 'rgba(0,0,0,0.22)');
    fg.addColorStop(0.88, 'rgba(255,255,255,0.14)');
    fg.addColorStop(1.0, 'rgba(0,0,0,0.42)');
    c.fillStyle = fg;
    c.fillRect(fx + x, fy, rw, fh);
  }
  // Crisp glass edge divider line
  c.fillStyle = 'rgba(255,255,255,0.88)';
  c.fillRect(fx + splitX - 1.5, fy, 3, fh);
  drawPill(c, fx + 24, fy + 24, '5.2 · FLUTED GLASS SHADER', {
    bg: 'rgba(11,13,18,0.82)', color: '#FFFFFF', border: 'rgba(255,255,255,0.16)', font: `700 13px ${FONT_MONO}`, h: 32,
  });
  c.restore();

  // RIGHT TOP: Real Live Studio Theater Screenshot
  const rx = 940, rw = 896;
  drawMacScreenshot(c, IMGS.studio, rx, fy, rw, 358, {
    dark: true,
    title: 'Continuity● Live Studio — Compare · Prompt · Motion Curve',
    zoom: 1.03 + 0.04 * u,
    panY: -0.05,
    r: 22,
  });

  // RIGHT BOTTOM: Live Animated 5.3 Elastic Cubic Bézier Node Wire
  const wy = fy + 382, wh = 268;
  drawElevatedCard(c, rx, wy, rw, wh, 22, true, 'rgba(56,189,248,0.28)');
  drawPill(c, rx + 24, wy + 20, '5.3 · ELASTIC NODE-GRAPH WIRE · LIVE', {
    bg: 'rgba(56,189,248,0.14)', color: '#38BDF8', font: `700 13px ${FONT_MONO}`, h: 28,
  });

  const n1x = rx + 64, n1y = wy + 114 + 34 * Math.sin(t * 1.45);
  const n2x = rx + rw - 294, n2y = wy + 136 - 26 * Math.cos(t * 1.25);
  const nw = 228, nh = 84;
  const p0x = n1x + nw, p0y = n1y + nh / 2;
  const p3x = n2x, p3y = n2y + nh / 2;
  const dx = Math.max(90, Math.abs(p3x - p0x) * 0.55);

  // Glowing horizontal-tangent cubic Bézier wire
  c.save();
  const wg = c.createLinearGradient(p0x, p0y, p3x, p3y);
  wg.addColorStop(0, '#38BDF8'); wg.addColorStop(1, '#10B981');
  c.strokeStyle = wg; c.lineWidth = 4;
  c.beginPath(); c.moveTo(p0x, p0y); c.bezierCurveTo(p0x + dx, p0y, p3x - dx, p3y, p3x, p3y); c.stroke();

  // Streaming signal pulses along B(u)
  for (let k = 0; k < 2; k++) {
    const pu = (t * 0.65 + k * 0.5) % 1;
    const inv = 1 - pu;
    const bx = inv*inv*inv*p0x + 3*inv*inv*pu*(p0x+dx) + 3*inv*pu*pu*(p3x-dx) + pu*pu*pu*p3x;
    const by = inv*inv*inv*p0y + 3*inv*inv*pu*p0y + 3*inv*pu*pu*p3y + pu*pu*pu*p3y;
    c.shadowColor = '#38BDF8'; c.shadowBlur = 18;
    c.beginPath(); c.arc(bx, by, 7, 0, Math.PI * 2);
    c.fillStyle = '#FFFFFF'; c.fill();
  }
  c.restore();

  // Node 1 & Node 2
  [
    { x: n1x, y: n1y, tag: 'TRIGGER', title: 'On Deploy', sub: 'main · sha 84f2a', col: '#38BDF8', portR: true },
    { x: n2x, y: n2y, tag: 'ACTION', title: 'Warm Edge CDN', sub: '38 regions · 12ms', col: '#10B981', portR: false },
  ].forEach(nd => {
    rrect(c, nd.x, nd.y, nw, nh, 16);
    c.fillStyle = '#FFFFFF'; c.fill();
    c.font = `700 11px ${FONT_MONO}`; c.fillStyle = nd.col;
    c.fillText(nd.tag, nd.x + 18, nd.y + 14);
    c.font = `700 18px ${FONT_EN}`; c.fillStyle = '#0B0D12';
    c.fillText(nd.title, nd.x + 18, nd.y + 34);
    c.font = `500 13px ${FONT_MONO}`; c.fillStyle = '#64748B';
    c.fillText(nd.sub, nd.x + 18, nd.y + 58);
    // Port dot
    const px = nd.portR ? nd.x + nw : nd.x;
    c.beginPath(); c.arc(px, nd.y + nh / 2, 6, 0, Math.PI * 2);
    c.fillStyle = nd.col; c.fill();
    c.strokeStyle = '#FFFFFF'; c.lineWidth = 2; c.stroke();
  });
  c.restore();
}

// --- S12: EDITION 8.0 INDUSTRIAL HARDWARE — NOTHING 17x17 LED + DIETER RAMS TOGGLE (Dark) ---
function drawS12HardwareLed(c, t, u, dur) {
  c.save();
  drawPill(c, 84, 118, 'EDITION 8.0 · INDUSTRIAL HARDWARE METAPHORS', {
    bg: 'rgba(215,25,33,0.16)', color: '#F87171', border: 'rgba(215,25,33,0.38)', font: `700 14px ${FONT_MONO}`, h: 32,
  });
  c.font = `800 42px ${FONT_ZH}`; c.fillStyle = '#FFFFFF';
  c.textAlign = 'left'; c.textBaseline = 'top';
  c.fillText('纯代码工业硬件：Nothing 点阵圆盘  ×  博朗开关', 540, 110);

  // LEFT HERO: Live 60fps 8.2 Nothing 17×17 Recessed LED Glyph Matrix
  const lx = 84, ly = 186, lw = 780, lh = 696;
  drawElevatedCard(c, lx, ly, lw, lh, 28, true, 'rgba(255,255,255,0.12)');
  drawPill(c, lx + 28, ly + 26, '8.2 · NOTHING 17×17 GLYPH MATRIX · LIVE', {
    bg: 'rgba(255,255,255,0.07)', color: '#F8FAFC', font: `700 14px ${FONT_MONO}`, h: 32, dot: '#D71921',
  });

  // Circular CNC recessed bezel
  const cx = lx + lw / 2, cy = ly + 368, outerR = 256;
  c.save();
  c.shadowColor = 'rgba(0,0,0,0.85)'; c.shadowBlur = 40; c.shadowOffsetY = 16;
  c.beginPath(); c.arc(cx, cy, outerR, 0, Math.PI * 2);
  c.fillStyle = '#08090C'; c.fill();
  c.restore();
  c.beginPath(); c.arc(cx, cy, outerR, 0, Math.PI * 2);
  c.strokeStyle = 'rgba(255,255,255,0.12)'; c.lineWidth = 2.5; c.stroke();
  c.beginPath(); c.arc(cx, cy, outerR - 10, 0, Math.PI * 2);
  c.strokeStyle = 'rgba(255,255,255,0.05)'; c.lineWidth = 1.5; c.stroke();

  // 17×17 LED grid masked inside circle
  const N = 17, pitch = 25;
  const half = (N - 1) / 2;
  const wavePhase = t * 3.8;
  // 5x7 crisp dot-matrix pixel bitmap for "6" and "0"
  const D6 = ['01110','10000','11110','10001','10001','10001','01110'];
  const D0 = ['01110','10001','10001','10001','10001','10001','01110'];
  const show60 = (Math.floor(t / 2.6) % 2 === 1);

  for (let r = 0; r < N; r++) {
    for (let col = 0; col < N; col++) {
      const dx = (col - half) * pitch;
      const dy = (r - half) * pitch;
      const dist = Math.hypot(dx, dy);
      if (dist > outerR - 26) continue;

      let lit = 0.08;
      let isCrimson = false;

      // Single disciplined Nothing crimson indicator LED at upper-right!
      if (r === 3 && col === 12) {
        isCrimson = true;
        lit = 0.65 + 0.35 * Math.sin(t * 5.0);
      } else if (show60) {
        // Render crisp "60" centered inside matrix
        const rOff = r - 5;
        if (rOff >= 0 && rOff < 7) {
          const c6 = col - 3;
          const c0 = col - 9;
          if (c6 >= 0 && c6 < 5 && D6[rOff][c6] === '1') lit = 1.0;
          if (c0 >= 0 && c0 < 5 && D0[rOff][c0] === '1') lit = 1.0;
        }
        // Subtle outer ambient ring
        const ring = Math.abs(dist - 188);
        if (ring < 16) lit = Math.max(lit, 0.28 + 0.14 * Math.sin(wavePhase - Math.atan2(dy, dx) * 2));
      } else {
        // Concentric pulsing optical glyph ring
        const ringDist = Math.abs(dist - (108 + 26 * Math.sin(t * 1.8)));
        lit = clamp(1.0 - ringDist / 44, 0.08, 1.0);
        if (dist < 42) lit = 0.12;
      }

      c.save();
      if (lit > 0.45) {
        c.shadowColor = isCrimson ? '#D71921' : 'rgba(255,255,255,0.85)';
        c.shadowBlur = isCrimson ? 18 : 12;
      }
      c.beginPath();
      c.arc(cx + dx, cy + dy, 7.6, 0, Math.PI * 2);
      if (isCrimson) {
        c.fillStyle = `rgba(215, 25, 33, ${lit})`;
      } else {
        c.fillStyle = `rgba(245, 247, 250, ${lit})`;
      }
      c.fill();
      c.restore();
    }
  }
  c.font = `600 14px ${FONT_MONO}`; c.fillStyle = 'rgba(255,255,255,0.55)';
  c.textAlign = 'center';
  c.fillText('225 RECESSED DIFFUSERS · 1 CRIMSON ACCENT (#D71921) · 60FPS', cx, ly + lh - 38);
  c.textAlign = 'left';

  // RIGHT TOP: Live 8.1 Dieter Rams Braun Physical Toggle
  const rx = 900, rw = 936, rth = 326;
  drawElevatedCard(c, rx, ly, rw, rth, 26, false);
  drawPill(c, rx + 26, ly + 24, '8.1 · DIETER RAMS PHYSICAL TOGGLE · LIVE', {
    bg: '#F1F5F9', color: '#0B0D12', font: `700 14px ${FONT_MONO}`, h: 30,
  });

  // Braun matte warm-ivory chassis
  const bW = 350, bH = 210, bX = rx + 62, bY = ly + 78;
  c.save();
  c.shadowColor = 'rgba(15,23,42,0.16)'; c.shadowBlur = 28; c.shadowOffsetY = 14;
  rrect(c, bX, bY, bW, bH, 30);
  c.fillStyle = '#F2F0EB'; c.fill();
  c.restore();
  rrect(c, bX, bY, bW, bH, 30);
  c.strokeStyle = 'rgba(15,23,42,0.10)'; c.lineWidth = 1.5; c.stroke();

  // Toggle spring cycle (on/off every 2.2s)
  const tgCycle = (t % 4.4);
  const tgOn = tgCycle >= 1.8 && tgCycle < 4.0;
  let tgU = 0;
  if (tgCycle < 1.8) tgU = 0;
  else if (tgCycle < 2.35) tgU = easeSpring((tgCycle - 1.8) / 0.55, 0.56, 11.5);
  else if (tgCycle < 4.0) tgU = 1;
  else tgU = 1 - easeSpring((tgCycle - 4.0) / 0.4, 0.62, 11.5);

  // Power LED
  c.save();
  if (tgU > 0.5) { c.shadowColor = '#10B981'; c.shadowBlur = 14; }
  c.beginPath(); c.arc(bX + 122, bY + 46, 6, 0, Math.PI * 2);
  c.fillStyle = tgU > 0.5 ? '#10B981' : '#94A3B8'; c.fill();
  c.restore();
  c.font = `700 14px ${FONT_MONO}`; c.fillStyle = '#475569';
  c.fillText(tgU > 0.5 ? 'POWER · ON' : 'POWER · OFF', bX + 140, bY + 40);

  // Deep recessed black slot
  const slX = bX + 68, slY = bY + 84, slW = 214, slH = 82;
  rrect(c, slX, slY, slW, slH, 20);
  c.fillStyle = '#111318'; c.fill();
  // Tactile concave thumb slider
  const thW = 92, thH = 68;
  const thX = slX + 7 + tgU * (slW - thW - 14);
  const thY = slY + 7;
  rrect(c, thX, thY, thW, thH, 15);
  const tgGrad = c.createLinearGradient(thX, thY, thX, thY + thH);
  tgGrad.addColorStop(0, '#FFFFFF'); tgGrad.addColorStop(1, '#E2E0D8');
  c.fillStyle = tgGrad; c.fill();
  // Grip ridge line
  c.fillStyle = '#94A3B8';
  rrect(c, thX + thW / 2 - 2, thY + 20, 4, 28, 2); c.fill();

  // Braun specs on right side of card
  c.font = `700 22px ${FONT_ZH}`; c.fillStyle = '#0B0D12';
  c.fillText('博朗物理拨动开关', rx + 448, ly + 104);
  c.font = `400 16px ${FONT_ZH}`; c.fillStyle = '#475569';
  c.fillText('多层内阴影凹陷滑槽 + 轻微过冲弹簧', rx + 448, ly + 144);
  c.fillText('过半瞬间同步触发微弱绿光指示灯', rx + 448, ly + 174);
  rrect(c, rx + 448, ly + 216, 444, 52, 12);
  c.fillStyle = '#F8FAFC'; c.fill();
  c.font = `600 14px ${FONT_MONO}`; c.fillStyle = '#0F172A';
  c.fillText('cubic-bezier(.20, 1.22, .34, 1) · 420ms', rx + 468, ly + 235);

  // RIGHT BOTTOM: Real Edition 8.0 Hardware Museum Screenshot
  drawMacScreenshot(c, IMGS.hardware, rx, ly + rth + 24, rw, lh - rth - 24, {
    dark: false,
    title: 'Continuity● — Edition 8.0 Hardware Metaphors (Toggle · Glyph · Keycap · Rotary)',
    zoom: 1.04 + 0.04 * u,
    panY: -0.04,
    r: 22,
  });
  c.restore();
}

// --- S13: EDITION 9.0 AI AGENT NATIVE — 9.1 VOICE ORB & 9.2 THINKING FOLD (Dark AI Lab) ---
function drawS13VoiceThinking(c, t, u, dur) {
  c.save();
  drawPill(c, 84, 118, 'EDITION 9.0 · AI AGENT NATIVE UI', {
    bg: 'rgba(167,139,250,0.16)', color: '#C4B5FD', border: 'rgba(167,139,250,0.38)', font: `700 14px ${FONT_MONO}`, h: 32,
  });
  c.font = `800 42px ${FONT_ZH}`; c.fillStyle = '#FFFFFF';
  c.textAlign = 'left'; c.textBaseline = 'top';
  c.fillText('AI 原生交互：语音流体光球  ×  冷静思考链折叠', 452, 110);

  // LEFT: 9.1 Voice Fluid Orb
  const lx = 84, ly = 186, lw = 840, lh = 696;
  drawElevatedCard(c, lx, ly, lw, lh, 28, true, 'rgba(167,139,250,0.28)');
  drawPill(c, lx + 28, ly + 26, '9.1 · AI VOICE FLUID ORB · LIVE', {
    bg: 'rgba(56,189,248,0.14)', color: '#38BDF8', font: `700 14px ${FONT_MONO}`, h: 32,
  });

  const cx = lx + lw / 2, cy = ly + 332;
  const vPhase = Math.floor(t / 2.8) % 3; // 0 Listening, 1 Thinking, 2 Speaking
  const energy = vPhase === 2 ? 1.0 : (vPhase === 1 ? 0.58 : 0.28);

  // Outer acoustic halo rings
  for (let k = 0; k < 3; k++) {
    const rp = ((t * 0.55 + k * 0.33) % 1);
    c.beginPath();
    c.arc(cx, cy, 138 + rp * 115 * energy, 0, Math.PI * 2);
    c.strokeStyle = `rgba(56, 189, 248, ${(1 - rp) * 0.28 * energy})`;
    c.lineWidth = 2;
    c.stroke();
  }

  // Organic multi-harmonic deformed fluid membrane (3 translucent stacked lobes)
  const lobes = [
    { col1: '#38BDF8', col2: '#6366F1', spd: 2.2, amp: 16 * energy, ph: 0 },
    { col1: '#818CF8', col2: '#EC4899', spd: -1.8, amp: 13 * energy, ph: 2.1 },
    { col1: '#22D3EE', col2: '#A855F7', spd: 3.1, amp: 10 * energy, ph: 4.2 },
  ];
  lobes.forEach((lb, li) => {
    c.save();
    c.globalCompositeOperation = li === 0 ? 'source-over' : 'screen';
    c.globalAlpha = li === 0 ? 0.92 : 0.55;
    c.beginPath();
    const steps = 96;
    for (let i = 0; i <= steps; i++) {
      const ang = (i / steps) * Math.PI * 2;
      const deform =
        Math.sin(ang * 3 + t * lb.spd + lb.ph) * lb.amp
        + Math.cos(ang * 5 - t * lb.spd * 1.3) * (lb.amp * 0.45);
      const rad = 128 + deform + 8 * Math.sin(t * 2.5);
      const px = cx + Math.cos(ang) * rad;
      const py = cy + Math.sin(ang) * rad;
      if (i === 0) c.moveTo(px, py); else c.lineTo(px, py);
    }
    c.closePath();
    const g = c.createRadialGradient(cx - 35, cy - 35, 18, cx, cy, 165);
    g.addColorStop(0, '#FFFFFF');
    g.addColorStop(0.28, lb.col1);
    g.addColorStop(1, lb.col2);
    c.fillStyle = g;
    c.fill();
    c.restore();
  });

  // State pills below orb
  const vStates = ['Listening · 聆听', 'Thinking · 推理', 'Speaking · 回复'];
  vStates.forEach((vs, i) => {
    const sx = lx + 126 + i * 204;
    drawPill(c, sx, ly + 572, vs, {
      bg: i === vPhase ? '#38BDF8' : 'rgba(255,255,255,0.06)',
      color: i === vPhase ? '#050608' : 'rgba(255,255,255,0.52)',
      font: `700 14px ${FONT_ZH}`, h: 36, padX: 20,
    });
  });
  c.font = `500 16px ${FONT_ZH}`; c.fillStyle = 'rgba(203,213,225,0.72)';
  c.textAlign = 'center';
  c.fillText('谐波阻尼实时响应语音振幅，在聆听、思考与发声间无缝过渡', cx, ly + 638);
  c.textAlign = 'left';

  // RIGHT: 9.2 Calm Thinking Trace Seamless Fold
  const rx = 960, rw = 876;
  drawElevatedCard(c, rx, ly, rw, lh, 28, true, 'rgba(56,189,248,0.24)');
  drawPill(c, rx + 28, ly + 26, '9.2 · CALM THINKING TRACE FOLD · LIVE', {
    bg: 'rgba(16,185,129,0.16)', color: '#34D399', font: `700 14px ${FONT_MONO}`, h: 32,
  });

  // User prompt bubble
  rrect(c, rx + 260, ly + 88, rw - 294, 56, 18);
  c.fillStyle = 'rgba(56,189,248,0.16)'; c.fill();
  c.strokeStyle = 'rgba(56,189,248,0.34)'; c.lineWidth = 1.2; c.stroke();
  c.font = `600 18px ${FONT_ZH}`; c.fillStyle = '#E0F2FE';
  c.fillText('帮我把卡片弹窗改造成 60fps FLIP 共享展开', rx + 286, ly + 107);

  // Cycle: 0..2.8s streaming thought steps -> 2.8..3.5s smooth spring fold -> 3.5..6.2s answer + hold
  const thLoop = (t % 6.2);
  const foldP = thLoop < 2.8 ? 0 : (thLoop < 3.6 ? easeSpring((thLoop - 2.8) / 0.8, 0.74, 9.5) : 1);
  const traceH = lerp(236, 54, foldP);

  // Thinking box
  rrect(c, rx + 34, ly + 174, rw - 68, traceH, 16);
  c.fillStyle = 'rgba(255,255,255,0.045)'; c.fill();
  c.strokeStyle = 'rgba(255,255,255,0.12)'; c.lineWidth = 1.2; c.stroke();

  c.font = `700 16px ${FONT_MONO}`;
  c.fillStyle = foldP > 0.6 ? '#34D399' : '#38BDF8';
  c.fillText(
    foldP > 0.6 ? '✦ Thought for 1.8s · 4 steps verified  ▸' : '◌ Reasoning · Checking physical laws...',
    rx + 56, ly + 193
  );

  // Reasoning trace lines (exit cleanly 0..35% of fold!)
  const traceA = clamp(1 - foldP / 0.35, 0, 1);
  if (traceA > 0.02) {
    c.save(); c.globalAlpha = traceA;
    const steps = [
      '1. Measure First rect via getBoundingClientRect()',
      '2. Apply target layout & measure Last rect',
      '3. Invert via GPU transform: translate3d + scale',
      '4. Stagger copy opacity: exit 0-30%, enter 50-100%',
    ];
    c.font = `500 15px ${FONT_MONO}`; c.fillStyle = 'rgba(148,163,184,0.88)';
    steps.forEach((st, i) => {
      if (thLoop > i * 0.52) c.fillText(st, rx + 58, ly + 238 + i * 38);
    });
    c.restore();
  }

  // Final crisp answer glides up smoothly directly under the folding capsule!
  const ansY = ly + 174 + traceH + 22;
  const ansA = clamp((foldP - 0.38) / 0.55, 0, 1);
  if (ansA > 0.02) {
    c.save(); c.globalAlpha = ansA;
    rrect(c, rx + 34, ansY, rw - 68, 332, 18);
    c.fillStyle = '#0B1120'; c.fill();
    c.strokeStyle = 'rgba(16,185,129,0.34)'; c.lineWidth = 1.4; c.stroke();
    c.font = `700 22px ${FONT_ZH}`; c.fillStyle = '#FFFFFF';
    c.fillText('✓ 已切换为 GPU 零重排 FLIP 展开', rx + 60, ansY + 28);
    c.font = `500 16px ${FONT_ZH}`; c.fillStyle = '#94A3B8';
    c.fillText('思考链折叠后下方正文平滑跟进，绝不产生突兀的滚动条跳变。', rx + 60, ansY + 68);
    rrect(c, rx + 60, ansY + 114, rw - 188, 182, 12);
    c.fillStyle = 'rgba(255,255,255,0.04)'; c.fill();
    c.font = `500 15px ${FONT_MONO}`; c.fillStyle = '#7DD3FC';
    c.fillText('el.style.transform = `translate3d(${dx}px,${dy}px,0) scale(${sx},${sy})`;', rx + 80, ansY + 144);
    c.fillStyle = '#34D399';
    c.fillText('requestAnimationFrame(() => el.style.transform = "none");', rx + 80, ansY + 184);
    c.fillStyle = '#CBD5E1';
    c.fillText('// Verified: 60.0fps · 0 Layout Thrash · Interruptible', rx + 80, ansY + 226);
    c.restore();
  }
  c.restore();
}

// --- S14: 9.4 CURSOR INLINE DIFF STREAM + 9.5 MULTI-AGENT SWARM TOPOLOGY (Dark AI Lab) ---
function drawS14DiffSwarm(c, t, u, dur) {
  c.save();
  drawPill(c, 84, 118, 'STUDIES 9.4 & 9.5 · AI DEV & ORCHESTRATION', {
    bg: 'rgba(16,185,129,0.16)', color: '#34D399', border: 'rgba(16,185,129,0.36)', font: `700 14px ${FONT_MONO}`, h: 32,
  });
  c.font = `800 42px ${FONT_ZH}`; c.fillStyle = '#FFFFFF';
  c.textAlign = 'left'; c.textBaseline = 'top';
  c.fillText('流式代码差异审阅  ×  多智能体蜂群拓扑', 512, 110);

  // LEFT: 9.4 Cursor Inline Diff Stream
  const lx = 84, ly = 186, lw = 860, lh = 696;
  drawElevatedCard(c, lx, ly, lw, lh, 24, true, 'rgba(255,255,255,0.14)');
  // IDE Chrome bar
  rrect(c, lx, ly, lw, 48, 24);
  c.fillStyle = '#141822'; c.fill();
  c.fillRect(lx, ly + 28, lw, 20);
  ['#FF5F57', '#FEBC2E', '#28C840'].forEach((col, i) => {
    c.beginPath(); c.arc(lx + 24 + i * 18, ly + 24, 5.5, 0, Math.PI * 2); c.fillStyle = col; c.fill();
  });
  c.font = `600 14px ${FONT_MONO}`; c.fillStyle = '#94A3B8';
  c.fillText('MotionCard.tsx  —  9.4 Cursor Inline Diff Stream', lx + 92, ly + 17);

  const dLoop = (t % 5.4) / 5.4;
  const codeY = ly + 74;
  const diffRows = [
    { kind: 'ctx', ln: '14', text: 'export function expandCard(el: HTMLElement) {' },
    { kind: 'del', ln: '15', text: '-  el.style.width = "640px";   // triggers reflow!' },
    { kind: 'del', ln: '16', text: '-  el.style.transition = "all 0.3s linear";' },
    { kind: 'add', ln: '15', text: '+  const first = el.getBoundingClientRect();' },
    { kind: 'add', ln: '16', text: '+  el.dataset.state = "expanded";' },
    { kind: 'add', ln: '17', text: '+  const last  = el.getBoundingClientRect();' },
    { kind: 'add', ln: '18', text: '+  const dx = first.left - last.left, dy = first.top - last.top;' },
    { kind: 'add', ln: '19', text: '+  el.animate([{ transform: `translate3d(${dx}px,${dy}px,0)` },' },
    { kind: 'add', ln: '20', text: '+              { transform: "none" }], spring(280, 24));' },
    { kind: 'ctx', ln: '21', text: '}' },
  ];

  let curY = codeY;
  diffRows.forEach((rw, idx) => {
    const rowH = 44;
    if (rw.kind === 'del') {
      const delCollapse = smoothstep(0.68, 0.84, dLoop);
      if (delCollapse > 0.98) return;
      const hh = rowH * (1 - delCollapse);
      c.save(); c.globalAlpha = 1 - delCollapse;
      c.fillStyle = 'rgba(239, 68, 68, 0.16)';
      c.fillRect(lx + 16, curY, lw - 32, hh);
      c.fillStyle = '#EF4444'; c.fillRect(lx + 16, curY, 4, hh);
      c.font = `500 15px ${FONT_MONO}`; c.fillStyle = '#FCA5A5';
      c.fillText(`${rw.ln}  ${rw.text}`, lx + 34, curY + 14);
      c.restore();
      curY += hh;
    } else if (rw.kind === 'add') {
      const addIdx = idx - 3;
      const prog = clamp((dLoop - (0.10 + addIdx * 0.08)) / 0.14, 0, 1);
      if (prog <= 0) return;
      const chars = Math.floor(rw.text.length * prog);
      c.fillStyle = 'rgba(16, 185, 129, 0.15)';
      c.fillRect(lx + 16, curY, lw - 32, rowH);
      c.fillStyle = '#10B981'; c.fillRect(lx + 16, curY, 4, rowH);
      c.font = `500 15px ${FONT_MONO}`; c.fillStyle = '#6EE7B7';
      c.fillText(`${rw.ln}  ${rw.text.slice(0, chars)}`, lx + 34, curY + 14);
      if (prog < 1) {
        const tw = c.measureText(`${rw.ln}  ${rw.text.slice(0, chars)}`).width;
        c.fillStyle = '#34D399'; c.fillRect(lx + 36 + tw, curY + 11, 9, 20);
      }
      curY += rowH;
    } else {
      c.font = `500 15px ${FONT_MONO}`; c.fillStyle = '#94A3B8';
      c.fillText(`${rw.ln}  ${rw.text}`, lx + 34, curY + 14);
      curY += rowH;
    }
  });

  // Floating Accept Diff Action Bar
  const accA = smoothstep(0.55, 0.72, dLoop);
  if (accA > 0.02) {
    c.save(); c.globalAlpha = accA;
    rrect(c, lx + 34, ly + lh - 86, lw - 68, 58, 16);
    c.fillStyle = 'rgba(16,185,129,0.16)'; c.fill();
    c.strokeStyle = 'rgba(16,185,129,0.45)'; c.lineWidth = 1.5; c.stroke();
    c.font = `700 17px ${FONT_ZH}`; c.fillStyle = '#34D399';
    c.fillText('✓ Continuity● Physics Patch Ready · +6 / -2 lines', lx + 56, ly + lh - 65);
    drawPill(c, lx + lw - 216, ly + lh - 74, 'Accept ⌘⏎', {
      bg: '#10B981', color: '#050608', font: `700 14px ${FONT_MONO}`, h: 34, padX: 20,
    });
    c.restore();
  }

  // RIGHT: 9.5 Multi-Agent Swarm Topology
  const rx = 980, rw = 856;
  drawElevatedCard(c, rx, ly, rw, lh, 24, true, 'rgba(56,189,248,0.26)');
  drawPill(c, rx + 28, ly + 26, '9.5 · MULTI-AGENT SWARM TOPOLOGY · LIVE', {
    bg: 'rgba(56,189,248,0.14)', color: '#38BDF8', font: `700 14px ${FONT_MONO}`, h: 32,
  });

  const scx = rx + rw / 2, scy = ly + 365;
  const workers = [
    { name: 'Motion Agent', sub: 'FLIP + Spring', ang: -Math.PI * 0.78, col: '#38BDF8' },
    { name: 'Optics Agent', sub: 'GLSL Refraction', ang: -Math.PI * 0.22, col: '#A855F7' },
    { name: 'Audio Agent', sub: 'Foley & Ducking', ang: Math.PI * 0.22, col: '#F59E0B' },
    { name: 'QA Verifier', sub: '60fps + Pixel Diff', ang: Math.PI * 0.78, col: '#10B981' },
  ];

  // Subtle orbital radar circles
  [140, 248].forEach(rad => {
    c.beginPath(); c.arc(scx, scy, rad, 0, Math.PI * 2);
    c.strokeStyle = 'rgba(255,255,255,0.06)'; c.lineWidth = 1.2; c.setLineDash([5, 6]); c.stroke(); c.setLineDash([]);
  });

  workers.forEach((wk, i) => {
    const wx = scx + Math.cos(wk.ang) * 265;
    const wy = scy + Math.sin(wk.ang) * 215;

    // Curved spline from orchestrator to worker
    c.strokeStyle = 'rgba(255,255,255,0.16)'; c.lineWidth = 2.2;
    c.beginPath(); c.moveTo(scx, scy);
    c.quadraticCurveTo((scx + wx) / 2, scy, wx, wy);
    c.stroke();

    // Bi-directional glowing task packet traveling along spline
    const pkt = (t * 0.72 + i * 0.23) % 1;
    const inv = 1 - pkt;
    const mx = (scx + wx) / 2, my = scy;
    const px = inv*inv*scx + 2*inv*pkt*mx + pkt*pkt*wx;
    const py = inv*inv*scy + 2*inv*pkt*my + pkt*pkt*wy;
    c.save();
    c.shadowColor = wk.col; c.shadowBlur = 16;
    c.beginPath(); c.arc(px, py, 6.5, 0, Math.PI * 2);
    c.fillStyle = wk.col; c.fill();
    c.restore();

    // Worker node card (generous width, clean 2-row separation -> zero overlap!)
    const nw = 252, nh = 92;
    drawElevatedCard(c, wx - nw / 2, wy - nh / 2, nw, nh, 18, true, wk.col);
    c.beginPath(); c.arc(wx - nw / 2 + 22, wy - 16, 5.5, 0, Math.PI * 2);
    c.fillStyle = wk.col; c.fill();
    c.font = `700 18px ${FONT_EN}`; c.fillStyle = '#FFFFFF';
    c.fillText(wk.name, wx - nw / 2 + 36, wy - 25);
    c.font = `500 13px ${FONT_MONO}`; c.fillStyle = '#94A3B8';
    c.fillText(wk.sub, wx - nw / 2 + 20, wy + 14);
    // Live spinning/done pill aligned bottom-right cleanly
    const done = ((t * 0.4 + i * 0.3) % 1) > 0.65;
    c.font = `700 12px ${FONT_MONO}`; c.fillStyle = done ? '#34D399' : wk.col;
    c.textAlign = 'right';
    c.fillText(done ? '✓ DONE' : '● RUN', wx + nw / 2 - 18, wy + 15);
    c.textAlign = 'left';
  });

  // Central Orchestrator Hub
  c.save();
  c.shadowColor = 'rgba(56,189,248,0.45)'; c.shadowBlur = 34;
  c.beginPath(); c.arc(scx, scy, 62, 0, Math.PI * 2);
  c.fillStyle = '#0F172A'; c.fill();
  c.strokeStyle = '#38BDF8'; c.lineWidth = 3; c.stroke();
  c.restore();
  c.font = `800 15px ${FONT_MONO}`; c.fillStyle = '#FFFFFF';
  c.textAlign = 'center'; c.textBaseline = 'middle';
  c.fillText('ORCHESTRATOR', scx, scy - 8);
  c.font = `600 12px ${FONT_MONO}`; c.fillStyle = '#38BDF8';
  c.fillText('4 ACTIVE', scx, scy + 14);
  c.textAlign = 'left';
  c.restore();
}

// --- S15: GRAND 6x6 MUSEUM SPECIMEN WALL (Dark Optical Theater + Real 6x6 Screenshot) ---
function drawS15Wall6x6(c, t, u, dur) {
  c.save();
  const ent = easeSpring(clamp(u * 3.5, 0, 1));
  drawMacScreenshot(c, IMGS.wall6x6, 84, 114 + (1 - ent) * 28, 1752, 782, {
    dark: true,
    title: 'woyun520.github.io/continuity-craft — 6×6 Luminous Specimen Wall (56 Live 60fps Studies)',
    zoom: 1.03 + 0.09 * u,
    panX: -0.25 + 0.50 * u,
    panY: -0.18 + 0.36 * u,
    r: 26,
    glow: 'rgba(56, 189, 248, 0.28)',
  });

  // Floating glass manifesto pill over bottom-left corner of wall
  const bx = 122, by = 772;
  c.shadowColor = 'rgba(0,0,0,0.65)'; c.shadowBlur = 28;
  rrect(c, bx, by, 760, 88, 20);
  c.fillStyle = 'rgba(8, 10, 16, 0.90)'; c.fill();
  c.shadowColor = 'transparent';
  c.strokeStyle = 'rgba(56,189,248,0.42)'; c.lineWidth = 1.5; c.stroke();
  c.font = `800 26px ${FONT_ZH}`; c.fillStyle = '#FFFFFF';
  c.textAlign = 'left'; c.textBaseline = 'top';
  c.fillText('9 大篇章 · 56 项实时标本 · 中英 AI 提示词 + 源码', bx + 28, by + 16);
  c.font = `600 14px ${FONT_MONO}`; c.fillStyle = '#38BDF8';
  c.fillText('LIVE COMPARE STUDIO · 0.3× SLOW-MO · ZERO EXTERNAL DEPENDENCIES', bx + 28, by + 54);
  c.restore();
}

// --- S16: TABULAR ODOMETER + OBSIDIAN TERMINAL INSTALL + REAL PLAYGROUND (Dark Theater) ---
function drawS16OdometerInstall(c, t, u, dur) {
  c.save();
  // TOP STRIP: Live 2.4 Tabular Mechanical Odometer
  const stats = [
    { val: 9, pad: 2, label: 'EDITIONS · 完整篇章', col: '#38BDF8' },
    { val: 56, pad: 2, label: 'INTERACTIVE STUDIES · 实时标本', col: '#10B981' },
    { val: 60, pad: 2, label: 'FPS GPU COMPOSITED · 丝滑帧率', col: '#F59E0B' },
  ];
  const odoP = easeOutQuart(clamp(u / 0.28, 0, 1));
  stats.forEach((st, i) => {
    const ox = 84 + i * 598, oy = 114, ow = 556, oh = 148;
    drawElevatedCard(c, ox, oy, ow, oh, 22, true, 'rgba(255,255,255,0.12)');
    const curVal = Math.round(st.val * odoP);
    const str = String(curVal).padStart(st.pad, '0');
    // Draw tabular digit drums
    for (let d = 0; d < str.length; d++) {
      const dx = ox + 28 + d * 68, dy = oy + 24;
      rrect(c, dx, dy, 58, 98, 14);
      c.fillStyle = '#050608'; c.fill();
      c.strokeStyle = 'rgba(255,255,255,0.14)'; c.lineWidth = 1.2; c.stroke();
      // Split-flap midline
      c.fillStyle = 'rgba(255,255,255,0.08)'; c.fillRect(dx + 4, dy + 49, 50, 1);
      c.font = `800 58px ${FONT_MONO}`; c.fillStyle = st.col;
      c.textAlign = 'center'; c.textBaseline = 'middle';
      c.fillText(str[d], dx + 29, dy + 52);
    }
    c.textAlign = 'left'; c.textBaseline = 'top';
    c.font = `700 20px ${FONT_ZH}`; c.fillStyle = '#FFFFFF';
    c.fillText(st.label.split(' · ')[1], ox + 186, oy + 42);
    c.font = `600 13px ${FONT_MONO}`; c.fillStyle = '#94A3B8';
    c.fillText(st.label.split(' · ')[0], ox + 186, oy + 78);
  });

  // BOTTOM LEFT: Obsidian Terminal typing `npx skills add WoYun520/continuity-craft`
  const tx = 84, ty = 290, tw = 1004, th = 602;
  drawElevatedCard(c, tx, ty, tw, th, 24, true, 'rgba(56,189,248,0.30)');
  rrect(c, tx, ty, tw, 48, 24);
  c.fillStyle = '#141822'; c.fill();
  c.fillRect(tx, ty + 28, tw, 20);
  ['#FF5F57', '#FEBC2E', '#28C840'].forEach((col, i) => {
    c.beginPath(); c.arc(tx + 24 + i * 18, ty + 24, 5.5, 0, Math.PI * 2); c.fillStyle = col; c.fill();
  });
  c.font = `600 14px ${FONT_MONO}`; c.fillStyle = '#94A3B8';
  c.fillText('zsh — Install Continuity● Agent Skill', tx + 96, ty + 16);

  const cmd = 'npx skills add WoYun520/continuity-craft';
  const typeP = clamp((u - 0.16) / 0.24, 0, 1);
  const typed = cmd.slice(0, Math.floor(cmd.length * typeP));
  c.font = `700 26px ${FONT_MONO}`;
  c.fillStyle = '#38BDF8'; c.fillText('$', tx + 36, ty + 92);
  c.fillStyle = '#FFFFFF'; c.fillText(typed, tx + 68, ty + 92);
  if (Math.floor(t * 2.5) % 2 === 0 || typeP < 1) {
    const cw = c.measureText(typed).width;
    c.fillStyle = '#38BDF8'; c.fillRect(tx + 72 + cw, ty + 90, 14, 30);
  }

  // Staggered install verification output
  const logs = [
    { at: 0.44, col: '#94A3B8', text: 'Fetching WoYun520/continuity-craft (main)...' },
    { at: 0.50, col: '#34D399', text: '✓ Installed skill: ui-continuity-craft (ZH + EN)' },
    { at: 0.56, col: '#34D399', text: '✓ Loaded 3 Physical Laws (GPU · Anti-Ghost · Concentric)' },
    { at: 0.62, col: '#34D399', text: '✓ Loaded 9 Editions · 56 60fps Motion Recipes' },
    { at: 0.68, col: '#7DD3FC', text: '✓ Synced to: Claude Code · Cursor · Codex · Antigravity' },
    { at: 0.76, col: '#FBBF24', text: '★ Ready! Next prompt automatically inherits Continuity● craft.' },
  ];
  c.font = `500 19px ${FONT_MONO}`;
  logs.forEach((lg, i) => {
    const la = smoothstep(lg.at, lg.at + 0.05, u);
    if (la <= 0.01) return;
    c.save(); c.globalAlpha = la;
    c.fillStyle = lg.col;
    c.fillText(lg.text, tx + 36, ty + 166 + i * 52);
    c.restore();
  });

  // Agent badges strip inside terminal bottom
  const agents = ['Claude Code', 'Cursor', 'Codex', 'Antigravity'];
  agents.forEach((ag, i) => {
    drawPill(c, tx + 36 + i * 194, ty + th - 76, `● ${ag}`, {
      bg: 'rgba(255,255,255,0.06)', color: '#E2E8F0', border: 'rgba(255,255,255,0.14)',
      font: `600 15px ${FONT_EN}`, h: 38, padX: 18,
    });
  });

  // BOTTOM RIGHT: Real Interactive Playground Screenshot (Obsidian Dark Frame)
  drawMacScreenshot(c, IMGS.playground, 1118, ty, 718, th, {
    dark: true,
    title: 'Interactive Playground — Flip 1 Switch',
    zoom: 1.04 + 0.04 * u,
    panX: 0.0,
    panY: -0.06 + 0.12 * u,
    r: 24,
  });
  c.restore();
}

// --- S17: SCREENSHOT-WORTHY 1-PAGE 9-EDITION CHEAT SHEET (Light Editorial Hold!) ---
function drawS17CheatSheet(c, t, u, dur) {
  c.save();
  c.font = `800 40px ${FONT_ZH}`; c.fillStyle = '#0B0D12';
  c.textAlign = 'left'; c.textBaseline = 'top';
  c.fillText('Continuity● 九大篇章一页速查表', 84, 108);
  drawPill(c, 1468, 112, '📸 建议暂停截图收藏 · PAUSE & SAVE', {
    bg: '#0052FF', color: '#FFFFFF', font: `700 16px ${FONT_ZH}`, h: 38, padX: 20,
  });

  const editions = [
    { num: '1.0', zh: '空间连续', en: 'Spatial', col: '#0052FF', tags: ['1.2 FLIP 卡片展开', '1.5 零重绘图表', '1.7 弹性共享胶囊'] },
    { num: '2.0', zh: '流体变形', en: 'State Morph', col: '#7C3AED', tags: ['2.1 自适应灵动岛', '2.2 原地变形按钮', '2.4 机械翻页数字'] },
    { num: '3.0', zh: '触感物理', en: 'Tactile', col: '#EA580C', tags: ['3.1 阻尼弹簧拖拽', '3.3 磁吸光标按钮', '3.4 高斯放大 Dock'] },
    { num: '4.0', zh: '精密排版', en: 'Precision', col: '#0D9F6E', tags: ['4.1 遮罩错峰入场', '4.3 等宽数值对齐', '4.5 瑞士网格排版'] },
    { num: '5.0', zh: '实时光学', en: 'Optics', col: '#0284C7', tags: ['5.1 WebGL2 液态玻璃', '5.2 长虹玻璃折射', '5.3 弹性贝塞尔连线'] },
    { num: '6.0', zh: '声景氛围', en: 'Acoustic', col: '#E11D48', tags: ['6.1 物理微拟音', '6.2 节拍声画同步', '6.4 动态空间声景'] },
    { num: '7.0', zh: '桌面光标', en: 'Desktop', col: '#4F46E5', tags: ['7.1 macOS 窗口连续', '7.3 命令面板呼出', '7.5 智能磁吸焦点'] },
    { num: '8.0', zh: '工业硬件', en: 'Hardware', col: '#1E293B', tags: ['8.1 博朗实体开关', '8.2 Nothing 点阵盘', '8.4 磁阻旋钮编码器'] },
    { num: '9.0', zh: '智能体原生', en: 'AI Agent', col: '#059669', tags: ['9.1 语音流体光球', '9.2 思考链平滑折叠', '9.4 Diff · 9.5 Swarm'] },
  ];

  const cols = 3, cw = 564, ch = 194, gx = 30, gy = 22;
  editions.forEach((ed, idx) => {
    const colI = idx % cols, rowI = Math.floor(idx / cols);
    const ex = 84 + colI * (cw + gx);
    const ey = 170 + rowI * (ch + gy);
    const ent = easeSpring(clamp((u - idx * 0.015) / 0.14, 0, 1), 0.78, 10.5);

    c.save();
    c.globalAlpha = clamp((u - idx * 0.012) / 0.08, 0, 1);
    drawElevatedCard(c, ex, ey + (1 - ent) * 18, cw, ch, 20, false);

    // Top color accent pill + title
    c.beginPath(); c.arc(ex + 30, ey + 34 + (1 - ent) * 18, 7, 0, Math.PI * 2);
    c.fillStyle = ed.col; c.fill();
    c.font = `800 22px ${FONT_MONO}`; c.fillStyle = ed.col;
    c.fillText(ed.num, ex + 48, ey + 23 + (1 - ent) * 18);
    c.font = `800 24px ${FONT_ZH}`; c.fillStyle = '#0B0D12';
    c.fillText(ed.zh, ex + 102, ey + 21 + (1 - ent) * 18);
    c.font = `600 15px ${FONT_EN}`; c.fillStyle = '#64748B';
    c.textAlign = 'right';
    c.fillText(ed.en, ex + cw - 24, ey + 27 + (1 - ent) * 18);
    c.textAlign = 'left';

    // Subtle divider
    c.fillStyle = 'rgba(15,23,42,0.06)';
    c.fillRect(ex + 24, ey + 64 + (1 - ent) * 18, cw - 48, 1);

    // 3 crisp recipe bullets
    c.font = `500 17px ${FONT_ZH}`; c.fillStyle = '#334155';
    ed.tags.forEach((tg, ti) => {
      c.fillText(`•  ${tg}`, ex + 26, ey + 82 + ti * 33 + (1 - ent) * 18);
    });
    c.restore();
  });

  // Bottom 3 Physical Iron Laws Golden Strip (y=812..896)
  const fy = 808, fh = 88;
  rrect(c, 84, fy, 1752, fh, 20);
  c.fillStyle = '#0B0D12'; c.fill();
  c.font = `700 20px ${FONT_ZH}`; c.fillStyle = '#38BDF8';
  c.fillText('三条物理铁律：', 114, fy + 31);
  const laws = [
    '01 仅动画 GPU transform / opacity + 阻尼弹簧',
    '02 防重影错峰：旧 0–30% 退场 / 新 50–100% 入场',
    '03 同心圆角 R_out = R_in + padding',
  ];
  c.font = `600 18px ${FONT_ZH}`; c.fillStyle = '#F8FAFC';
  laws.forEach((lw, i) => {
    c.fillText(lw, 278 + i * 518, fy + 32);
  });
  c.restore();
}

// --- S18: OUTRO END-SCREEN (Dark Framer Optical Theater) ---
function drawS18Outro(c, t, u, dur) {
  c.save();
  const ent = easeSpring(clamp(u * 3.5, 0, 1));
  // Subtle ambient center glow
  const g = c.createRadialGradient(W / 2, 430, 30, W / 2, 430, 520);
  g.addColorStop(0, 'rgba(56,189,248,0.16)');
  g.addColorStop(0.5, 'rgba(229,57,53,0.06)');
  g.addColorStop(1, 'rgba(5,6,8,0)');
  c.fillStyle = g; c.fillRect(0, 0, W, H);

  // Giant Continuity● Wordmark
  c.font = `800 124px ${FONT_EN}`;
  c.fillStyle = '#FFFFFF';
  c.textAlign = 'center'; c.textBaseline = 'middle';
  const wordW = c.measureText('Continuity').width;
  c.fillText('Continuity', W / 2 - 22, 340 + (1 - ent) * 28);
  const pulse = 0.9 + 0.1 * Math.sin(t * 3.5);
  c.save();
  c.shadowColor = '#E53935'; c.shadowBlur = 28;
  c.beginPath(); c.arc(W / 2 + wordW / 2 + 12, 344 + (1 - ent) * 28, 22 * pulse, 0, Math.PI * 2);
  c.fillStyle = '#E53935'; c.fill();
  c.restore();

  c.font = `500 32px ${FONT_ZH}`; c.fillStyle = 'rgba(226,232,240,0.85)';
  c.fillText('Motion that feels inevitable · 开源 60fps 动效设计系统', W / 2, 444 + (1 - ent) * 20);

  // Two luminous repo & live museum URL pills (dynamically measured & symmetrically centered!)
  const p1Text = 'GitHub  github.com/WoYun520/continuity-craft';
  const p2Text = 'npx skills add WoYun520/continuity-craft';
  c.font = `600 19px ${FONT_MONO}`;
  const w1 = c.measureText(p1Text).width + 52 + 16;
  const w2 = c.measureText(p2Text).width + 48;
  const rowGap = 28;
  const row1X = (W - (w1 + rowGap + w2)) / 2;
  drawPill(c, row1X, 524 + (1 - ent) * 18, p1Text, {
    bg: 'rgba(255,255,255,0.08)', color: '#FFFFFF', border: 'rgba(255,255,255,0.22)',
    font: `600 19px ${FONT_MONO}`, h: 54, padX: 26, dot: '#38BDF8',
  });
  drawPill(c, row1X + w1 + rowGap, 524 + (1 - ent) * 18, p2Text, {
    bg: 'rgba(56,189,248,0.14)', color: '#7DD3FC', border: 'rgba(56,189,248,0.38)',
    font: `600 19px ${FONT_MONO}`, h: 54, padX: 24,
  });

  // Bilibili & YouTube Action Pills (dynamically measured & evenly spaced!)
  const ctas = [
    { txt: '👍 点赞支持 Like', col: '#38BDF8' },
    { txt: '⭐ 收藏 & GitHub Star', col: '#FBBF24' },
    { txt: '🔔 关注追更 Subscribe', col: '#34D399' },
  ];
  c.font = `700 20px ${FONT_ZH}`;
  const ctaWidths = ctas.map(ct => c.measureText(ct.txt).width + 52);
  const ctaGap = 26;
  let ctaCurX = (W - (ctaWidths.reduce((a, b) => a + b, 0) + ctaGap * 2)) / 2;
  ctas.forEach((ct, i) => {
    drawPill(c, ctaCurX, 642 + (1 - ent) * 16, ct.txt, {
      bg: 'rgba(255,255,255,0.06)', color: ct.col, border: 'rgba(255,255,255,0.16)',
      font: `700 20px ${FONT_ZH}`, h: 54, padX: 26,
    });
    ctaCurX += ctaWidths[i] + ctaGap;
  });

  c.font = `500 17px ${FONT_MONO}`; c.fillStyle = 'rgba(148,163,184,0.68)';
  c.fillText('LIVE SPECIMEN MUSEUM · woyun520.github.io/continuity-craft', W / 2, 766);
  c.restore();
}

// --- 5.2 Fluted Ribbed Glass Curtain Wipe Between Light <-> Dark Worlds ---
function drawFlutedWipe(c, p) {
  // p goes 0 -> 1 over 0.44s
  const bandW = 540;
  const cx = lerp(-bandW, W + bandW, easeInOutCubic(p));
  const fluteW = 24;
  c.save();
  for (let x = cx - bandW / 2; x < cx + bandW / 2; x += fluteW) {
    if (x + fluteW < 0 || x > W) continue;
    const distNorm = Math.abs((x - cx) / (bandW / 2));
    const alpha = (1 - distNorm * distNorm) * 0.85;
    const g = c.createLinearGradient(x, 0, x + fluteW, 0);
    g.addColorStop(0.0, `rgba(255,255,255,${alpha * 0.45})`);
    g.addColorStop(0.3, `rgba(56,189,248,${alpha * 0.22})`);
    g.addColorStop(0.7, `rgba(11,13,18,${alpha * 0.55})`);
    g.addColorStop(1.0, `rgba(255,255,255,${alpha * 0.30})`);
    c.fillStyle = g;
    c.fillRect(x, 0, fluteW, H);
  }
  c.restore();
}

// --- Main Deterministic Frame Renderer ---
const SCENE_MAP = {
  s01_hook: drawS01Hook,
  s02_three_sins: drawS02ThreeSins,
  s03_root_cause: drawS03RootCause,
  s04_law1_spring: drawS04Law1Spring,
  s05_law2_opacity: drawS05Law2Opacity,
  s06_law3_geometry: drawS06Law3Geometry,
  s07_flip_compare: drawS07FlipCompare,
  s08_chart_island: drawS08ChartIsland,
  s09_morph_dock: drawS09MorphDock,
  s10_optics_lens: drawS10OpticsLens,
  s11_fluted_and_wire: drawS11FlutedWire,
  s12_hardware_led: drawS12HardwareLed,
  s13_voice_thinking: drawS13VoiceThinking,
  s14_diff_swarm: drawS14DiffSwarm,
  s15_wall_6x6: drawS15Wall6x6,
  s16_odometer_install: drawS16OdometerInstall,
  s17_cheatsheet: drawS17CheatSheet,
  s18_outro: drawS18Outro,
};

function findActiveSegment(t) {
  const segs = TL.segments;
  for (let i = 0; i < segs.length; i++) {
    const cur = segs[i];
    const next = segs[i + 1];
    const endBound = next ? (cur.end + next.start) / 2 : TL.total_dur + 1;
    if (t < endBound || i === segs.length - 1) {
      return { seg: cur, idx: i, prev: i > 0 ? segs[i - 1] : null, boundStart: i === 0 ? 0 : (segs[i - 1].end + cur.start) / 2, boundEnd: endBound };
    }
  }
  return { seg: segs[segs.length - 1], idx: segs.length - 1, prev: segs[segs.length - 2], boundStart: 0, boundEnd: TL.total_dur };
}

function renderFrame(t) {
  const { seg, idx, prev, boundStart, boundEnd } = findActiveSegment(t);
  const dark = (seg.theme === 'dark');
  const localT = Math.max(0, t - boundStart);
  const segSpan = Math.max(0.5, boundEnd - boundStart);
  const u = clamp(localT / segSpan, 0, 1);

  // Smooth spring interpolation for top 6-chapter elastic capsule!
  let smoothChap = seg.chapter;
  if (prev && prev.chapter !== seg.chapter && localT < 0.55) {
    smoothChap = lerp(prev.chapter, seg.chapter, easeSpring(localT / 0.55, 0.72, 10.5));
  }

  // 1) World Background
  if (dark) {
    const hue = seg.id === 's12_hardware_led' ? 'crimson' : (seg.id.startsWith('s13') ? 'violet' : 'blue');
    drawDarkTheaterBg(ctx, t, hue);
  } else {
    drawLightEditorialBg(ctx, t);
  }

  // 2) Active 60fps Interactive Scene
  const fn = SCENE_MAP[seg.id];
  if (fn) {
    ctx.save();
    const fadeIn = smoothstep(0.0, 0.22, localT);
    ctx.globalAlpha = idx === 0 ? smoothstep(0.0, 0.35, t) : fadeIn;
    fn(ctx, t, u, segSpan);
    ctx.restore();
  }

  // 3) Top 6-Chapter Elastic Capsule Bar
  drawTopHeader(ctx, t, seg.chapter, smoothChap, dark);

  // 4) Bilingual Clause-Synced Bottom Subtitles
  drawSubtitles(ctx, t, seg, dark);

  // 5) Fluted Glass Curtain Wipe across Light <-> Dark world transitions!
  if (prev && prev.theme !== seg.theme && localT < 0.44) {
    drawFlutedWipe(ctx, localT / 0.44);
  }
  // Gentle fade-out on final 0.5s
  if (t > TL.total_dur - 0.5) {
    ctx.fillStyle = `rgba(5,6,8,${clamp((t - (TL.total_dur - 0.5)) / 0.5, 0, 1)})`;
    ctx.fillRect(0, 0, W, H);
  }
}

// Deterministic CDP frame hook (supports setFrame, renderAtFrame, seekTo)
window.setFrame = function(frameIdx) {
  renderFrame(frameIdx / 60.0);
};
window.seekTo = function(sec) {
  renderFrame(sec);
};
window.renderAtFrame = function(frameIdx) {
  renderFrame(frameIdx / 60.0);
};
window.TOTAL_FRAMES = TL.total_frames;
window.TOTAL_DURATION = TL.total_dur;

window.addEventListener('load', () => {
  renderFrame(0.0);
});
</script>
</body>
</html>
"""


def main():
    with open(os.path.join(BASE, "timeline.json"), encoding="utf-8") as f:
        tl = json.load(f)

    html = HTML_TEMPLATE
    html = html.replace("__TIMELINE_JSON__", json.dumps(tl, ensure_ascii=False))
    html = html.replace("__IMG_HERO__", load_b64("hero.jpg"))
    html = html.replace("__IMG_OPTICS_SPREAD__", load_b64("optics_spread.jpg"))
    html = html.replace("__IMG_STUDIO__", load_b64("studio.jpg"))
    html = html.replace("__IMG_HARDWARE__", load_b64("hardware.jpg"))
    html = html.replace("__IMG_WALL6X6__", load_b64("wall6x6.jpg"))
    html = html.replace("__IMG_PLAYGROUND__", load_b64("playground.jpg"))
    html = html.replace("__IMG_SPLIT_COMPARE__", load_b64("split_compare.jpg"))

    out_path = os.path.join(BASE, "continuity_flagship_1080p60.html")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"Wrote {out_path} ({os.path.getsize(out_path) // 1024} KB) | {tl['total_frames']} frames ({tl['total_dur']}s)")


if __name__ == "__main__":
    main()
