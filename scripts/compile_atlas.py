#!/usr/bin/env python3
"""
Deterministic Compiler for Jiyu Book Atlas Workbench V5.1.
Usage:
  python3 scripts/compile_atlas.py --data examples/principles_data.json \
      --out output/book_atlas.html [--cover cover.jpg] [--template templates/jiyu_book_atlas_v5.html]
"""

import argparse
import base64
import io
import json
import sys
from pathlib import Path

try:
    import jsonschema
except ImportError:
    jsonschema = None

try:
    from PIL import Image
except ImportError:
    Image = None


def encode_cover_image(cover_path: Path) -> str:
    if not cover_path or not cover_path.exists():
        return ""
    if Image is not None:
        with Image.open(cover_path) as im:
            im = im.convert("RGB")
            im.thumbnail((1200, 1600))
            buf = io.BytesIO()
            im.save(buf, format="JPEG", quality=82, optimize=True)
            b64 = base64.b64encode(buf.getvalue()).decode("ascii")
            return f"data:image/jpeg;base64,{b64}"
    raw = cover_path.read_bytes()
    ext = cover_path.suffix.lower().lstrip(".") or "jpeg"
    if ext == "jpg":
        ext = "jpeg"
    return f"data:image/{ext};base64,{base64.b64encode(raw).decode('ascii')}"


def main() -> int:
    parser = argparse.ArgumentParser(description="Compile Jiyu Book Atlas V5.1 offline HTML.")
    parser.add_argument("--data", required=True, help="Path to atlas JSON data file")
    parser.add_argument("--out", required=True, help="Output HTML file path")
    parser.add_argument("--cover", default="", help="Optional cover reference image path")
    parser.add_argument("--template", default="", help="Optional template HTML path")
    parser.add_argument("--schema", default="", help="Optional JSON schema path")
    args = parser.parse_args()

    repo_root = Path(__file__).resolve().parent.parent
    data_path = Path(args.data)
    out_path = Path(args.out)
    tpl_path = Path(args.template) if args.template else (repo_root / "templates/jiyu_book_atlas_v5.html")
    schema_path = Path(args.schema) if args.schema else (repo_root / "schemas/atlas_data.schema.json")

    if not data_path.exists():
        print(f"[ERROR] Data file not found: {data_path}", file=sys.stderr)
        return 1
    if not tpl_path.exists():
        print(f"[ERROR] Template file not found: {tpl_path}", file=sys.stderr)
        return 1

    data = json.loads(data_path.read_text(encoding="utf-8"))

    if schema_path.exists() and jsonschema is not None:
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
        jsonschema.validate(instance=data, schema=schema)
        print("[OK] Schema validation passed.")
    else:
        assert "meta" in data and "pages" in data and len(data["pages"]) >= 4, "Invalid data structure"
        print("[OK] Basic structural check passed.")

    cover_b64 = encode_cover_image(Path(args.cover)) if args.cover else ""
    tpl = tpl_path.read_text(encoding="utf-8")

    doc_title = data.get("meta", {}).get("doc_title") or data.get("meta", {}).get("book_title", "技域动态知识图谱")
    safe_json = json.dumps(data, ensure_ascii=False).replace("</script>", "<\\/script>")

    compiled = (
        tpl.replace("__ATLAS_DOC_TITLE__", doc_title)
           .replace("__ATLAS_DATA_JSON__", safe_json)
           .replace("__COVER_IMAGE_B64__", cover_b64)
    )

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(compiled, encoding="utf-8")
    print(f"[OK] Compiled offline HTML: {out_path} ({len(compiled.encode('utf-8')):,} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
