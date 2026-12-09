# GitHub Pages first-time setup · JIYU V5.2.2

The repository source and Actions build can be ready while the public Pages site is still disabled. A successful artifact upload is not a published website.

## One-time repository-owner actions

1. Open **Settings → Pages**:
   https://github.com/wakazhangjiahuang/jiyu-book-atlas/settings/pages
2. Under **Build and deployment**, set **Source** to **GitHub Actions**, then save.
3. Open the repository's **About** gear / Edit repository details:
   https://github.com/wakazhangjiahuang/jiyu-book-atlas
4. Set **Website** to:
   https://wakazhangjiahuang.github.io/jiyu-book-atlas/
   Save changes. This is repository metadata; editing README does not populate the About Website field.
5. Open **Actions**, select the latest **Deploy JIYU Book Atlas Workbench** run, and choose **Re-run all jobs** if it has already failed.

## Public routes to verify after a successful deployment

- Landing page: https://wakazhangjiahuang.github.io/jiyu-book-atlas/
- Interactive workbench: https://wakazhangjiahuang.github.io/jiyu-book-atlas/workbench/
- Standalone golden HTML: https://wakazhangjiahuang.github.io/jiyu-book-atlas/examples/principles-golden-sample.html

## Acceptance

A deployment is not complete until all three URLs open in a signed-out browser, the workbench can fetch `registry.json`, the Principles iframe renders, and the About Website field points to the landing page.

The repository preserves the original Chinese filename `examples/《原则》样例.html`. The public link uses the ASCII-safe alias to avoid URL encoding inconsistencies.
