# HTML 原型转换

在项目根目录执行，使用 Node 22+ 和本机 Chrome 或 Playwright Chromium。仅运行可信的自包含原型。浏览器使用新环境并阻止 HTTP(S) 请求，预览会保留原脚本，普通浏览器打开时仍有原脚本的权限。不要把含业务数据的输出提交到公开仓库。

```sh
npm install
node tools/prototype.mjs input.html .private/run
```

以独立目录保存每次运行。使用原有 Drafts pages.json、页面 Markdown 和对应 JSONL 分区，按 Title、父级、文本、重复结构和尺寸排序。同分或缺少内容证据时保留待确认。不要按排名签署审批。现阶段只在桌面数据挖掘流程验证。外链、跨域帧、Shadow DOM、异步接口和复杂多步业务需要额外检查。

## 设计源

首选将仓库 Actions 的 yinglong-64-figma-pages-and-standards 解压到 .private，或将 YL_LINKED_PAGES 指向含 index.json 的 linked-pages。没有导出包时尝试用仓库原始 .fig、Python 3 及 zstd 调用 V2 解码与导出工具，缓存到 .private/prototype-source。可用 YL_PYTHON 指定解释器。缺失时 library.json 明示降级，仅从拆解文档提取候选。源版本变化后使用同版本导出包。

## 证据与边界

- source-ast.json、manifest.json、source-state-*.json 记录初始 DOM、坐标、计算样式、字段与交互后的结构。源 HTML 是业务逻辑的唯一输入。交互按可见控件去重，跳过删除、提交等操作。未观察到变化不算通过。
- retrieval.json 列出同名画板，instances.json 和 masters.json 追踪原始实例及 Drafts 内的母版。跨文件同 ID 不能证明绑定。mapping.json 保存模块、元素、组件 Title、候选变体、状态、尺寸、截图采样及审批结果。component-evidence.json 提供原始变体子树的字段与哈希。states.json 关联动态页面，动态候选不自动替换。
- design-plan.json 在渲染前生成。preview.html 保留原运行时，按共享 describe 描述增强兼容的原生按钮、输入框和选择器，标为 preview。首屏尺寸偏差超过 6 px 的未审核绑定会回退并重测。其余控件原样保留。这个预览不能作为已审批成品发布。
- qa.json、diff.png、区域裁图与操作前后截图用于对比原型和预览，差异阈值为任一通道超过 12。保留缺失节点、样式、token、错误、回放与附加宽度检查。原稿视觉验收仍由原有 release gate 管理。
- 真实审批包可作为第三参数，含 inputHash、pageHash、request、catalog、approvals、mappings、recordHashes（以组件 ID 为键）、instances（以 DOM 序号为键）。使用 YL_CATALOG 指定 V2 catalog.sqlite，先由 tools/evidence.py 验证。布局 namespace 为 drafts，组件 namespace 为 components，组件 id 使用 dom-加元素序号。仅兼容原生控件可绑定。对于独立已审批布局，tools/compile.mjs 的 request.outputs 可包含 html，读取 outputs.html。监听 yl-action、yl-change 接入业务逻辑。
- npm test 运行单测。设置 YL_MINING_HTML 为私有原型路径，YL_TEST_OUT 为独立证据目录后运行 npm test 可启用真实页面回归。原型不随仓库分发。
