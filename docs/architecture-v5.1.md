# 技域动态知识图谱工作台 V5.1｜工程链路图

依据用户上传的 V5.1 工程架构图整理。图中为工程模块关系，不代表运行时性能数据。

```mermaid
flowchart LR
  subgraph S1["阶段 01 · 一手原件接入与边界锁定"]
    A1["PDF / 精读笔记 / 网页原文 / 字幕"] --> A2["缺失即 BLOCKED"] --> A3["原书/原件 · 叙事 · AI"] --> A4["封面视觉锚定"]
  end
  subgraph S2["阶段 02 · 知识提纯与 3 层图型路由"]
    B1["8 大类 · 12 核心模板"] --> B2["表达载体"] --> B3["知识组织方式"] --> B4["数据表现方式"] --> B5["JSON Schema"]
  end
  subgraph S3["阶段 03 · 双层混合渲染"]
    C1["确定性编译器"] --> C2["DOM/CSS 排版"]
    C1 --> C3["1:1 Retina Canvas"]
    C2 --> C4["10 色板 × 10 字体 × 3 画幅"]
    C3 --> C4
  end
  subgraph S4["阶段 04 · 四道确定性门禁"]
    D1["Schema/来源"] --> D2["WCAG AAA"] --> D3["双层引擎/全屏"] --> D4["Node.js 语法"]
  end
  subgraph S5["阶段 05 · 三端同步交付"]
    E1["离线 HTML"] 
    E2["GitHub Pages 工作台"]
    E3["GPT / Projects Skill"]
    E4["Gemini Skill"]
  end
  S1 --> S2 --> S3 --> S4 --> S5
```

## V5.2 双向交接

```mermaid
flowchart LR
  W["GitHub Pages 工作台"] --> H["atlas-handoff.json"] --> K["jiyu-book-atlas Skill"]
  K --> P["compile_atlas.py"] --> Q["verify_atlas.py · Gate 1–4"]
  Q --> R["atlas-result.json + 离线 HTML"] --> W
  K --> G["已授权 GitHub Connector"] --> GH["GitHub 主库"]
  GH --> W
```
