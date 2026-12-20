/**
 * ContinuityFX — 60fps Continuity● UI-as-Storytelling Engine + 6:3:1 Gallery Palette Mapper
 *
 * Designed to fuse Continuity● physical UI choreography INTO ANY non-UI video topic
 * (AI workflows, product explainers, tech journalism, tutorials, essays) — NOT videos about UI.
 *
 * Core Aesthetic Contract (Strict 6:3:1 Dual-World Discipline):
 *   - 60% Pigmented Light Ground (never sterile #FFFFFF / dull gray)
 *   - 30% Deep Chromatic Ink & Chromatic Darkroom (never dead #000 black + neon blue or black+yellow+green)
 *   - 10% Single Signature Motion Accent (cursors, clicks, active capsules, climax numbers, live pulses)
 *   - Dual-World Flip: Light ground becomes Darkroom highlight ink; Light primary ink becomes Darkroom stage!
 *
 * Deterministic & Seek-Safe: Every primitive is a pure function of time `t` or normalized progress `p`.
 * Zero requestAnimationFrame, zero setTimeout, zero CSS transitions.
 */
(function (global) {
  'use strict';

  const FONT_ZH = '"PingFang SC", "Hiragino Sans GB", "Noto Sans CJK SC", -apple-system, sans-serif';
  const FONT_EN = '"SF Pro Display", "Inter", -apple-system, BlinkMacSystemFont, sans-serif';
  const FONT_MONO = '"SF Mono", "JetBrains Mono", "Menlo", monospace';

  // --- Color Utilities (Deterministic Hex Mixing for Catalog Auto-Derivation) ---
  function hexToRgb(hex) {
    const h = String(hex).replace('#', '');
    const n = parseInt(h.length === 3 ? h.split('').map(c => c + c).join('') : h, 16);
    return [(n >> 16) & 255, (n >> 8) & 255, n & 255];
  }
  function rgbToHex(r, g, b) {
    const cl = v => Math.max(0, Math.min(255, Math.round(v)));
    return '#' + [cl(r), cl(g), cl(b)].map(v => v.toString(16).padStart(2, '0')).join('').toUpperCase();
  }
  function mixHex(a, b, t) {
    const [r1, g1, b1] = hexToRgb(a);
    const [r2, g2, b2] = hexToRgb(b);
    return rgbToHex(r1 + (r2 - r1) * t, g1 + (g2 - g1) * t, b1 + (b2 - b1) * t);
  }
  function hexRgba(hex, alpha) {
    const [r, g, b] = hexToRgb(hex);
    return `rgba(${r},${g},${b},${alpha})`;
  }
  function relLum(hex) {
    const [r, g, b] = hexToRgb(hex).map(v => {
      const c = v / 255;
      return c <= 0.03928 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4);
    });
    return 0.2126 * r + 0.7152 * g + 0.0722 * b;
  }

  /**
   * Curated Benchmark-Verified 6:3:1 Gallery Presets (verbatim from snow-video 100-palette catalog.json)
   */
  const PRESETS = {
    '053': {
      id: '053', name: '杏白红蓝', benchmark: 'BUCK × Vox Editorial 6:3:1',
      light: '#FDF0D5', dark: '#003049', accent: '#D62828',
    },
    '042': {
      id: '042', name: '青瓷陶土', benchmark: 'Ordinary Folk × Japanese Celadon',
      light: '#E4EEE6', dark: '#1F4433', accent: '#B05B24',
    },
    '031': {
      id: '031', name: '云杉纸页', benchmark: 'Stripe Press × Kinfolk Monograph',
      light: '#EEE9D6', dark: '#132C1F', accent: '#9A6B32', accentDark: '#E3BD8D',
    },
    '029': {
      id: '029', name: '青绿桃雾', benchmark: 'Dia Studio × Vimeo Retro Optical',
      light: '#F5E9E4', lightWarm: '#EFCBBE', dark: '#1C1B21', accent: '#008C8D', accentDark: '#26B5B6',
    },
    '014': {
      id: '014', name: '熔岩深绿', benchmark: 'Dia Studio × Industrial Bold',
      light: '#ECF2F0', dark: '#003D37', accent: '#EB4743',
    },
    '026': {
      id: '026', name: '酒红旧梦', benchmark: 'A24 × Luxury Print Monograph',
      light: '#FCF5E2', dark: '#4A010A', accent: '#8A2D28', accentDark: '#E8A598',
    },
  };

  /**
   * Derive a complete Dual-World 6:3:1 theme from either:
   *   - a preset id ('053', '042', '031', '029', '014', '026'), OR
   *   - a raw entry from assets/palettes/catalog.json, OR
   *   - a custom 3-color spec { light, dark, accent }
   */
  function buildTheme(specOrId) {
    let spec = typeof specOrId === 'string' ? PRESETS[specOrId] : specOrId;
    if (!spec) spec = PRESETS['053'];

    // Support direct catalog.json entry ({ colors: [{hex}, ...], default_roles })
    if (Array.isArray(spec.colors) && spec.colors.length >= 2) {
      const sorted = [...spec.colors].sort((a, b) => relLum(b.hex) - relLum(a.hex));
      const lightest = sorted[0].hex;
      const darkest = sorted[sorted.length - 1].hex;
      const mid = sorted.length >= 3 ? sorted[1].hex : (spec.default_roles?.accent?.hex || darkest);
      spec = {
        id: spec.number || 'custom',
        name: spec.name || 'Custom Catalog',
        light: relLum(lightest) > 0.55 ? lightest : mixHex(lightest, '#FAF7F0', 0.82),
        dark: relLum(darkest) < 0.16 ? darkest : mixHex(darkest, '#0E141B', 0.65),
        accent: mid,
      };
    }

    const light = spec.light;
    const dark = spec.dark;
    const accent = spec.accent;
    const accentDark = spec.accentDark || mixHex(accent, '#FFFFFF', 0.34);

    return {
      id: spec.id || '053',
      name: spec.name || '杏白红蓝',
      // Light World (60% pigmented ground + 30% chromatic ink + 10% signature accent)
      paper: light,
      paperWarm: spec.lightWarm || mixHex(light, dark, 0.08),
      card: mixHex(light, '#FFFFFF', 0.72),
      ink: dark,
      inkBorder: dark,
      inkMid: mixHex(dark, light, 0.24),
      inkMuted: mixHex(dark, light, 0.34),
      inkFaint: mixHex(dark, light, 0.54),
      inkMist: mixHex(dark, light, 0.74),
      // Signature 10% Accent
      accent: accent,
      accentLt: accentDark,
      accentWash: mixHex(accent, '#FFFFFF', 0.88),
      // Dark World (Chromatic Darkroom — NEVER dead #000 + yellow + green!)
      obsidian: mixHex(dark, '#000000', 0.28),
      obsCard: dark,
      obsChrome: mixHex(dark, '#000000', 0.42),
      cream: light,
      creamCard: mixHex(light, '#FFFFFF', 0.72),
      // Folder / Artifact pigment matched strictly to accent
      folderTop: mixHex(accent, '#FFFFFF', 0.14),
      folderBot: mixHex(accent, '#000000', 0.14),
      folderTab: mixHex(accent, '#000000', 0.24),
    };
  }

  // --- Deterministic Physics & Math ---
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
    const end = 1 - Math.exp(-zeta * omega) * (Math.cos(wd) + (zeta * omega / wd) * Math.sin(wd));
    return val / (end || 1);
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

  // --- Dual-World Backdrops ---
  function drawLightStudioBg(c, W, H, pal) {
    c.fillStyle = pal.paper;
    c.fillRect(0, 0, W, H);
    c.fillStyle = hexRgba(pal.ink, 0.075);
    for (let gx = 20; gx < W; gx += 32) {
      for (let gy = 20; gy < H; gy += 32) c.fillRect(gx, gy, 1.4, 1.4);
    }
  }

  function drawDarkTheaterBg(c, W, H, t, pal, mood = 'accent') {
    c.fillStyle = pal.obsidian;
    c.fillRect(0, 0, W, H);
    const g1 = c.createRadialGradient(
      W * (0.5 + 0.04 * Math.sin(t * 0.4)), H * 0.44, 24, W * 0.5, H * 0.46, 780
    );
    if (mood === 'accent') {
      g1.addColorStop(0, hexRgba(pal.accent, 0.28));
      g1.addColorStop(0.55, hexRgba(pal.cream, 0.05));
    } else {
      g1.addColorStop(0, hexRgba(pal.obsCard, 0.72));
      g1.addColorStop(0.55, hexRgba(pal.accent, 0.08));
    }
    g1.addColorStop(1, hexRgba(pal.obsidian, 0));
    c.fillStyle = g1; c.fillRect(0, 0, W, H);

    c.strokeStyle = hexRgba(pal.cream, 0.045); c.lineWidth = 1;
    for (let gx = 0; gx < W; gx += 64) { c.beginPath(); c.moveTo(gx, 0); c.lineTo(gx, H); c.stroke(); }
    for (let gy = 0; gy < H; gy += 64) { c.beginPath(); c.moveTo(0, gy); c.lineTo(W, gy); c.stroke(); }
  }

  // --- Shared Tactile Chrome Primitives ---
  function drawElevatedCard(c, x, y, w, h, r, pal, opts = {}) {
    const { dark = false, accent = null, fillOverride = null } = opts;
    c.save();
    c.shadowColor = dark ? 'rgba(0,0,0,0.58)' : hexRgba(pal.ink, 0.08);
    c.shadowBlur = dark ? 40 : 20;
    c.shadowOffsetY = dark ? 16 : 8;
    rrect(c, x, y, w, h, r);
    c.fillStyle = fillOverride || (dark ? pal.obsCard : pal.card);
    c.fill();
    c.restore();

    c.save();
    rrect(c, x, y, w, h, r);
    c.strokeStyle = accent || (dark ? hexRgba(pal.cream, 0.22) : pal.inkBorder);
    c.lineWidth = dark ? 1.5 : 1.9;
    c.stroke();
    c.restore();
  }

  function drawPill(c, x, y, text, pal, opts = {}) {
    const {
      font = `700 16px ${FONT_ZH}`,
      bg = pal.ink,
      color = pal.creamCard,
      border = null,
      dot = null,
      padX = 18,
      h = 36,
      center = false,
    } = opts;
    c.save();
    c.font = font;
    const tw = c.measureText(text).width;
    const dotW = dot ? 16 : 0;
    const w = tw + padX * 2 + dotW;
    const px = center ? x - w / 2 : x;
    rrect(c, px, y, w, h, h / 2);
    c.fillStyle = bg; c.fill();
    if (border) { c.strokeStyle = border; c.lineWidth = 1.6; c.stroke(); }
    if (dot) {
      c.beginPath(); c.arc(px + padX + 4, y + h / 2, 4.5, 0, Math.PI * 2);
      c.fillStyle = dot; c.fill();
    }
    c.fillStyle = color;
    c.textAlign = 'left'; c.textBaseline = 'middle';
    c.fillText(text, px + padX + dotW, y + h / 2 + 0.5);
    c.restore();
    return w;
  }

  function drawEditorialHeaderPill(c, x, y, leftTxt, rightTxt, pal, center = false) {
    c.save();
    c.font = `700 16px ${FONT_ZH}`;
    const lw = c.measureText(leftTxt).width;
    const rw = c.measureText(rightTxt).width;
    const innerW = rw + 24;
    const totalW = 22 + lw + 14 + innerW + 8;
    const px = center ? x - totalW / 2 : x;
    const h = 44;
    rrect(c, px, y, totalW, h, h / 2);
    c.fillStyle = pal.ink; c.fill();
    c.fillStyle = pal.cream;
    c.textAlign = 'left'; c.textBaseline = 'middle';
    c.fillText(leftTxt, px + 22, y + h / 2 + 0.5);
    const rx = px + 22 + lw + 14;
    rrect(c, rx, y + 6, innerW, h - 12, (h - 12) / 2);
    c.fillStyle = pal.accent; c.fill();
    c.fillStyle = pal.creamCard;
    c.textAlign = 'center';
    c.fillText(rightTxt, rx + innerW / 2, y + h / 2 + 0.5);
    c.restore();
    return totalW;
  }

  function drawCursor(c, x, y, pal, scale = 1.0, click = 0) {
    c.save();
    c.translate(x, y);
    if (click > 0.01) {
      c.beginPath();
      c.arc(0, 0, 12 + click * 32, 0, Math.PI * 2);
      c.strokeStyle = hexRgba(pal.accent, (1 - click) * 0.72);
      c.lineWidth = 2.6; c.stroke();
    }
    const s = scale * (1 - 0.14 * Math.sin(click * Math.PI));
    c.scale(s, s);
    c.shadowColor = 'rgba(0,0,0,0.32)'; c.shadowBlur = 10; c.shadowOffsetY = 4;
    c.beginPath();
    c.moveTo(0, 0); c.lineTo(0, 28); c.lineTo(7, 21.5);
    c.lineTo(12, 31.5); c.lineTo(16.5, 29.2); c.lineTo(11.5, 19.2); c.lineTo(20.5, 19.2);
    c.closePath();
    c.fillStyle = pal.ink; c.fill();
    c.lineWidth = 2.0; c.strokeStyle = pal.creamCard; c.stroke();
    c.restore();
  }

  // --- Continuity● 1.7 Elastic Shared Tab Capsule (Persistent Chapter Bar) ---
  function drawElasticChapterBar(c, W, t, chapters, dark, pal, opts = {}) {
    const { brandText = '', totalLabel = '', showProgress = 1 } = opts;
    const barH = 82;
    c.save();
    c.fillStyle = dark ? hexRgba(pal.obsidian, 0.92) : hexRgba(pal.paper, 0.95);
    c.fillRect(0, 0, W, barH);
    c.fillStyle = dark ? hexRgba(pal.cream, 0.16) : pal.inkBorder;
    c.fillRect(0, barH - 1.5, W, 1.5);

    if (brandText) {
      drawPill(c, 52, 23, brandText, pal, {
        bg: dark ? pal.obsCard : pal.ink,
        color: pal.creamCard,
        border: dark ? hexRgba(pal.cream, 0.26) : null,
        dot: pal.accent,
        font: `700 15px ${FONT_ZH}`, h: 36, padX: 16,
      });
    }

    if (showProgress > 0.01 && chapters && chapters.length) {
      c.save();
      c.globalAlpha = showProgress;
      const tabW = Math.min(224, Math.floor((W - 620) / chapters.length));
      const trackW = tabW * chapters.length + 12;
      const trackX = (W - trackW) / 2;
      const trackY = 18, trackH = 46;

      rrect(c, trackX, trackY, trackW, trackH, 23);
      c.fillStyle = dark ? pal.obsCard : pal.card; c.fill();
      c.strokeStyle = dark ? hexRgba(pal.cream, 0.22) : pal.inkBorder;
      c.lineWidth = 1.6; c.stroke();

      let actIdx = 0;
      for (let i = 0; i < chapters.length; i++) if (t >= chapters[i].start) actIdx = i;
      let smoothPos = actIdx;
      if (actIdx > 0) {
        const dt = t - chapters[actIdx].start;
        if (dt < 0.55) smoothPos = lerp(actIdx - 1, actIdx, easeSpring(dt / 0.55, 0.70, 10.8));
      }
      const pillX = trackX + 6 + smoothPos * tabW;
      const stretch = Math.abs(smoothPos - Math.round(smoothPos)) * 20;

      rrect(c, pillX - stretch * 0.5, trackY + 4, tabW + stretch, trackH - 8, 19);
      c.fillStyle = dark ? pal.accent : pal.ink; c.fill();

      chapters.forEach((ch, idx) => {
        const cx = trackX + 6 + idx * tabW + tabW / 2;
        const isAct = (idx === actIdx);
        c.font = `${isAct ? 700 : 600} 15px ${FONT_ZH}`;
        c.fillStyle = isAct ? pal.creamCard : (dark ? hexRgba(pal.cream, 0.62) : pal.inkMuted);
        c.textAlign = 'center'; c.textBaseline = 'middle';
        c.fillText(`${ch.num} ${ch.label}`, cx, trackY + trackH / 2 + 0.5);
      });
      c.restore();
    }

    if (totalLabel) {
      const mm = String(Math.floor(t / 60)).padStart(2, '0');
      const ss = String(Math.floor(t % 60)).padStart(2, '0');
      c.font = `700 15px ${FONT_MONO}`;
      c.fillStyle = dark ? hexRgba(pal.cream, 0.74) : pal.ink;
      c.textAlign = 'right'; c.textBaseline = 'middle';
      c.fillText(`${mm}:${ss} / ${totalLabel}`, W - 54, barH / 2 + 1);
    }
    c.restore();
  }

  // --- Continuity● 2.1 Auto-Height Dynamic Island ---
  function drawDynamicIsland(c, cx, y, progress, text, pal) {
    const iw = lerp(180, 560, progress), ih = lerp(48, 64, progress);
    c.save();
    rrect(c, cx - iw / 2, y, iw, ih, ih / 2);
    c.fillStyle = pal.ink; c.fill();
    rrect(c, cx - iw / 2, y, iw, ih, ih / 2); c.clip();
    const alpha = clamp((progress - 0.55) / 0.35, 0, 1);
    if (alpha > 0.01) {
      c.globalAlpha = alpha;
      c.beginPath(); c.arc(cx - iw / 2 + 34, y + ih / 2, 7, 0, Math.PI * 2);
      c.fillStyle = pal.accentLt; c.fill();
      c.font = `700 20px ${FONT_ZH}`; c.fillStyle = pal.creamCard;
      c.textAlign = 'left'; c.textBaseline = 'middle';
      c.fillText(text, cx - iw / 2 + 54, y + ih / 2 + 1);
    }
    c.restore();
  }

  // --- Continuity● 5.1 Live Offscreen-Canvas Liquid Glass Refractive Lens ---
  function drawLiquidGlassLens(c, srcCanvas, lx, ly, lw, lh, pal, mag = 1.25) {
    const lr = lh / 2;
    c.save();
    c.shadowColor = 'rgba(0,0,0,0.68)'; c.shadowBlur = 42; c.shadowOffsetY = 24;
    rrect(c, lx - lw / 2, ly - lh / 2, lw, lh, lr);
    c.fillStyle = hexRgba(pal.cream, 0.04); c.fill();
    c.restore();

    c.save();
    rrect(c, lx - lw / 2, ly - lh / 2, lw, lh, lr);
    c.clip();
    c.drawImage(
      srcCanvas,
      lx - lw / (2 * mag), ly - lh / (2 * mag), lw / mag, lh / mag,
      lx - lw / 2, ly - lh / 2, lw, lh
    );
    c.save();
    c.globalAlpha = 0.14;
    c.globalCompositeOperation = 'screen';
    c.drawImage(
      srcCanvas,
      lx - lw / (2 * (mag + 0.03)) - 3, ly - lh / (2 * (mag + 0.03)), lw / (mag + 0.03), lh / (mag + 0.03),
      lx - lw / 2, ly - lh / 2, lw, lh
    );
    c.restore();

    const lg = c.createLinearGradient(lx - lw / 2, ly - lh / 2, lx + lw / 2, ly + lh / 2);
    lg.addColorStop(0.0, hexRgba(pal.cream, 0.28));
    lg.addColorStop(0.32, hexRgba(pal.accent, 0.10));
    lg.addColorStop(0.75, hexRgba(pal.cream, 0.03));
    lg.addColorStop(1.0, hexRgba(pal.cream, 0.24));
    c.fillStyle = lg;
    c.fillRect(lx - lw / 2, ly - lh / 2, lw, lh);

    rrect(c, lx - lw / 2 + 4, ly - lh / 2 + 4, lw - 8, lh - 8, lr - 4);
    c.strokeStyle = hexRgba(pal.accent, 0.52); c.lineWidth = 4; c.stroke();
    rrect(c, lx - lw / 2 + 7, ly - lh / 2 + 7, lw - 14, lh - 14, lr - 7);
    c.strokeStyle = hexRgba(pal.cream, 0.44); c.lineWidth = 3; c.stroke();
    c.restore();

    rrect(c, lx - lw / 2, ly - lh / 2, lw, lh, lr);
    c.strokeStyle = hexRgba(pal.cream, 0.92); c.lineWidth = 2.4; c.stroke();
  }

  // --- Continuity● 5.2 Fluted Glass Curtain Wipe ---
  function drawFlutedWipe(c, W, H, p, pal) {
    const bandW = 520;
    const cx = lerp(-bandW, W + bandW, easeInOutCubic(p));
    const fluteW = 24;
    c.save();
    for (let x = cx - bandW / 2; x < cx + bandW / 2; x += fluteW) {
      if (x + fluteW < 0 || x > W) continue;
      const dn = Math.abs((x - cx) / (bandW / 2));
      const a = (1 - dn * dn) * 0.85;
      const g = c.createLinearGradient(x, 0, x + fluteW, 0);
      g.addColorStop(0.0, hexRgba(pal.cream, a * 0.55));
      g.addColorStop(0.35, hexRgba(pal.accent, a * 0.16));
      g.addColorStop(0.75, hexRgba(pal.ink, a * 0.68));
      g.addColorStop(1.0, hexRgba(pal.cream, a * 0.32));
      c.fillStyle = g;
      c.fillRect(x, 0, fluteW, H);
    }
    c.restore();
  }

  // --- Continuity● 8.1 Dieter Rams Physical Toggle ---
  function drawPhysicalToggle(c, cx, cy, flipP, leftLabel, rightLabel, pal) {
    const bw = 780, bh = 124, bx = cx - bw / 2, by = cy - bh / 2;
    drawElevatedCard(c, bx, by, bw, bh, 24, pal, { dark: false });
    c.save();
    c.font = `800 22px ${FONT_ZH}`;
    c.fillStyle = flipP < 0.5 ? pal.accent : pal.inkFaint;
    c.textAlign = 'right'; c.textBaseline = 'middle';
    c.fillText(leftLabel, cx - 128, cy);

    c.fillStyle = flipP >= 0.5 ? pal.ink : pal.inkFaint;
    c.textAlign = 'left';
    c.fillText(rightLabel, cx + 128, cy);

    const slW = 192, slH = 66, slX = cx - slW / 2, slY = cy - slH / 2;
    rrect(c, slX, slY, slW, slH, 16);
    c.fillStyle = pal.ink; c.fill();
    const thW = 84, thH = 54;
    const thX = slX + 6 + flipP * (slW - thW - 12), thY = slY + 6;
    rrect(c, thX, thY, thW, thH, 12);
    c.fillStyle = pal.card; c.fill();
    rrect(c, thX + thW / 2 - 2, thY + 15, 4, 24, 2);
    c.fillStyle = pal.inkMuted; c.fill();

    c.beginPath(); c.arc(cx + 114, cy, 5.5, 0, Math.PI * 2);
    c.fillStyle = flipP > 0.5 ? pal.accent : pal.inkMist; c.fill();
    c.restore();
    return { thumbX: thX + thW / 2, thumbY: thY + thH / 2 };
  }

  // --- Continuity● 2.4 Tactile Ceramic Split-Flap Odometer ---
  function drawCeramicSplitFlap(c, x, y, digits, isTarget, pal) {
    const s = String(digits);
    for (let d = 0; d < s.length; d++) {
      const dx = x + d * 150, dy = y, dw = 128, dh = 176;
      c.save();
      c.shadowColor = hexRgba(pal.ink, 0.14); c.shadowBlur = 12; c.shadowOffsetY = 6;
      rrect(c, dx, dy, dw, dh, 16);
      c.fillStyle = pal.card; c.fill();
      c.restore();

      rrect(c, dx, dy, dw, dh, 16);
      c.strokeStyle = pal.inkBorder; c.lineWidth = 2.0; c.stroke();

      c.fillStyle = hexRgba(pal.ink, 0.18); c.fillRect(dx + 6, dy + dh / 2 - 1, dw - 12, 2);
      c.fillStyle = pal.ink;
      rrect(c, dx + 2, dy + dh / 2 - 10, 6, 20, 3); c.fill();
      rrect(c, dx + dw - 8, dy + dh / 2 - 10, 6, 20, 3); c.fill();

      c.font = `900 106px ${FONT_MONO}`;
      c.fillStyle = isTarget ? pal.accent : pal.ink;
      c.textAlign = 'center'; c.textBaseline = 'middle';
      c.fillText(s[d], dx + dw / 2, dy + dh / 2 + 4);
    }
  }

  // --- Personal IP Sticker Character (60fps Spring Pop-in + Breathing Bob + Speech Bubble) ---
  function drawIpSticker(c, img, cx, bottomY, height, t, pal, opts = {}) {
    const {
      enterP = 1, alpha = 1, flipX = false,
      bubble = null, bubbleBg = pal.ink, bubbleColor = pal.creamCard,
      bubbleBorder = null, bubbleOffsetX = 0, bubbleOffsetY = -14, phase = 0,
    } = opts;
    if (!img || !img.complete || img.naturalWidth === 0 || enterP <= 0.01 || alpha <= 0.01) return;
    const drawH = height;
    const drawW = drawH * (img.naturalWidth / img.naturalHeight);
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
      drawPill(c, bx, by, bubble, pal, {
        bg: bubbleBg, color: bubbleColor, border: bubbleBorder,
        font: `800 16px ${FONT_ZH}`, h: 36, padX: 16, center: true,
      });
      if (Math.abs(bubbleOffsetX) < 40) {
        c.beginPath();
        c.moveTo(bx - 7, by + 35); c.lineTo(bx + 7, by + 35); c.lineTo(bx, by + 44);
        c.closePath(); c.fillStyle = bubbleBg; c.fill();
      }
      c.restore();
    }
  }

  global.ContinuityFX = {
    PRESETS,
    buildTheme,
    mixHex,
    hexRgba,
    clamp,
    lerp,
    smoothstep,
    easeOutQuart,
    easeInOutCubic,
    easeSpring,
    rrect,
    drawLightStudioBg,
    drawDarkTheaterBg,
    drawElevatedCard,
    drawPill,
    drawEditorialHeaderPill,
    drawCursor,
    drawElasticChapterBar,
    drawDynamicIsland,
    drawLiquidGlassLens,
    drawFlutedWipe,
    drawPhysicalToggle,
    drawCeramicSplitFlap,
    drawIpSticker,
  };
})(typeof window !== 'undefined' ? window : globalThis);
