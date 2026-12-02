---
name: hennysky-motion-library
description: 个人沉淀的高质感 Web / React / CSS / Canvas 动效库技能（动效库 skill）。包含经过逐帧拆解验证的成熟动效原子与完整产品级动效套装（如 Allo 拟人轻盈系、Fomo 暗黑金融丝滑系），并提供“套用动效”和“逐帧学习并入库新动效”两大工作流。只要用户提到“动效库”、“从动效库里选”、“加点高级动效/转场”、“用 Allo/Fomo 那套动效”、“Match-Cut 转场”、“图文内联推开”、“光学模糊文字”、“伪3D头像”、“底部体积光晕”，或者发来参考视频要求“逐帧学习并收录到动效库”，都必须激活此技能。
metadata:
  version: "1.0.0"
  author: "hennysky"
  type: "evergreen-motion-library"
---

# 动效库 Skill（Motion Library）

这是一个**可持续生长的个人高质感动效库**。所有收录的动效均经过原始参考视频的逐帧拆解、数学/缓动参数提取与 60fps 实战 Demo 验证，避免“塑料感默认 CSS 过渡”，确保每个转场都在点上、克制且舒服。

---

## 一、核心使用场景（两种模式）

### 模式 A：从库中选用动效落地到项目
当用户需要为页面、组件、Hero 区、产品展示页添加动效时：
1. 根据下方的 **动效索引表**，结合用户的产品气质（轻盈拟人 vs 暗黑科技/金融）推荐 1–2 个最匹配的动效原子或整套风格。
2. **按需读取**对应的 `references/*.md` 获取精确的缓动曲线、弹簧参数、CSS 质感配方与代码范式（不要一次性把所有 reference 全读进上下文）。
3. 落地时遵循**物理一致性原则**：同一页面只选一套主缓动体系，优先使用 `transform`、`opacity`、`filter` 等合成层属性，所有滚动数字必须开启 `font-variant-numeric: tabular-nums`，并尊重 `prefers-reduced-motion`。

### 模式 B：逐帧学习新视频并入库（持续扩充）
当用户发来新的参考动画/视频链接并说“逐帧学习并收入动效库”时：
1. 下载原视频，用 `ffmpeg` 抽帧并生成带时间间隔的 5×4 接触表 + 挑取关键转场高清原帧精读。
2. 提炼出可复用的**动效原子**（名称、触发时机、时长、缓动曲线、视觉质感参数）与独立 HTML Demo。
3. 在本技能目录下：
   - 新增 `references/<pack-slug>.md` 存放详细拆解与代码配方；
   - 将可运行参考 Demo 放入 `assets/<pack-slug>-demo.html`；
   - 更新本文件 `SKILL.md` 下方的 **动效目录索引表**，完成入库。

---

## 二、已收录动效目录索引

### 套装 01：Allo × Grok Bot（高明度极简 · 拟人轻盈系）
- **气质**：白绿极简、灵动、俏皮、有角色生命力
- **适用**：AI 助手、个人主页轻松交互区、效率工具、对话/消息产品
- **详细配方**：读取 [references/allo-playful-bot.md](references/allo-playful-bot.md)
- **参考标本**：`assets/allo-grok-bot-demo.html`
- **包含动效原子**：
  1. `fake-3d-sphere-head` — 2D 伪 3D 球体转头（眼睛/耳罩按球面投影联动）
  2. `directional-squash-stretch` — 方向性挤压拉伸（飞行胶囊形变 + 着地回弹）
  3. `inline-pill-push-apart` — 图文内联推开（中间弹入胶囊/头像，两侧文字丝滑让位）
  4. `dynamic-island-morph` — 灵动岛形态无缝切换 + 实时音频声波条
  5. `chat-bubble-3stage-growth` — 聊天气泡三段式生长（`...` → 短文案 → 附属卡片）
  6. `camera-anchor-zoom` — 桌面端窗口锚点推进（侧边栏自然移出画外聚焦聊天区）
  7. `emerald-aurora-dot-finale` — 深墨绿斜向极光 + 细微点阵收尾

### 套装 02：Fomo（暗黑金融 · 丝滑踩点转场系）
- **气质**：午夜黑 + 电光蓝紫、克制、高级、电影快门速度感
- **适用**：作品集 Hero 区、数据/金融产品、AI 产品发布会风格落地页
- **详细配方**：读取 [references/fomo-dark-fintech.md](references/fomo-dark-fintech.md)
- **参考标本**：`assets/fomo-demo.html`
- **包含动效原子**：
  1. `volumetric-bottom-glow` — 底部电光蓝紫白呼吸体积光晕
  2. `match-cut-pill-collapse` — URL 胶囊抽离 → 彗星徽章点击 → 运动模糊光棒坍缩转场
  3. `avatar-sweep-card-unfold` — 单元素保留 + 蓝白扫光展开成 1px 扫光边框卡片
  4. `dof-orbit-icons` — 景深轨道环绕（近景大圆高模糊 + 远景小圆锐利）
  5. `optical-blur-kinetic-type` — 光学动态模糊逐词动能排版（`blur(7px)→0` + 缩放微弹）
  6. `touch-ripple-rocket-counter` — 真实白色触控波纹 + 等宽数字高速滚动暴涨 + 柱状图拉升
  7. `concentric-ripple-rings` — 手机背后三层半透明同心圆弧形呼吸波纹

### 通用基础设施与物理曲线
- **详细配方**：读取 [references/motion-tokens.md](references/motion-tokens.md)
- **内容**：全局缓动曲线表（Ease Out Quint / Expo In-Out / 欠阻尼弹簧函数）、`2×3` Bento 24 秒无缝接力时间轴引擎架构。

---

## 三、快速选型速查表

| 你想解决的视觉需求 | 推荐动效原子 | 所属文档 |
| :--- | :--- | :--- |
| 标题文案太死板，想在文字中间插入图标/徽章 | `inline-pill-push-apart` | `allo-playful-bot.md` |
| 大标题逐词出现，但普通淡入太廉价 | `optical-blur-kinetic-type` | `fomo-dark-fintech.md` |
| 暗色页面背景太死黑，缺高级氛围光 | `volumetric-bottom-glow` / `emerald-aurora-dot-finale` | 对应套装文档 |
| 两个界面切换不想用生硬淡入淡出 | `match-cut-pill-collapse` / `avatar-sweep-card-unfold` | `fomo-dark-fintech.md` |
| 展示 AI 对话或 Agent 思考与输出过程 | `chat-bubble-3stage-growth` + `fake-3d-sphere-head` | `allo-playful-bot.md` |
| 展示多段产品特性 Showreel | `2×3 Bento 接力循环引擎` | `motion-tokens.md` |
