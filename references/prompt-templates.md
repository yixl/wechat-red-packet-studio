# 微信红包封面全套提示词模板库

> 适用于 Nano Banana (`image-generator`) 生图与 Dreamina／即梦 Seedance 2.5 图生视频（I2V）。使用时把 `{变量}` 替换为具体红包主题。

---

## 一、主封面静图提示词模板（Nano Banana · 3:4）

### 模板 A：3D 国潮盲盒漆器鎏金风（高质感主推）

```text
Generate a high-craft vertical 3:4 festive artwork designed specifically as a WeChat Red Packet cover (pure illustration without any UI buttons, text, watermarks, or borders).

Create a luxurious 3D stylized Chinese New Year figurine-style scene of {HERO_SUBJECT} {HERO_ACTION} with {LUCKY_ELEMENTS}.

Composition and vertical zoning (strictly 3:4 portrait):
- Upper 30% of the frame: a calm, richly shaded deep imperial crimson background (#7A0B12 at the top softly grading to #A8121B) with subtle, very low-contrast tone-on-tone Chinese auspicious cloud damask pattern and tiny soft golden bokeh sparkles tucked near the far left and right edges, keeping the upper-center clean, dark, and uncluttered.
- Middle focal zone (34% to 78% of the frame): centered cleanly with breathing room from all four edges, {DETAILED_HERO_DESCRIPTION} rendered in tactile glossy designer-toy lacquer ({PRIMARY_HEX}), cinnabar red accents (#D41C24), and polished brushed 24k gold (#FFD452 with #FFF4C2 highlights), performing {DYNAMIC_FROZEN_MOMENT} with shimmering {SCATTER_ELEMENTS} arcing playfully in the air.
- Lower 22% of the frame: {HERO_SUBJECT} rests atop a compact sculptural base of {BASE_DESCRIPTION}, transitioning smoothly into a calm deep crimson shaded area at the bottom center.

Materials and lighting: tactile high-end 3D designer-toy rendering reminiscent of lacquered porcelain, satin automotive enamel, and brushed 24k gold foil. Warm studio key light from upper-right casting soft creamy highlights, balanced with soft crimson rim lighting and delicate floating golden confetti dust. Smooth natural contrast, crisp clean surfaces, joyful and prosperous Chinese New Year mood. Format: 3:4.
```

### 模板 B：现代国潮烫金插画风（备选对比）

```text
Generate a high-craft vertical 3:4 festive artwork designed specifically as a WeChat Red Packet cover (pure artwork without any UI buttons, text, watermarks, or borders).

Create an opulent modern Chinese GuoChao digital illustration of {HERO_SUBJECT} dynamically {HERO_ACTION} surrounded by {LUCKY_ELEMENTS}.

Composition and vertical zoning (strictly 3:4 portrait):
- Upper 30% of the frame: deep vermilion-to-maroon lacquer red sky (#780A12 deepening to #9E111A) patterned with faint tone-on-tone hairline cloud swirls and subtle golden sparks near the outer edges, keeping the upper-center calm, dark, and spacious.
- Middle focal zone (34% to 78% of the frame): crisp layered vector-meets-gouache GuoChao illustration with refined gold-foil outlines (#F8CF62), depicting {DETAILED_HERO_DESCRIPTION} with kinetic celebratory energy, radiant golden light rays, and curling red-and-gold silk ribbons.
- Lower 22% of the frame: stylized layered crimson wave or cloud corners tucked symmetrically toward the lower-left and lower-right, leaving the lower-center calm dark red.

Style and palette: premium modern Chinese New Year editorial illustration with gold-foil embossing feel, subtle paper grain texture, rich cinnabar red (#C8161D), imperial gold (#F5B82E), warm cream highlights (#FFF1BE), and deep lacquer maroon (#6B080E). Crisp shapes, clean composition with zero embedded text or logos. Format: 3:4.
```

---

## 二、动态封面图生视频提示词模板（即梦 Seedance 2.5 · 4秒固定机位）

> **强制要求**：只要涉及动态红包封面，必须把下方结构填满为**结合具体主题、可直接复制粘贴给即梦 Seedance 2.5 的完整中文提示词**，严禁保留 `{变量}` 占位符。
> **推荐即梦操作**：使用「首尾帧图生视频」模式（首帧、尾帧均上传同一张主封面静图以锁定完美循环），画幅选 **3:4**，时长选 **4 秒**；生成完成后用 `scripts/process_dynamic_cover.py convert` 转成 3.0 秒微信合规 MP4。

### 通用骨架（填满后输出为单个 `text` 代码块）

```text
4秒，3:4竖屏，1080p，高端3D国潮漆器潮玩渲染动态红包封面。以参考图中的{主角与配色}为主体，在深朱红暗纹空间内完成一次利落喜庆的{核心开运动作}。全局维持原图构图、漆面质感与暖金演播室布光：画面顶部32%深红暗纹底与底部22%红底保持绝对静止干净，仅中段主体产生动作。0.0–1.3秒，固定机位不动，{主角蓄力或起手动作细节}，局部暖光微微提亮，配饰随惯性轻轻摆动；1.3–2.7秒，{主角核心高潮动作，严格控制所有动作、道具与飞溅物最高点低于画面上方32%祝福语安全线}，引发{金元宝/铜钱/光斑/主题吉兆等}抛起并旋转闪烁出细腻星芒与细碎金粉，底座折射流动金辉；2.7–4.0秒，飞扬元素自然回落归位，主体柔和回稳至初始展示姿态，金色星尘缓缓消散，无缝衔接初始静止画面。全程固定中景三脚架机位，无镜头推拉摇移，无剪辑切换；无声或静音输出，无任何文字、水印、UI按钮与额外人物，禁止主体结构变形、多余部件、移出安全区或顶部背景变亮。
```

### 写作核对清单（输出前必查）
- 明确写死 `4秒，3:4竖屏，1080p`，且全片**固定中景三脚架机位、无推拉摇移、无剪辑切换**；
- 明确锁定**顶部 32% 深红底与底部 22% 红底绝对静止干净**，高潮动作不越过祝福语安全线；
- 三段连续不重叠时间码总和严格等于 `4.0秒`（`0.0–1.3秒` 起手蓄力 → `1.3–2.7秒` 主题高潮生金 → `2.7–4.0秒` 自然回落复位衔接首帧）；
- 包含具体材质光效反馈（漆面反光、暖光提亮、星芒、金粉、底座流光）与静音、无文字/无水印/不变形禁止项。

---

## 三、封面挂件 & 气泡挂件素材生图模板（纯白无影底 · 16:9）

> 铁律：永远生成在 **纯平纯白背景（`#FFFFFF`）** 上，强调 **零投影、零渐变、零底板/祥云杂物**，随后交由 `scripts/build_pendants.py` 精准抠图并组装到 `1053×1746` 或 `480×384`。

```text
Generate a clean, isolated 3D Chinese New Year decorative cluster of ONLY {PURE_THEME_OBJECTS} on a completely pure solid flat white background (#FFFFFF) with zero background shadows, zero gradients, and zero floor reflections.

Design a wide, lush, celebratory horizontal overflowing pile of tactile 3D {MATERIAL_STYLE} elements (strictly NO red clouds, NO frames, NO flat shelves, NO Chinese knots, NO ribbons, and NO text):
- At the center sits a large, plump hero {CENTER_OBJECT}, surrounded by a dense, organic overflowing mound of medium and smaller {SUPPORTING_OBJECTS} tilted at lively angles stretching across a wide horizontal span.
- Interspersed and scattering dynamically around the outer left, right, and upper edges are small {BURST_ELEMENTS} radiating outward as if overflowing from the top of a festive red envelope.
- Crisp hard outer silhouettes against pure flat #FFFFFF white background, generous pure white margin on all four sides, zero cast shadows on white backdrop, zero text. Format: 16:9.
```

---

## 四、封面故事竖版海报生图模板（Nano Banana · 9:16 → 裁切 750×1250）

```text
Generate a tall vertical 9:16 cinematic 3D Chinese New Year story poster illustration (pure visual artwork with zero text, zero letters, zero logos, and zero UI overlays).

Create an enchanting, story-rich 3D GuoChao blind-box lacquer and brushed 24k gold world scene expanding the story of {HERO_SUBJECT}:
- Upper third: a calm deep imperial crimson twilight sky (#780B12 grading softly to #B0151E) framed near the left and right edges by warm glowing floating red Chinese lanterns and soft golden stardust bokeh, keeping the upper-center open and dark enough for optional editorial gold title typography.
- Midground and distant depth: misty golden silhouettes of traditional upturned palace rooftops nestled among swirling auspicious clouds.
- Lower-middle two-thirds: {HERO_SUBJECT} (exact same proportions, lacquer colors, and 24k gold details as the main cover) set inside a lush festive treasure landscape performing {HERO_STORY_MOMENT}, surrounded by rich foreground depth elements ({FOREGROUND_TREASURES}) bathed in warm golden sparkles.

Materials and lighting: tactile high-craft C4D designer-toy and lacquered porcelain aesthetic, warm golden key light, crimson rim lighting, delicate sparkling golden light dust, smooth natural contrast, joyful and prosperous mood. Format: 9:16.
```

---

## 五、故事描述文案结构公式（严格 ≤ 40 字符）

为每个新主题输出以下 4 种语气（逐字统计含标点，绝不超过 40 字）：
1. **大气贺岁风（30–36 字）**：`[开年动作]+[好运具象]！祝你新的一年[四字祝福]、[四字祝福]、[四字祝福]！`
2. **奇幻故事感（32–38 字）**：`传说[奇幻场景]的[主角]一启动，[吉兆]便如星雨洒落——这份满满好运，专程送给你！`
3. **职场/创业共鸣（32–38 字）**：`[脚踏实地金句]，[动作]出[好运]！愿你新岁事业一路开挂，[四字祝福]、万事胜意！`
4. **俏皮轻松短句（20–28 字）**：`[拟声词]！你的专属[主题主角]已开工，[动作]送你满满[吉兆]！`
