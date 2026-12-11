# 应龙组件本地复用

在设计工具中导入同目录的 `应龙组件.fig`，选择原稿实例或变体，复制到目标画板。该文件包含源画布与内嵌资源。文字渲染需要匹配原稿字体及字重。

## 实现页面

1. 从[按原稿标题分类的索引](../组件终极形态/README.md)选取目标变体。用下方命令读取组件与所有直属、嵌套图层。输出为逐行 JSON，可按 ID 定位每个图层。
2. 使用父层下的 transform 和 size 定位图层。按 children 顺序读取，结合 visible、遮罩、裁切和 opacity 判断实际显示内容。自动布局使用 stackMode、间距、内边距和尺寸策略。
3. 从 textData 取原文和分段样式，结合 fontName、fontSize、lineHeight、letterSpacing 和布局对齐排版。保留百分比和像素单位。
4. 实例的 symbolData.symbolID 指向主组件。以 sessionID:localID 查询主组件，叠加本实例的 symbolOverrides、缩放和派生布局。图片按 fillPaints 中的图像哈希查 images.json，使用 images 内的原文件，并复用裁切变换。矢量图层的 paths 给出可解析的路径，完整二进制几何保存在源稿内。
5. 按目标状态、视口和字体渲染，用原稿同一组件对齐检查。分别检查描边、图标、文字基线和点击区域。

## 示例

从仓库根目录运行：

```sh
python3 yinglong/源组件库/query.py 22709:32393 --tree
python3 yinglong/源组件库/query.py 75:2128 --tree
```

第一条读取 76 × 32 的中号主按钮、16 × 16 前置图标实例与 14px 按钮文字。第二条读取该实例引用的图标母版。pages.json 是页面名索引，layers 是按所属页面保存的 gzip 压缩 JSON Lines。源稿保留压缩图层记录中省略的派生文字渲染缓存及插件数据。
