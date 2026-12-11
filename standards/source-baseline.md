# 源稿核查基准 / Source audit baseline

## 原则

原稿属性按 source + node ID 查找；实际页面实例优先保留覆盖值。原稿中同名定义可能属于不同版本或组件族。不能把它们合并为一套新的假想全局标准。既有应用 CSS 是指定样本的复用记录，不代表所有库组件通用参数。完整两源标准提取通过 526,577 条节点；1,700 条定义含历史、软删除及外部引用。

## 组件库：同名品牌样式实测冲突

| 原稿名称 | 节点 ID | 实测值 |
|---|---|---|
| Brand1-Light | 5434:33961 | #F3F0FF |
| Brand2-Focus | 5434:33962 | #E8E5FF |
| Brand3-Disabled | 16:53 | #D4CFFF |
| Brand6-Hover | 16:57 | #837DFF |
| Brand7-Normal | 16:58 / 23306:1628 | #5755FF |
| Brand8-Click | 16:59 | #3D3FD9 |
| Brand3-Disabled | 134323:66030 | #B5C7FF |
| Brand6-Hover | 134323:66024 | #366EF4 |
| Brand7-Normal | 134323:66019 | #0052D9 |
| Brand8-Click | 134323:66027 | #003CAB |

这些是两个不同来源分支的真实定义值，不构成新增品牌规范，也不自动选择紫色或蓝色用于每个组件。读取实际 styleIdForFill、styleIdForStrokeFill、变量绑定及覆盖值后决定。

## 组件库：文字样式实测

| Style | ID | Family | Style | Size / line height px |
|---|---|---|---|---|
| Headline/Large | 21:92 | Source Han Sans SC | Medium | 36/44 |
| Title/ExtraLarge | 21:97 | Source Han Sans SC | Bold | 20/28 |
| Title/Medium | 21:102 | Source Han Sans SC | Regular | 16/24 |
| Body/Large | 21:103 | Source Han Sans SC | Regular | 14/22 |
| Title/Small | 21:107 | Source Han Sans SC | Normal | 14/22 |
| Body/Medium | 21:108 | Source Han Sans SC | Regular | 14/22 |
| Mark/Small | 21:128 | Source Han Sans SC | Medium | 12/20 |
| Body/Small | 21:129 | Source Han Sans SC | Regular | 12/20 |

保留单位、混排字重与原始字体；不能自动替换字体。历史定义 21:93、21:98 的 PingFang SC 样式带有软删除标记。全部文字定义见生成包。

## 组件库：网格原始字段

| Name | ID | type | axis | numSections | offset | gutterSize | sectionSize |
|---|---|---|---|---:|---:|---:|---:|
| col-12-nonmenu | 1879:25827 | STRETCH | X | 24 | 32 | 16 | 10 |
| col-12-menu-unfold | 5667:0 | STRETCH | X | 24 | 32 | 16 | 82 |

名称不覆盖底层字段；需在 Figma 验证具体渲染语义。

## 其他标准的来源

- 颜色、渐变、透明度、效果、描边、圆角：paint，保留完整原始 RGBA 与矩阵。
- 字体、字距、行高、分段字样式：typography，保留 RAW/PERCENT/PIXELS 单位。
- 尺寸、坐标、旋转与约束：geometry，保持原始相对变换。
- 间距、Auto Layout、网格、容器和裁切：layout，按原实际节点。
- 变量集合、mode、alias 和样式绑定：bindings，未解析的外部引用不得臆造。
- 组件、变体、状态及母版：component，按源 ID 和属性映射，不按同名猜测。
- 原稿原型交互、动画和状态：interaction，原稿并不必然提供真实业务逻辑。
- 矢量与路径：vector，原始 Blob 引用仍需结合原始解析文件；不能把引用当作完成渲染。
- 来源、版本、可见状态：identity，未审核数据不能作为生产默认值。

既有应用原样本的 tokens 见 [application-token-index.json](application-token-index.json) 与 [原 CSS](../yinglong/assets/arena-tokens.css)。统计见 [coverage-summary.json](coverage-summary.json)。完整公开组件库标准包由 GitHub Actions 实际生成：[Artifact](https://github.com/DD-HHHHH/yinglong-ui-skill/actions/runs/48714008976/artifacts/16487192887)（30日保留，可通过仓库中的脚本复现）。完整新增 Drafts 数据未发布到公开仓库。
