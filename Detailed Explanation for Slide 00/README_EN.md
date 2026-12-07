[Back to contents](../README_EN.md) · [中文](README.md) · **English**

# Slide 00 — Where Did Our Research Questions Come From?

> Research Ideas Extracted from the Assigned Literature

**Starting point:** Professor Mainul Haque's **Project 3H (Version B)** brief supplied the predator–prey ODE and explicitly identified the recommended literature and analytical programme in §1.2. Our focus here is not a list of mathematical techniques but **the questions asked by previous studies and the wider research ideas that can be extracted from them**.

The page follows **Paper → Question Studied → Research Idea Extracted**. Model-specific proofs and calculations belong to the later slides.

---

## Assigned / Recommended Studies and Their Research Ideas

### 01 · Haque (2011) — Study an ecological model as a complete dynamical system

**Paper:** M. Haque, [*A detailed study of the Beddington–DeAngelis predator–prey model*](https://doi.org/10.1016/j.mbs.2011.07.003), *Mathematical Biosciences* **234** (2011), 1–16. **Reference [1] and the main research programme in the project brief.**

**Question studied:** In a related predator–prey model with predator intraspecific competition, how do we establish persistence, equilibrium stability (local and global), and qualitative changes caused by parameter variation? The paper also explores stochastic environments.

**Research idea extracted:** **A predator–prey equation is more than a system to solve. We should ask what long-term states are possible, whether those states are stable, and how the qualitative dynamics change with ecological parameters.**

### 02 · Cantrell & Cosner (2001) — Survival and the form of long-term behaviour are different questions

**Paper:** R. S. Cantrell & C. Cosner, [*On the Dynamics of Predator–Prey Models with the Beddington–DeAngelis Functional Response*](https://doi.org/10.1006/jmaa.2000.7343), *Journal of Mathematical Analysis and Applications* **257** (2001), 206–222. **Reference [3], explicitly recommended for global stability.**

**Question studied:** Under what conditions do species persist or become extinct? When species persist, does the system approach a globally stable coexistence equilibrium or can periodic orbits occur? The work considers both ODE and reaction–diffusion models.

**Research idea extracted:** **The question of whether species survive is different from the question of how they behave in the long term. Local stability also does not establish global behaviour for all initial states.**

### 03 · Khan et al. — The feeding mechanism changes the mathematical problem

**Assigned source:** Project 3H (Version B), References [2], *Stability, bifurcations and chaos control in a discrete-time predator–prey foraging-arena model* (listed as a **manuscript** in the brief; its complete version and authorship still require verification).

**Question documented by the brief:** The assigned discrete-time predator–prey model involves a foraging-arena feeding response and predator-density-dependent interactions.

**Research idea extracted:** **The choice of feeding response is a structural part of the model. When predator intake is limited by interference or prey vulnerability, ecological interactions and possible dynamics can change.**

*This entry relies on the project brief's description, not on an independently verified manuscript proof. In particular, discrete-time conclusions cannot be transferred automatically to our continuous-time ODE.*

### 04 · Hsu, Hwang & Kuang (2001) — Go from local stability to global outcomes

**Paper:** S.-B. Hsu, T.-W. Hwang & Y. Kuang, [*Global analysis of the Michaelis–Menten-type ratio-dependent predator–prey system*](https://doi.org/10.1007/s002850100079), *Journal of Mathematical Biology* **42** (2001), 489–506. **Reference [4] in the project brief, recommended for further global dynamics and limit-cycle analysis.**

**Question studied:** Can the asymptotic behaviour of a nonlinear predator–prey system be classified globally? When do outcomes depend on initial conditions? How do limit cycles affect the complete description?

**Research idea extracted:** **Knowing equilibria and local stability is not enough: we also need to understand where trajectories from different initial populations eventually go.**

---

## A Research-question Sequence Synthesised from These Readings

The following is **our synthesis of recurring questions across these papers**, not a sequence copied verbatim from a single source:

1. **Persistence and Extinction** — Can the species establish and survive?
2. **Possible Long-term States** — What equilibrium or oscillatory behaviour is possible after persistence?
3. **Stability and Multiplicity** — Are those states unique, and are they locally stable?
4. **Parameter-dependent Changes** — How can changes in ecological conditions reorganise the dynamics?
5. **Global Outcomes and Initial Conditions** — When alternative outcomes are possible, how do the initial populations affect the eventual state?

**Answer provided by Slide 00:** The organisation of these mathematical questions has a traceable basis in the assigned project brief and the research problems repeatedly examined in its recommended literature. The later slides provide the model-specific answers.

---

## Source Evidence and Further Reading (expand as needed)

<details>
<summary><strong>A. How Project 3H (Version B) specifies the research programme</strong></summary>

**Primary document:** *Project 3H (Version B) — Detailed study of a predator–prey model with weak Allee growth and foraging-arena functional response*, supplied by Professor Haque.

- **§1.1.1, Eq. (1.1):** Specifies the original continuous-time ODE with weak Allee prey growth and foraging-arena response.
- **§1.2, References [1]–[3]:** Explicitly calls for an analysis following Haque (2011), uses Khan et al. as a model reference, and recommends Cantrell & Cosner for global stability ideas.
- **§1.2 (i)–(iv):** Identifies persistence, equilibria, local stability and global stability as connected mathematical questions.
- **§1.2 (v)–(vi):** Calls for the paradox of enrichment and bifurcation analysis of the assigned system.
- **§1.2.1:** Describes potential approaches using Lyapunov functions, Dulac's criterion and planar limit-set theory.
- **§1.2 (vii) and other tasks:** Some extensions concern stochastic perturbations; this page focuses on the deterministic ODE programme used in the presentation, rather than claiming those extensions were completed.

Thus, the **brief identifies the goals** and the **recommended studies show how related mathematical questions have been investigated**.

</details>

<details>
<summary><strong>B. Which parts of the studies support these extracted ideas?</strong></summary>

| Study | Verifiable scope / section | Extracted conceptual question |
| --- | --- | --- |
| Haque (2011) | Abstract; §3.1 permanence; §3.2 equilibria, stability and transcritical/saddle-node/Hopf/BT bifurcations; §3.3 stochastic stability | How can one organise a complete qualitative study of an ecological model? |
| Cantrell & Cosner (2001) | Abstract; permanence, extinction, globally stable coexistence or periodic orbits; project brief §1.2.1 | Why are persistence and the nature of the long-term attractor separate questions? |
| Khan et al. (manuscript cited by the brief) | The directly verified description is §1.1.1 and References [2] of the brief; complete manuscript not independently verified | Why does the functional response change the model's ecological interactions? |
| Hsu, Hwang & Kuang (2001) | Abstract; global asymptotic behaviour, limit cycles, dependence on initial conditions | Why must local analysis be extended to global classification? |

A study's documented finding is distinguished from **the general research idea extracted from it**. Similar research questions do not transfer a theorem from one set of equations to another.

</details>

<details>
<summary><strong>C. Additional ecological literature (not the same as assigned readings)</strong></summary>

- **Ahrens, Walters & Christensen (2012)** — [*Foraging arena theory*](https://doi.org/10.1111/j.1467-2979.2011.00432.x), *Fish and Fisheries* **13**, 41–59. Main idea: prey vulnerability and foraging behaviour can limit trophic flow. This is a conceptual explanation, not a direct derivation of our complete functional response.
- **J. R. Beddington (1975)** — [*Mutual Interference Between Parasites or Predators and its Effect on Searching Efficiency*](https://doi.org/10.2307/3866), *Journal of Animal Ecology* **44**, 331–340. Main idea: interference among predators can make searching efficiency depend on predator density.
- **Guin et al. (2023)** — [*Influence of Allee effect on the spatiotemporal behavior of a diffusive predator–prey model with Crowley–Martin type response function*](https://doi.org/10.1038/s41598-023-28419-0), *Scientific Reports* **13**, 4710. Main idea: density-dependent prey growth and feeding mechanisms can affect population dynamics. Its prey growth term admits an algebraic correspondence with ours, but its full response and diffusion model differ.
- **Haque (2012)** — [*Existence of complex patterns in the Beddington–DeAngelis predator–prey model*](https://doi.org/10.1016/j.mbs.2012.05.006), *Mathematical Biosciences* **239**, 179–190. This concerns reaction–diffusion and spatial patterns. The Version B brief explicitly excludes a spatial PDE/Turing extension from the assigned ODE, so this paper is not presented as a direct step in the ODE analysis.

</details>

---

## Citation / Source Notes

**Primary assigned source:** Project 3H (Version B), §1.1.1, §1.2, §1.2.1, References [1]–[4]. Publication details and DOI links are given in the entries above. This page summarises mathematical research ideas supported by the readings; it does not claim that earlier papers prove every result of our model or invent the order in which the group originally formed its ideas.

[Model and ecological mechanisms: Slide 02](../Detailed%20Explanation%20for%20Slide%2002/README_EN.md) · [Mathematical analysis: Slide 03](../Detailed%20Explanation%20for%20Slide%2003/README_EN.md)
