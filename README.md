![Group 2](assets/group-2.png)

# Detailed Mathematical Explanations

Supplementary materials for the MATH3082 Group 2 presentation and Q&A.

Select the corresponding slide below. Each section opens in Chinese by default, with a link to the English version.

| Slide | Topic |
| --- | --- |
| [Slide 02](Detailed%20Explanation%20for%20Slide%2002/) | Model Formulation |
| [Slide 03](Detailed%20Explanation%20for%20Slide%2003/) | Predator Invasion, Extinction and Permanence |
| [Slide 04](Detailed%20Explanation%20for%20Slide%2004/) | Transcritical Bifurcation |
| [Slide 05](Detailed%20Explanation%20for%20Slide%2005/) | Coexistence Equilibria |
| [Slide 06](Detailed%20Explanation%20for%20Slide%2006/) | Fold Bifurcations |
| [Slide 07](Detailed%20Explanation%20for%20Slide%2007/) | Local Stability |
| [Slide 08](Detailed%20Explanation%20for%20Slide%2008/) | Nonhyperbolic Equilibria |
| [Slide 09](Detailed%20Explanation%20for%20Slide%2009/) | Hopf Bifurcation |
| [Slide 10](Detailed%20Explanation%20for%20Slide%2010/) | Cusp Bifurcation |
| [Slide 11](Detailed%20Explanation%20for%20Slide%2011/) | Bogdanov–Takens Bifurcation |
| [Slide 12](Detailed%20Explanation%20for%20Slide%2012/) | Global Stability |
| [Slide 13](Detailed%20Explanation%20for%20Slide%2013/) | Bistability and Basins of Attraction |
| [Slide 14](Detailed%20Explanation%20for%20Slide%2014/) | Enrichment and Basin Switching |


## Reading Slides 03–08 as one argument

这六页沿着同一条主线展开：**能否生存 → 阈值处发生什么 → 有几个共存状态 → 状态怎样产生或消失 → 哪些稳定 → 临界点需要什么非线性分析。**

Each page starts with a compact explanation of the slide. Open the numbered **expandable mathematical notes** only when you need the full calculation or a Q&A follow-up. The Chinese and English pages use the same mathematics, with previous/next links throughout.

| Mathematical object | What it means | Where to look |
| --- | --- | --- |
| Trajectory / 轨迹 | A population state evolving with time | Slide 03; local behaviour in 07–08 |
| Equilibrium / 平衡点 | A state where both population derivatives vanish | Slide 05 |
| Equilibrium branch / 平衡点分支 | Equilibria traced while a model parameter changes | Slides 04 and 06 |

Permanence means both species remain away from extinction; it does not require convergence to a sink. A transcritical crossing exchanges stability between intersecting branches; a fold creates or removes a pair. Slide 07 handles the hyperbolic cases, while Slide 08 examines the nonlinear terms in critical directions.

**Reproducible figures:** the figures added for Slides 04–07 have same-name Python source files beside their SVGs. Run a source file to regenerate its image using the original model parameters. Slide 08 also includes an exact symbolic verification of its model-specific coefficients.


Display equations are stored as self-contained SVGs so they also render inside collapsed notes. Each slide's `equations/source.json` preserves the complete LaTeX. To regenerate these images:

```bash
npm --prefix scripts install
node scripts/render_equations.mjs
```
