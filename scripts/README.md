# 公式、图像与核验 · Equations, figures and checks

[返回目录 / Back to index](../README.md)

## 公式 · Equations

P3–P14 的显示公式以自包含 SVG 保存，保证在 GitHub 的表格与折叠说明中也能显示。`equations/source.json` 保留完整 LaTeX。SVG 使用真正的数学排版和内嵌矢量字形；公式图片不需要浏览器加载数学脚本或外部字体。

Display equations on Slides 03–14 are self-contained SVGs. Each slide's `equations/source.json` stores the editable LaTeX. Glyphs are embedded as vector paths, including inside expandable notes.

```bash
npm --prefix scripts ci
node scripts/render_equations.mjs
```

To render selected slides only:

```bash
node scripts/render_equations.mjs 9 10 11
```

When adding a new display formula, write it between `$$` delimiters in either language, then convert the block into a shared equation-catalog entry and image link:

```bash
python scripts/prepare_equations.py 9 10 11
node scripts/render_equations.mjs 9 10 11
```

The converter reuses identical LaTeX in both language versions. It preserves existing equations and excludes Slide 02. Inline equations use GitHub's math notation; the display-image path avoids mixing block math with HTML containers.

## 图像 · Figures

The new figures have Python scripts in their slide folders. Scripts keep the original model parameters and time and write their outputs beside the script. Chinese and English plots have matching data and language-specific labels. Some figures read the unchanged report datasets in [references/report-v9](../references/report-v9/README.md).

The report's original computational requirements are in [Figures_01_to_18_Python_Requirements.txt](../references/report-v9/Shared/Figures_01_to_18_Python_Requirements.txt). New symbolic verifications use SymPy; plots use NumPy, SciPy and Matplotlib. A Noto CJK font is needed when rebuilding Chinese labels.

## 页面核验 · Page validation

```bash
python scripts/validate_notes.py
```

This checks local links and assets, equation catalogs, expandable-section balance, bilingual presence and the three-section structure. It also rejects placeholders in Slides 03–14. Mathematical identities and numerical methods are verified by the separate scripts linked from the relevant pages; structural checks alone do not establish mathematical correctness.
