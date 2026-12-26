# 微信红包封面全套定制 Agent Skill (`wechat-red-packet-studio`)

<p align="center">
  <a href="./README.md">English</a> | <b>简体中文</b>
</p>

一套面向 AI Agent（Antigravity / Claude Code / Codex / Cursor / OpenClaw 等）的**微信红包封面全流程定制专属 Skill**。基于 [微信红包封面开放平台](https://cover.weixin.qq.com/) 真机上传实测、报错红框坐标逆向与真实遮挡层级（Z-Order）沉淀而成，一句话主题即可端到端交付**直接过审的微信红包五件套**。

---

## 核心能力与五件套官方合规规格

| 平台上传栏位 | 标准分辨率 (px) | 格式与体积上限 | 本 Skill 自动保障的过审红线 |
| :--- | :--- | :--- | :--- |
| **静态主封面** *(必填)* | `957 × 1278` (3:4) | JPG/PNG · `≤ 500 KB` | 顶部 32% 深色干净留白，确保浅金色祝福语（真机实测 `y ≈ 315–499`）高对比可读；绝不自带“開”字或水印 |
| **动态封面** *(选填)* | `960 × 1280` (3:4 偶数) | MP4 (`H.264/yuv420p`) · `1–3s` · `≤ 30fps` · `≤ 3000 kbps` · `≤ 20 MB` · 无声 | 支持本地直接生成 3 秒流光循环，也支持将即梦 Seedance 2.5 / 可灵 4–5 秒原片一键转码、防撞字无损下移并导出像素对齐的 `957×1278` 配套静图 |
| **封面挂件** *(选填)* | `1053 × 1746` | 透明 PNG · `≤ 300 KB` | 严格遵循微信真实 Z-Order：顶部完整包住 `(48, 117)` 与 `(1005, 117)` 做到 `0 px` 露角；底部装饰仅沿外缘溢散，避开系统橘红下兜的硬切遮挡 |
| **气泡挂件** *(选填)* | `480 × 384` | 透明 PNG · `≤ 300 KB` | 代码级强断言官方 `96 / 216 / 72` 红线（中部 `y = 96..311` 必须 100% `alpha = 0`）；采用无托板满溢或 Q 版趴边设计，完美契合聊天气泡右半边展示特性 |
| **封面故事** *(选填)* | `750 × 1250` (3:5) | JPG/PNG · `≤ 300 KB` | 同步导出纯净版 + 24K 鎏金标题字版（统一基线防偏字），并附 4 条不同风格且严格 `≤ 40 字` 的故事描述文案 |

---

## 实测案例展示与真机校验效果

### 案例一：挖掘机挖金元宝（3D 潮玩 + 即梦 Seedance 2.5 真实抬臂挖金 + 纯金满溢挂件）

| 静态主封面双风格预览 | 即梦动态三大节拍安全区实测 | 封面故事海报 (`750×1250`) |
| :---: | :---: | :---: |
| ![挖掘机主封面](assets/showcase/case1_excavator_covers.jpg) | ![挖掘机动态节拍](assets/showcase/case1_excavator_dynamic_beats.jpg) | ![挖掘机封面故事](assets/showcase/case1_excavator_story.jpg) |

### 案例二：理发师 × 羊年——《从“头”发财》（双路线主封面 + 金剪羊毛满溢挂件 + 小金羊趴边气泡）

| 主封面 A / B 双路线对比 | 封面挂件 + 两版气泡挂件（真机 Z-Order & `96/216/72` 校验） | 封面故事海报 (`750×1250`) |
| :---: | :---: | :---: |
| ![理发师羊年主封面](assets/showcase/case2_barber_sheep_covers.jpg) | ![理发师羊年全套挂件](assets/showcase/case2_barber_sheep_pendants.jpg) | ![理发师羊年封面故事](assets/showcase/case2_barber_sheep_story.jpg) |

---

## 安装指南

### 1. 本地运行环境依赖（用于自动抠图、转码与预览脚本）

- **Python 3.10+** 及图像处理库：
  ```bash
  pip install pillow numpy
  ```
- **FFmpeg**（已加入系统 `PATH`，用于 `960×1280` H.264/yuv420p 动态封面编码与 `ffprobe` 参数校验）。

### 2. 安装到你的 AI Agent

#### 方式一：通过 `skills` CLI 一键安装（推荐）

```bash
npx skills add yixl/wechat-red-packet-studio
```

#### 方式二：手动克隆到各 Agent 的 Skills 目录

- **Antigravity（全局生效）**：
  ```bash
  git clone https://github.com/yixl/wechat-red-packet-studio.git ~/.gemini/config/skills/wechat-red-packet-studio
  ```
- **Claude Code（全局生效）**：
  ```bash
  git clone https://github.com/yixl/wechat-red-packet-studio.git ~/.claude/skills/wechat-red-packet-studio
  ```
- **Codex / Cursor / 项目级 Agent**：
  ```bash
  git clone https://github.com/yixl/wechat-red-packet-studio.git .agents/skills/wechat-red-packet-studio
  ```

---

## 如何在 Agent 中使用

安装完成后，只要你在对话中提到**微信红包封面、封面挂件、气泡挂件、封面故事、动态红包封面**，Agent 就会自动加载本 Skill 并按五阶段 SOP 执行。

### 常用对话调用示例

1. **一句话启动全套五件套创作**：
   > 「帮我用 `wechat-red-packet-studio` 设计一套结合**理发师**与**羊年**主题的微信红包封面五件套（静图、动态视频+即梦提示词、封面挂件、气泡挂件、封面故事），要 3D 国潮盲盒质感。」
2. **把即梦 / 可灵生成的视频一键做成合规微信动态封面**：
   > 「这是我在即梦生成的 4 秒视频（`xxx.mp4`），帮我检查高潮动作有没有撞到微信祝福语，按微信规范转成 `960×1280` 3 秒无声循环 MP4，并抽一帧像素对齐的 `957×1278` 配套静图。」
3. **根据微信后台报错图或真机截图秒级微调**：
   > *(直接粘贴微信后台的粉色「不可编辑区」报错图或手机预览图)*  
   > 「按这张微信后台截图帮我微调气泡挂件 / 封面挂件的边界对齐。」

---

## 核心提示词模板示例

完整提示词库位于 [`references/prompt-templates.md`](references/prompt-templates.md)，以下为最常用的静图与即梦动态模板：

### 1. 主封面生图提示词（3D 国潮盲盒漆器与 24K 鎏金 · 3:4）

```text
高端3D国潮盲盒漆器与24K鎏金质感，微信红包封面竖版构图（3:4，纯净画面无任何文字、Logo、按钮与边框）。
- 顶部32%：深朱红暗纹背景（#7A0B12过渡至#A8121B），仅极淡暗纹祥云与左右边缘微小暖金光斑，正上方深沉留白确保浅金色祝福语清晰可读。
- 中段34%–78%：视觉黄金区，居中呈现【主角与服饰材质】正在【招财核心动作】，抛光24K金工具与闪耀金元宝、方孔铜钱在半空迸发。
- 底部22%：低矮红漆底座配少量金元宝，自然过渡到深红简洁地面给圆形“開”字按钮留白。
```

### 2. 动态封面图生视频提示词（即梦 Seedance 2.5 · 4 秒固定机位）

> **即梦推荐设置**：选择「首尾帧图生视频」，首帧与尾帧均上传同一张主封面静图（锁定无缝循环），画幅 `3:4`，时长 `4 秒`；生成后交给 Agent 用 `process_dynamic_cover.py` 一键转为 `3.0s` 微信合规 MP4。

```text
4秒，3:4竖屏，1080p，高端3D国潮漆器潮玩渲染动态红包封面。以参考图中系着红金烫金围布、端坐在复古朱红金边理发椅上的奶油白与24K鎏金卷毛小羊及悬浮黄金剪刀为主体，在深朱红暗纹空间内完成一次喜庆讨彩的“剪毛生金”开运动作。全局维持原图构图、漆器盲盒质感与暖金演播室布光：画面顶部32%深红暗纹底与底部22%红底保持绝对静止干净，仅中段主体产生动作。0.0–1.3秒，固定机位不动，小金羊灵动眨眼、小耳轻抖，悬浮的24K黄金剪刀与金梳顺滑靠近头顶蓬松卷毛，剪刃扫过细腻金芒；1.3–2.7秒，黄金剪刀利落轻剪两下，被剪落的金白羊毛团在半空幻化为一串旋转闪耀的24K金元宝与方孔铜钱向两侧洒落，所有最高点严格低于画面上方32%祝福语安全线；小羊头顶泛起招财金晕、眉眼弯弯微笑；2.7–4.0秒，元宝与铜钱自然回落，剪刀与金梳柔和退回初始悬浮姿态，无缝衔接初始静止画面。全程固定中景三脚架机位，无推拉摇移与剪辑切换；无声输出，无文字、水印与UI按钮，禁止变形或顶部背景变亮。
```

---

## 完整调用结果示例（以案例二「理发师 × 羊年」为例）

执行完整工作流后，Agent 会在本地工作区输出一整套已校验、可直接对应微信后台栏位上传的成品清单：

| 输出文件 | 实测像素 | 实测体积 | 自动校验结论 |
| :--- | :--- | :--- | :--- |
| `01_主封面_路线A_招财小金羊剪发版_957x1278.jpg` | `957 × 1278` | `212.6 KB` | `≤ 500 KB` · 顶部祝福语与底部“開”字零遮挡 |
| `02_主封面_路线B_Tony羊理发师版_957x1278.jpg` | `957 × 1278` | `231.2 KB` | `≤ 500 KB` · 顶部无缝加高 `+34px` 留白 |
| `03_动态封面_路线A_流光溢彩循环版_960x1280_3s.mp4` | `960 × 1280` | `0.55 MB` | `3.00s` · `30fps` · `H.264/yuv420p` · `1539 kbps` · 无声 |
| `05_封面挂件_金剪羊毛元宝满溢版_1053x1746.png` | `1053 × 1746` | `173.2 KB` | `≤ 300 KB` · 顶边 `y=117` 实测 `0 px` 露角 |
| `06_气泡挂件_主推_小金羊趴边版_480x384.png` | `480 × 384` | `103.1 KB` | `≤ 300 KB` · 不可编辑区 `y=96..311` 实测 `alpha = 0` |
| `07_封面故事_发财理发馆_纯净版_750x1250.jpg` | `750 × 1250` | `277.5 KB` | `≤ 300 KB` · 无字纯净竖版海报 |
| `08_封面故事_发财理发馆_贺岁字版_750x1250.jpg` | `750 × 1250` | `263.4 KB` | `≤ 300 KB` · 统一基线 24K 鎏金标题「从头发财」 |
| `05_全套挂件_拆红包页与聊天气泡真机层级预览.png` | 联合预览板 | `762.2 KB` | 真机 Z-Order 遮挡 + 官方 `96/216/72` 红框实测 |

**配套故事描述输出（严格 ≤ 40 字）**：
- 大气贺岁版（34 字）：`一剪去烦恼，一梳迎鸿运！祝你羊年从头发财、喜气洋洋，全年顺心又顺发！`
- 理发师主理人版（34 字）：`Tony 老师专属发财剪已开刃！祝你羊年换个好发型，剪出满头福气与好头彩！`

---

## 独立脚本命令行用法

`scripts/` 下的 4 个自动化工具也可以脱离 Agent 单独运行：

```bash
# 1. 导出 957x1278 静态主封面（<= 500KB）
python scripts/export_cover_and_story.py cover --input raw.jpg --output out/cover_957x1278.jpg

# 2. 导出 750x1250 封面故事海报（纯净版 + 鎏金标题版，<= 300KB）
python scripts/export_cover_and_story.py story \
  --input raw_9x16.jpg \
  --out-clean out/story_clean.jpg \
  --out-titled out/story_titled.jpg \
  --title "从头发财" --subtitle "剪去旧岁烦恼丝 · 梳出新年好头彩" --seal "顺"

# 3. 将即梦/可灵原片转为 3.0s 合规动态封面（含顶延下移防撞字 + 自动抽对齐静图）
python scripts/process_dynamic_cover.py convert \
  --input jimeng_4s.mp4 --out-dir out --prefix 03_dynamic --reframe-scale 0.90 --shift-y 128

# 4. 纯白底防白边抠图 + 封面挂件/气泡挂件合成（内置 96/216/72 零像素断言）
python scripts/build_pendants.py cutout --input white_bg.jpg --output sprite.png
python scripts/build_pendants.py bubble-pendant --top top.png --bottom bot.png --output out/bubble_480x384.png

# 5. 一键生成微信真机 Z-Order 遮挡层级 + 聊天气泡联合校验预览图
python scripts/preview_wechat_suite.py pendants \
  --cover out/cover_957x1278.jpg \
  --cover-pendant out/cover_pendant_1053x1746.png \
  --bubble-pendant out/bubble_480x384.png \
  --output out/preview_board.png
```

---

## 仓库目录结构

```text
wechat-red-packet-studio/
├── SKILL.md                          # Agent Skill 主指令与五阶段标准 SOP
├── README.md                         # 英文文档
├── README.zh-CN.md                   # 简体中文文档
├── LICENSE                           # MIT 开源协议
├── references/
│   ├── specs-and-pitfalls.md         # 微信官方规格、真机实测像素坐标与 Z-Order 避坑指南
│   └── prompt-templates.md           # 静图、即梦 Seedance 2.5 动态、挂件与封面故事提示词库
├── scripts/
│   ├── export_cover_and_story.py     # 957x1278 主封面与 750x1250 封面故事导出脚本
│   ├── process_dynamic_cover.py      # 960x1280 3秒 H.264 转码、防撞字下移与流光循环生成器
│   ├── build_pendants.py             # 纯白底防白边抠图与 1053x1746 / 480x384 挂件合成工具
│   └── preview_wechat_suite.py       # 微信真机 Z-Order 层级与 96/216/72 校验预览生成器
└── assets/showcase/                  # 真实双案例实测效果展示图
```

---

## 开源协议

[MIT](./LICENSE)
