---
name: jiyu-book-atlas
description: Use when the user wants to turn first-hand books, reports, long-form articles, web originals, transcripts, or reading notes into a source-traceable dynamic knowledge graph, compile an offline HTML atlas, use the JIYU GitHub Pages workbench, or sync validated assets to the jiyu-book-atlas repository.
---

# 技域 JIYU · 动态知识图谱工作台 V5.2.2

## Canonical project
- Repository: https://github.com/wakazhangjiahuang/jiyu-book-atlas
- Owner/repo: wakazhangjiahuang/jiyu-book-atlas
- Default branch: main
- Pages entry: https://wakazhangjiahuang.github.io/jiyu-book-atlas/
- Workbench: /workbench/

Before repository operations, inspect repository metadata, default branch, latest commit/tree and exact target paths with the authenticated GitHub Connector. Current repository files outrank packaged fallback references. Never ask for or embed a Personal Access Token.

## Source discipline
1. Use user-provided or explicitly authorized first-hand material as the factual basis.
2. If complete source pages, transcript or original files are missing, return BLOCKED and identify what is missing.
3. Distinguish 【原书】/【原件】, 【叙事】 and 【AI】. Never invent page numbers, quotes, statistics or source references.

## V5.1 architecture
- DOM/CSS handles all text, cards, steps and source notes.
- 1:1 Retina DPR Canvas handles connector paths, arrows, pulses, radar and Venn graphics.
- Preserve the three-layer separation: expression carrier, knowledge organization, data display.
- Route each page by knowledge relationship. Supported diagram_type: cover_poster, mindmap, fishbone, swimlane, matrix_tree, radar_matrix, venn_funnel, system_loop, sankey, roadmap, quadrant, pyramid.

## Public workbench and asset library
- Root Pages entry: `https://wakazhangjiahuang.github.io/jiyu-book-atlas/`.
- Workbench: `https://wakazhangjiahuang.github.io/jiyu-book-atlas/workbench/`.
- Golden sample: `https://wakazhangjiahuang.github.io/jiyu-book-atlas/examples/principles-golden-sample.html`.
- Before reporting the site as live, inspect the latest successful deployment and verify `has_pages=true`; README links alone do not prove deployment. Keep the root homepage, workbench header links, and repository About → Website aligned.

## Workbench handoff
Workbench exports atlas-handoff.json:
- artifact_type=jiyu-book-atlas-handoff
- direction=workbench_to_skill
- atlas_data is an editable draft, not a source of truth.

Return two separate files:
1. atlas-result.json with schema_version=1.0, artifact_type=jiyu-book-atlas-result, direction=skill_to_workbench, source_handoff_id, project, final atlas_data, compiled_html filename/SHA-256/bytes, and qa.gates evidence for Gate 1–4.
2. The compiled offline HTML.

## Execution
1. Inspect first-hand source completeness.
2. Present the core thesis, page-by-page topology routing and source-boundary plan.
3. Read the current GitHub Schema, taxonomy, template, compiler and verifier.
4. Generate 4–16 pages; each page has required fields, source boundary and 2–5 steps.
5. Run scripts/compile_atlas.py. Never bypass it with hand-authored final HTML.
6. Run scripts/verify_atlas.py. Gate 1 checks Schema/source tags; Gate 2 WCAG AAA; Gate 3 dual-layer/zero CDN/fullscreen/truncation/path leakage; Gate 4 Node.js vm.Script.
7. Deliver HTML, final JSON, atlas-result.json and full logs. Never claim PASS without real output.

## GitHub sync
Only write when the user explicitly requests synchronization. Inspect branch/head/tree first, preserve the golden sample and valid assets, make auditable commits, then read back changed paths. If the Connector or permission is unavailable, report BLOCKED. Do not store tokens in browser code or prompts.
