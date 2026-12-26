# WeChat Red Packet Studio (`wechat-red-packet-studio`)

<p align="center">
  <b>English</b> | <a href="./README.zh-CN.md">简体中文</a>
</p>

An end-to-end **Agent Skill** for designing, animating, matting, validating, and packaging **WeChat Red Packet Covers (微信红包封面)** that pass the official [WeChat Red Packet Cover Open Platform](https://cover.weixin.qq.com/) review on the first try.

Built from real-world WeChat platform uploads, error-screenshot pixel measurements, and true WeChat UI Z-Order reverse-engineering—covering all **five official deliverables** from a single theme prompt.

---

## What It Delivers (Full 5-Piece Official Spec)

| Platform Slot | Resolution (px) | Format & Limit | Key Rules Enforced by This Skill |
| :--- | :--- | :--- | :--- |
| **Static Cover** *(Required)* | `957 × 1278` (3:4) | JPG/PNG · `≤ 500 KB` | Top 32% dark uncluttered safe zone for gold blessing text (`y ≈ 315–499`); zero baked-in `開` button or UI |
| **Dynamic Cover** *(Optional)* | `960 × 1280` (3:4 even) | MP4 (`H.264/yuv420p`) · `1–3s` · `≤ 30fps` · `≤ 3000 kbps` · `≤ 20 MB` · Silent | Auto-converts 4–5s Seedance 2.5 / Kling I2V clips into 3.0s seamless loops, reframes if motion hits header text, and exports a pixel-aligned `957×1278` static cover |
| **Cover Pendant** *(Optional)* | `1053 × 1746` | Transparent PNG · `≤ 300 KB` | Enforces real WeChat Z-Order: seals top corners `(48, 117)` & `(1005, 117)` with `0 px` exposed red corners; bottom accents stay strictly on outer edges so WeChat's foreground coral flap never slices them |
| **Chat Bubble Pendant** *(Optional)* | `480 × 384` | Transparent PNG · `≤ 300 KB` | Hard-asserts WeChat's official `96 / 216 / 72` zone (`y = 96..311` strictly `alpha = 0`); shelf-free overflowing or peeking designs tuned for right-half bubble placement |
| **Cover Story** *(Optional)* | `750 × 1250` (3:5) | JPG/PNG · `≤ 300 KB` | Exports both clean and 24K gold-titled poster editions (unified baseline typography) + 4 ready-to-paste story descriptions strictly `≤ 40` Chinese characters |

---

## Visual Showcase & Real Invocation Results

### Case 1: Excavator Scooping Gold Ingots (`挖掘机挖金元宝`)

| Static Covers (3D Blind-Box & GuoChao) | Seedance 2.5 Dynamic 3-Beat Safe-Zone Check | Cover Story Poster (`750×1250`) |
| :---: | :---: | :---: |
| ![Excavator Covers](assets/showcase/case1_excavator_covers.jpg) | ![Excavator Dynamic Beats](assets/showcase/case1_excavator_dynamic_beats.jpg) | ![Excavator Story](assets/showcase/case1_excavator_story.jpg) |

### Case 2: Barber × Year of the Sheep — "From the Head to Wealth" (`理发师 × 羊年：从“头”发财`)

| Static Covers (Route A & Route B) | Cover Pendant + Bubble Pendants (True Z-Order & 96/216/72 Check) | Cover Story Poster (`750×1250`) |
| :---: | :---: | :---: |
| ![Barber Sheep Covers](assets/showcase/case2_barber_sheep_covers.jpg) | ![Barber Sheep Pendants](assets/showcase/case2_barber_sheep_pendants.jpg) | ![Barber Sheep Story](assets/showcase/case2_barber_sheep_story.jpg) |

---

## Installation

### Prerequisites (for Local Processing Scripts)

- **Python 3.10+** with `Pillow` and `numpy`:
  ```bash
  pip install pillow numpy
  ```
- **FFmpeg** on `PATH` (for dynamic cover encoding, 3.0s retiming, and `ffprobe` validation).

### Install as an Agent Skill

#### Option 1: One-Line Install via `skills` CLI (Recommended)

```bash
npx skills add yixl/wechat-red-packet-studio
```

#### Option 2: Manual `git clone` for Specific Agents

- **Google Antigravity (Global)**:
  ```bash
  git clone https://github.com/yixl/wechat-red-packet-studio.git ~/.gemini/config/skills/wechat-red-packet-studio
  ```
- **Claude Code (Global)**:
  ```bash
  git clone https://github.com/yixl/wechat-red-packet-studio.git ~/.claude/skills/wechat-red-packet-studio
  ```
- **Codex / Cursor / Workspace-Scoped Agents**:
  ```bash
  git clone https://github.com/yixl/wechat-red-packet-studio.git .agents/skills/wechat-red-packet-studio
  ```

---

## How to Use with Your AI Agent

Once installed, the agent automatically activates `wechat-red-packet-studio` whenever you mention WeChat red packet covers (`微信红包封面`, `封面挂件`, `气泡挂件`, `封面故事`, `动态红包封面`).

### Example User Prompts to Give Your Agent

1. **Full 5-Piece Suite from Scratch**:
   > "Using `wechat-red-packet-studio`, design a complete 5-piece WeChat Red Packet Cover suite (static cover, dynamic cover + Seedance 2.5 prompt, cover pendant, chat bubble pendant, and cover story) combining a **Barber** theme with **Year of the Sheep**."
2. **Convert an AI Video (Seedance 2.5 / Kling) into a WeChat-Compliant 3s Dynamic Cover**:
   > "I generated this 4-second video in Seedance 2.5 (`path/to/video.mp4`). Check if the peak action collides with WeChat's blessing text, reframe if needed, convert it to a compliant `960×1280` 3s silent H.264 MP4, and export a pixel-aligned `957×1278` static cover."
3. **Fix Platform Validation Errors from a Screenshot**:
   > *(Upload screenshot of WeChat's pink `不可编辑区` error or mobile preview)*  
   > "Fix the bubble pendant / cover pendant alignment based on this WeChat preview screenshot."

---

## Prompt Templates Included

Full templates live in [`references/prompt-templates.md`](references/prompt-templates.md). Below are two core examples ready to adapt:

### 1. Static Cover Prompt (3D Blind-Box Lacquer & 24K Gold · 3:4)

```text
Generate a high-craft vertical 3:4 festive artwork designed specifically as a WeChat Red Packet cover (pure illustration without any UI buttons, text, watermarks, or borders).
- Upper 32%: calm deep imperial crimson background (#7A0B12 to #A8121B) with subtle low-contrast cloud damask and tiny edge sparkles, keeping upper-center dark and uncluttered for WeChat's gold blessing text.
- Middle 34%–78%: centered chunky 3D blind-box figurine of [HERO_SUBJECT] performing [LUCKY_ACTION] in glossy lacquer and brushed 24k gold, with gleaming yuanbao ingots and square-hole coins arcing mid-air.
- Lower 22%: compact sculptural pedestal fading smoothly into a calm deep crimson floor for WeChat's circular '開' button. Format: 3:4.
```

### 2. Dynamic Cover I2V Prompt (Dreamina / Seedance 2.5 · 4s Fixed Camera)

> **Recommended Seedance 2.5 Settings**: First-and-Last-Frame I2V (upload the same static cover to both first and last frames for a seamless loop), Aspect Ratio `3:4`, Duration `4s`.

```text
4秒，3:4竖屏，1080p，高端3D国潮漆器潮玩渲染动态红包封面。以参考图中系着红金烫金围布、端坐在复古朱红金边理发椅上的奶油白与24K鎏金卷毛小羊及悬浮黄金剪刀为主体，在深朱红暗纹空间内完成一次喜庆讨彩的“剪毛生金”开运动作。全局维持原图构图、漆器盲盒质感与暖金演播室布光：画面顶部32%深红暗纹底与底部22%红底保持绝对静止干净，仅中段主体产生动作。0.0–1.3秒，固定机位不动，小金羊灵动眨眼、小耳轻抖，悬浮的24K黄金剪刀与金梳顺滑靠近头顶蓬松卷毛，剪刃扫过细腻金芒；1.3–2.7秒，黄金剪刀利落轻剪两下，被剪落的金白羊毛团在半空幻化为一串旋转闪耀的24K金元宝与方孔铜钱向两侧洒落，所有最高点严格低于画面上方32%祝福语安全线；小羊头顶泛起招财金晕、眉眼弯弯微笑；2.7–4.0秒，元宝与铜钱自然回落，剪刀与金梳柔和退回初始悬浮姿态，无缝衔接初始静止画面。全程固定中景三脚架机位，无推拉摇移与剪辑切换；无声输出，无文字、水印与UI按钮，禁止变形或顶部背景变亮。
```

---

## Expected Invocation Output (Verified Case 2 Result)

When invoked end-to-end on the **Barber × Year of the Sheep** theme, the agent outputs a ready-to-upload directory with every constraint verified:

| Output File | Dimensions | Size | Validation Result |
| :--- | :--- | :--- | :--- |
| `01_主封面_路线A_招财小金羊剪发版_957x1278.jpg` | `957 × 1278` | `212.6 KB` | `≤ 500 KB` · Header & `開` button clear |
| `02_主封面_路线B_Tony羊理发师版_957x1278.jpg` | `957 × 1278` | `231.2 KB` | `≤ 500 KB` · Seamless `+34px` top cushion |
| `03_动态封面_路线A_流光溢彩循环版_960x1280_3s.mp4` | `960 × 1280` | `0.55 MB` | `3.00s` · `30fps` · `H.264/yuv420p` · `1539 kbps` · Silent |
| `05_封面挂件_金剪羊毛元宝满溢版_1053x1746.png` | `1053 × 1746` | `173.2 KB` | `≤ 300 KB` · `0 px` exposed red corners at `y=117` |
| `06_气泡挂件_主推_小金羊趴边版_480x384.png` | `480 × 384` | `103.1 KB` | `≤ 300 KB` · Forbidden `y=96..311` max `alpha = 0` |
| `07_封面故事_发财理发馆_纯净版_750x1250.jpg` | `750 × 1250` | `277.5 KB` | `≤ 300 KB` · Clean panoramic poster |
| `08_封面故事_发财理发馆_贺岁字版_750x1250.jpg` | `750 × 1250` | `263.4 KB` | `≤ 300 KB` · Unified-baseline 24K gold typography |
| `05_全套挂件_拆红包页与聊天气泡真机层级预览.png` | Composite | `762.2 KB` | Real WeChat Z-Order + `96/216/72` visual proof |

**Story Copy Output (`≤ 40` chars, verified)**:
- `一剪去烦恼，一梳迎鸿运！祝你羊年从头发财、喜气洋洋，全年顺心又顺发！` *(34 chars)*
- `Tony 老师专属发财剪已开刃！祝你羊年换个好发型，剪出满头福气与好头彩！` *(34 chars)*

---

## Standalone CLI Scripts

All automation scripts under `scripts/` can also be executed directly:

```bash
# 1. Export 957x1278 static cover (<= 500KB)
python scripts/export_cover_and_story.py cover --input raw.jpg --output out/cover_957x1278.jpg

# 2. Export 750x1250 cover story posters (clean + gold-titled, <= 300KB)
python scripts/export_cover_and_story.py story \
  --input raw_9x16.jpg \
  --out-clean out/story_clean.jpg \
  --out-titled out/story_titled.jpg \
  --title "从头发财" --subtitle "剪去旧岁烦恼丝 · 梳出新年好头彩" --seal "顺"

# 3. Convert Seedance 2.5 / Kling video into compliant 3.0s WeChat MP4 + aligned static cover
python scripts/process_dynamic_cover.py convert \
  --input jimeng_4s.mp4 --out-dir out --prefix 03_dynamic --reframe-scale 0.90 --shift-y 128

# 4. White-background anti-halo matting & compliant pendant assembly
python scripts/build_pendants.py cutout --input white_bg.jpg --output sprite.png
python scripts/build_pendants.py bubble-pendant --top top.png --bottom bot.png --output out/bubble_480x384.png

# 5. Render true WeChat Z-Order + 96/216/72 UI preview board
python scripts/preview_wechat_suite.py pendants \
  --cover out/cover_957x1278.jpg \
  --cover-pendant out/cover_pendant_1053x1746.png \
  --bubble-pendant out/bubble_480x384.png \
  --output out/preview_board.png
```

---

## Repository Structure

```text
wechat-red-packet-studio/
├── SKILL.md                          # Main Agent Skill instructions & 5-stage SOP
├── README.md                         # English documentation
├── README.zh-CN.md                   # Chinese documentation (简体中文文档)
├── LICENSE                           # MIT License
├── references/
│   ├── specs-and-pitfalls.md         # Official WeChat specs, real pixel coordinates & Z-Order pitfalls
│   └── prompt-templates.md           # Static, Seedance 2.5 I2V, Pendant & Story prompt library
├── scripts/
│   ├── export_cover_and_story.py     # 957x1278 cover & 750x1250 story exporter
│   ├── process_dynamic_cover.py      # 960x1280 3s H.264 converter, reframer & shimmer loop generator
│   ├── build_pendants.py             # Anti-halo white-bg matting & 1053x1746 / 480x384 pendant builder
│   └── preview_wechat_suite.py       # Real WeChat Z-Order & 96/216/72 visual validator
└── assets/showcase/                  # Verified real-world case study previews
```

---

## License

[MIT](./LICENSE)
