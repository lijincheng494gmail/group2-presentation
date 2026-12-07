# 公式、图像与核验 · Equations, figures and checks

[返回目录 / Back to index](../README.md)

## 公式 · Equations

P3–P14 的显示公式以自包含 SVG 保存，保证在 GitHub 的表格与折叠说明中也能显示。`equations/source.json` 保留完整 LaTeX。SVG 使用真正的数学排版和内嵌矢量字形；公式图片不需要浏览器加载数学脚本或外部字体。

Display equations on Slides 03–14 are self-contained SVGs. Each slide's `equations/source.json` stores the editable LaTeX for the shared renderer. Slide 03 also preserves its original `eq-001.svg`–`eq-079.svg` assets, whose LaTeX is recorded in `equations/SOURCES.md`. Glyphs are embedded as vector paths, including inside expandable notes.

```bash
npm --prefix scripts ci
node scripts/render_equations.mjs
```

The default render scope is P3, P4 and P6–P14. This leaves the preserved P2 and P5 files untouched. A different supported selection must be passed explicitly.

To render selected slides only:

```bash
node scripts/render_equations.mjs 9 10 11
```

When adding a new display formula, write it between `$$` delimiters in either language, then convert the block into a shared equation-catalog entry and image link:

```bash
python scripts/prepare_equations.py 9 10 11
node scripts/render_equations.mjs 9 10 11
```

The converter reuses identical LaTeX in both language versions. It preserves existing equations and excludes Slide 02. Outside the comparison tables, inline equations use GitHub's math notation. Inside raw HTML table cells, both inline and display equations use local SVG images. Inline entries have `"display": false` in the equation catalog so they keep an appropriate text size.

## 文献对照内容 · Paired source and model derivations

Each repaired slide (P3, P4 and P6–P14) has a `literature.json` containing the Chinese and English source explanations and the retained model derivations. These include the actual source equations and locators, with expanded intermediate calculations. The page's `build_literature.py` or `rebuild_literature.py` combines them into both READMEs. `literature_support.py` converts mathematical expressions to image elements before placing them in HTML cells; raw Markdown images and literal TeX are not left inside those cells.

```bash
python -m pip install -r scripts/requirements.txt
```

After rebuilding a page's comparison section, run the equation renderer and page validator. These scripts modify only the explanation files and their mathematical assets; the original report archive remains unchanged.

## 图像 · Figures

The new figures have Python scripts in their slide folders. Scripts keep the original model parameters and time and write their outputs beside the script. Chinese and English plots have matching data and language-specific labels. Some figures read the unchanged report datasets in [references/report-v9](../references/report-v9/README.md).

The report's original computational requirements are in [Figures_01_to_18_Python_Requirements.txt](../references/report-v9/Shared/Figures_01_to_18_Python_Requirements.txt). New symbolic verifications use SymPy; plots use NumPy, SciPy and Matplotlib. A Noto CJK font is needed when rebuilding Chinese labels.

## 页面核验 · Page validation

```bash
python scripts/validate_notes.py
```

The default validation scope is P3, P4 and P6–P14 (22 README files); P2 and P5 are preserved in this repair. Pass explicit slide numbers, such as `python scripts/validate_notes.py 3 4 6`, to check a smaller selection.

This checks local links and assets, equation catalogs, expandable-section balance, bilingual presence and the three-section structure. Both cells of every comparison table must contain a full derivation, and the left cell must link to its source. It also rejects unresolved generated content, raw Markdown images inside HTML and literal TeX code spans. Per-column text and equation counts support manual completeness review. Mathematical identities and numerical methods are verified by the separate scripts linked from the relevant pages; structural checks alone do not establish mathematical correctness.
