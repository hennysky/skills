# 套装 02：Fomo（暗黑金融 · 丝滑踩点转场系）

> 灵感来源：Fomo 24s 产品宣传片（2×3 接力 Bento Showreel）
> 视觉性格：午夜黑底、底部电光蓝紫呼吸光晕、Match-Cut 共享锚点、电影快门光学模糊

## 色彩与视觉 Token

```css
:root {
  --fomo-midnight: #09090f;
  --fomo-electric: #5e72ff;
  --fomo-electric-glow: #93a7ff;
  --fomo-bull: #22c55e;
  --fomo-bear: #ef4444;
}
```

## 动效原子清单与落地配方

### 1. `volumetric-bottom-glow`（底部呼吸体积光晕）
- **原理**：暗色页面避免死黑，在视口底部居中放置超大椭圆径向渐变，并随页面状态（品牌露出 / 暗黑数据卡）调节亮度与高度 `lift`。

```css
.fomo-volumetric-glow {
  background-color: #09090f;
  background-image: radial-gradient(
    88% 72% at 50% 104%,
    rgba(235, 241, 255, 0.92) 0%,
    rgba(126, 143, 255, 0.74) 34%,
    rgba(65, 78, 218, 0.30) 64%,
    rgba(9, 9, 15, 0) 100%
  );
}
```

### 2. `match-cut-pill-collapse`（URL 胶囊抽离 → 光棒坍缩转场）
- **为什么丝滑**：旧画面的一个 UI 元素（如手机里的分享链接胶囊）被原地保留放大成为主角，其余界面退场；点击后胶囊在 `450ms` 内用 `Expo In-Out` 坍缩为细长发光蓝白光棒，并在中段施加 `filter: blur(5.5px)` 模拟高速快门拖影，再顺势爆开成下一个场景。
- **关键参数**：
  - 宽度：`220px → 68px`，高度：`44px → 14px`
  - 动态模糊：`blur(sin(p * π) * 5.5px)`（首尾清晰，中段速度最快时最模糊）

### 3. `avatar-sweep-card-unfold`（单元素保留 + 蓝白扫光展开卡片）
- **效果**：列表/计数器旁的一排头像退出时，**仅保留最后一个头像**滑向左侧，背后瞬间拉出蓝白高光矩形并向右展开成 `1px` 扫光边框的暗黑玻璃卡片。

```css
.fomo-trade-card {
  background: linear-gradient(135deg, rgba(255,255,255,0.06) 0%, rgba(12,13,22,0.95) 55%, rgba(25,32,68,0.92) 100%);
  border: 1px solid rgba(147, 167, 255, 0.24);
  box-shadow: 0 20px 46px rgba(0, 0, 0, 0.7), inset 0 1px 0 rgba(255, 255, 255, 0.14);
  font-variant-numeric: tabular-nums;
}
```

### 4. `dof-orbit-icons`（景深轨道环绕）
- **原理**：围绕中心设备（手机/卡片）布置 5–6 个圆形图标，沿椭圆轨道缓慢公转。按视觉远近分层设定**尺寸 + 高斯模糊**：
  - 前景近处图标：大尺寸（`60–64px`）+ `filter: blur(5px ~ 6px)`
  - 焦平面图标：中等尺寸（`50–54px`）+ `filter: blur(1px ~ 1.5px)`
  - 镜头 Zoom-in 时，轨道半径同步外扩 `1.45×` 配合退场，空间纵深感极强。

### 5. `optical-blur-kinetic-type`（光学模糊动能排版）
- **适用**：Hero 标语逐词出现、转场金句冲击（如 `follow every move` → 超大 `and the` → 缩排 `and the thinking behind it`）。
- **核心秘诀**：禁止纯 `opacity: 0 → 1`！必须叠加短促的高斯模糊消散与微缩放，配合紧凑负字距（`letter-spacing: -0.045em`）。

```tsx
// Framer Motion 范式
<motion.span
  initial={{ opacity: 0, scale: 0.92, filter: "blur(7px)" }}
  animate={{ opacity: 1, scale: 1, filter: "blur(0px)" }}
  transition={{ duration: 0.24, ease: [0.22, 1, 0.36, 1], delay: index * 0.09 }}
>
  {word}
</motion.span>
```

### 6. `touch-ripple-rocket-counter`（触控波纹 + 滚数暴涨）
- **节奏**：点击按钮时在中心渲染一枚 `18px` 纯白半透明发光圆点（`opacity: sin(p*π)`，`scale: 0.7 → 1.4`）同时按钮微压 `scale(0.9)`；紧接着上方余额用 `easeOutQuint` 在 `1.5s` 内高速滚动跳涨，必须开启 `font-variant-numeric: tabular-nums` 保证小数点稳如磐石。

### 7. `concentric-ripple-rings`（同心圆弧形呼吸波纹）
- 在高亮蓝紫底与前景设备之间，放置 3 层超大圆角粗描边（`border: 22px solid rgba(255,255,255,0.14)`），随滚动或时间以 `scale(1 + sin(t * 2.2) * 0.03)` 极克制呼吸。
