---
name: wechat-red-packet-studio
description: >-
  End-to-end WeChat Red Packet Cover (微信红包封面) customization studio workflow covering
  all five official platform deliverables: static cover (957x1278), dynamic cover video
  (960x1280 H.264 3s loop + Seedance 2.5 I2V pipeline), cover pendant (1053x1746 transparent PNG),
  chat bubble pendant (480x384 transparent PNG with strict 96/216/72 zone enforcement),
  and cover story poster (750x1250) with <=40-character story copy, plus true WeChat Z-order
  UI preview verification. Use whenever the user asks to design, create, customize, animate,
  or fix a 微信红包封面, 红包封面挂件, 气泡挂件, 封面故事, or 动态红包封面.
---

# WeChat Red Packet Studio（微信红包封面全套定制工作流）

将任意主题（IP、生肖、财神、萌宠、机械、国潮、品牌定制等）按微信红包封面开放平台（`cover.weixin.qq.com`）真实审核标准，一次性落地为可直接上传过审的**五件套**成品，并在交付前用真机坐标与真实遮挡层级（Z-Order）完成视觉自检。

## 快速执行总览

根据用户需求决定交付范围（用户只说“做一个红包封面”时先交付 **阶段 1**；要求全套或分步追问时按顺序推进）：

```text
交付清单（输出至工作区 <project_dir>/）：
- [ ] 阶段 1：主封面静图（957×1278，≤500KB）+ 拆红包页 UI 预览
- [ ] 阶段 2：动态封面（960×1280，3.0s，H.264/yuv420p，≤30fps，≤3000kbps，无声）+ 像素对齐配套静图
- [ ] 阶段 3：封面挂件（1053×1746 透明 PNG，≤300KB，真机顶边封角 + 底部外缘溢散）
- [ ] 阶段 4：气泡挂件（480×384 透明 PNG，≤300KB，严格遵守 96/216/72 零侵入红线）
- [ ] 阶段 5：封面故事（750×1250 海报 ≤300KB 纯净版+贺岁字版，及 ≤40 字故事描述文案）
```

> 详细官方规格、实测真机坐标与高频踩坑清单见 [references/specs-and-pitfalls.md](references/specs-and-pitfalls.md)。
> 生图与即梦 Seedance 2.5 图生视频标准提示词模板见 [references/prompt-templates.md](references/prompt-templates.md)。

---

## 阶段 1：静态主封面（957 × 1278 px，≤ 500 KB）

1. **视觉方向**：默认用 `image-generator` 并行生成 **2 版不同质感**（如「3D 国潮盲盒漆器鎏金风」与「国潮烫金插画风」），方便用户定调；若用户已指定画风则聚焦单一画风出 2 版构图。
2. **构图分区硬约束**（详见 [references/prompt-templates.md](references/prompt-templates.md)）：
   - **顶部 0%–32%**：深沉喜庆底色（如 `#7A0B12`–`#A8121B` 暗纹），严禁纯白或高亮杂乱图案，保证浅金色微信昵称与「恭喜发财，大吉大利」（真机实测位于 `y ≈ 315–499 px`）高对比可读。
   - **中段 34%–78%**：主视觉黄金展示区，主体完整居中不贴边。
   - **底部 78%–100%**：沉稳过渡底，给圆形金色「開」字按钮留白。
   - **零内置 UI**：严禁在原图里绘制「開」字按钮、头像、水印或边框。
3. **规范导出与自检**：
   ```bash
   python scripts/export_cover_and_story.py cover --input <raw_img> --output <out_dir>/01_主封面_957x1278.jpg
   python scripts/preview_wechat_suite.py cover --cover <out_dir>/01_主封面_957x1278.jpg --output <out_dir>/00_拆红包页安全区预览.png
   ```
   务必用 `read_file` 检查预览图：确认文字不撞主体、底部不压「開」字。

---

## 阶段 2：动态封面（960 × 1280 px，3.0s，H.264 无声）

> **强制交付铁律**：只要用户提到需要“动态效果 / 动态封面 / 视频封面”，**无论处于方案构思阶段还是出图执行阶段，都必须直接输出一条结合当前主题定制、可直接复制粘贴的即梦 Seedance 2.5（I2V 图生视频）完整中文提示词**（独立 `text` 代码块），不可只写抽象分镜要点或占位符模板。

提供双路径：

- **路径 A（即刻可用 · 本地流光动效）**：在用户暂无外部 AI 视频时，用 `scripts/process_dynamic_cover.py shimmer` 直接基于静图生成 3 秒无缝循环扫金流光 + 星芒微粒 MP4。
- **路径 B（大片级真实动作 · 即梦 Seedance 2.5 / 可灵 I2V）**：
  1. **直接产出主题定制提示词**：按 [references/prompt-templates.md](references/prompt-templates.md) 的即梦 Seedance 2.5 规范，结合当前主题主角、职业/生肖道具、核心招财高潮动作与安全区上限，直接写成**一条完整可复制的 4 秒固定机位中文提示词**（明确标注即梦参数：首尾帧模式双传同一张主封面静图、3:4、4 秒），交由用户生成后把 MP4 发回。
  2. 收到原片后先抽 4fps 接触表检查水印、变形与最高动作点是否撞到「恭喜发财，大吉大利」。
  3. 运行转码脚本一键输出**完整循环加速版（3.0s）**、**原速高光剪辑版（3.0s）**、**首帧像素对齐配套静图（957×1278）**以及**三大节拍安全区实测图**：
     ```bash
     python scripts/process_dynamic_cover.py convert \
       --input <jimeng_video.mp4> \
       --out-dir <out_dir> \
       --prefix 03_动态封面 \
       --reframe-scale 0.90 --shift-y 128
     ```
     *(若原片高潮帧未撞顶部祝福语，设 `--reframe-scale 1.0 --shift-y 0`；若撞字，默认 `0.90 / 128` 可自动无缝延展顶部暗纹背景并下移主体。)*
  4. 用 `ffprobe` 与 `read_file` 复核：`width=960`、`height=1280`（必须偶数）、`h264/yuv420p`、`30fps`、`duration<=3.0s`、`bit_rate<=3000k`、无音轨。

---

## 阶段 3 & 4：封面挂件（1053×1746）与气泡挂件（480×384）

### 核心设计铁律（血泪实测，必须遵守）
1. **元素纯粹、拒绝老气拼凑**：挂件优先使用与主封面同源的**主题核心物件满溢散射**（如纯 24K 金元宝与铜钱迸发、纯主题元素堆叠溢散），**避免生硬红托板、下弯露角拱桥或与主视觉割裂的厚重祥云边框**。
2. **封面挂件真机 Z-Order（`1053 × 1746`）**：
   - 红包卡片真实区域：`x = 48..1005`（宽 957），`y = 117..1708`（高 1591）。
   - **顶部在卡片上层**：顶部装饰必须**完整包住左上角 `(48, 117)` 与右上角 `(1005, 117)`**，严禁露出深红尖角。
   - **底部橘红下兜在挂件上层**：任何画在 `x = 48..1005, y = 1340..1708` 内部的图案都会被微信系统橘红下兜切掉！底部装饰只能分布在**外缘（左 `x < 48`、右 `x > 1005`、底 `y > 1708`）**做自然溢散。
3. **气泡挂件硬红线（`480 × 384`）**：
   - 官方不可编辑区：**`y = 96 .. 311`（高 216px）必须严格 `alpha = 0`**！
   - 顶部可编辑区 `y = 0 .. 95`（96px）、底部可编辑区 `y = 312 .. 383`（72px）。
   - 微信聊天中气泡挂件仅压在橙红气泡**右半边**（底图已露出主画面），顶部应做**大号饱满、无底板的主题满溢元素**（或直接踩边的去托板 Q 版主角），底部用轻盈散落元素呼应，严禁平直托板小全景。

### 素材生成、无白边抠图与合成
1. 用 `image-generator` 在**纯平纯白背景（`#FFFFFF`、零阴影、零渐变）**上生成孤立 3D 主题装饰组件；若遇到生图额度受限，可直接从已有纯白底素材精确提取并清洗纯主题精灵。
2. 使用 `scripts/build_pendants.py` 完成边缘防白边去色溢抠图（Flood-fill + 颜色去污染 + 内孔穿透）、尺寸合成、RGBA 量化压缩（严格 `≤ 300 KB`）以及气泡挂件 `y = 96..311` 零透明度强断言：
   ```bash
   # 抠图工具测试单张素材
   python scripts/build_pendants.py cutout --input <white_bg.jpg> --output <sprite.png>
   # 组装封面挂件（1053x1746，<=300KB）
   python scripts/build_pendants.py cover-pendant --top <top_rgba.png> --bottom <bot_rgba.png> --output <out_dir>/05_封面挂件_1053x1746.png
   # 组装气泡挂件（480x384，<=300KB，强制清零 y=96..311）
   python scripts/build_pendants.py bubble-pendant --top <top_rgba.png> --bottom <bot_rgba.png> --output <out_dir>/06_气泡挂件_480x384.png
   ```
3. **必做真机层级视觉校验**：
   ```bash
   python scripts/preview_wechat_suite.py pendants \
     --cover <out_dir>/03_动态封面_配套静态封面_957x1278.jpg \
     --cover-pendant <out_dir>/05_封面挂件_1053x1746.png \
     --bubble-pendant <out_dir>/06_气泡挂件_480x384.png \
     --output <out_dir>/05_全套挂件真机层级预览.png
   ```
   用 `read_file` 仔细检查：顶部无露角、底部无被橘红块腰斩、聊天气泡清晰不拼凑、无白边残渣。

---

## 阶段 5：封面故事（750 × 1250 px + ≤ 40 字文案）

1. 用 `image-generator` 生成 `9:16` 竖版无字世界观延伸海报（同主封面角色与材质，展开完整节日场景与景深氛围，顶部留适当暗红天际空间）。
2. 一键导出**纯净版**与**鎏金贺岁标题版**（`750 × 1250 px`，均严格 `≤ 300 KB`；字体按统一基线绘制，避免「一」等字上漂，文案不写死年份以防过期）：
   ```bash
   python scripts/export_cover_and_story.py story \
     --input <raw_story_9x16.jpg> \
     --out-clean <out_dir>/07_封面故事_纯净版_750x1250.jpg \
     --out-titled <out_dir>/08_封面故事_贺岁字版_750x1250.jpg \
     --kicker "· 新 春 开 运 · 封 面 故 事 ·" \
     --title "一铲生金" \
     --subtitle "挖满一斗金元宝 · 铲出整年好运气" \
     --seal "吉"
   ```
3. 撰写 **4 条风格各异的故事描述文案**（大气贺岁 / 奇幻故事 / 职场创业 / 俏皮短句），**逐条计数确保含标点严格 ≤ 40 字**。

---

## 最终交付标准

每次交付或迭代完成，按「微信红包封面开放平台上传栏位对照表」列出全部文件路径（可点击 `file:///` 链接）、实测像素尺寸、文件体积与校验结论。若用户发回微信后台的报错图或真机预览截图，直接测量截图坐标微调像素并在 1 轮内闭环修复。
