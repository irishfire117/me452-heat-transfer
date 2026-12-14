---
course: ME 452
topic: How to use this vault
tags: [me452, course-map]
up: "[[ME 452 - Home]]"
aliases: [ME 452 How to use this vault]
src: "00_front_matter.md#How to use this document"
---

# ME 452 — How to use this vault

> [!summary] Same document, cut into pieces. Nothing was summarised away: each unit of each Part is its own note, so you can drill one idea at a time and Obsidian links it to the module hub, the neighbouring units and the equation sheet.

## How to use this document

This is a **replacement for the lectures**, not a summary of them. Each part teaches the module from
the physics up, derives the equations instead of asserting them, and then asks the kind of question
the exams actually ask.

1. **Read a part in order.** Units build on each other; the numbering matches the ``
   unit numbering, so a part number maps onto the packet you may already have drilled.
2. **Derive along with it.** Every derivation is written as a 3-to-8-line chain. Cover the lines and
   reproduce them on paper. That is exactly what the first midterm (symbolic questions) and the second midterm
   (FVM/ghost cell, lumped, semi-infinite) demanded.
3. **Answer the check questions before reading the answer.** The exams are conceptual: "is this
   possible?", "explain why", "which way does it go".
4. **Use [[ME 452 - Appendix A - Master Equation Sheet|Appendix A]] as the exam-day sheet** and the Traps section at the end of each part as the
   pre-exam read. Most of the marks lost in this course were lost at the wording/reading step, not
   the physics.

**Notation and typographic rules used everywhere (no LaTeX, terminal-safe):**

| Symbol | Meaning | Units |
|---|---|---|
| $T$ | temperature (always capital) | $\mathrm{K}$ or $\mathrm{C}$ |
| $t$ | time (always lowercase) | $\mathrm{s}$ |
| $q$, $q'$, $q''$, $\dot{q}$ | rate, per length, per area (flux), generation per volume | $\mathrm{W}$, $\mathrm{W/m}$, $\mathrm{W/m^2}$, $\mathrm{W/m^3}$ |
| $T_s$ / $T_\infty$ / $T_{sur}$ | surface / free-stream fluid / surroundings temperature | $\mathrm{K}$ |
| $\theta$ | excess temperature, $T - T_\infty$ (or $T - T_i$ for transient) | $\mathrm{K}$ |
| $k$ | thermal conductivity (a property) | $\mathrm{W/(m\cdot K)}$ |
| $h$, $h_r$, $h_m$ | convection / radiation-linearized / convection mass transfer coefficient | $\mathrm{W/(m^2\cdot K)}$, $\mathrm{W/(m^2\cdot K)}$, $\mathrm{m/s}$ |
| $\alpha = \frac{k}{\rho c_p}$ | thermal diffusivity | $\mathrm{m^2/s}$ |
| $\nu = \frac{\mu}{\rho}$ | kinematic viscosity (momentum diffusivity) | $\mathrm{m^2/s}$ |
| $D_{AB}$ | binary mass diffusivity | $\mathrm{m^2/s}$ |
| $\sigma$ | Stefan–Boltzmann constant, $5.670 \times 10^{-8}$ | $\mathrm{W/(m^2\cdot K^4)}$ |

Capital **$T$** for temperature and lowercase **$t$** for time is not cosmetic: nearly every equation in
Module 6 contains both, and mixing them is a logged error in this course.

---

## Where things live in the vault

* **One folder per module** (folders `01 … 10`), each with a hub note holding that module's recap, equation table and traps, plus one note per unit.
* **Check questions are folded** into callouts under each unit: answer them cold, then reveal. Folded callouts are marked with a caret.
* **Equations:** each module hub holds its own equation table; [[ME 452 - Appendix A - Master Equation Sheet|Appendix A]] is the index, A.1 is the exam-day sheet.
* **Sources:** [[ME 452 - Appendix C - Sources and How to Pull a Topic Back Out|Appendix C]] says where every page came from.

## The original preamble

Compiled   (, , the professor, ).
Primary source: **Bergman, Lavine, Incropera, DeWitt, _Fundamentals of Heat and Mass Transfer_, 8th ed.**
(on disk as ``). Every page citation below is a
**PDF page**; $\text{printed page} = \text{PDF page} - 24$. Secondary sources: the [[ME 452 - Modules 1-2 - Modes, Fourier's Law and the Heat Equation|Module 1]]–9 slide decks,
`class notes`, the lecture recording, the `` lessons built from
those decks, and the  record of mistakes actually made in this course.

---
