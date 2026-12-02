# 通用物理曲线、缓动 Token 与 2×3 接力引擎

## 1. 缓动与弹簧曲线速查表

| 动效意图 | CSS `cubic-bezier` | Framer Motion / JS 配方 | 典型时长 |
| :--- | :--- | :--- | :--- |
| **丝滑干脆展开**（内联推开、卡片出现） | `cubic-bezier(0.22, 1, 0.36, 1)` | `easeOutQuint`: `1 - (1 - x)^5` | `320ms – 480ms` |
| **踩点急停转场**（Match-Cut、镜头推拉） | `cubic-bezier(0.76, 0, 0.24, 1)` | `easeInOutExpo` | `380ms – 550ms` |
| **拟人俏皮弹性**（头像落地、徽章弹出） | 需 JS / 弹簧物理 | `spring: { stiffness: 420, damping: 22, mass: 0.9 }` | `~450ms` |
| **光学模糊文字**（逐词入场） | `cubic-bezier(0.22, 1, 0.36, 1)` | 词间 stagger `80–100ms` + `blur(7px)→0` | `200ms – 260ms` |

```js
// 零依赖欠阻尼弹簧函数（t ∈ [0, 1]）
export function springOut(x, freq = 9.5, decay = 5.6) {
  if (x <= 0) return 0;
  if (x >= 1) return 1;
  return 1 - Math.exp(-decay * x) * Math.cos(freq * x);
}
```

## 2. 2×3 错峰接力 Bento 引擎范式

如果想制作类似 Allo / Fomo 的高密度产品 Showreel，只需编写**一套连续的 `24s` 渲染函数 `renderScene(container, t)`**：

- **2×3 六宫格同屏模式（4s 循环）**：6 个格子分别渲染 `t_cell = segIndex * 4.0 + (globalTime % 4.0)`。由于每一段的 `4.00s` 画面与下一段的 `0.00s` 首帧一致，六格同屏时会产生极其震撼的视觉接力感。
- **24s 完整单屏模式**：单个画布直接按 `globalTime % 24.0` 连续播放全片。
- **响应式画布缩放**：内部使用固定逻辑坐标系（如 `540×310` 或 `640×360`），外层通过 `scale = Math.min(cellW / logicW, cellH / logicH)` 居中无损缩放，确保任意屏幕比例下像素级排版不走样。

## 3. 工程质量红线

1. **只动合成层**：优先动画 `transform`、`opacity`、`filter`，避免频繁触发布局回流（唯一例外是小范围的 `inline-pill-push-apart`，推荐用 Framer Motion `layout` 或极简 flex 子项控制）。
2. **等宽数字纪律**：任何滚动数字、计数器、价格标签必须加 `font-variant-numeric: tabular-nums`。
3. **无障碍降级**：正式项目接入时监听 `@media (prefers-reduced-motion: reduce)`，将大幅位移与动态模糊降级为温和的 `opacity` 淡入。
