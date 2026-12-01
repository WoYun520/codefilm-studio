<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/brand/logo-mark-reverse.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/brand/logo-mark.svg">
  <img alt="codefilm-studio logo" src="./assets/brand/logo-mark.svg" width="88" height="88">
</picture>

# codefilm-studio

[English](README.md) | **中文**

[![License](https://img.shields.io/badge/license-Apache--2.0-blue)](LICENSE)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-skill-d97757)](SKILL.md)
[![Codex](https://img.shields.io/badge/Codex-skill-10a37f)](SKILL.md)
[![Antigravity](https://img.shields.io/badge/Antigravity-skill-4285F4)](SKILL.md)
[![风格包](https://img.shields.io/badge/%E9%A3%8E%E6%A0%BC%E5%8C%85-32%20%E5%A5%97%E5%AE%9E%E6%B5%8B%E9%AA%8C%E8%AF%81-ff9800)](#风格库预览)
[![成片规格](https://img.shields.io/badge/%E6%88%90%E7%89%87-1080p%2060fps%20CRF%2015-111111)](#交付清单)

<img src="./assets/readme/cover.webp" width="100%" alt="12 套纯代码商业宣传片风格画廊封面">

[**▶ 浏览全部 32 套风格包**](#风格库预览) · [**⚙️ 工作流揭秘**](#它能做什么) · [**🚀 一行安装**](#安装)

</div>

## 它能做什么

只需对 Claude Code、Codex 或 Antigravity 说一句「给我的产品做一支发布宣传片」。Agent 会从 **32 套实测验证的商业视觉风格包** 中自动匹配（或跨风格自由混搭），用你的真实文案与数据写出单文件 **HTML5 Canvas 2D + WebGL2 GLSL** 动效引擎，按背景音乐精确节拍程序化合成 **同调性拟音 Foley**，强制通过 **16 帧视觉体检（`qa_sheet.png`）**，最终在本地输出 **1080p @ 60fps** 双母带 MP4 成片。

它**不是** AI 抽卡视频生成器——**零 AI 视频积分、零文字乱码、零画面漂移、零 Blender、零笨重 Remotion 脚手架**。每一道液态玻璃折射、每一根 K 线蜡烛、每一块机械翻牌和 1-Bit 像素抖动均由确定性代码逐帧绘制，清晰锐利且 100% 可编辑。

**工作流一览**

![五步动态工作流：输入需求或仓库 → 匹配 32 套风格包 → 确定性 WebGL2 + Canvas 60fps 渲染引擎 → 16 帧视觉与鼓点质检 → 输出 1080p60 CRF-15 双母带 MP4](assets/readme/workflow.webp)

> [!TIP]
> ### 为什么是「1 个总控 Skill + 32 个按需风格包」，而不是 32 个平级 Skill？
> 直接装 32 个独立 Skill 会把每轮对话的系统提示词撑爆，甚至被宿主截断隐藏。**codefilm-studio** 采用 **渐进式按需加载（Progressive Disclosure）**：平时只有 `~5 KB` 的轻量路由 [SKILL.md](SKILL.md) 常驻上下文，选中风格后才按需读取对应的 `styles/<id>/style.md` 与参考引擎，永不浪费 Token。

---

## 安装

专为 **Claude Code**、**Codex** 与 **Antigravity** 深度调优。最简单的方式是直接把链接丢给你的 Agent：

```text
帮我安装这个 skill：https://github.com/WoYun520/codefilm-studio
```

或使用 [skills](https://skills.sh/) CLI 一行安装：

```bash
npx skills add WoYun520/codefilm-studio
```

或手动软链安装：

```bash
git clone https://github.com/WoYun520/codefilm-studio.git
cd codefilm-studio

ln -s "$(pwd)" ~/.claude/skills/codefilm-studio        # Claude Code
ln -s "$(pwd)" ~/.codex/skills/codefilm-studio         # Codex
ln -s "$(pwd)" ~/.gemini/config/skills/codefilm-studio # Antigravity
```

---

## 怎么用

直接说人话，不需要记任何复杂命令。

| 你只要说 | Agent 会做什么 |
|---|---|
| `用 codefilm-studio 给我的产品拍一支宣传片` | 自动根据你的行业推荐最契合的 3 套风格包，映射配乐鼓点并直出双母带成片 |
| `用 08-editorial-teal-search 风格拍我们的 AI 研究引擎` | 加载「观星」深青编辑部风格包（2–4 秒沉静长推镜、抛物线转场、行内 `[1][2]` 溯源核验抽屉） |
| `用 25-amber-quant-terminal 展示我们的量化交易平台` | 生成实体彩色 `<GO>` 键盘、实时 K 线、`axis-rescale-shock` 突破纵轴重缩放、盘口深度墙与板块热力图 |
| `把 03-monochrome-3d-dof 浅景深和 24-splitflap-fintech-board 混搭` | 通过 [motion-primitives.md](references/motion-primitives.md) 将 WebGL2 16-tap 物理散景与 Solari 机械翻牌自由融合 |
| `把我的 GitHub 仓库用 09-repo-showcase-grid 做成宣传片 + 六宫格` | 自动抓取仓库真实素材与动图，产出 30 秒高清导演剪辑版 + README 顶部 6 宫格预告 |

---

## 风格库预览

共 **32 套纯代码风格包**，覆盖 5 大商业场景。下方每一张动态预览均直接截取自本地确定性渲染的 **1080p60 真实成片**（零 AI 生成画面）。

<table>
<tr>
<td align="center" width="50%"><b>08 · 深青编辑部引用</b> · SaaS 与 AI<br><img src="./assets/readme/examples/saas-search.webp" width="100%" alt="08-editorial-teal-search 动态预览"><br><sub><code>08-editorial-teal-search</code>：观星沉静节奏、行内 <code>[1][2]</code> 原文核验抽屉与抛物线转场</sub></td>
<td align="center" width="50%"><b>07 · 弹性自动变焦录屏</b> · SaaS 与 AI<br><img src="./assets/readme/examples/saas-zoom.webp" width="100%" alt="07-elastic-zoom-demo 动态预览"><br><sub><code>07-elastic-zoom-demo</code>：弹簧阻尼 3D 自动变焦、贝塞尔丝滑光标与壁纸工坊</sub></td>
</tr>
<tr>
<td align="center" width="50%"><b>06 · AI IDE 代码流 Diff</b> · 开发者工具<br><img src="./assets/readme/examples/dev-codeflow.webp" width="100%" alt="06-codeflow-diff-ide 动态预览"><br><sub><code>06-codeflow-diff-ide</code>：暗曜石 IDE 多文件统一 Diff、实时单测终端与并行 Agent</sub></td>
<td align="center" width="50%"><b>03 · 黑白 3D 浅景深</b> · 开发者工具<br><img src="./assets/readme/examples/dev-dof.webp" width="100%" alt="03-monochrome-3d-dof 动态预览"><br><sub><code>03-monochrome-3d-dof</code>：WebGL2 3D 透视平面投影 + 物理 16-tap Vogel-Disk 光学散景</sub></td>
</tr>
<tr>
<td align="center" width="50%"><b>19 · 1-Bit 实体手摇柄掌机</b> · 硬件与光学<br><img src="./assets/readme/examples/hw-crank.webp" width="100%" alt="19-crank-1bit-handheld 动态预览"><br><sub><code>19-crank-1bit-handheld</code>：可折叠 360° 拉丝手摇柄 + 像素级 400×240 1-Bit Bayer 反射屏</sub></td>
<td align="center" width="50%"><b>18 · 液态玻璃光学折射</b> · 硬件与光学<br><img src="./assets/readme/examples/hw-glass.webp" width="100%" alt="18-liquid-glass-optics 动态预览"><br><sub><code>18-liquid-glass-optics</code>：实时 GLSL ES 3.00 2.5D SDF 凸缘折射、磨砂模糊与色散高光</sub></td>
</tr>
<tr>
<td align="center" width="50%"><b>25 · 华尔街琥珀量化终端</b> · 金融与市场<br><img src="./assets/readme/examples/fin-terminal.webp" width="100%" alt="25-amber-quant-terminal 动态预览"><br><sub><code>25-amber-quant-terminal</code>：彩色 <code>&lt;GO&gt;</code> 键盘、<code>axis-rescale-shock</code> 破位与 L2 盘口深度墙</sub></td>
<td align="center" width="50%"><b>24 · Solari 机械翻牌金融</b> · 金融与市场<br><img src="./assets/readme/examples/fin-splitflap.webp" width="100%" alt="24-splitflap-fintech-board 动态预览"><br><sub><code>24-splitflap-fintech-board</code>：真实 3D 铰链机械翻牌墙 + 拉丝黑钛企业卡</sub></td>
</tr>
<tr>
<td align="center" width="50%"><b>11 · 情感水彩光点与点彩</b> · 品牌叙事<br><img src="./assets/readme/examples/brand-watercolor.webp" width="100%" alt="11-emotive-watercolor-point 动态预览"><br><sub><code>11-emotive-watercolor-point</code>：日光丝绸水彩着色器 + 1,400 点像素点彩动态雕塑</sub></td>
<td align="center" width="50%"><b>27 · 3D 厚底糖果游戏化</b> · 消费增长<br><img src="./assets/readme/examples/pop-candy.webp" width="100%" alt="27-gamified-candy-3d 动态预览"><br><sub><code>27-gamified-candy-3d</code>：零模糊 3D 厚底糖果按钮、按钮全屏擦除与连胜礼花爆发</sub></td>
</tr>
</table>

<details>
<summary><b>展开查看全部 32 套风格包完整索引（含直达规范链接）</b></summary>

#### A. SaaS、AI 工具与开发者大片（9 套）
- `01` [`01-kinetic-rsvp-launch`](styles/01-kinetic-rsvp-launch/style.md)（灵感：Apple Don't Blink 150 BPM 快切与冷幽默静默刹车）
- `02` [`02-macro-ui-shader`](styles/02-macro-ui-shader/style.md)（灵感：Framer 黑底 300% 微距提示词框与 6 着色器轮盘）
- `03` [`03-monochrome-3d-dof`](styles/03-monochrome-3d-dof/style.md)（灵感：Linear 黑白 3D 物理浅景深）
- `04` [`04-3d-command-palette`](styles/04-3d-command-palette/style.md)（灵感：Raycast 悬浮暗玻璃 3D 命令启动栏）
- `05` [`05-prism-edge-network`](styles/05-prism-edge-network/style.md)（灵感：Vercel 黑三角棱镜色散与全球边缘节点球）
- `06` [`06-codeflow-diff-ide`](styles/06-codeflow-diff-ide/style.md)（灵感：Cursor / Claude Code 多文件 Diff 与并行 Agent）
- `07` [`07-elastic-zoom-demo`](styles/07-elastic-zoom-demo/style.md)（灵感：Screen Studio 弹性自动变焦录屏与贝塞尔光标）
- `08` [`08-editorial-teal-search`](styles/08-editorial-teal-search/style.md)（灵感：Perplexity × Studio Freight 观星节奏与引用核验）
- `09` [`09-repo-showcase-grid`](styles/09-repo-showcase-grid/style.md)（灵感：极简白棚开源项目宣传片 + 6 宫格预告）

#### B. 品牌叙事、编辑部与手绘插画（8 套）
- `10` [`10-parchment-serif-editorial`](styles/10-parchment-serif-editorial/style.md)（灵感：Anthropic 温润羊皮纸文艺衬线）
- `11` [`11-emotive-watercolor-point`](styles/11-emotive-watercolor-point/style.md)（灵感：OpenAI × Studio Dumbar 水彩光点与点彩雕塑）
- `12` [`12-monochrome-ink-blocks`](styles/12-monochrome-ink-blocks/style.md)（灵感：Notion 黑白钢笔墨线插画与乐高模块）
- `13` [`13-multiplayer-vector-canvas`](styles/13-multiplayer-vector-canvas/style.md)（灵感：Figma Config 多人光标与矢量画布）
- `14` [`14-swiss-bauhaus-poster`](styles/14-swiss-bauhaus-poster/style.md)（灵感：瑞士国际主义 / 包豪斯 / DIA 孔版海报）
- `15` [`15-tactile-gouache-motion`](styles/15-tactile-gouache-motion/style.md)（灵感：Ordinary Folk / BUCK 温润水粉果冻物理）
- `16` [`16-editorial-data-explainer`](styles/16-editorial-data-explainer/style.md)（灵感：Vox 新闻剪纸拼贴数据科普）
- `17` [`17-cinemascope-35mm-trailer`](styles/17-cinemascope-35mm-trailer/style.md)（灵感：A24 2.39:1 35mm 电影胶片预告）

#### C. 硬件、光学与工业设计（5 套）
- `18` [`18-liquid-glass-optics`](styles/18-liquid-glass-optics/style.md)（灵感：Apple WWDC25 液态玻璃实时 SDF 光学折射）
- `19` [`19-crank-1bit-handheld`](styles/19-crank-1bit-handheld/style.md)（灵感：Playdate × TE 实体 360° 手摇柄 × 1-Bit 反射屏）
- `20` [`20-glyph-dot-matrix`](styles/20-glyph-dot-matrix/style.md)（灵感：Nothing 环形 LED 点阵与暗红单色工业风）
- `21` [`21-industrial-spec-manual`](styles/21-industrial-spec-manual/style.md)（灵感：Teenage Engineering / Dieter Rams 扁平工业手册）
- `22` [`22-optical-lens-monograph`](styles/22-optical-lens-monograph/style.md)（灵感：Leica 黄铜与黑白光学镜头单色志）

#### D. 金融科技、交易终端与战术态势（4 套）
- `23` [`23-luminous-mesh-fintech`](styles/23-luminous-mesh-fintech/style.md)（灵感：Stripe 流体网格渐变与全球支付弧线）
- `24` [`24-splitflap-fintech-board`](styles/24-splitflap-fintech-board/style.md)（灵感：Ramp Solari 物理机械翻牌墙与拉丝黑钛卡）
- `25` [`25-amber-quant-terminal`](styles/25-amber-quant-terminal/style.md)（灵感：Bloomberg Terminal × TradingView 琥珀交易台）
- `26` [`26-tactical-contour-sandtable`](styles/26-tactical-contour-sandtable/style.md)（灵感：Anduril / NASA 3D 发光等高线地形沙盘）

#### E. 游戏化消费、数据派对与实验影像（6 套）
- `27` [`27-gamified-candy-3d`](styles/27-gamified-candy-3d/style.md)（灵感：Duolingo × Rive 厚底 3D 糖果按钮与火焰连胜）
- `28` [`28-dopamine-wrapped-data`](styles/28-dopamine-wrapped-data/style.md)（灵感：Spotify Wrapped 多巴胺年度数据派对）
- `29` [`29-elastic-pastel-browser`](styles/29-elastic-pastel-browser/style.md)（灵感：Arc 弹性糖果色窗口电影感）
- `30` [`30-cosmos-starfield-chronicle`](styles/30-cosmos-starfield-chronicle/style.md)（灵感：Grok 深空星场宇宙纪年）
- `31` [`31-phosphor-crt-arcade`](styles/31-phosphor-crt-arcade/style.md)（灵感：1989 复古 CRT 荧光扫描线终端）
- `32` [`32-high-contrast-mincho-teaser`](styles/32-high-contrast-mincho-teaser/style.md)（灵感：庵野秀明 / 明朝体高对比黑白红预告）

</details>

---

## 交付清单

| 产物 | 说明 |
|---|---|
| **完整主片** | `MP4`，`1920×1080`，`60 fps`，`H.264 CRF 15`，`AAC 256k`，配乐 + 同调性程序化音效（`~-17.4 dB` RMS 零削波） |
| **纯净配乐版** | `*_bgm_only_1080p60.mp4` — 无损视频流秒拷 + 纯净配乐，方便你后期配口播或二剪 |
| **单文件工程源码** | 独立 HTML5 + WebGL2 源码（`*_1080p60.html`），可直接浏览器打开预览或逐帧精调 |
| **16 帧质检接触表** | `qa_sheet.png` — 全片渲染前强制通过的 4×4 视觉防穿帮验收样表 |
| **程序化音效脚本** | 独立 Python + NumPy 拟音混音脚本（`make_audio_*.py`），严丝合缝锁定 BPM 与调性 |

---

## 环境依赖

| 依赖 | 用途 |
|---|---|
| **Node.js 18+** 与 **Chrome / Chromium** | 无头 CDP 2-worker 确定性 60fps 逐帧抓取 |
| **Python 3.9+**（`numpy`, `pillow`） | 音频起音/节拍分析、程序化拟音合成、16 帧 QA 拼图 |
| **FFmpeg / FFprobe** | CRF-15 双母带压制、响度（`volumedetect`）与流完整性校验 |

<details>
<summary><b>16 GB 内存 Mac 与无头 Linux 说明</b></summary>

- **内存安全红线**：16 GB 机器始终锁定 `--workers 2` 串行渲染（Apple Silicon 渲染 2,500 帧 1080p 仅需约 `65–88 秒`）。
- **零磁盘堆积**：`scripts/mux_dual_masters.sh` 在校验完成片 MP4 后会自动清理临时 `frames/` 与 `qa_frames/`。
- **无需额外下载浏览器**：`render_parallel_cdp.mjs` 直接复用系统已安装的 Chrome / Chromium。

</details>

---

## 商标与开源协议

本项目基于 [Apache-2.0](LICENSE) 开源。  
风格表中提及的品牌与设计工作室仅作为历史视觉与动态设计风格灵感参考，本项目与上述公司无任何隶属关系；实际商业交付时请一律替换为你的品牌标识与产品文案。
