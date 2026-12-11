---
name: yinglong-ui-design
description: 在设计、实现或评审应龙 Arena 桌面 UI 时查阅画板、节点尺寸、组件变体、颜色、字体和布局。适用于数据池、数据集、质检、切片、结果集和历史任务页面。
---

# 应龙 UI 设计标准

参考资料位于本仓库的 `yinglong/` 目录。从 [设计标准](../../../yinglong/设计标准.md) 开始，根据页面场景、画板尺寸和节点 ID 选择对应画板。

- 查看具体部件时，阅读 [节点拆解](../../../yinglong/节点拆解.md)。需要确认坐标或子图层时，从仓库根目录运行 `python3 yinglong/tools/lookup.py '106001:264053' --children`，替换成目标节点 ID。
- 需要核对组件变体、交互或设计资产时，按 [参考包索引](../../../yinglong/README.md) 定位参考文档、图标、token 和截图。
- 记录尺寸时注明画板、节点和坐标基准。优先使用图层数据和已有项目组件。截图用于核对视觉效果。

## 应龙组件_终极形态

使用 [64 个原稿条目的索引](../../../yinglong/组件终极形态/README.md) 按 Figma 页面标题或节点 ID 查找全局样式、页面模版和组件。先看 Styles、Layout-demo 和 Typography-demo，再打开目标组件条目。

- 实现组件时，先选原稿对应尺寸、变体和状态，核对控件尺寸、圆角和自动布局，再匹配文字家族、样式、字号、行高及颜色。
- 阅读排版与颜色表时，用样本节点 ID 回查适用角色。同组频次用于导航，具体实例的语义以所在原稿为准。
- 校验页面时，从导航骨架到内容区逐项检查，再按实际运行界面验证键盘操作、焦点及动态状态。

## 本地复刻

需要复刻或移植到其他项目时，使用[源组件库](../../../yinglong/源组件库/README.md)。从标题索引选实际变体，查询本地组件树和实例母版，按原文字、尺寸、字体、图片、路径、绘制顺序和布局实现。直接从 images 取原图。验收时记录目标节点、字体环境、渲染尺寸和实际差异。

## 全量收录与跨项目生成（V2）

先执行根目录 `tools/build_registry.py` 建立本地机器可读索引，再遵循 [设计执行协议](../../../core/design-protocol.md)。保留所有历史、隐藏及未命名节点，但只有明确获批的组件和页面可以用于严格复刻。源命名空间与节点 ID 一起使用，不能仅凭节点名称或尺寸匹配。对尚未收录的源文件使用本地只读 Figma exporter，保留原稿及每个页面的导出。输出 Figma、React、Vue 前先按 [设计计划 Schema](../../../core/design-plan.schema.json) 记录同一组源组件、状态、业务插槽和阻塞项。执行 `python3 tools/check_plan.py plan.json`；结构检查不等于真实视觉验收。未知状态、字体缺失或源版本冲突须报告。不得把未授权内部资产加入公开仓库。

## V0.2 execution adapters
Use `tools/import_fig.py` for local lossless archival and `tools/catalog.py` / `tools/search_catalog.py` for indexed queries. The matcher at `core/match.mjs` requires explicit source approval and permitted business slots. Native reuse plugin: `packages/figma/`; shared React/Vue rendering: `packages/shared/`, `packages/react/`, `packages/vue/`. All implementations must be checked against the original design, and unsupported variants must block strict generation. See `core/implementation-status.md` for current limitations and commands; do not present unverified demo components as original replicas.

## 原稿全量标准（强制）
首先读取 [全量设计标准](../../../standards/README.md)。从完整解码源运行 tools/extract_standards.py，将原始节点按九类属性建立 standards.sqlite。按 source + node ID 使用 tools/query_standard.py 查询。定义和观测值必须区分，保留原始变量集合/模式、别名、字体单位、实例覆盖、历史和隐藏状态。原稿字段缺失时回查完整 JSONL，不可凭频率或截图制造规范。严格生成仍要求已审核的组件和页面映射及原稿验收。
