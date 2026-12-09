# 技域 JIYU｜动态知识图谱工作台 V5.2

将书籍、报告、长文、网页原文和字幕等一手材料提纯为可验证、可录屏的离线动态知识图谱，并提供独立 GitHub Pages 交互工作台。

## 独立工作台
- GitHub Pages 入口：https://wakazhangjiahuang.github.io/jiyu-book-atlas/
- 工作台：/workbench/
- 黄金样例：[examples/《原则》样例.html](examples/《原则》样例.html)

工作台支持资产检索、HTML 预览、JSON/源码查看、Atlas JSON 编辑、结构预检、导出 Skill 交接文件，以及导入 Skill 回传的 JSON 和 HTML。

## V5.1 工程基准
- 上层 DOM/CSS 负责文字、卡片、步骤和来源注脚；底层 1:1 Retina DPR Canvas 负责连线和图形动效。
- 12 种拓扑：cover_poster、mindmap、fishbone、swimlane、matrix_tree、radar_matrix、venn_funnel、system_loop、sankey、roadmap、quadrant、pyramid。
- 10 套色板、10 套字体；A4 / 16:9 / 9:16；纯净全屏录屏。
- 四道正式门禁：Schema/来源边界、WCAG AAA、双层引擎合规、Node.js 语法。

## 双向交接
1. 工作台导出 atlas-handoff.json（artifact_type=jiyu-book-atlas-handoff，数据位于 atlas_data）。
2. Skill 回到一手原件核验数据，调用 scripts/compile_atlas.py 编译。
3. Skill 调用 scripts/verify_atlas.py，Gate 1–4 全部 PASS 才能交付。
4. Skill 回传 atlas-result.json（含最终 atlas_data 和门禁回执）及独立 HTML。
5. 工作台可重新导入两份文件，进入本地资产库。

GitHub Pages 是静态托管：浏览器本地草稿和导入资产不会自动写回仓库。需要持久化时，由已授权的 GitHub Connector 执行仓库同步；不得在前端保存 GitHub Token。

## 本地验收
```bash
python3 -m pip install jsonschema
python3 scripts/verify_atlas.py --html "examples/《原则》样例.html" --data examples/principles_data.json --schema schemas/atlas_data.schema.json
node scripts/build-registry.mjs
node scripts/verify-workbench.mjs
```

## GitHub Pages 首次启用（一次性人工设置）
当前 GitHub Actions 工作流负责构建、验收和部署，不尝试自动创建 Pages 站点。原因是 GitHub Actions 的内置令牌无法代替仓库管理员完成首次 Pages 站点创建。

首次发布前，仓库管理员需要打开 Settings → Pages → Build and deployment，将 Source 设为 **GitHub Actions**。保存后，在 Actions 中运行 **Deploy JIYU Book Atlas Workbench**，或向 main 推送新提交。后续部署由工作流自动完成。
