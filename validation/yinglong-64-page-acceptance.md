# Yinglong Design System — 64 项验收清单

> 用于正式测试 Figma、React、Vue 三种交付的一致性。此清单是人工验收模板，不代表任何组件已经通过视觉验收。

## 全局验收条件

- [ ] 64 个 target node ID 均可定位到原稿，标题与源数据一致。
- [ ] 64 个 Canvas 页面均已核对；5 个 Frame 目标同时检查其父 Canvas 完整页面。
- [ ] 使用同一 Figma 源版本、视口、缩放、字体环境和测试数据。
- [ ] Figma、React、Vue 的结构、尺寸、字体、颜色、布局和交互状态逐项对照。
- [ ] 视觉差异截图、交互录屏/结果、源 node ID、reviewer 均有留档。
- [ ] 所有64项完成后，才可申请 Skill V1.0 验收；CI 通过不等于视觉验收通过。

## 单项记录说明

每个条目需完成 Figma 原稿核对、React、Vue、视觉回归和交互测试。`PASS` 必须有证据；`BLOCKED` 需写明缺失字体、变量、母版、业务状态或权限等阻塞原因。

## 基础设计规范（1 项）

| 原稿标题 / Figma | Node ID | Figma | React | Vue | 视觉差异 | 交互 | 结论 / Reviewer / Evidence |
|---|---|---|---|---|---|---|---|
| [Styles 全局样式](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=0-1) | `0:1` | [ ] | [ ] | [ ] | [ ] | [ ] |  |

## 页面模板（1 项）

| 原稿标题 / Figma | Node ID | Figma | React | Vue | 视觉差异 | 交互 | 结论 / Reviewer / Evidence |
|---|---|---|---|---|---|---|---|
| [Template 页面模版 📑](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=63959-213876) | `63959:213876` | [ ] | [ ] | [ ] | [ ] | [ ] |  |

## AI 体验（1 项）

| 原稿标题 / Figma | Node ID | Figma | React | Vue | 视觉差异 | 交互 | 结论 / Reviewer / Evidence |
|---|---|---|---|---|---|---|---|
| [✨ AIChat 🎨🌟](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=147316-31294) | `147316:31294` | [ ] | [ ] | [ ] | [ ] | [ ] |  |

## 基础组件（4 项）

| 原稿标题 / Figma | Node ID | Figma | React | Vue | 视觉差异 | 交互 | 结论 / Reviewer / Evidence |
|---|---|---|---|---|---|---|---|
| [Button 按钮✅️](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=30382-113576) | `30382:113576` | [ ] | [ ] | [ ] | [ ] | [ ] |  |
| [Divider 分割线✅️](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=30445-122549) | `30445:122549` | [ ] | [ ] | [ ] | [ ] | [ ] |  |
| [Icon 图标✅️](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=22069-32294) | `22069:32294` | [ ] | [ ] | [ ] | [ ] | [ ] |  |
| [Link 链接✅️](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=69043-216748) | `69043:216748` | [ ] | [ ] | [ ] | [ ] | [ ] |  |

## 导航组件（9 项）

| 原稿标题 / Figma | Node ID | Figma | React | Vue | 视觉差异 | 交互 | 结论 / Reviewer / Evidence |
|---|---|---|---|---|---|---|---|
| [Anchor 锚点✅️](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=44474-319685) | `44474:319685` | [ ] | [ ] | [ ] | [ ] | [ ] |  |
| [BackTop 返回顶部✅️](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=87935-157505) | `87935:157505` | [ ] | [ ] | [ ] | [ ] | [ ] |  |
| [Breadcrumb 面包屑✅️](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=43652-307932) | `43652:307932` | [ ] | [ ] | [ ] | [ ] | [ ] |  |
| [Dropdown 下拉菜单✅️](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=24901-36226) | `24901:36226` | [ ] | [ ] | [ ] | [ ] | [ ] |  |
| [Menu 导航菜单✅️](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=35282-32783) | `35282:32783` | [ ] | [ ] | [ ] | [ ] | [ ] |  |
| [Pagination 分页✅️](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=45562-332659) | `45562:332659` | [ ] | [ ] | [ ] | [ ] | [ ] |  |
| [Steps 步骤条✅️](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=43752-306570) | `43752:306570` | [ ] | [ ] | [ ] | [ ] | [ ] |  |
| [StickyTool 侧边栏](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=87128-156921) | `87128:156921` | [ ] | [ ] | [ ] | [ ] | [ ] |  |
| [Tabs 选项卡✅️](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=35336-295539) | `35336:295539` | [ ] | [ ] | [ ] | [ ] | [ ] |  |

## 表单与数据输入（16 项）

| 原稿标题 / Figma | Node ID | Figma | React | Vue | 视觉差异 | 交互 | 结论 / Reviewer / Evidence |
|---|---|---|---|---|---|---|---|
| [Cascader 级联选择器✅️](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=46236-328290) | `46236:328290` | [ ] | [ ] | [ ] | [ ] | [ ] |  |
| [Checkbox 多选框✅️](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=43626-307824) | `43626:307824` | [ ] | [ ] | [ ] | [ ] | [ ] |  |
| [ColorPicker 颜色选择器](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=74957-229661) | `74957:229661` | [ ] | [ ] | [ ] | [ ] | [ ] |  |
| [DatePicker 日期选择器✅️](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=30345-106262) | `30345:106262` | [ ] | [ ] | [ ] | [ ] | [ ] |  |
| [Form 表单✅️](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=39306-305660) | `39306:305660` | [ ] | [ ] | [ ] | [ ] | [ ] |  |
| [Input 输入框✅️](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=24929-36227) | `24929:36227` | [ ] | [ ] | [ ] | [ ] | [ ] |  |
| [InputAdornment 输入装饰器✅️](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=115409-3186) | `115409:3186` | [ ] | [ ] | [ ] | [ ] | [ ] |  |
| [InputNumber 数字输入框✅️](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=42459-300256) | `42459:300256` | [ ] | [ ] | [ ] | [ ] | [ ] |  |
| [Radio 单选框✅️](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=43606-304677) | `43606:304677` | [ ] | [ ] | [ ] | [ ] | [ ] |  |
| [Search 搜索✅️](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=72086-226133) | `72086:226133` | [ ] | [ ] | [ ] | [ ] | [ ] |  |
| [Select 选择器✅️](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=30450-105768) | `30450:105768` | [ ] | [ ] | [ ] | [ ] | [ ] |  |
| [Slider 滑块✅️](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=46618-337304) | `46618:337304` | [ ] | [ ] | [ ] | [ ] | [ ] |  |
| [Switch 开关✅️](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=45757-378235) | `45757:378235` | [ ] | [ ] | [ ] | [ ] | [ ] |  |
| [TimePicker 时间选择器✅️](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=30344-105678) | `30344:105678` | [ ] | [ ] | [ ] | [ ] | [ ] |  |
| [Transfer 穿梭框✅️](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=46709-352686) | `46709:352686` | [ ] | [ ] | [ ] | [ ] | [ ] |  |
| [Upload 上传✅️](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=43937-309296) | `43937:309296` | [ ] | [ ] | [ ] | [ ] | [ ] |  |

## 数据展示（20 项）

| 原稿标题 / Figma | Node ID | Figma | React | Vue | 视觉差异 | 交互 | 结论 / Reviewer / Evidence |
|---|---|---|---|---|---|---|---|
| [Avatar 头像✅️](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=48508-519809) | `48508:519809` | [ ] | [ ] | [ ] | [ ] | [ ] |  |
| [Badge 徽标✅️](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=46283-335213) | `46283:335213` | [ ] | [ ] | [ ] | [ ] | [ ] |  |
| [Calendar 日历](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=45690-372729) | `45690:372729` | [ ] | [ ] | [ ] | [ ] | [ ] |  |
| [Card 卡片✅️](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=73982-226298) | `73982:226298` | [ ] | [ ] | [ ] | [ ] | [ ] |  |
| [Collapse 折叠面板✅️](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=27782-86747) | `27782:86747` | [ ] | [ ] | [ ] | [ ] | [ ] |  |
| [Comment 评论 ✅️](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=48167-516148) | `48167:516148` | [ ] | [ ] | [ ] | [ ] | [ ] |  |
| [Descriptions 描述](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=94093-157152) | `94093:157152` | [ ] | [ ] | [ ] | [ ] | [ ] |  |
| [Empty 空状态✅️](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=134323-63004) | `134323:63004` | [ ] | [ ] | [ ] | [ ] | [ ] |  |
| [ImageViewer 图片预览✅️](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=98004-157568) | `98004:157568` | [ ] | [ ] | [ ] | [ ] | [ ] |  |
| [List 列表](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=44408-311307) | `44408:311307` | [ ] | [ ] | [ ] | [ ] | [ ] |  |
| [Progress 进度条✅️](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=45334-322289) | `45334:322289` | [ ] | [ ] | [ ] | [ ] | [ ] |  |
| [QRCode 二维码](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=147916-3568) | `147916:3568` | [ ] | [ ] | [ ] | [ ] | [ ] |  |
| [Rate 评分✅️](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=30938-112261) | `30938:112261` | [ ] | [ ] | [ ] | [ ] | [ ] |  |
| [Skeleton 骨架屏✅️](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=42210-300233) | `42210:300233` | [ ] | [ ] | [ ] | [ ] | [ ] |  |
| [Statistic 统计数值](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=91847-157166) | `91847:157166` | [ ] | [ ] | [ ] | [ ] | [ ] |  |
| [Table 表格✅️](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=46868-353120) | `46868:353120` | [ ] | [ ] | [ ] | [ ] | [ ] |  |
| [Tag 标签✅️](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=31256-112577) | `31256:112577` | [ ] | [ ] | [ ] | [ ] | [ ] |  |
| [Timeline 时间轴✅️](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=73586-226339) | `73586:226339` | [ ] | [ ] | [ ] | [ ] | [ ] |  |
| [Tooltip 文字提示✅️](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=44907-322227) | `44907:322227` | [ ] | [ ] | [ ] | [ ] | [ ] |  |
| [Tree 树结构✅️](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=49473-473352) | `49473:473352` | [ ] | [ ] | [ ] | [ ] | [ ] |  |

## 反馈与消息（7 项）

| 原稿标题 / Figma | Node ID | Figma | React | Vue | 视觉差异 | 交互 | 结论 / Reviewer / Evidence |
|---|---|---|---|---|---|---|---|
| [Alert 警告✅️](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=50063-541914) | `50063:541914` | [ ] | [ ] | [ ] | [ ] | [ ] |  |
| [Dialog 对话框✅️](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=41952-300048) | `41952:300048` | [ ] | [ ] | [ ] | [ ] | [ ] |  |
| [Drawer 抽屉✅️](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=45841-327431) | `45841:327431` | [ ] | [ ] | [ ] | [ ] | [ ] |  |
| [Loading 加载中✅️](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=45921-328218) | `45921:328218` | [ ] | [ ] | [ ] | [ ] | [ ] |  |
| [Message 全局提示✅️](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=46808-353123) | `46808:353123` | [ ] | [ ] | [ ] | [ ] | [ ] |  |
| [Notification 消息通知✅️](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=45829-327191) | `45829:327191` | [ ] | [ ] | [ ] | [ ] | [ ] |  |
| [Popconfirm 气泡确认框✅️](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=45434-322799) | `45434:322799` | [ ] | [ ] | [ ] | [ ] | [ ] |  |

## 布局、排版与交互示例（5 项）

| 原稿标题 / Figma | Node ID | Figma | React | Vue | 视觉差异 | 交互 | 结论 / Reviewer / Evidence |
|---|---|---|---|---|---|---|---|
| [Guide-demo 用户引导示例](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=134607-61250) | `134607:61250` | [ ] | [ ] | [ ] | [ ] | [ ] |  |
| [Layout-demo 布局示例](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=48218-528833) | `48218:528833` | [ ] | [ ] | [ ] | [ ] | [ ] |  |
| [Swiper-demo 轮播框示例](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=72265-226134) | `72265:226134` | [ ] | [ ] | [ ] | [ ] | [ ] |  |
| [Typography-demo 排版示例](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=110218-1251) | `110218:1251` | [ ] | [ ] | [ ] | [ ] | [ ] |  |
| [Watermark 水印示例](https://www.figma.com/design/hlkWHmQ40OZxxnxKEI1x3o/%E5%BA%94%E9%BE%99%E7%BB%84%E4%BB%B6_%E7%BB%88%E6%9E%81%E5%BD%A2%E6%80%81?node-id=74762-227462) | `74762:227462` | [ ] | [ ] | [ ] | [ ] | [ ] |  |

## 单项验收检查

**Figma：** 原始节点、父子层级、组件母版、变体、Auto Layout、约束、变量/样式绑定、隐藏/裁切和图片/矢量资源。

**React / Vue：** 共享 token 与组件映射；props/slots 只替换批准的业务插槽；布局、尺寸、字体、颜色、状态和键盘交互一致。

**视觉回归：** 同一 viewport 与 DPR，字体加载完成后截图；分别比较 Figma→React、Figma→Vue、React↔Vue；保存 diff 图及数值结果。

**交互：** 只测试原稿实际定义的状态和行为；不得自行补造未定义状态。检查 hover、active、focus、disabled、loading、empty、error、弹层、关闭、校验和键盘操作（仅在原稿存在时）。

**记录：** 每个 PASS 必须附源 node ID、源记录 SHA-256、Figma 版本、截图/录屏、浏览器与字体环境、reviewer 和日期。