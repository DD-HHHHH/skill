# 应龙全量设计标准 / Source-grounded standards

本目录定义机器可读标准的组织规则。两份原稿完整二进制解析后的标准以 source + node ID 为主键，严禁合并同名但不同来源的记录。生成的数据目录包含 definitions.json（原稿样式、变量、集合定义）、observations.json（所有已观测值及出现次数）、summary.json（覆盖统计）、standards.sqlite（逐节点九类属性）和 field-groups.json。原始 JSONL 是完整字段证据，不因归类而删除。未分类字段只通过原始记录查询。

## 权威和使用
- 已知页面实例：优先原稿实例、画板、实例覆盖值；使用原有 `yinglong/设计标准.md`、`yinglong/v4参考/` 确认角色及页面语义。
- 通用组件：使用批准的对应母版及变体、组件属性及源库的精确值，不能从组件出现频率推断统一规范。
- 原稿样式/变量定义：区分变量集合、模式、别名、源版本、已软删除记录；保留模式和别名，不猜测解析失败的值。
- 原稿中存在的原始设计值不等于已批准发布标准。历史、隐藏、外部库和内部画布记录不能自动成为默认标准。
- UI 渲染值、字体字形、矢量、交互状态与业务逻辑仍须实际验收。未批准的规范禁止作为像素级严格生成依据。

## 九类
1. identity: source namespace, node ID, visibility, version
2. geometry: original size, transform, constraint
3. layout: Auto Layout, padding, gap, grid, clipping
4. paint: fill, gradient, stroke, alpha, radius, shadow/effect
5. typography: original family/style, size, line-height units, spacing, inline style runs
6. bindings: style IDs, variable collections/modes and aliases
7. component: master/instance references, variants, property definitions/overrides
8. interaction: prototype triggers/actions, overlays, animation and timing
9. vector: original paths/blob references, masks, export data; not a semantic renderer

## Generate and query
```sh
python3 tools/decode_kiwi.py /authorized/drafts.fig .private/full-decode/drafts
python3 tools/decode_kiwi.py yinglong/源组件库/应龙组件.fig .private/full-decode/components
python3 tools/extract_standards.py .private/full-decode .private/standards
python3 tools/query_standard.py components 21:92 --group typography
```

The GitHub Actions standards job generates a downloadable standards artifact from the existing component-library source that is already in the repository; new Drafts private data is not pushed. No screenshots, new source binaries or font files are published.

## Verified baseline and downloadable artifact

See [source-baseline.md](source-baseline.md), [coverage-summary.json](coverage-summary.json) and [application-token-index.json](application-token-index.json). The existing component-library standards artifact was successfully uploaded in CI run 48714008976 (154,584 records, 532 definitions, SQLite integrity check passed). The full new Drafts data remains local.

## 用户指定的64个 Figma 节点（全部纳入）

用户提供的链接去重后为64个不同 target node ID，逐一在 `yinglong/源组件库/应龙组件.fig` 的解码数据库中匹配成功。对应64个完整 Canvas 页面，其中5个 target 是页面内 Frame，导出时包含其父 Canvas 的整页上下文。

- [按原稿标题分类的组件入口](../yinglong/组件终极形态/README.md)
- [机器可读目标清单](figma-link-input.json)：64个原稿 target node ID、预期标题和分类。
- [人类可读分类目录](figma-link-catalog.md)
- [Skill 使用规则](../.agents/skills/yinglong-ui-design/SKILL.md)

当前源版本覆盖64个 Canvas 页面子树，共92,584条节点记录、653个直属一级节点。GitHub Actions 会从原始组件库 `.fig` 重新解码，生成完整 manifest，校验全部64个文档标题、节点 ID、父子关系和 SHA-256，再生成 `yinglong-64-figma-pages-and-standards` Artifact。Artifact 包含逐页原始 JSONL、完整 Blob 表、505个嵌入图片、源元数据和 SQLite 标准库，保留30天。

**公共仓库说明：**此自动导出仅针对已经存在于仓库中的 `yinglong/源组件库/应龙组件.fig`。不要把 Drafts 或其他未授权内部源文件加入公开仓库；公开仓库的 Actions Artifact 同样可被外部访问。
