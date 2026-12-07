# 原报告与可复算材料 · Original report and reproducible materials

[返回目录 / Back to index](../../README.md) · [报告 PDF / Report PDF](Report_Group2_v9.pdf) · [原始 TeX / Original TeX](Report_Group2_v9.tex)

这里保存项目提供的 **Report_Group2_v9** 原稿，以及解释页所依据的原模型、数据和计算程序。保留文件的内容与上传版本一致；[manifest.json](manifest.json) 记录文件大小与 SHA-256，便于核对来源。原稿中的论述与网页中的补充说明可分别查阅。

This directory preserves the supplied **Report_Group2_v9** manuscript and its original model, data and computational programs. The retained files are unchanged from the supplied archive. [manifest.json](manifest.json) records sizes and SHA-256 hashes. The explanation pages give the accompanying derivations and state the scope of numerical evidence where relevant.

## 按问题定位 · Locate the supporting material

| Slides | Report location | Original calculation or data |
| --- | --- | --- |
| 03–04 | §3.2.1–3.2.2; Proposition 3.1 and Theorem 3.2 | [Boundary exchange figure](Figure_Code/Figure_01_Transcritical_Bifurcation_and_Population_Bound.py), [invasion and critical decay](Figure_Code/Figure_02_Predator_Invasion_and_Critical_Decay.py) |
| 05–06 | §3.1; Theorem 3.3(iv) | [Saddle-node calculations](Figure_Code/Figure_05_Saddle_Node_Bifurcations.py) |
| 07–08 | §3.2.3; Theorem 3.3(i)–(ii) | [Triple-root behaviour](Figure_Code/Figure_08_Triple_Root_Stability.py) |
| 09 | Theorem 3.3(v); Theorem 3.5(i)–(ii) | [Hopf and enrichment figure](Figure_Code/Figure_12_Hopf_Bifurcations_and_Enrichment.py), [Hopf crossing values](Tables/Table_06_Hopf_Crossing_Values.csv) |
| 10 | Theorem 3.4(iii) | [Cusp and fold curves](Figure_Code/Figure_09_Cusp_and_Fold_Curves.py) |
| 11 | Theorem 3.3(vi); Theorem 3.4(iv) | [BT bifurcation curves](Figure_Code/Figure_13_Bogdanov_Takens_Bifurcation_Curves.py) |
| 12 | Theorem 3.3(iii), Table 7, U1–U2 | [Original model](Shared/Section_2_1_Predator_Prey_Model.py) |
| 13–14 | Theorem 3.4(i); §4.6, Figure 17 | [Basin-switching figure](Figure_Code/Figure_17_Basin_Switching.py), [basin data](Figure_Data/), [recomputation](Data_Generation/Figure_17_Recompute_Basin_Switching.py) |

## 复算 · Reproduction

Original requirements: [Shared/Figures_01_to_18_Python_Requirements.txt](Shared/Figures_01_to_18_Python_Requirements.txt).

Run a figure script from this directory with the supplied data, for example:

```bash
python -m pip install -r Shared/Figures_01_to_18_Python_Requirements.txt
python -B Figure_Code/Figure_17_Basin_Switching.py
```

The [tool guide](../../scripts/README.md) for the explanation pages describes how to rebuild their equation images and check their links. The original report figures retained here are vector PDFs; PNG duplicates and operating-system metadata were omitted.

For Figure 17, the sampled basins use **k = 1**; the enrichment comparison instead fixes the initial state at **(3/25, 4)** and compares different constant carrying capacities. [Slide 14](../../Detailed%20Explanation%20for%20Slide%2014/README.md) explains the numerical threshold and the distinction between a sampled crossing and a proof of uniqueness.
