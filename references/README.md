# 我们调研的文献 · Literature We Reviewed

**本次上传的完整报告 / Latest uploaded full report:** [Report_Group2.pdf — GitHub 在线 PDF 预览 / View online](https://github.com/lijincheng494gmail/group2-presentation/blob/main/Report_Group2.pdf) (39 pages). 原 `references/report-v9/` 中的旧版本保留作对照。 / The earlier v9 copy remains available for comparison.

[返回目录 / Back to index](../README.md) · [原报告与计算材料 / Original report and calculations](report-v9/README.md)

每页第 03 部分把文献中的具体方程、计算和条件验证，与本模型的完整推导并排展开。左列注明原文章节、公式或定理位置；为读懂原文而补出的中间计算另行说明。以下索引给出所读版本与对应内容。

Section 03 develops the source's actual equations, calculations and hypothesis checks alongside the full derivation for our model. The left column gives section, equation or theorem locations and identifies intermediate algebra added to explain the source. The index below records the versions and passages used.

| Work | 原文与链接 · Source links | 用途 · Role |
| --- | --- | --- |
| M. Haque (2011), *A detailed study of the Beddington–DeAngelis predator–prey model*, Mathematical Biosciences 234, 1–16 | [DOI](https://doi.org/10.1016/j.mbs.2011.07.003) | Original Eq. (2.1), the equilibrium elimination in §3.1.1, boundary calculations in §3.2.2, and local stability/Dulac calculations in §3.2.3. The notes differentiate the actual source equations and identify printed algebraic inconsistencies where they affect the displayed calculation. |
| R. S. Cantrell & C. Cosner (2001), *On the Dynamics of Predator–Prey Models with the Beddington–DeAngelis Functional Response*, JMAA 257, 206–222 | [DOI](https://doi.org/10.1006/jmaa.2000.7343) · [Author-hosted article](https://www.math.miami.edu/~rsc/docs/2001dynamics.pdf) | Lemma 3.3 and Eqs. (3.8)–(3.10), pp. 212–214: the weighted logarithmic Lyapunov construction adapted in P12. |
| Y. A. Kuznetsov (1998), *Elements of Applied Bifurcation Theory*, 2nd edition | [Publisher / DOI](https://doi.org/10.1007/b98848) · [Second-edition text, Imperial academic copy](https://www.ma.imperial.ac.uk/~dturaev/kuznetsov.pdf) · [Author's second-edition errata](https://webspace.science.uu.nl/~kouzn101/BOOK_ERR2.pdf) | Ch. 3 fold reductions and Example 3.1's complete predator–prey Hopf calculation; §5.4 centre-manifold coefficients; §8.2 cusp reduction; §8.4 BT transformations and Example 8.3's Bazykin model. P10 and P11 use the author's corrections to printed pp. 302 and 319. |
| A. Megretski (2003), MIT 6.243J, *Lecture 8: Local Behavior at Equilibria*, version of 3 October 2003 | [MIT OpenCourseWare lecture PDF](https://ocw.mit.edu/courses/6-243j-dynamics-of-nonlinear-systems-fall-2003/da3ee58a1bcd2becd6920e201eeea7b1_lec8_6243_2003.pdf) | §8.1.1, Theorem 8.1 and Example 8.2, p. 2; §8.1.2, pp. 3–4: the differentiability remainder condition, the Lyapunov matrix equation and the scope of linearisation in P7. |
| G. Teschl, *Ordinary Differential Equations and Dynamical Systems*, author's preliminary version, preface April 2012 | [Author-hosted book](https://www.mat.univie.ac.at/~gerald/ftp/book-ode/ode.pdf) | §6.6 Lyapunov/LaSalle; §7.3 planar limit sets and Dulac's criterion; §9.2 stable and unstable manifolds. The numbering refers to this linked version. |
| I. A. García, H. Giacomini & M. Grau, *The inverse integrating factor and the Poincaré map*, Transactions of the AMS 362 (2010), 3591–3612; author preprint (2007) | [Author preprint, arXiv:0710.3238v1](https://arxiv.org/abs/0710.3238v1) | P8.5 uses the preprint's Definition 1, Theorem 2, proof in §2 and worked family in Example 1. The source's exact integrating-factor identity is distinguished from the defect identity calculated for our degenerate equilibrium. |
| SciPy project, `brentq.c`, fixed version v1.16.3, and `solve_ivp` documentation | [Brent implementation](https://github.com/scipy/scipy/blob/v1.16.3/scipy/optimize/Zeros/brentq.c) · [Brent method](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.brentq.html) · [ODE integration and events](https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.solve_ivp.html) | P14.3 traces the actual interpolation, bracket safeguards, bisection fallback, stopping rule and event location. These are computational primary references; the stability and manifold theorems are cited separately. |

文献原文由作者或出版方提供链接。解释页中的公式推导、符号核验和双语图像均保存在本仓库；本仓库不重复托管这些第三方论文或书籍。

The articles and books are linked to their authors or publishers. This repository contains the project-specific derivations, symbolic checks and bilingual figures.
