---
name: ui-audit
description: "对前端界面、工作台、Web 应用或单文件页面做权威双维度 UI 体检与审美精修（融合 Vercel Web Interface Guidelines 硬指标审计 + Impeccable 设计总监级反 AI 味批判与减法精修）。自然语言触发：审一下UI、查查界面、做个UI体检、前端审美审计、去去AI味、看看界面哪里别扭、精修一下UI、做界面减法。不用于纯后端接口、构建脚本或与界面无关的代码审查。"
---

# 权威双维度 UI 审计与精修（`ui-audit`）

把开源社区两套最权威的 UI 审查基准合成一套顺手工作流，**默认先体检出报告、不擅自大改代码**，等用户拍板优先级后再动手精修：

1. **硬指标体检官**（来源：Vercel `web-design-guidelines` + Impeccable `audit`）：专抓无障碍、焦点与键盘导航、表单防呆、暗色对比度、动效卡顿、布局溢出与边界态硬伤，定位到具体 `文件:行号`。
2. **设计总监审美与减法官**（来源：Paul Bakaus `impeccable` 的 `critique` / `craft-floor` / `distill` / `mode-operate`）：专治 AI 样板味、套娃卡片、信息割裂、悬浮杂件与视觉层级混乱，给出清晰的「保留 / 简化 / 砍掉 / 重排」裁决。

## 一、按任务路由参考文档（按需读取，不盲目全灌上下文）

所有原版基准保存在本技能 `references/` 目录（2026-12-04 同步）：

- **做全面 UI 体检（默认）**：必读 `references/vercel-command.md`、`references/impeccable-audit.md`、`references/impeccable-craft-floor.md`；如被审页面是工作台/工具/后台（Operate 型），加读 `references/impeccable-mode-operate.md`。
- **做深度视觉与交互批评（用户说“看着别扭 / 去去 AI 味”）**：加读 `references/impeccable-critique.md`、`references/impeccable-critique-rubric.md`、`references/impeccable-foundations.md`。
- **做界面减法瘦身（用户说“太乱 / 太挤 / 做减法”）**：加读 `references/impeccable-distill.md`。
- **拍板后动手精修代码**：加读 `references/impeccable-polish.md` 与 `references/impeccable-craft-floor.md`。

## 二、执行流程（两把刀 + 实机核验）

### 第 1 步：定性与划界
先摸清被审目标的技术栈、核心页面/组件目录，以及产品形态：
- **工作台 / 工具型（Operate）**：效率、动线、信息层级与状态反馈第一；拒绝多余悬浮窗、本地与云端割裂的鸡肋小卡、无意义装饰壳子；关键概况大卡直览，长文本默认折叠。
- **展示 / 教程 / 内容型（Read / Persuade）**：排版节奏、正文字宽（65–75ch）、视觉锚点与留白呼吸感第一。

### 第 2 步：第一刀 — 硬指标技术体检（Vercel + Impeccable Audit）
对照 `references/vercel-command.md` 与 `references/impeccable-audit.md`，逐项核查 5 大维度（每维打 0–4 分）：
1. **无障碍与语义（A11y）**：图标按钮 `aria-label`、表单 `<label>`、用 `<button>`/`<a>` 替代 `<div onClick>`、键盘焦点可见（禁裸 `outline-none`）、模态/抽屉焦点管理、正文对比度 ≥4.5:1（大字 ≥3:1）。
2. **交互与表单边界态**：空态、加载态、报错态、禁用态是否齐全；未保存离开提醒、提交防连点、不拦截粘贴、非认证字段 `autocomplete` 与错误就近提示。
3. **动效与渲染性能**：禁止 `transition: all`，优先合成层属性（`transform`/`opacity`）；检查高频状态更新导致的重排/重绘、无界 `backdrop-filter`/重阴影拖慢画布、`prefers-reduced-motion` 适配。
4. **主题与设计 Token**：硬编码色值、暗色/亮色下层次塌陷或对比不足、原生滚动条/选中态/等宽数字（`tabular-nums`）是否统一。
5. **响应式与触控热区**：窄屏或分栏下是否横向溢出、文字截断是否合理、按钮热区与拖拽手势（`touch-action`、取消/失焦清理状态）是否稳健。

### 第 3 步：第二刀 — 审美批判与反 AI 味减法（Impeccable Craft & Distill）
对照 `references/impeccable-craft-floor.md` 与 `references/impeccable-distill.md`，重点狙击高频 AI 塑料感与工作台通病：
- **版式与卡片病**：套娃卡片（卡片里再套卡片）、同尺寸「图标+标题+简介」卡片墙、每个区块强行加眉标（eyebrow）或装饰编号（01/02/03）、本该内联或抽屉完成的轻任务乱弹全屏模态框。
- **表面装饰病**：无目的的渐变文字、拿毛玻璃/发光光晕当装饰、圆角框单侧竖彩条边框、1px 实线边框与大软阴影双重叠加、拿 Emoji 充当 UI 图标、滥用等宽字体装“极客感”。
- **工作台信息病**：高频主操作埋太深而低频配置占黄金位；同一语义在顶栏/侧栏/浮层重复入口；长提示词或日志默认摊开挤爆视口。

### 第 4 步：实机对照（如本地服务可用且用户允许）
- 静态代码审查只看得到结构，像素对齐、实际对比度、重叠遮挡、真实数据溢出必须结合渲染结果判断；
- 若本次未开浏览器实测，在报告末尾明确标注「本次为静态源码审计，以下视觉项建议开实机页面复核」，不拿脑补冒充实测。

## 三、报告输出格式（高信噪比，直接可执行）

禁止空泛套话和堆砌长篇理论，统一按以下四段输出：

1. **总评与五维体检分**（每维 0–4 分 + 一句话定性最大短板）。
2. **P0 必改（交互/可访问性/布局硬伤）**：逐条标明 `文件:行号`、具体现象、影响与最小改法。
3. **P1 重点优化（审美去 AI 味 / 层级与减法重构）**：逐条给明确裁决（**重排 / 合并 / 折叠 / 砍掉**），必要时用纯文本结构树先对齐改后布局。
4. **P2 顺手抛光（Token / 排版 / 微交互细节）**：可一并顺手修掉的小细节清单。

最后明确询问用户：**直接按 P0 → P1 分批开改，还是先挑其中几项动手？**

## 四、上游来源与更新说明

- **Vercel Web Interface Guidelines**（`vercel-labs/agent-skills@web-design-guidelines`）：`references/vercel-command.md`
- **Impeccable by Paul Bakaus**（`pbakaus/impeccable`，Apache-2.0）：`references/impeccable-*.md`
- 仅在用户明确要求更新基准时，再从上述上游仓库重新拉取对应参考文件覆盖 `references/`。
