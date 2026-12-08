# 技域动态知识图谱工作台 V5.1｜工程基准

依据用户上传的《技域动态知识图谱工作台 V5.1 工程落地指导书》（2026-12-08，8 页）整理。本摘要用于仓库检索；原始指导书仍为一手基准。

## 1. 系统定位
将书籍 PDF、精读笔记、网页原文、字幕等一手材料，提纯为离线单文件动态知识图谱 HTML，适配书单口播录屏、知识分享与深度精读。

## 2. 双层混合渲染
- 上层：原生 DOM/CSS 弹性排印，承载标题、正文、卡片、徽章、步骤和来源注脚。
- 底层：1:1 Retina DPR Canvas，通过 ResizeObserver 锁定 devicePixelRatio，读取 DOM 卡片边缘坐标，绘制贝塞尔连线、鱼骨箭头、脉冲、雷达图和维恩图。
- 职责边界：DOM 负责文字与排版；Canvas 负责连线和图形动效。

## 3. 三层可视化解耦
1. 表达载体：单页信息图、知识卡片、单页总结图。
2. 知识组织方式：思维导图、鱼骨因果、泳道流程、系统闭环、金字塔论证。
3. 数据表现方式：评分矩阵、雷达、维恩、漏斗、桑基、四象限。

## 4. 12 种原生拓扑
| 知识关系 | diagram_type |
|---|---|
| 动态封面 | cover_poster |
| 全书脉络 | mindmap |
| 原因与根因演变 | fishbone |
| 多阶段操作流程 | swimlane |
| 评分与分歧裁决 | matrix_tree |
| 多维能力匹配 | radar_matrix |
| 概念交集与转化 | venn_funnel |
| 系统模型与反馈 | system_loop |
| 多工具流向 | sankey |
| 时间演变与计划 | roadmap |
| 分类与优先级 | quadrant |
| 核心观点与论证 | pyramid |

## 5. 黄金样例与来源边界
《原则》V5.1 确认版为视觉和交互黄金样例，共 10 页：P01 cover_poster、P02 mindmap、P03 fishbone、P04 swimlane、P05 matrix_tree、P06 radar_matrix、P07 venn_funnel、P08 system_loop、P09 sankey、P10 roadmap。
每页必须标注【原书】/【原件】、【叙事】、【AI】来源边界。不得将 AI 延伸内容伪装成原书事实。

## 6. 视觉与录屏
10 套色板 R01–R10、10 套字体 F01–F10；A4、16:9、9:16；284px 左侧控制台；纯净全屏录屏隐藏 UI。指导书记录的常规卡片最低对比度 12.49:1、高亮主文 11.39:1、副文 8.88:1，均超过 WCAG 2.1 AAA 的 7:1 阈值。

## 7. 编译与四道门禁
唯一正式编译器：scripts/compile_atlas.py；正式验证器：scripts/verify_atlas.py。
- Gate 1：Schema 契约与来源边界；
- Gate 2：10 套色板 WCAG AAA；
- Gate 3：零 CDN、双层引擎、纯净全屏、零截断、零路径泄露；
- Gate 4：Node.js vm.Script 语法校验。
仅四道门禁全部 PASS 才能正式交付。

## 8. V5.2 工作台交接边界
工作台负责检索、预览、JSON 编辑、结构预检、导出与导入；Skill 负责一手资料提纯、数据生成、正式编译和四道门禁；GitHub Connector 负责经用户授权的仓库读写。静态 Pages 不直接写 GitHub，不在浏览器保存 Token。
