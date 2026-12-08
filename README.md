# 技域动态知识图谱工作台 V5.1（Jiyu Book Atlas Workbench）

把任何书籍 PDF、精读笔记、行业报告或长文链接，提纯为**离线单文件交互式动态知识图谱 HTML**，专为**书单口播视频录屏、知识IP分享与深度精读展示**而设计。

## 在线演示（黄金样例）
仓库根目录 `index.html` 与 `examples/《原则》样例.html` 已预置经确认的《原则》V5.1 黄金样例，开启 GitHub Pages 后即可直接访问演示。

## 核心技术特性（Dual-Layer Hybrid Engine V5.1）
- **双层混合渲染引擎**：底层 `1:1 Retina DPR` 像素锁定 Canvas 负责贝塞尔连线、流光脉冲、1:1 雷达图与三元维恩图；上层原生 DOM/CSS 弹性网格负责高精文字排版，根治纯 Canvas 的糊屏、省略号截断与连线穿字问题。
- **12 种内置图表拓扑**：`cover_poster`、`mindmap`、`fishbone`、`swimlane`、`matrix_tree`、`radar_matrix`、`venn_funnel`、`system_loop`、`sankey`、`roadmap`、`quadrant`、`pyramid`。
- **10 套静心书单色板（WCAG AAA）× 10 套手写/书宋字体**：全量色板通过 WCAG 2.1 AAA 对比度校验（主卡对比度 ≥ 11.39:1）。
- **为口播录屏而生的苹果极简交互**：`284px` 左侧控制台收拢所有操作；一键进入**纯净全屏录屏**后自动隐藏全部 UI 控件；支持 `A4 竖版 / 16:9 横屏 / 9:16 竖屏` 实时切换、翻书自动播放与自定义停留时长。
- **零外部 CDN · 四道确定性门禁**：单文件离线双击即开，配套 `scripts/verify_atlas.py` 自动验证 Schema、对比度、架构合规与 JS 运行时语法。

## 快速开始（30 秒本地编译）
```bash
# 1. 编译《原则》样例 JSON 为离线单文件 HTML
python3 scripts/compile_atlas.py   --data examples/principles_data.json   --out dist/principles_atlas.html

# 2. 运行四道确定性门禁质检
python3 scripts/verify_atlas.py   --html dist/principles_atlas.html   --data examples/principles_data.json
```

## 仓库目录结构
```text
jiyu-book-atlas-workbench-v5/
├── index.html                        # GitHub Pages 入口（《原则》V5.1 确认版）
├── START_PROMPT.txt                  # 精简实战启动词（可直接粘贴至 Gemini / GPT）
├── README.md                         # 项目文档
├── .github/workflows/pages.yml       # GitHub Pages 自动部署工作流
├── templates/
│   └── jiyu_book_atlas_v5.html       # V5.1 双层混合渲染引擎参数化模板
├── schemas/
│   └── atlas_data.schema.json        # 强契约 JSON Schema（12 图型拓扑）
├── scripts/
│   ├── compile_atlas.py              # 单源确定性编译器
│   └── verify_atlas.py               # 四道门禁自动质检脚本
├── references/
│   └── chart_style_taxonomy.md       # 8大类·12核心模板知识可视化路由指南
└── examples/
    ├── 《原则》样例.html               # 确认版黄金样例（离线单文件）
    └── principles_data.json          # 《原则》结构化 JSON 内核
```

## GitHub Pages 一键部署
1. 将本仓库推送到 GitHub（如 `jiyu-book-atlas-workbench`）。
2. 进入仓库 **Settings → Pages → Build and deployment**，Source 选择 **GitHub Actions**。
3. 推送到 `main` 分支后，`.github/workflows/pages.yml` 自动发布，访问 `https://<你的用户名>.github.io/<仓库名>/` 即可演示或录屏。
