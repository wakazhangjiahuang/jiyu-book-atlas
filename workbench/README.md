# JIYU V5.2.1 Workbench

- Search the checked-in asset registry.
- Preview HTML and inspect JSON / Markdown / Python sources.
- Edit atlas_data JSON and export a handoff file.
- Import Skill return files (atlas-result.json + compiled HTML).
- Run lightweight browser structural preflight.

GitHub Pages is static: local imports and drafts remain in the current browser. Formal compilation and four-gate QA stay with the repository Python scripts. Repository writes use the authenticated GitHub Connector, never a browser token.


## Golden sample
- The dedicated `《原则》样例` tab embeds `examples/《原则》样例.html` as a live HTML page.
- The sample is also available as a standalone Pages route: `../examples/%E3%80%8A%E5%8E%9F%E5%88%99%E3%80%8B%E6%A0%B7%E4%BE%8B.html`.
- Do not use GitHub `blob` URLs to preview HTML; those pages show source code.
