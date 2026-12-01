<div align="center">

# CodeFilm Studio

**1 个统一总控 Skill · 32 套纯代码 WebGL2 / Canvas 商业宣传片风格包 · 零 AI 视频积分**

[English](README.md) | **中文**

[![License](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](LICENSE)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-Skill-d97757.svg)](SKILL.md)
[![Codex](https://img.shields.io/badge/Codex-Skill-10a37f.svg)](SKILL.md)
[![Antigravity](https://img.shields.io/badge/Antigravity-Skill-4285F4.svg)](SKILL.md)
[![Output](https://img.shields.io/badge/Output-1080p%2060fps%20CRF%2015-111111.svg)](#架构设计)

<img src="./assets/gallery_hero.png" width="100%" alt="12 套代表风格画廊预览">

</div>

## 这是什么？

**CodeFilm Studio** 让你的 AI 编程助手（Claude Code / Codex / Antigravity）化身为全流程纯代码商业片导演：只需一句话描述产品、贴入官网或 GitHub 仓库，Agent 会从 **32 套经过实机验证的纯代码风格包** 中自动匹配（或跨风格混搭），编写确定性 **HTML5 Canvas 2D + WebGL2 GLSL** 渲染引擎，按背景音乐真实节拍与调性程序化合成拟音 Foley，强制执行 **16 帧视觉体检（`qa_sheet.png`）**，最终在本地输出广播级 **1080p @ 60fps CRF 15 双母带 MP4**。

- **零 AI 视频抽卡积分、零文字乱码、零画面漂移**：每一个字符、折线刻度、液态玻璃折射、K 线蜡烛、1-Bit 像素抖动均由确定性代码逐帧精确渲染。
- **零 Blender、零笨重脚手架**：单文件 HTML + WebGL2 即可运行，由内置 2-worker Chromium CDP 脚本高速确定性逐帧抓取（16 GB 内存 Mac 安全无压力）。
- **1 个总控 Skill，拒绝 32 个平级 Skill 撑爆上下文**：采用渐进式按需加载（Progressive Disclosure），平时仅 `SKILL.md`（~5 KB）常驻上下文；选定风格后才读取对应的 `styles/<id>/style.md` 与参考引擎。
- **标配双母带输出**：每次交付同时包含 `*_1080p60.mp4`（配乐 + 同调性程序化音效）与 `*_bgm_only_1080p60.mp4`（纯净配乐版，视频流零损耗秒拷）。

---

## 快速安装

### 环境依赖
- **Node.js 18+** 与 **Google Chrome / Chromium**
- **Python 3.9+**（`pip install numpy pillow`）
- **FFmpeg**（macOS：`brew install ffmpeg`）

### 安装为 Agent Skill
```bash
# One-line install via skills CLI (recommended)
npx skills add WoYun520/codefilm-studio

# Or clone manually
git clone https://github.com/WoYun520/codefilm-studio.git
cd codefilm-studio

# Claude Code
ln -s "$(pwd)" ~/.claude/skills/codefilm-studio

# Codex
ln -s "$(pwd)" ~/.codex/skills/codefilm-studio

# Antigravity
ln -s "$(pwd)" ~/.gemini/config/skills/codefilm-studio
```

---

## 使用方式

直接用自然语言指挥你的 Agent：

- 「用 `codefilm-studio` 的 `08-editorial-teal-search` 风格，给我的 AI 研究产品拍一支 40 秒发布片」
- 「根据我的量化交易 App，从 `codefilm-studio` 推荐 3 套最合适的风格并开拍」
- 「把 `03-monochrome-3d-dof` 的 3D 浅景深和 `25-amber-quant-terminal` 的实时 K 线混搭，做一支新品预告」
- 「把我的 GitHub 仓库 `https://github.com/...` 用 `09-repo-showcase-grid` 拍成 30 秒宣传片 + 6 宫格动图」

---

## 架构设计

```text
codefilm-studio/
├── SKILL.md                     # 唯一轻量总控路由（~5 KB，永不占满上下文预算）
├── scripts/                     # 零重复共享核心底座
│   ├── render_parallel_cdp.mjs  # 2-worker 确定性 1080p60 Chromium 抓取器
│   ├── beat_probe.py            # 通用音频起音点 / BPM / 小节能量分析器
│   ├── qa_sheet.py              # 通用 16 帧 4×4 视觉质检接触表拼图器
│   └── mux_dual_masters.sh      # CRF-15 双母带压制 + ffprobe + 响度质检 + 自动清理
├── references/                  # 跨风格通用导演知识库
│   ├── craft-rules.md           # 32 套实战沉淀的反套路与防穿帮铁律
│   ├── audio-design.md          # 同调性程序化 Foley 合成与响度标准
│   └── motion-primitives.md     # 可跨风格自由混搭的 WebGL2 光学与转场原子库
└── styles/                      # 32 套工艺命名、按需加载的独立 Style Packs
    ├── 01-kinetic-rsvp-launch/
    ├── ...
    └── 32-high-contrast-mincho-teaser/
```

---

## 32 套商业风格包总览（5 大商业场景）

- **A. SaaS、AI 工具与开发者大片（01–09）**：`01-kinetic-rsvp-launch`（Apple 150 BPM 快切）、`02-macro-ui-shader`（Framer 黑底着色器）、`03-monochrome-3d-dof`（Linear 黑白浅景深）、`04-3d-command-palette`（Raycast 命令栏）、`05-prism-edge-network`（Vercel 棱镜边缘网络）、`06-codeflow-diff-ide`（Cursor 代码流 Diff）、`07-elastic-zoom-demo`（Screen Studio 弹性录屏）、`08-editorial-teal-search`（Perplexity 观星引用）、`09-repo-showcase-grid`（开源仓库 + 六宫格）
- **B. 品牌叙事、编辑部与手绘插画（10–17）**：`10-parchment-serif-editorial`（Anthropic 羊皮纸衬线）、`11-emotive-watercolor-point`（OpenAI 水彩光点与点彩雕塑）、`12-monochrome-ink-blocks`（Notion 墨线乐高）、`13-multiplayer-vector-canvas`（Figma 多人画布）、`14-swiss-bauhaus-poster`（瑞士包豪斯孔版海报）、`15-tactile-gouache-motion`（Ordinary Folk 水粉果冻物理）、`16-editorial-data-explainer`（Vox 剪纸数据科普）、`17-cinemascope-35mm-trailer`（A24 35mm 宽银幕预告）
- **C. 工业硬件、光学折射与触感机械（18–22）**：`18-liquid-glass-optics`（WWDC 液态玻璃 SDF 折射）、`19-crank-1bit-handheld`（Playdate 实体手摇柄 × 1-Bit 反射屏）、`20-glyph-dot-matrix`（Nothing LED 点阵）、`21-industrial-spec-manual`（TE / Dieter Rams 工业手册）、`22-optical-lens-monograph`（Leica 光学单色志）
- **D. 金融科技、交易终端与战术沙盘（23–26）**：`23-luminous-mesh-fintech`（Stripe 流体网格金融）、`24-splitflap-fintech-board`（Ramp 物理机械翻牌）、`25-amber-quant-terminal`（Bloomberg × TradingView 琥珀交易台）、`26-tactical-contour-sandtable`（3D 发光等高线地形沙盘）
- **E. 游戏化消费、数据派对与实验影像（27–32）**：`27-gamified-candy-3d`（Duolingo 厚底 3D 糖果按钮）、`28-dopamine-wrapped-data`（Spotify 多巴胺年度数据）、`29-elastic-pastel-browser`（Arc 弹性糖果窗口）、`30-cosmos-starfield-chronicle`（Grok 深空宇宙纪年）、`31-phosphor-crt-arcade`（1989 复古 CRT 荧光屏）、`32-high-contrast-mincho-teaser`（明朝体高对比预告）

---

## 开源协议与商标声明

本项目基于 [Apache-2.0](LICENSE) 开源。  
文档中所提及的知名品牌与设计工作室名称仅作为历史视觉与动态设计风格灵感参考，本项目与相关公司无任何隶属或官方授权关系；实际生产交付时请一律替换为客户或你自己的品牌标识与文案。
