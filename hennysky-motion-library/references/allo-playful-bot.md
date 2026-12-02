# 套装 01：Allo × Grok Bot（高明度极简 · 拟人轻盈系）

> 灵感来源：Allo × Grok Bot 24s 产品宣传片（2×3 接力 Bento Showreel）
> 视觉性格：极简冰雪白底、纯黑线条、翡翠绿点缀、物理弹性与角色拟人感

## 色彩与视觉 Token

```css
:root {
  --allo-surface: #f6f8fa;
  --allo-ink: #0a0b0d;
  --allo-green: #12b878;
  --allo-yellow: #fde047;
  --allo-emerald-dark: #03150d;
}
```

## 动效原子清单与落地配方

### 1. `fake-3d-sphere-head`（2D 伪 3D 球体转头）
- **原理**：主体圆形保持正圆不动，仅将五官（双竖椭圆眼睛）与配件（左右耳罩、麦克风杆）按水平偏航 `yaw ∈ [-1, 1]` 和俯仰 `pitch ∈ [-1, 1]` 做球面投影位移和横向缩放。
- **关键参数**：
  - 眼睛水平位移：`eyeOffsetX = yaw * 15`（基于 100×100 viewBox）
  - 眼睛透视压窄：`eyeScaleX = max(0.25, 1 - |yaw| * 0.42)`
  - 远侧耳罩压窄：`leftCupRx = max(1.5, 7 * (1 - max(0, yaw) * 0.75))`
  - 超过阈值隐藏背面五官：`|pitch| >= 0.88 || |yaw| >= 0.92`

### 2. `directional-squash-stretch`（方向性挤压拉伸）
- **适用**：图标/角色高速飞入、弹跳着地、组件扣合瞬间。
- **三阶段节奏**：
  1. **高速飞入（0–650ms）**：沿速度切线旋转，拉长成胶囊 `scaleX = 1 + sin(p*π)*0.65`，`scaleY = 1 - sin(p*π)*0.24`。
  2. **着地反压（650–1000ms）**：瞬间压扁 `scaleX: 1.14, scaleY: 0.86`，迅速回正。
  3. **次级受击（扣合配件时）**：轻微下沉 `translateY(7px)` + `scaleX: 1.12, scaleY: 0.88`，制造重量感。

### 3. `inline-pill-push-apart`（图文内联推开）
- **效果**：`Its own [📞 ••••••••] number`、`Connect Allo to [bot] Grok Bot`。
- **实现要点**：
  - 外层使用 `display: flex; align-items: center; justify-content: center; white-space: nowrap`。
  - 中间插入槽从 `width: 0; margin: 0; scale: 0; opacity: 0` 通过欠阻尼弹簧（`stiffness: 420, damping: 22`）展开至目标宽度，左右文案自动丝滑向两边让位。

```tsx
// Framer Motion 范式
<motion.span
  initial={{ width: 0, scale: 0, opacity: 0, marginInline: 0 }}
  animate={{ width: 92, scale: 1, opacity: 1, marginInline: 8 }}
  transition={{ type: "spring", stiffness: 420, damping: 22 }}
  className="inline-flex items-center justify-center overflow-hidden rounded-full bg-[#12b878]"
/>
```

### 4. `dynamic-island-morph`（灵动岛形态切换 + 音频声波）
- **节奏**：角色缩小俯冲进灵动岛左侧头像槽（`650ms, easeInOutCubic`）→ 左侧头像交叉淡化为角色白底头像 → 右侧绿接听键变形为 9 根实时跳动黄绿声波条（`height = 4 + |sin(t*9 + i*0.9)| * 16`）。

### 5. `chat-bubble-3stage-growth`（聊天气泡三段式生长）
- **核心原则**：同一个气泡容器连续变形（Shared Layout），不要销毁重建。
  1. 迷你倾斜打字态：`...`（`min-width: 44px; rotate(14deg → 0deg)`，弹簧入场）
  2. 短文案展开态：`Hi Gonzalo!`（宽度平滑插值，`easeOutQuint, 450ms`）
  3. 完整消息 + 附属卡片态：顶部文案撑开，正下方卡片从 `scale(0.84) translateY(-8px)` 向下顺滑生长展开。

### 6. `camera-anchor-zoom`（窗口锚点推进）
- **效果**：完整桌面端窗口先展示全局（侧边栏 + 主内容区），随后将 `transform-origin` 锚定在主内容区中心，整体 `scale(1 → 1.56)` + 微平移，让左侧边栏自然移出画外，视觉无割裂地聚焦对话流。

### 7. `emerald-aurora-dot-finale`（深墨绿斜向极光 + 细微点阵收尾）
```css
.allo-emerald-finale {
  background-color: #03150d;
  background-image:
    radial-gradient(circle at 18% 85%, rgba(16, 185, 129, 0.34), transparent 52%),
    radial-gradient(circle at 86% 18%, rgba(6, 130, 88, 0.28), transparent 48%),
    radial-gradient(rgba(255, 255, 255, 0.035) 1px, transparent 1px);
  background-size: 100% 100%, 100% 100%, 6px 6px;
}
```
