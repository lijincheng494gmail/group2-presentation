"""Render paired literature/model derivations for GitHub's raw HTML tables.

All mathematics is a local SVG; editable TeX lives in each equation catalog.
This avoids relying on Markdown or GitHub math parsing inside a raw HTML td.
"""
from __future__ import annotations
import hashlib
import html
import json
from pathlib import Path
import re
from markdown_it import MarkdownIt
from lxml import html as LH

ROOT = Path(__file__).resolve().parents[1]
MD = MarkdownIt('commonmark', {'html': True}).enable('table')


def folder_for(slide: int) -> Path:
    return ROOT / f'Detailed Explanation for Slide {slide:02d}'


def equation(latex: str, folder: str | Path, display: bool = True) -> str:
    folder = Path(folder)
    latex = html.unescape(latex).strip()
    catalog = folder / 'equations' / 'source.json'
    data = json.loads(catalog.read_text()) if catalog.exists() else {'equations': []}
    entry = next((e for e in data['equations'] if e['latex'].strip() == latex and e.get('display', True) == display), None)
    if entry is None:
        prefix = 'math-' if display else 'inline-'
        entry = {'file': prefix + hashlib.sha256(latex.encode()).hexdigest()[:12] + '.svg', 'latex': latex}
        if not display:
            entry['display'] = False
        data['equations'].append(entry)
        catalog.parent.mkdir(exist_ok=True, parents=True)
        catalog.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')
    align = '' if display else ' align="middle"'
    return f'<img src="equations/{entry["file"]}" alt="{html.escape(latex, quote=True)}"{align} />'


def render_markdown(text: str, folder: str | Path) -> str:
    """Accept ordinary Markdown with $inline$, $`inline`$, and $$display$$."""
    saved: list[str] = []
    def hold(latex: str, display: bool) -> str:
        saved.append(equation(latex, folder, display))
        return f'MATHPLACEHOLDER{len(saved)-1}END'
    text = re.sub(r'\$\$\s*([\s\S]*?)\s*\$\$', lambda m: hold(m[1], True), text)
    text = re.sub(r'\$`([^`\n]+)`\$', lambda m: hold(m[1], False), text)
    text = re.sub(r'(?<!\\)\$([^$\n]+?)(?<!\\)\$', lambda m: hold(m[1], False), text)
    rendered = MD.render(text)
    for i, value in enumerate(saved):
        rendered = rendered.replace(f'MATHPLACEHOLDER{i}END', value)
    return rendered


def repair_existing_html(text: str, folder: str | Path) -> str:
    """Fix prior Markdown-in-HTML image failures and literal inline TeX."""
    text = re.sub(r'!\[[^\n]*?\]\((equations/[^\s)]+\.svg)\)',
                  lambda m: f'<img src="{m[1]}" alt="Mathematical formula" />', text)
    def fix_code(match: re.Match) -> str:
        code = html.unescape(match[1])
        is_math = bool(re.search(r'\\[A-Za-z]|[=^<>]|_[A-Za-z0-9{]|^[A-Za-z](?:[0-9]|\([^\n]*\))?$', code))
        if not is_math or re.search(r'\.py\b|\.json\b|\.svg\b|https?://|solve_ivp|brentq|DOP853|Radau|np\.', code):
            return match[0]
        return equation(code, folder, False)
    text = re.sub(r'<code>(.*?)</code>', fix_code, text, flags=re.S)
    text = re.sub(r'\$`([^`\n]+)`\$', lambda m: equation(m[1], folder, False), text)
    return text


def extract_right_html(section: str) -> str:
    """Keep each right cell, including all nested details, without duplication."""
    doc = LH.fragment_fromstring(section, create_parent='div')
    out = []
    for table in doc.xpath('.//table[not(ancestor::table)]'):
        rows = table.xpath('./tbody/tr|./tr')
        for row in rows:
            cells = row.xpath('./td')
            if len(cells) == 2:
                cell = cells[1]
                if cell.text:
                    out.append(html.escape(cell.text))
                out.extend(LH.tostring(child, encoding='unicode', method='html') for child in cell)
    if not out:
        raise ValueError('No right-hand content in comparison section')
    return '\n'.join(out)


def comparison(left_md: str, right_html: str, folder: str | Path,
               language: str = 'zh', left_summary: str = '', right_summary: str = '') -> str:
    """Build a top-aligned two-column table with equally accessible derivations."""
    zh = language == 'zh'
    left_title = '我们调研的论文与专著 · 原文的具体数学步骤' if zh else 'Literature We Reviewed · Detailed Mathematics in the Source'
    right_title = '我们的模型 · 对应的具体数学步骤' if zh else 'Our Model · Corresponding Detailed Mathematics'
    details = '具体数学说明：文献中的方程、计算与结论' if zh else 'Mathematical Details: source equations, calculations and conclusions'
    if 'https://' not in left_summary:
        source_link = re.search(r'\[[^\]\n]+\]\((https://[^\s)]+)\)', left_md)
        if source_link:
            label = '原文与定位' if zh else 'Source and location'
            left_summary += f'\n\n[{label}]({source_link[1]})'
    left = render_markdown(left_summary, folder) if left_summary else ''
    left += f'<details><summary><strong>{details}</strong></summary>\n{render_markdown(left_md, folder)}\n</details>'
    right = (render_markdown(right_summary, folder) if right_summary else '') + repair_existing_html(right_html, folder)
    return ('<table>\n<thead><tr><th width="50%">' + left_title + '</th><th width="50%">' + right_title +
            '</th></tr></thead>\n<tbody><tr>\n<td width="50%" valign="top">\n' + left +
            '\n</td>\n<td width="50%" valign="top">\n' + right +
            '\n</td>\n</tr></tbody>\n</table>\n')


def split_sections(text: str) -> tuple[str, list[tuple[str, str]]]:
    match = re.search(r'^## 03\b[^\n]*\n', text, re.M)
    if not match:
        raise ValueError('Missing Section 03')
    prefix = text[:match.end()]
    chunks = re.split(r'(?=^### )', text[match.end():], flags=re.M)
    sections = []
    for chunk in chunks:
        if chunk.startswith('### '):
            title, _, body = chunk.partition('\n')
            sections.append((title, body))
    return prefix, sections
