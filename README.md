![Group 2](assets/group-2.png)

# Detailed Mathematical Explanations

**中文** · [English](README_EN.md)

MATH3082 Group 2 展示与 Q&A 的数学说明。按幻灯片编号进入对应页面；每页默认中文，可在顶部切换英文。

## 完整报告 · PDF 在线预览

**[直接打开《Report_Group2.pdf》｜39 页 PDF（GitHub 内置预览）](https://github.com/lijincheng494gmail/group2-presentation/blob/main/Report_Group2.pdf)**

这份报告保留原始 PDF 格式，可在 GitHub 页面直接翻页阅读，无须通过 Raw 或下载链接打开。原有 v9 资料与代码仍保留在 `references/report-v9/`。

## 按幻灯片查阅

| Slide | 主题 | 这一页回答的数学问题 |
| --- | --- | --- |
| [00](Detailed%20Explanation%20for%20Slide%2000/README.md) | 研究问题的文献来源 | 教授指定了哪些论文？从中提炼了哪些数学研究思想？ |
| [02](Detailed%20Explanation%20for%20Slide%2002/README.md) | 模型构建 | 每个变量、参数和增长／捕食项表示什么？ |
| [03](Detailed%20Explanation%20for%20Slide%2003/README.md) | 入侵、灭绝与持续生存 | 捕食者能否建立种群？这个阈值对所有正初值意味着什么？ |
| [04](Detailed%20Explanation%20for%20Slide%2004/README.md) | Transcritical 分岔 | 猎物独存与共存分支如何在入侵阈值交换稳定性？ |
| [05](Detailed%20Explanation%20for%20Slide%2005/README.md) | 共存平衡点的数量 | 为什么三次方程能给出一个、两个或三个共存位置？ |
| [06](Detailed%20Explanation%20for%20Slide%2006/README.md) | Fold 分岔 | 哪两条分支发生碰撞？平衡点数量怎样变化？ |
| [07](Detailed%20Explanation%20for%20Slide%2007/README.md) | 局部稳定性 | 小扰动会衰减还是增长？中间点为什么必为鞍点？ |
| [08](Detailed%20Explanation%20for%20Slide%2008/README.md) | 非双曲平衡点 | 出现零实部特征值时，哪些非线性项决定行为？ |
| [09](Detailed%20Explanation%20for%20Slide%2009/README.md) | Hopf 分岔 | 稳定共存如何失稳，并产生小振幅振荡？ |
| [10](Detailed%20Explanation%20for%20Slide%2010/README.md) | Cusp 分岔 | 两条折叠曲线怎样在三重根处汇合？ |
| [11](Detailed%20Explanation%20for%20Slide%2011/README.md) | Bogdanov–Takens 分岔 | Fold 与 Hopf 曲线为什么在双零点附近相遇？ |
| [12](Detailed%20Explanation%20for%20Slide%2012/README.md) | 全局稳定性 | 哪些充分条件保证每个正初始状态都趋向唯一共存点？ |
| [13](Detailed%20Explanation%20for%20Slide%2013/README.md) | 双稳定与吸引域 | 相同参数下，为什么不同初值会趋向不同稳定点？ |
| [14](Detailed%20Explanation%20for%20Slide%2014/README.md) | 富营养化与吸引域切换 | 两个稳定点仍然稳定时，提高环境容量为何能改变最终状态？ |

先阅读 [Slide 00：指定论文及提炼出的研究思想](Detailed%20Explanation%20for%20Slide%2000/README.md)，再查看模型与后续数学证明。Slide 00 说明研究问题来源；Slide 02 说明原模型与生态机制；P3–P14 展示具体分析。

## 每页的阅读顺序

P3–P14 采用统一的三部分结构：

1. **Mathematical Questions · 数学问题**：先确定要判断的对象和问题。
2. **Main Results · 核心结果**：展示幻灯片的结论、条件、图像及其含义。
3. **Literature & Mathematical Analysis · 文献与数学分析**：左列列出我们调研的文献、链接和分析方法；右列说明本模型如何代入、计算和验证。每个步骤下面的 **具体数学说明** 保存完整推导。

页面采用原模型的变量、参数和时间。平衡点、随时间的轨迹、随参数变化的平衡分支，以及参数平面中的分岔曲线，分别在相应页面解释。

## 原稿与复算

[原报告与代码](references/report-v9/README.md) · [文献索引](references/README.md) · [公式与图像的复算方法](scripts/README.md)

原稿、解释页中的解析计算、以及数值图像都提供对应来源。公式的可编辑 LaTeX 存于各页 `equations/source.json`；新绘图的 Python 代码与图像放在同页。P14 对数值定位的切换阈值标明了计算方法与证据范围。
