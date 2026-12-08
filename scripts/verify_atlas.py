#!/usr/bin/env python3
"""
4-Gate Deterministic Verifier for Jiyu Book Atlas Workbench V5.1.
Usage:
  python3 scripts/verify_atlas.py --html output/book_atlas.html [--data examples/principles_data.json]
"""

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

try:
    import jsonschema
except ImportError:
    jsonschema = None


def hex_to_rgb(h: str):
    h = h.lstrip("#")
    return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))


def rel_luminance(rgb):
    def chan(c):
        s = c / 255.0
        return s / 12.92 if s <= 0.03928 else ((s + 0.055) / 1.055) ** 2.4
    r, g, b = rgb
    return 0.2126 * chan(r) + 0.7152 * chan(g) + 0.0722 * chan(b)


def contrast_ratio(hex1: str, hex2: str) -> float:
    l1 = rel_luminance(hex_to_rgb(hex1))
    l2 = rel_luminance(hex_to_rgb(hex2))
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def main() -> int:
    parser = argparse.ArgumentParser(description="Run 4-Gate QA verification on compiled V5.1 HTML.")
    parser.add_argument("--html", required=True, help="Compiled HTML file path")
    parser.add_argument("--data", default="", help="Optional source JSON data file path")
    parser.add_argument("--schema", default="", help="Optional JSON schema path")
    args = parser.parse_args()

    repo_root = Path(__file__).resolve().parent.parent
    html_path = Path(args.html)
    if not html_path.exists():
        print(f"[FAIL] HTML file not found: {html_path}")
        return 1

    html = html_path.read_text(encoding="utf-8")
    all_pass = True

    # ---------------- GATE 1: Schema & Source/AI Boundary ----------------
    g1_issues = []
    if args.data:
        data_path = Path(args.data)
        schema_path = Path(args.schema) if args.schema else (repo_root / "schemas/atlas_data.schema.json")
        data = json.loads(data_path.read_text(encoding="utf-8"))
        if schema_path.exists() and jsonschema is not None:
            schema = json.loads(schema_path.read_text(encoding="utf-8"))
            try:
                jsonschema.validate(instance=data, schema=schema)
            except Exception as e:
                g1_issues.append(f"Schema error: {e}")
        pages = data.get("pages", [])
    else:
        m_pages = re.search(r"const PAGES = (\[.*?\]);", html)
        m_atlas = re.search(r"const ATLAS_DATA = (\{.*?\});", html)
        if m_atlas:
            pages = json.loads(m_atlas.group(1)).get("pages", [])
        elif m_pages:
            pages = json.loads(m_pages.group(1))
        else:
            pages = []
            g1_issues.append("Cannot locate PAGES or ATLAS_DATA in HTML")

    boundary_hits = sum(
        1 for p in pages
        if any(tag in (p.get("footerRight") or "") for tag in ("【原书】", "【原件】", "【叙事】", "【AI】", "【引用】"))
    )
    if len(pages) < 4:
        g1_issues.append(f"Too few pages: {len(pages)}")
    if pages and boundary_hits < len(pages):
        g1_issues.append(f"Source boundary tags missing on {len(pages) - boundary_hits} page(s)")

    if g1_issues:
        all_pass = False
        print(f"[Gate 1] FAIL | {'; '.join(g1_issues)}")
    else:
        print(f"[Gate 1] PASS | Pages={len(pages)}, Source/AI boundary tags={boundary_hits}/{len(pages)}")

    # ---------------- GATE 2: WCAG 2.1 AAA Contrast Audit ----------------
    m_themes = re.search(r"const THEMES = (\[.*?\]);", html)
    if not m_themes:
        all_pass = False
        print("[Gate 2] FAIL | THEMES array not found")
    else:
        themes = json.loads(m_themes.group(1))
        min_card, min_act, min_sub = 99.0, 99.0, 99.0
        fails = []
        for t in themes:
            cr_card = contrast_ratio(t["ink"], t["card"])
            cr_act = contrast_ratio(t["activeFg"], t["activeBg"])
            cr_sub = contrast_ratio(t["activeSub"], t["activeBg"])
            min_card = min(min_card, cr_card)
            min_act = min(min_act, cr_act)
            min_sub = min(min_sub, cr_sub)
            if cr_card < 7.0 or cr_act < 7.0 or cr_sub < 7.0:
                fails.append(f"{t['id']}({cr_card:.2f}/{cr_act:.2f}/{cr_sub:.2f})")
        if fails or len(themes) < 10:
            all_pass = False
            print(f"[Gate 2] FAIL | Themes={len(themes)}, Failures={fails}")
        else:
            print(f"[Gate 2] PASS | All {len(themes)} palettes WCAG AAA (min card={min_card:.2f}:1, active={min_act:.2f}:1, sub={min_sub:.2f}:1)")

    # ---------------- GATE 3: Dual-Layer Engine, Zero-CDN, Pure-FS, Zero-Leak ----------------
    g3_issues = []
    if re.search(r"<(script|link)[^>]+https?://", html, re.I):
        g3_issues.append("External CDN script/link detected")
    if "devicePixelRatio" not in html or "getBoundingClientRect" not in html:
        g3_issues.append("Missing Dual-Layer DPR/DOM-anchor engine primitives")
    if "body.is-fs .sidebar" not in html:
        g3_issues.append("Missing Pure Fullscreen sidebar-hide CSS rule")
    if "/working_dir/" in html or "artifacts/file_generation" in html:
        g3_issues.append("Internal sandbox path leaked into HTML")
    if "…" in html and re.search(r"<div class=\"n-(?:title|desc)\">[^<]*…\s*</div>", html):
        g3_issues.append("Truncated ellipsis detected inside diagram card")

    if g3_issues:
        all_pass = False
        print(f"[Gate 3] FAIL | {'; '.join(g3_issues)}")
    else:
        print("[Gate 3] PASS | Zero-CDN, Dual-Layer DPR+DOM-anchor, Pure-FS, Zero-Truncation, Zero-Path-Leak")

    # ---------------- GATE 4: Node.js Runtime Syntax & Data Integrity ----------------
    m_script = re.search(r"<script>([\s\S]*?)</script>", html)
    if not m_script:
        all_pass = False
        print("[Gate 4] FAIL | Missing <script> block")
    else:
        js_code = m_script.group(1)
        node_check = (
            "const fs = require('fs'); const vm = require('vm');"
            "const code = fs.readFileSync(0, 'utf8');"
            "new vm.Script(code);"
            "console.log('SYNTAX_OK');"
        )
        res = subprocess.run(["node", "-e", node_check], input=js_code, capture_output=True, text=True)
        if res.returncode != 0 or "SYNTAX_OK" not in res.stdout:
            all_pass = False
            print(f"[Gate 4] FAIL | Node.js syntax check failed: {res.stderr.strip()[:200]}")
        else:
            print(f"[Gate 4] PASS | Node.js vm.Script syntax verified ({len(js_code):,} chars JS)")

    print("=" * 64)
    print("OVERALL VERIFICATION:", "ALL 4 GATES PASSED" if all_pass else "FAILED")
    return 0 if all_pass else 1


if __name__ == "__main__":
    raise SystemExit(main())
