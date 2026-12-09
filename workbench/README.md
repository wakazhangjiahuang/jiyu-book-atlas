# JIYU V5.2.2 Workbench

- Search the checked-in asset registry.
- Preview HTML and inspect JSON / Markdown / Python sources.
- Edit atlas_data JSON and export a handoff file.
- Import Skill return files (atlas-result.json + compiled HTML).
- Run lightweight browser structural preflight.

GitHub Pages is static: local imports and drafts remain in the current browser. Formal compilation and four-gate QA stay with the repository Python scripts. Repository writes use the authenticated GitHub Connector, never a browser token.


## Golden sample
- The dedicated `《原则》样例` tab embeds `examples/principles-golden-sample.html` as a live HTML page.
- Rendered standalone Pages sample: [open《原则》HTML](https://wakazhangjiahuang.github.io/jiyu-book-atlas/examples/principles-golden-sample.html). Source file: [GitHub blob](https://github.com/wakazhangjiahuang/jiyu-book-atlas/blob/main/examples/principles-golden-sample.html).
- Do not use GitHub `blob` URLs to preview HTML; those pages show source code.


## Public navigation and asset capabilities
- The workbench header links directly to the root landing page, the standalone Principles HTML, and the GitHub repository.
- Asset search supports keyword, category, and type filters. Asset details provide current-content copy/download actions. Asset detail exposes stable ID, implementation/preview/test status, a Pages preview link, and the GitHub source link.
- The standalone Principles page uses the ASCII-safe route `../examples/principles-golden-sample.html`; the original Chinese filename remains in the repository for backward compatibility.
- Only actions backed by a real file or current asset capability should be shown. HTML uses a live iframe preview; JSON uses the structured editor; source files are shown as text/source, not falsely marked as rendered previews.
