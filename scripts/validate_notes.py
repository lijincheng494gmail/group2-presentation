"""Structural checks for the bilingual GitHub explanations, Slides 03–14.

This validates deliverable integrity, not the truth of a mathematical theorem.
Run the model-specific verification scripts for the identities they test.
"""
from __future__ import annotations
from html import unescape
from pathlib import Path
import json
import re
import sys
from urllib.parse import unquote, urlsplit
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
errors: list[str] = []
pages: list[dict] = []


def fail(path: Path, message: str) -> None:
    errors.append(f"{path.relative_to(ROOT)}: {message}")


def check_link(path: Path, target: str) -> None:
    target = unescape(target.strip().strip('<>'))
    parsed = urlsplit(target)
    if parsed.scheme or parsed.netloc or not parsed.path:
        return
    dest = (path.parent / unquote(parsed.path)).resolve()
    if not dest.exists():
        fail(path, f"missing local target {target}")


def check_page(path: Path, slide: int | None = None) -> None:
    if not path.exists():
        fail(path, "page does not exist")
        return
    text = path.read_text()
    if any(ord(ch) < 32 and ch not in '\n\t\r' for ch in text):
        fail(path, "unexpected control character in page text")
    for target in re.findall(r'\]\(([^\n]+?)\)', text):
        # The project's relative targets do not contain parenthesised titles.
        check_link(path, target)
    for target in re.findall(r'(?:src|href)=["\x27]([^"\x27]+)["\x27]', text):
        check_link(path, target)
    opened = len(re.findall(r'<details(?:\s[^>]*)?>', text, re.I))
    closed = len(re.findall(r'</details>', text, re.I))
    summaries = len(re.findall(r'<summary(?:\s[^>]*)?>', text, re.I))
    if opened != closed or opened != summaries:
        fail(path, f"unbalanced details: {opened} opens / {closed} closes / {summaries} summaries")
    if slide is None:
        return
    if re.search(r'待补充|暂未完成|TODO|TBD|Coming soon|To be added', text, re.I):
        fail(path, "unfinished placeholder")
    if '$$' in text:
        fail(path, "display equation has not been converted to an SVG")
    headings = re.findall(r'^##\s+(0[123])\b.*', text, re.M)
    if headings != ['01', '02', '03']:
        fail(path, f"expected the three sections 01/02/03, found {headings}")
    if not re.search(r'Literature We Reviewed|我们调研的文献', text):
        fail(path, "literature column is missing")
    if 'references/report-v9/' not in text:
        fail(path, "original report correspondence is missing")
    if opened == 0:
        fail(path, "no mathematical details")
    pair = 'README.md' if path.name == 'README_EN.md' else 'README_EN.md'
    if f']({pair})' not in text:
        fail(path, "language switch is missing")
    pages.append({'slide': slide, 'language': 'en' if path.name.endswith('_EN.md') else 'zh',
                  'details': opened, 'characters': len(text),
                  'equation_references': len(re.findall(r'\]\(equations/', text))})


def check_catalog(folder: Path) -> int:
    catalog = folder / 'equations' / 'source.json'
    if not catalog.exists():
        fail(folder, "missing editable equation catalog")
        return 0
    data = json.loads(catalog.read_text())
    seen = set()
    for eq in data['equations']:
        if eq['file'] in seen:
            fail(catalog, f"duplicate equation filename {eq['file']}")
        seen.add(eq['file'])
        image = catalog.parent / eq['file']
        if not image.exists():
            fail(catalog, f"missing rendered formula {eq['file']}")
            continue
        try:
            svg = ET.parse(image).getroot()
            if not svg.tag.endswith('svg'):
                fail(image, 'not an SVG')
            if 'data-mml-node="merror"' in image.read_text():
                fail(image, 'MathJax error')
            if float(svg.attrib.get('width', '0').removesuffix('px')) <= 0:
                fail(image, 'invalid width')
        except (ET.ParseError, ValueError) as error:
            fail(image, str(error))
        if not eq.get('latex', '').strip():
            fail(catalog, f"empty source for {eq['file']}")
        if any(ord(ch) < 32 and ch not in '\n\t\r' for ch in eq.get('latex', '')):
            fail(catalog, f"invalid control character in {eq['file']}")
    return len(seen)


if __name__ == '__main__':
    total = 0
    for slide in range(3, 15):
        folder = ROOT / f'Detailed Explanation for Slide {slide:02d}'
        for name in ('README.md', 'README_EN.md'):
            check_page(folder / name, slide)
        total += check_catalog(folder)
    for relative in ('README.md', 'README_EN.md', 'scripts/README.md',
                     'references/README.md', 'references/report-v9/README.md'):
        check_page(ROOT / relative)
    by_slide = {slide: [p for p in pages if p['slide'] == slide] for slide in range(3, 15)}
    for slide, pair in by_slide.items():
        if len(pair) == 2 and pair[0]['details'] != pair[1]['details']:
            fail(ROOT / f'Detailed Explanation for Slide {slide:02d}',
                 'different expandable-section counts in the two languages')
    for error in errors:
        print('ERROR:', error)
    print(json.dumps({'pages': len(pages), 'catalog_equations': total,
                      'expandable_sections': sum(p['details'] for p in pages),
                      'errors': len(errors), 'per_page': pages}, ensure_ascii=False, indent=2))
    sys.exit(bool(errors))
