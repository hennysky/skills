---
name: hennysky-admin-visual-system
description: hennysky 专属的 B 端数字化后台视觉规范 Skill。整合 Apple 留白与层级克制、Material 3 自适应框架、Fluent 2 的 4px 基模、Carbon 的 2px–64px 间距梯级、Atlassian 的间距语义命名与 Ant Design 的 24 栏栅格，提炼为一套不打架的数字化后台设计与前端落地规则。用于新建、重设计或审查企业后台、经营分析中台、ERP/CRM、数据看板、表格/筛选/表单/抽屉与多级权限页面。
metadata:
  version: "1.1.0"
  author: "hennysky"
---

# 数字化后台视觉规范（Admin Visual System）

把六家大厂规范**按职责分工**，不混堆、不打架。每套只取它最稳的一层：

| 层级 | 参考来源 | 本 Skill 采用的唯一规则 |
| --- | --- | --- |
| 基模与间距 | Fluent 2 + IBM Carbon | `4px` 基模（微调才用 `2px`），间距只从 `2 / 4 / 8 / 12 / 16 / 24 / 32 / 48` 里选 |
| 间距归属 | Atlassian Design | 按关系定间距：图标与字 → 控件内 → 组内 → 卡片内 → 区块间，禁止拍脑袋写 `13px / 18px / 22px` |
| 栅格与断点 | Ant Design + Material 3 | 桌面端 24 栏栅格（`gutter: 16px`），宽屏限宽或流式分栏；窄屏折叠为单栏/抽屉 |
| 留白与克制 | Apple HIG | 优先用间距和底色差区分层级，少画嵌套边框；同一屏重点颜色不超过 1 个主色 + 语义警示色 |

## 适用场景

- **用**：企业经营分析后台、ERP/财务对账台、BI 看板、配置中心、列表/筛选/详情抽屉/表单页、多级权限管理页。
- **不用**：营销落地页、个人作品集官网、视觉实验页（这些走 `frontend-design` / `hennysky-motion-library`）。

## 五条铁律

1. **先选密度，再填像素**：数据报表与财务核账用**紧凑档**（表行 `36–40px`，卡片内边距 `16px`）；常规管理后台用**标准档**（表行 `44–48px`，卡片内边距 `20–24px`）。同一页面不混两档。
2. **数字永远右对齐 + 等宽数字**：金额、百分比、数量、同比环比统一开启 `font-variant-numeric: tabular-nums`，表头与单元格同向对齐（文字左、状态中或左、数字右、操作右）。
3. **一屏一条主脊柱**：侧边导航、顶栏、筛选项、KPI 条、表格列严格对齐到同一条 `16px / 24px` 边线；禁止出现左 18px、右 20px、卡片内 15px 这种漂移。
4. **先定义“为什么隔这么远”**：每个 `gap` / `padding` 必须能说清属于哪一层（见 `references/spacing-and-grid.md`）。能用 `gap` 解决的绝不用子元素乱塞 `margin-right`。
5. **所有状态画全才算完**：任何后台模块默认覆盖 **加载骨架 / 空数据 / 无权限 / 接口报错 / 超长文本 / 极端数值**，不能只交一张“理想截图”。

## 执行工作流

1. **定页面骨架**：按业务选一种经典框架（侧栏 + 顶栏 + 主画布 / 上筛选下表格 / 左树右表 / 列表 + 详情抽屉），读取 [spacing-and-grid.md](references/spacing-and-grid.md) 确定栅格、断点与 CSS 变量。
2. **搭核心组件**：按 [components-and-states.md](references/components-and-states.md) 编写顶栏、筛选栏、KPI 卡、表格、表单与状态反馈，默认带 `tabular-nums`、明确的主次按钮层级和危险操作二次确认。
3. **交付前自检**：按 [qa-checklist.md](references/qa-checklist.md) 逐条过一遍（重点查 `4px` 网格合规、边框嵌套、表格对齐、窄屏降级、颜色对比度与状态完整性）。

## 按需查阅

- [spacing-and-grid.md](references/spacing-and-grid.md)：`2px–48px` 间距 Token、CSS 变量 / Tailwind v4 映射、24 栏栅格与自适应断点。
- [components-and-states.md](references/components-and-states.md)：KPI 卡、筛选栏、数据表、详情抽屉、表单与六类边界状态规则。
- [qa-checklist.md](references/qa-checklist.md)：交付前 12 项快速体检清单。
- [anti-ai-slop-ui.md](references/anti-ai-slop-ui.md)：去 AI 味 UI 硬规范（删废话、禁彩色左竖条/星星图标/补零编号、筛选写 URL、选中不改字重、图表直线方点）。
