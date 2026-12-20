#!/usr/bin/env python3
"""Build high-CTR 1920x1080 Bilibili & YouTube Cover Thumbnail HTML for Continuity● Flagship Film."""
import base64
import os

BASE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(BASE, "assets_opt", "wall6x6.jpg"), "rb") as f:
    WALL_B64 = "data:image/jpeg;base64," + base64.b64encode(f.read()).decode("ascii")
with open(os.path.join(BASE, "assets_opt", "optics_spread.jpg"), "rb") as f:
    OPTICS_B64 = "data:image/jpeg;base64," + base64.b64encode(f.read()).decode("ascii")

HTML = r"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<style>
  * { margin: 0; padding: 0; box-sizing: border-box; }
  html, body {
    width: 1920px; height: 1080px; overflow: hidden;
    background: #050608;
    font-family: "PingFang SC", "SF Pro Display", -apple-system, sans-serif;
    position: relative;
  }
  .bg-wall {
    position: absolute; right: -80px; top: -40px;
    width: 1260px; height: 1160px;
    object-fit: cover;
    transform: perspective(1400px) rotateY(-12deg) rotateZ(2deg) scale(1.06);
    opacity: 0.72;
    filter: contrast(1.08) saturate(1.12);
    border-radius: 28px;
    box-shadow: -40px 20px 120px rgba(0, 122, 255, 0.25);
  }
  .vignette {
    position: absolute; inset: 0;
    background: linear-gradient(95deg, #050608 0%, #050608 42%, rgba(5,6,8,0.82) 58%, rgba(5,6,8,0.18) 100%);
  }
  .aura {
    position: absolute; left: -120px; top: 120px;
    width: 820px; height: 820px;
    background: radial-gradient(circle, rgba(0,122,255,0.22) 0%, rgba(5,6,8,0) 70%);
  }
  .left {
    position: relative; z-index: 10;
    padding: 84px 0 0 88px;
    width: 1080px;
  }
  .kicker {
    display: inline-flex; align-items: center; gap: 14px;
    padding: 12px 26px; border-radius: 999px;
    background: rgba(255,255,255,0.08);
    border: 1.5px solid rgba(255,255,255,0.20);
    color: #F8FAFC; font-size: 26px; font-weight: 700; letter-spacing: 1px;
    margin-bottom: 34px;
  }
  .dot {
    width: 16px; height: 16px; border-radius: 50%;
    background: #E53935; box-shadow: 0 0 18px #E53935;
  }
  .title-1 {
    font-size: 132px; font-weight: 900; line-height: 1.08;
    color: #FFFFFF; letter-spacing: -2px;
    text-shadow: 0 12px 42px rgba(0,0,0,0.65);
  }
  .title-2 {
    font-size: 138px; font-weight: 900; line-height: 1.12;
    background: linear-gradient(90deg, #38BDF8 0%, #60A5FA 55%, #A78BFA 100%);
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    letter-spacing: -2px;
    margin-bottom: 42px;
  }
  .vs-row {
    display: flex; align-items: center; gap: 22px;
    margin-bottom: 44px;
  }
  .pill-bad {
    padding: 16px 30px; border-radius: 18px;
    background: rgba(239,68,68,0.16);
    border: 2px solid rgba(239,68,68,0.55);
    color: #FCA5A5; font-size: 32px; font-weight: 800;
  }
  .vs-badge {
    font-size: 30px; font-weight: 900; color: #94A3B8;
  }
  .pill-good {
    padding: 16px 32px; border-radius: 18px;
    background: rgba(16,185,129,0.18);
    border: 2px solid #10B981;
    color: #6EE7B7; font-size: 32px; font-weight: 800;
    box-shadow: 0 0 32px rgba(16,185,129,0.28);
  }
  .bottom-bar {
    display: inline-flex; align-items: center; gap: 28px;
    padding: 20px 34px; border-radius: 22px;
    background: rgba(15, 23, 42, 0.88);
    border: 1.5px solid rgba(56,189,248,0.40);
  }
  .stat { font-size: 34px; font-weight: 900; color: #FFFFFF; }
  .stat span { color: #38BDF8; }
  .sep { width: 2px; height: 34px; background: rgba(255,255,255,0.18); }
  .pip-card {
    position: absolute; right: 78px; bottom: 72px; z-index: 12;
    width: 560px; border-radius: 22px; overflow: hidden;
    border: 2px solid rgba(255,255,255,0.26);
    box-shadow: 0 28px 70px rgba(0,0,0,0.85), 0 0 40px rgba(56,189,248,0.28);
    transform: rotate(-1.5deg);
  }
  .pip-card img { display: block; width: 100%; height: auto; }
  .pip-tag {
    position: absolute; top: 16px; right: 16px;
    background: #0052FF; color: #FFF; font-size: 20px; font-weight: 800;
    padding: 8px 18px; border-radius: 999px;
  }
</style>
</head>
<body>
  <img class="bg-wall" src="__WALL__" />
  <div class="vignette"></div>
  <div class="aura"></div>
  <div class="left">
    <div class="kicker"><span class="dot"></span>OPEN SOURCE · Continuity● 开源动效系统</div>
    <div class="title-1">AI 写的界面</div>
    <div class="title-2">为什么一眼假？</div>
    <div class="vs-row">
      <div class="pill-bad">✕ 默认 AI · 0ms 硬切</div>
      <div class="vs-badge">VS</div>
      <div class="pill-good">✓ 60fps 物理连续性</div>
    </div>
    <div class="bottom-bar">
      <div class="stat"><span>56</span> 项实时标本</div>
      <div class="sep"></div>
      <div class="stat"><span>3</span> 条物理铁律</div>
      <div class="sep"></div>
      <div class="stat"><span>1</span> 行装进 AI</div>
    </div>
  </div>
  <div class="pip-card">
    <img src="__OPTICS__" />
    <div class="pip-tag">WebGL2 液态玻璃</div>
  </div>
</body>
</html>
"""

out = os.path.join(BASE, "thumbnail_1080p.html")
with open(out, "w", encoding="utf-8") as f:
    f.write(HTML.replace("__WALL__", WALL_B64).replace("__OPTICS__", OPTICS_B64))
print("Wrote", out)
