---
name: yinglong-ui-design
description: 在设计、实现或评审应龙 Arena 桌面 UI 时查阅完整 Figma 设计体系，并将同一套规范复用到 Figma、React 与 Vue。适用于 HTML 原型改版、数据挖掘、数据池、数据集、质检、切片、结果集、历史任务、AIChat、组件库和页面模板。
---

# Yinglong Design System Skill

本 Skill 的目标是：让不同项目复用应龙设计体系时，保留原稿视觉语言、组件结构、布局行为与交互规则，只替换明确允许的业务内容。Figma、React、Vue 必须共用同一份 source mapping，不允许三个目标各自猜测设计。

## 本地设计知识库

先看 [离线检索说明](../../../knowledge/README.md)。可信原型先扫描 DOM、CSS、模块、字段、资源和交互，再按原始 Title 与关键词检索。首次使用 Python 检索或原稿更新后运行 python tools/knowledge.py build。按命中的 namespace 和 Node ID 执行 python tools/knowledge.py show drafts 108762:301718 --tree。示例 ID 不能作为默认画板。用父级、业务字段、尺寸、布局与实例证据比较全部同名候选，依次判定页面、模块和组件。

用 masterReferences 回查同文件母版，核对 variantValues、交互、子节点样式和本地素材。跨文件仅凭相同 ID 或 Title 无法证明绑定。查阅 knowledge/updates.json 时区分几何快照和原始图层。先保存映射计划再渲染。标明缺失、歧义、未审批和保留的原型行为。使用仓库图层即可离线工作，用户无需打开 Figma。新增资产按内容哈希复用，重命名和不同版本保留证据。

## HTML 原型转换

对可信本地原型，在本仓库根目录安装依赖后运行 node tools/prototype.mjs "原型.html" "独立输出目录"。不要预选画板或复制旧模板。先检查 source-ast.json、manifest.json、交互记录，再用 retrieval.json 核查现有 Drafts Title、分区、同名画板及完整子树。检查 mapping.json 的模块、实例、原始库 Title、变体与证据，结合 states.json 检查动态界面。
仅在有真实审核包时传入第三个参数。核对 design-plan.json、qa.json、差异图、回放和未解析项。预览绑定不能视为审批或原稿复刻通过。无法证实时保留原型功能，说明差异。不要要求用户手动查找 Figma 资源。

## 0. 必读入口与权威顺序

1. [64 个 Figma 节点分类索引](../../../yinglong/组件终极形态/README.md)：按用户提供的原稿标题分类，找具体组件/页面。
2. [64 个链接节点机器清单](../../../standards/figma-link-input.json)：精确 target node ID、预期原稿标题与分类。完整父 Canvas、SHA-256、直属一级节点和 Figma URL 由 CI 从原稿生成，并放入 Artifact 的 manifest.json。
3. [64 个节点分类目录](../../../standards/figma-link-catalog.md)：人类可读的分类导航。
4. [全量设计标准](../../../standards/README.md)：颜色、字体、变量、布局、组件、交互与矢量的字段规范。
5. [应龙设计标准](../../../yinglong/设计标准.md) 和 [组件参考包](../../../yinglong/README.md)：解释原稿语义与既有设计体系。
6. 具体组件的 `yinglong/组件终极形态/<node-id>.md`：完整结构拆解和原稿实例。
7. 可选复核材料 GitHub Actions Artifact：`yinglong-64-figma-pages-and-standards`，包含64个 Canvas 完整子树的原始 JSONL、完整 Blob 表、图片资源、源元数据和 SQLite 标准库。

若文字说明、页面截图、同名组件或历史值发生冲突，优先级为：**精确源节点/实例覆盖与母版绑定 → 当前 Figma 页面 → 已审核设计标准 → 文档说明 → 统计频次/推断**。不得凭组件名称、颜色频率或旧截图擅自统一冲突值。

## 1. 用户指定的64个 Figma 节点（必须全部覆盖）

用户提供的链接去重后为64个不同 target node ID，分为9类：

| 分类 | 节点数 | 范围 |
|---|---:|---|
| 基础设计规范 | 1 | Styles 全局样式 |
| 页面模板 | 1 | Template 页面模版 |
| AI 体验 | 1 | AIChat |
| 基础组件 | 4 | Button、Divider、Icon、Link |
| 导航组件 | 9 | Menu、Anchor、BackTop、Breadcrumb、Dropdown、Pagination、Steps、StickyTool、Tabs |
| 表单与数据输入 | 16 | Input、Select、Cascader、ColorPicker、Checkbox、Form、DatePicker、InputAdornment、InputNumber、Radio、Search、Slider、Switch、Transfer、Upload、TimePicker |
| 数据展示 | 20 | List、Badge、Calendar、Card、Comment、Empty、Descriptions、ImageViewer、Collapse、Progress、QRCode、Rate、Skeleton、Statistic、Table、Avatar、Tag、Timeline、Tree、Tooltip |
| 反馈与消息 | 7 | Loading、Alert、Message、Dialog、Drawer、Notification、Popconfirm |
| 布局、排版与交互示例 | 5 | Layout-demo、Typography-demo、Swiper-demo、Watermark、Guide-demo |

**完整性事实：**64个 target 节点对应64个 Canvas 页面。59个链接直接指向 Canvas；另外5个链接指向 Canvas 内的 Frame。Frame 的父 Canvas 全页也被纳入，避免只导出局部示例。按当前源版本，64个 Canvas 页面合计92,584条节点记录、653个直属一级节点。标题中的勾号/emoji 仅保留原稿命名，不代表验收状态。

## 2. 选择源组件的强制流程

每次生成前：
1. 根据业务需求确定组件类别，再从分类索引找到原稿标题。
2. 使用 `target_node_id` 和 `page_node_id` 定位；不要只按名称搜索。两个组件可能同名但属于不同源分支。
3. 打开该组件 `.md` 拆解；按组件 Node ID 从本地 components 分区读取完整子树。
4. 检查实例是否引用母版、变体属性、状态组、样式 ID、变量集合/mode、实例覆盖和隐藏/删除状态。
5. 记录 `source`, `targetNodeId`, `pageNodeId`, `recordSha256`, 组件变体、状态、布局与业务插槽。未知值必须标为 blocker，不允许臆造。
6. 只允许在经过审核的业务插槽中替换文案、数据、图片或业务内容；不允许擅自改变组件几何、字体、颜色、层级、间距、交互或响应行为。

查询工具：
```sh
python3 tools/build_linked_page_manifest.py .private/standards/standards.sqlite .private/linked-page-manifest
python3 tools/verify_linked_pages.py .private/standards/standards.sqlite --manifest .private/linked-page-manifest/manifest.json
python3 tools/query_standard.py components <node-id> --group geometry
python3 tools/query_standard.py components <node-id> --group layout
python3 tools/query_standard.py components <node-id> --group paint
python3 tools/query_standard.py components <node-id> --group typography
```

本地重新导出全部用户指定页面：
```sh
python3 tools/decode_kiwi.py yinglong/源组件库/应龙组件.fig .private/full-decode/components
python3 tools/extract_standards.py .private/full-decode .private/standards components
python3 tools/verify_linked_pages.py .private/standards/standards.sqlite
python3 tools/build_linked_page_manifest.py .private/standards/standards.sqlite .private/linked-page-manifest
python3 tools/verify_linked_pages.py .private/standards/standards.sqlite --manifest .private/linked-page-manifest/manifest.json
python3 tools/export_linked_pages.py .private/full-decode/components .private/standards/standards.sqlite yinglong/源组件库/应龙组件.fig .private/linked-pages --manifest .private/linked-page-manifest/manifest.json
```

## 3. 设计标准九大属性域

- Identity：源命名空间、节点 ID、可见性、版本。
- Geometry：尺寸、位置、旋转、约束、变换。
- Layout：Auto Layout、Padding、Gap、网格、对齐、裁切。
- Paint：纯色、渐变、透明度、描边、圆角、阴影与效果。
- Typography：字体家族/字重、字号、行高及其单位、字距、文字对齐、分段样式。
- Bindings：样式 ID、变量集合、模式、别名、变量解析值。
- Component：母版、实例、变体、属性定义、实例覆盖。
- Interaction：原型触发器、动作、弹层、动画、时间参数。
- Vector：原始路径、几何 Blob 引用、蒙版、导出设置。

原稿中的定义值、页面实际使用值、历史/删除值必须区分。出现次数只用于检索，不用于批准 token。字体缺失、变量别名未解析、外部库不可用、Blob 未解析时，必须显式报告。

## 4. Figma / React / Vue 一致性协议

同一需求先生成一份 Design Plan，再分别编译：
- Figma：优先复用原始组件实例与变体；保留组件属性、约束、Auto Layout、变量绑定、图层层级。
- React：使用共享 token 与组件映射，业务差异仅通过批准的 props/slots 注入。
- Vue：使用与 React 相同的 token、组件映射、props/slots 与状态矩阵，不得单独实现另一套视觉规则。
- 匹配器 `core/match.mjs` 必须读取明确的 source approval 与 permitted business slots；未批准的匹配不能进入严格生成。
- 禁止 React 与 Vue 各自硬编码颜色/间距/字体。公共样式放在共享包，组件逻辑按框架适配。
- 无源组件、无状态定义或无批准映射时，严格复刻必须阻塞；可以提出“近似实现”，但必须标注差异，不能宣称完全一致。

按 [设计执行协议](../../../core/design-protocol.md) 和 [设计计划 Schema](../../../core/design-plan.schema.json) 输出计划，执行：
```sh
python3 tools/check_plan.py plan.json
node tools/compile.mjs request.json catalog.json approvals.json mappings.json output.json
npm test
npm run build
npm run test:browser
python3 validation/compare.py reference.png candidate.png --diff diff.png
```

## 5. 验收门槛

执行 [64 项逐页验收清单](../../../validation/yinglong-64-page-acceptance.md)。每个原稿页面都要分别记录 Figma、React、Vue、视觉差异和交互结果；CI 成功不能代替人工视觉验收。


每个组件和页面至少检查：
- 结构：父子层级、组件实例/母版、变体、隐藏/裁切、Z 顺序。
- 几何：宽高、坐标、约束、Auto Layout、Gap、Padding、响应式行为。
- 视觉：字体实际加载、字号/行高/字距、颜色/透明度、边框、圆角、阴影、图标与图片。
- 状态：Default、Hover、Active、Focus、Disabled、Loading、Empty、Error 等，仅按原稿实际定义检查，不擅自补状态。
- 交互：点击/键盘/焦点、弹层、关闭、校验、异步反馈、滚动和动画。
- 多端一致性：Figma 参考图、React 截图、Vue 截图使用相同视口和字体环境；记录差异图与数值。
- 证据：每项验收绑定源 node ID、源记录 SHA-256、目标截图、运行环境和 reviewer。AI 不得代替真实审核人签字。

## 6. 禁止事项

- 不得遗漏本索引中的任何一个标题或节点 ID。
- 不得把相同名称当作同一个组件；不得跨来源混用节点。
- 不得把历史/隐藏/删除的设计值自动设为默认值。
- 不得把原始解析成功描述为视觉复刻完成。
- 不得把 React/Vue 合成截图一致描述为已完成 Figma 原稿视觉验收。
- 不得把未授权的内部资产或字体文件加入公开仓库。
- 不得在缺失源证据时补造 token、组件状态、交互或页面结构。

## 7. 工程实现状态与本地索引

- Native Figma plugin：`packages/figma/`。
- Figma 原稿只读导出器：`tools/figma-exporter/`；归档工具：`tools/import_fig.py`。
- React/Vue 适配器：`packages/react/`、`packages/vue/`；共享 token/样式：`packages/shared/`。
- 本地索引：`tools/build_registry.py`、`tools/catalog.py`、`tools/search_catalog.py`、`tools/build_reference_index.py`。
- 当前引擎与 demo 的边界见 `core/implementation-status.md`。

源数据收录完整不等于所有组件均已实现或通过视觉回归；发布前必须满足 `validation/release_gate.py` 的真实证据要求。
## Drafts 业务页面原稿

复刻数据挖掘、数据需求、数据池、质检等业务页面时，先按[Drafts 页面目录](../../../yinglong/Drafts/README.md)匹配原稿标题与节点。使用 Drafts 目录的 query.py 读取目标树和实例覆盖，按 images.json 取图，再与组件规范对照。
