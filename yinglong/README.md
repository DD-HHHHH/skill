# 应龙 UI 设计标准 · Skill 参考包

先打开 `设计标准.md`。正在复刻具体部件时，打开 `节点拆解.md` 和 `data/` 下的图层与文字表。无需安装依赖即可查看 Markdown、图片及 CSV。Python 查询脚本只使用标准库。

将整个文件夹放入现有 `arena-ui-visual/references/yinglong/`；在原 Skill 入口的读取顺序中加一行：“应龙页面以 references/yinglong/设计标准.md 为入口，按画板和节点 ID 查值，复用原型交互。”相对目录请一起保留。

原稿截图在 `figures/`。现有 v4 的图标、token 和组件谱系在 `assets/`，原有参考文档在 `v4参考/`。

[应龙组件_终极形态索引](组件终极形态/README.md) 收录 64 个指定 Figma 节点的原稿标题、变体和样式记录。

## 用户指定的64个 Figma 页面与组件

按原稿标题分类的完整入口位于 [组件终极形态](组件终极形态/README.md)。机器目标清单位于 [figma-link-input.json](../standards/figma-link-input.json)，全部分类见 [figma-link-catalog.md](../standards/figma-link-catalog.md)。64个目标对应64个 Canvas 页面，5个 Frame 示例同时保留父 Canvas 全页上下文。完整源节点导出由 GitHub Actions Artifact 提供。
