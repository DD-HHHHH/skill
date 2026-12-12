# 应龙组件_终极形态：64 个 Figma 节点分类索引

> 根据用户提供的 64 个唯一 Figma node-id，在仓库中的原始 `.fig` 解码数据库中逐一匹配节点标题。输入文本有 128 次链接文本/目标 URL 出现，去重后为 64 个目标。保留原始标题与状态符号，不将标题中的勾号解释为质量验收。

## 覆盖总览

| 指标 | 数量 |
|---|---:|
| 用户提供的唯一目标节点 | 64 |
| 对应 Figma Canvas 页面 | 64 |
| 目标为 Frame（位于 Canvas 内） | 5 |
| 全部 64 个 Canvas 页面子树节点 | 92,584 |
| 页面直属一级节点 | 653 |

| 分类 | 数量 |
|---|---:|
| 基础设计规范 | 1 |
| 页面模板 | 1 |
| AI 体验 | 1 |
| 基础组件 | 4 |
| 导航组件 | 9 |
| 表单与数据输入 | 16 |
| 数据展示 | 20 |
| 反馈与消息 | 7 |
| 布局、排版与交互示例 | 5 |

## 使用规则

- 所有目标都使用 `target_node_id` 定位；不可仅按显示名称匹配。
- `page_node_id` 是完整 Canvas 页；五个 demo 目标是 Canvas 内 Frame，保留其父 Canvas 全页作为上下文。
- 每页的直属一级节点 ID 和名称均在 JSON 清单 `top_level_nodes` 中。
- GitHub Actions 从原始 `.fig` 重新解码并导出每个页面完整子树，保留节点原始 JSONL、Blob、图片资源和源元数据。
- 观测值不是自动批准的 token；按源 ID、变量绑定、实例覆盖及审核记录使用。

## 基础设计规范

### Styles 全局样式
- Figma target: `0:1` (CANVAS)
- Canvas page: **Styles 全局样式** · `0:1`
- Page subtree: 1,385 nodes; 11 top-level nodes
- Target subtree: 1,385 nodes; 11 direct children
- [Open in Figma](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=0-1)

## 页面模板

### Template 页面模版 📑
- Figma target: `63959:213876` (CANVAS)
- Canvas page: **Template 页面模版 📑** · `63959:213876`
- Page subtree: 7,567 nodes; 54 top-level nodes
- Target subtree: 7,567 nodes; 54 direct children
- [Open in Figma](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=63959-213876)

## AI 体验

### ✨ AIChat 🎨🌟
- Figma target: `147316:31294` (CANVAS)
- Canvas page: **✨ AIChat 🎨🌟** · `147316:31294`
- Page subtree: 1,908 nodes; 9 top-level nodes
- Target subtree: 1,908 nodes; 9 direct children
- [Open in Figma](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=147316-31294)

## 基础组件

### Button 按钮✅️
- Figma target: `30382:113576` (CANVAS)
- Canvas page: **Button 按钮✅️** · `30382:113576`
- Page subtree: 6,958 nodes; 139 top-level nodes
- Target subtree: 6,958 nodes; 139 direct children
- [Open in Figma](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=30382-113576)

### Divider 分割线✅️
- Figma target: `30445:122549` (CANVAS)
- Canvas page: **Divider 分割线✅️** · `30445:122549`
- Page subtree: 180 nodes; 4 top-level nodes
- Target subtree: 180 nodes; 4 direct children
- [Open in Figma](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=30445-122549)

### Icon 图标✅️
- Figma target: `22069:32294` (CANVAS)
- Canvas page: **Icon 图标✅️** · `22069:32294`
- Page subtree: 5,720 nodes; 4 top-level nodes
- Target subtree: 5,720 nodes; 4 direct children
- [Open in Figma](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=22069-32294)

### Link 链接✅️
- Figma target: `69043:216748` (CANVAS)
- Canvas page: **Link 链接✅️** · `69043:216748`
- Page subtree: 1,595 nodes; 3 top-level nodes
- Target subtree: 1,595 nodes; 3 direct children
- [Open in Figma](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=69043-216748)

## 导航组件

### Anchor 锚点✅️
- Figma target: `44474:319685` (CANVAS)
- Canvas page: **Anchor 锚点✅️** · `44474:319685`
- Page subtree: 532 nodes; 5 top-level nodes
- Target subtree: 532 nodes; 5 direct children
- [Open in Figma](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=44474-319685)

### BackTop 返回顶部✅️
- Figma target: `87935:157505` (CANVAS)
- Canvas page: **BackTop 返回顶部✅️** · `87935:157505`
- Page subtree: 212 nodes; 3 top-level nodes
- Target subtree: 212 nodes; 3 direct children
- [Open in Figma](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=87935-157505)

### Breadcrumb 面包屑✅️
- Figma target: `43652:307932` (CANVAS)
- Canvas page: **Breadcrumb 面包屑✅️** · `43652:307932`
- Page subtree: 453 nodes; 5 top-level nodes
- Target subtree: 453 nodes; 5 direct children
- [Open in Figma](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=43652-307932)

### Dropdown 下拉菜单✅️
- Figma target: `24901:36226` (CANVAS)
- Canvas page: **Dropdown 下拉菜单✅️** · `24901:36226`
- Page subtree: 2,024 nodes; 7 top-level nodes
- Target subtree: 2,024 nodes; 7 direct children
- [Open in Figma](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=24901-36226)

### Menu 导航菜单✅️
- Figma target: `35282:32783` (CANVAS)
- Canvas page: **Menu 导航菜单✅️** · `35282:32783`
- Page subtree: 2,351 nodes; 16 top-level nodes
- Target subtree: 2,351 nodes; 16 direct children
- [Open in Figma](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=35282-32783)

### Pagination 分页✅️
- Figma target: `45562:332659` (CANVAS)
- Canvas page: **Pagination 分页✅️** · `45562:332659`
- Page subtree: 456 nodes; 3 top-level nodes
- Target subtree: 456 nodes; 3 direct children
- [Open in Figma](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=45562-332659)

### Steps 步骤条✅️
- Figma target: `43752:306570` (CANVAS)
- Canvas page: **Steps 步骤条✅️** · `43752:306570`
- Page subtree: 1,024 nodes; 9 top-level nodes
- Target subtree: 1,024 nodes; 9 direct children
- [Open in Figma](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=43752-306570)

### StickyTool 侧边栏
- Figma target: `87128:156921` (CANVAS)
- Canvas page: **StickyTool 侧边栏** · `87128:156921`
- Page subtree: 168 nodes; 7 top-level nodes
- Target subtree: 168 nodes; 7 direct children
- [Open in Figma](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=87128-156921)

### Tabs 选项卡✅️
- Figma target: `35336:295539` (CANVAS)
- Canvas page: **Tabs 选项卡✅️** · `35336:295539`
- Page subtree: 2,166 nodes; 25 top-level nodes
- Target subtree: 2,166 nodes; 25 direct children
- [Open in Figma](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=35336-295539)

## 表单与数据输入

### Cascader 级联选择器✅️
- Figma target: `46236:328290` (CANVAS)
- Canvas page: **Cascader 级联选择器✅️** · `46236:328290`
- Page subtree: 3,283 nodes; 28 top-level nodes
- Target subtree: 3,283 nodes; 28 direct children
- [Open in Figma](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=46236-328290)

### Checkbox 多选框✅️
- Figma target: `43626:307824` (CANVAS)
- Canvas page: **Checkbox 多选框✅️** · `43626:307824`
- Page subtree: 198 nodes; 7 top-level nodes
- Target subtree: 198 nodes; 7 direct children
- [Open in Figma](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=43626-307824)

### ColorPicker 颜色选择器
- Figma target: `74957:229661` (CANVAS)
- Canvas page: **ColorPicker 颜色选择器** · `74957:229661`
- Page subtree: 754 nodes; 6 top-level nodes
- Target subtree: 754 nodes; 6 direct children
- [Open in Figma](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=74957-229661)

### DatePicker 日期选择器✅️
- Figma target: `30345:106262` (CANVAS)
- Canvas page: **DatePicker 日期选择器✅️** · `30345:106262`
- Page subtree: 3,651 nodes; 14 top-level nodes
- Target subtree: 3,651 nodes; 14 direct children
- [Open in Figma](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=30345-106262)

### Form 表单✅️
- Figma target: `39306:305660` (CANVAS)
- Canvas page: **Form 表单✅️** · `39306:305660`
- Page subtree: 641 nodes; 7 top-level nodes
- Target subtree: 641 nodes; 7 direct children
- [Open in Figma](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=39306-305660)

### Input 输入框✅️
- Figma target: `24929:36227` (CANVAS)
- Canvas page: **Input 输入框✅️** · `24929:36227`
- Page subtree: 1,811 nodes; 7 top-level nodes
- Target subtree: 1,811 nodes; 7 direct children
- [Open in Figma](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=24929-36227)

### InputAdornment 输入装饰器✅️
- Figma target: `115409:3186` (CANVAS)
- Canvas page: **InputAdornment 输入装饰器✅️** · `115409:3186`
- Page subtree: 189 nodes; 4 top-level nodes
- Target subtree: 189 nodes; 4 direct children
- [Open in Figma](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=115409-3186)

### InputNumber 数字输入框✅️
- Figma target: `42459:300256` (CANVAS)
- Canvas page: **InputNumber 数字输入框✅️** · `42459:300256`
- Page subtree: 390 nodes; 9 top-level nodes
- Target subtree: 390 nodes; 9 direct children
- [Open in Figma](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=42459-300256)

### Radio 单选框✅️
- Figma target: `43606:304677` (CANVAS)
- Canvas page: **Radio 单选框✅️** · `43606:304677`
- Page subtree: 862 nodes; 10 top-level nodes
- Target subtree: 862 nodes; 10 direct children
- [Open in Figma](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=43606-304677)

### Search 搜索✅️
- Figma target: `72086:226133` (CANVAS)
- Canvas page: **Search 搜索✅️** · `72086:226133`
- Page subtree: 807 nodes; 7 top-level nodes
- Target subtree: 807 nodes; 7 direct children
- [Open in Figma](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=72086-226133)

### Select 选择器✅️
- Figma target: `30450:105768` (CANVAS)
- Canvas page: **Select 选择器✅️** · `30450:105768`
- Page subtree: 1,671 nodes; 34 top-level nodes
- Target subtree: 1,671 nodes; 34 direct children
- [Open in Figma](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=30450-105768)

### Slider 滑块✅️
- Figma target: `46618:337304` (CANVAS)
- Canvas page: **Slider 滑块✅️** · `46618:337304`
- Page subtree: 803 nodes; 4 top-level nodes
- Target subtree: 803 nodes; 4 direct children
- [Open in Figma](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=46618-337304)

### Switch 开关✅️
- Figma target: `45757:378235` (CANVAS)
- Canvas page: **Switch 开关✅️** · `45757:378235`
- Page subtree: 226 nodes; 3 top-level nodes
- Target subtree: 226 nodes; 3 direct children
- [Open in Figma](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=45757-378235)

### TimePicker 时间选择器✅️
- Figma target: `30344:105678` (CANVAS)
- Canvas page: **TimePicker 时间选择器✅️** · `30344:105678`
- Page subtree: 1,370 nodes; 9 top-level nodes
- Target subtree: 1,370 nodes; 9 direct children
- [Open in Figma](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=30344-105678)

### Transfer 穿梭框✅️
- Figma target: `46709:352686` (CANVAS)
- Canvas page: **Transfer 穿梭框✅️** · `46709:352686`
- Page subtree: 590 nodes; 6 top-level nodes
- Target subtree: 590 nodes; 6 direct children
- [Open in Figma](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=46709-352686)

### Upload 上传✅️
- Figma target: `43937:309296` (CANVAS)
- Canvas page: **Upload 上传✅️** · `43937:309296`
- Page subtree: 993 nodes; 4 top-level nodes
- Target subtree: 993 nodes; 4 direct children
- [Open in Figma](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=43937-309296)

## 数据展示

### Avatar 头像✅️
- Figma target: `48508:519809` (CANVAS)
- Canvas page: **Avatar 头像✅️** · `48508:519809`
- Page subtree: 428 nodes; 4 top-level nodes
- Target subtree: 428 nodes; 4 direct children
- [Open in Figma](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=48508-519809)

### Badge 徽标✅️
- Figma target: `46283:335213` (CANVAS)
- Canvas page: **Badge 徽标✅️** · `46283:335213`
- Page subtree: 166 nodes; 3 top-level nodes
- Target subtree: 166 nodes; 3 direct children
- [Open in Figma](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=46283-335213)

### Calendar 日历
- Figma target: `45690:372729` (CANVAS)
- Canvas page: **Calendar 日历** · `45690:372729`
- Page subtree: 443 nodes; 7 top-level nodes
- Target subtree: 443 nodes; 7 direct children
- [Open in Figma](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=45690-372729)

### Card 卡片✅️
- Figma target: `73982:226298` (CANVAS)
- Canvas page: **Card 卡片✅️** · `73982:226298`
- Page subtree: 1,001 nodes; 29 top-level nodes
- Target subtree: 1,001 nodes; 29 direct children
- [Open in Figma](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=73982-226298)

### Collapse 折叠面板✅️
- Figma target: `27782:86747` (CANVAS)
- Canvas page: **Collapse 折叠面板✅️** · `27782:86747`
- Page subtree: 395 nodes; 11 top-level nodes
- Target subtree: 395 nodes; 11 direct children
- [Open in Figma](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=27782-86747)

### Comment 评论 ✅️
- Figma target: `48167:516148` (CANVAS)
- Canvas page: **Comment 评论 ✅️** · `48167:516148`
- Page subtree: 180 nodes; 4 top-level nodes
- Target subtree: 180 nodes; 4 direct children
- [Open in Figma](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=48167-516148)

### Descriptions 描述
- Figma target: `94093:157152` (CANVAS)
- Canvas page: **Descriptions 描述** · `94093:157152`
- Page subtree: 3,869 nodes; 5 top-level nodes
- Target subtree: 3,869 nodes; 5 direct children
- [Open in Figma](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=94093-157152)

### Empty 空状态✅️
- Figma target: `134323:63004` (CANVAS)
- Canvas page: **Empty 空状态✅️** · `134323:63004`
- Page subtree: 1,139 nodes; 3 top-level nodes
- Target subtree: 1,139 nodes; 3 direct children
- [Open in Figma](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=134323-63004)

### ImageViewer 图片预览✅️
- Figma target: `98004:157568` (CANVAS)
- Canvas page: **ImageViewer 图片预览✅️** · `98004:157568`
- Page subtree: 253 nodes; 7 top-level nodes
- Target subtree: 253 nodes; 7 direct children
- [Open in Figma](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=98004-157568)

### List 列表
- Figma target: `44408:311307` (CANVAS)
- Canvas page: **List 列表** · `44408:311307`
- Page subtree: 999 nodes; 5 top-level nodes
- Target subtree: 999 nodes; 5 direct children
- [Open in Figma](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=44408-311307)

### Progress 进度条✅️
- Figma target: `45334:322289` (CANVAS)
- Canvas page: **Progress 进度条✅️** · `45334:322289`
- Page subtree: 289 nodes; 3 top-level nodes
- Target subtree: 289 nodes; 3 direct children
- [Open in Figma](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=45334-322289)

### QRCode 二维码
- Figma target: `147916:3568` (CANVAS)
- Canvas page: **QRCode 二维码** · `147916:3568`
- Page subtree: 160 nodes; 3 top-level nodes
- Target subtree: 160 nodes; 3 direct children
- [Open in Figma](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=147916-3568)

### Rate 评分✅️
- Figma target: `30938:112261` (CANVAS)
- Canvas page: **Rate 评分✅️** · `30938:112261`
- Page subtree: 777 nodes; 8 top-level nodes
- Target subtree: 777 nodes; 8 direct children
- [Open in Figma](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=30938-112261)

### Skeleton 骨架屏✅️
- Figma target: `42210:300233` (CANVAS)
- Canvas page: **Skeleton 骨架屏✅️** · `42210:300233`
- Page subtree: 180 nodes; 3 top-level nodes
- Target subtree: 180 nodes; 3 direct children
- [Open in Figma](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=42210-300233)

### Statistic 统计数值
- Figma target: `91847:157166` (CANVAS)
- Canvas page: **Statistic 统计数值** · `91847:157166`
- Page subtree: 426 nodes; 6 top-level nodes
- Target subtree: 426 nodes; 6 direct children
- [Open in Figma](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=91847-157166)

### Table 表格✅️
- Figma target: `46868:353120` (CANVAS)
- Canvas page: **Table 表格✅️** · `46868:353120`
- Page subtree: 4,697 nodes; 25 top-level nodes
- Target subtree: 4,697 nodes; 25 direct children
- [Open in Figma](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=46868-353120)

### Tag 标签✅️
- Figma target: `31256:112577` (CANVAS)
- Canvas page: **Tag 标签✅️** · `31256:112577`
- Page subtree: 7,752 nodes; 6 top-level nodes
- Target subtree: 7,752 nodes; 6 direct children
- [Open in Figma](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=31256-112577)

### Timeline 时间轴✅️
- Figma target: `73586:226339` (CANVAS)
- Canvas page: **Timeline 时间轴✅️** · `73586:226339`
- Page subtree: 1,949 nodes; 12 top-level nodes
- Target subtree: 1,949 nodes; 12 direct children
- [Open in Figma](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=73586-226339)

### Tooltip 文字提示✅️
- Figma target: `44907:322227` (CANVAS)
- Canvas page: **Tooltip 文字提示✅️** · `44907:322227`
- Page subtree: 516 nodes; 3 top-level nodes
- Target subtree: 516 nodes; 3 direct children
- [Open in Figma](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=44907-322227)

### Tree 树结构✅️
- Figma target: `49473:473352` (CANVAS)
- Canvas page: **Tree 树结构✅️** · `49473:473352`
- Page subtree: 9,526 nodes; 12 top-level nodes
- Target subtree: 9,526 nodes; 12 direct children
- [Open in Figma](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=49473-473352)

## 反馈与消息

### Alert 警告✅️
- Figma target: `50063:541914` (CANVAS)
- Canvas page: **Alert 警告✅️** · `50063:541914`
- Page subtree: 1,098 nodes; 3 top-level nodes
- Target subtree: 1,098 nodes; 3 direct children
- [Open in Figma](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=50063-541914)

### Dialog 对话框✅️
- Figma target: `41952:300048` (CANVAS)
- Canvas page: **Dialog 对话框✅️** · `41952:300048`
- Page subtree: 373 nodes; 4 top-level nodes
- Target subtree: 373 nodes; 4 direct children
- [Open in Figma](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=41952-300048)

### Drawer 抽屉✅️
- Figma target: `45841:327431` (CANVAS)
- Canvas page: **Drawer 抽屉✅️** · `45841:327431`
- Page subtree: 168 nodes; 6 top-level nodes
- Target subtree: 168 nodes; 6 direct children
- [Open in Figma](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=45841-327431)

### Loading 加载中✅️
- Figma target: `45921:328218` (CANVAS)
- Canvas page: **Loading 加载中✅️** · `45921:328218`
- Page subtree: 125 nodes; 3 top-level nodes
- Target subtree: 125 nodes; 3 direct children
- [Open in Figma](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=45921-328218)

### Message 全局提示✅️
- Figma target: `46808:353123` (CANVAS)
- Canvas page: **Message 全局提示✅️** · `46808:353123`
- Page subtree: 181 nodes; 3 top-level nodes
- Target subtree: 181 nodes; 3 direct children
- [Open in Figma](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=46808-353123)

### Notification 消息通知✅️
- Figma target: `45829:327191` (CANVAS)
- Canvas page: **Notification 消息通知✅️** · `45829:327191`
- Page subtree: 232 nodes; 4 top-level nodes
- Target subtree: 232 nodes; 4 direct children
- [Open in Figma](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=45829-327191)

### Popconfirm 气泡确认框✅️
- Figma target: `45434:322799` (CANVAS)
- Canvas page: **Popconfirm 气泡确认框✅️** · `45434:322799`
- Page subtree: 559 nodes; 3 top-level nodes
- Target subtree: 559 nodes; 3 direct children
- [Open in Figma](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=45434-322799)

## 布局、排版与交互示例

### Guide-demo 用户引导示例
- Figma target: `134607:61250` (FRAME)
- Canvas page: **Guide 用户引导✅️** · `134607:52908`
- Page subtree: 557 nodes; 1 top-level nodes
- Target subtree: 556 nodes; 27 direct children
- [Open in Figma](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=134607-61250)

### Layout-demo 布局示例
- Figma target: `48218:528833` (FRAME)
- Canvas page: **Layout 布局✅️** · `48218:528564`
- Page subtree: 130 nodes; 1 top-level nodes
- Target subtree: 129 nodes; 10 direct children
- [Open in Figma](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=48218-528833)

### Swiper-demo 轮播框示例
- Figma target: `72265:226134` (FRAME)
- Canvas page: **Swiper 轮播框✅️** · `72265:226133`
- Page subtree: 584 nodes; 1 top-level nodes
- Target subtree: 583 nodes; 100 direct children
- [Open in Figma](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=72265-226134)

### Typography-demo 排版示例
- Figma target: `110218:1251` (FRAME)
- Canvas page: **Typography 排版✅️** · `110218:1211`
- Page subtree: 277 nodes; 1 top-level nodes
- Target subtree: 276 nodes; 57 direct children
- [Open in Figma](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=110218-1251)

### Watermark 水印示例
- Figma target: `74762:227462` (FRAME)
- Canvas page: **Watermark 水印✅️** · `74762:227461`
- Page subtree: 217 nodes; 1 top-level nodes
- Target subtree: 216 nodes; 9 direct children
- [Open in Figma](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=74762-227462)