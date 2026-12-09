# 技域 JIYU｜动态知识图谱工作台 V5.2.2

将书籍、报告、长文、网页原文和字幕等一手材料提纯为可验证、可录屏的离线动态知识图谱，并提供独立 GitHub Pages 交互工作台。

## 独立工作台
- GitHub Pages 入口：https://wakazhangjiahuang.github.io/jiyu-book-atlas/
- 工作台：https://wakazhangjiahuang.github.io/jiyu-book-atlas/workbench/
- 《原则》独立 HTML 样例：https://wakazhangjiahuang.github.io/jiyu-book-atlas/examples/principles-golden-sample.html
- 黄金样例：[打开《原则》独立 HTML 页面](https://wakazhangjiahuang.github.io/jiyu-book-atlas/examples/principles-golden-sample.html) · [查看 GitHub 源文件](https://github.com/wakazhangjiahuang/jiyu-book-atlas/blob/main/examples/principles-golden-sample.html)

工作台支持资产检索、分类/类型组合筛选、HTML 实时预览、JSON/源码查看、Atlas JSON 编辑、当前内容复制/下载、结构预检、导出 Skill 交接文件，以及导入 Skill 回传的 JSON 和 HTML。V5.2.2 增加独立的「《原则》样例」页面，在工作台内嵌入完整可运行 HTML，并提供独立打开入口。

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

注意：GitHub 仓库的 `blob` 文件页显示的是源码文本，不是 HTML 网页。请使用上面的 GitHub Pages 独立 HTML 链接或工作台「《原则》样例」标签查看渲染页面。

## 发布入口
- About → Website 应设置为：https://wakazhangjiahuang.github.io/jiyu-book-atlas/
- 工作台顶部提供「工作台首页」「《原则》HTML 样例」「GitHub 主库」三个直接入口。
- 《原则》另保留原中文文件名 examples/《原则》样例.html；公开访问优先使用 ASCII 路径，减少中文 URL 兼容问题。
- 首次启用 Pages 与 About Website 的操作见 [PAGES_SETUP.md](PAGES_SETUP.md)。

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
