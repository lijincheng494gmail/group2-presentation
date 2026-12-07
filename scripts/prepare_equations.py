"""Turn new display-math blocks into local SVG references, keeping editable TeX.

Run from any directory: python scripts/prepare_equations.py [3 ... 14]
Then run node scripts/render_equations.mjs. Slide 02 is intentionally excluded.
Existing image references and equation catalogs are preserved.
"""
from __future__ import annotations
import hashlib
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
DISPLAY = re.compile(r"\$\$\s*([\s\S]*?)\s*\$\$")


def prepare(slide: int) -> int:
    folder = ROOT / f"Detailed Explanation for Slide {slide:02d}"
    equations = folder / "equations"
    equations.mkdir(exist_ok=True)
    catalog = equations / "source.json"
    data = json.loads(catalog.read_text()) if catalog.exists() else {
        "slide": slide,
        "format": "LaTeX display mathematics; original model variables and time",
        "equations": [],
    }
    by_latex = {entry["latex"].strip(): entry for entry in data["equations"]}
    filenames = {entry["file"] for entry in data["equations"]}
    count = 0

    for language in ("README.md", "README_EN.md"):
        path = folder / language
        original = path.read_text()

        def replace(match: re.Match[str]) -> str:
            nonlocal count
            latex = match.group(1).strip()
            if not latex:
                raise ValueError(f"Empty equation in {path}")
            entry = by_latex.get(latex)
            if entry is None:
                filename = "math-" + hashlib.sha256(latex.encode()).hexdigest()[:12] + ".svg"
                if filename in filenames:
                    raise ValueError(f"Equation filename collision: {filename}")
                entry = {"file": filename, "latex": latex}
                data["equations"].append(entry)
                by_latex[latex] = entry
                filenames.add(filename)
            # Keep full accessible TeX with the catalog and inside the SVG title.
            # A short alt text avoids malformed Markdown from matrix row options.
            label = "数学公式" if language == "README.md" else "Mathematical formula"
            count += 1
            return f"![{label}](equations/{entry['file']})"

        updated = DISPLAY.sub(replace, original)
        if updated != original:
            path.write_text(updated)
    catalog.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    return count


if __name__ == "__main__":
    slides = [int(x) for x in sys.argv[1:]] or list(range(3, 15))
    if any(x < 3 or x > 14 for x in slides):
        raise SystemExit("Only slides 3–14 may be prepared.")
    for number in slides:
        print(f"Slide {number:02d}: {prepare(number)} display blocks prepared")
