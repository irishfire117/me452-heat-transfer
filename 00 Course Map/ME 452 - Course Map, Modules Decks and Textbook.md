---
course: ME 452
topic: "Course map: syllabus module, slide deck, textbook"
tags: [me452, course-map]
up: "[[ME 452 - Home]]"
aliases: ["ME 452 Course map: syllabus module, slide deck, textbook"]
src: "00_front_matter.md#Map of the course: syllabus module ↔ slide deck ↔ textbook"
---

# ME 452 — Course map: syllabus module, slide deck, textbook

> [!summary] Two numbering traps live here: module number $=$ textbook chapter $- 1$, and syllabus Modules 8 and 9 are swapped between the deck filenames and the syllabus.

## Map of the course: syllabus module ↔ slide deck ↔ textbook

| Part here | Syllabus module | Slide deck on disk | TeachPacket | Bergman 8ed | PDF p |
|---|---|---|---|---|---|
| 1 | 1 Introduction + 2 Conductive heat transfer | the Module 1 slides, the Module 2 slides | `M1_M2_Modes_Fourier_HeatEq.md` | Ch 1–2 | 25–54, 59–119 |
| 2 | 3 Steady 1D conduction | the Module 3 slides, the Module 3 slides | `M3_1D_Steady_Conduction.md` | Ch 3.1–3.5 | 124–166 |
| 3 | 4 Extended surfaces (fins) | the Module 4 slides | `M4b_Fins_Remainder.md` | Ch 3.6 | 167–186 |
| 4 | 5 Numerical methods | `class notes` + the lecture | `M5_Numerical.md` | **not in the book**; cf. Ch 4.4–4.5 and 5.10 | 245–260, 328–341 |
| 5 | 6 Transient (part A) | the Module 6 slides (image-only deck) | `M6_Transient.md`, `M6_Coverage.md` | Ch 5.1–5.3 | 278–296 |
| 6 | 6 Transient (part B) | the Module 6 slides | `M6_Transient.md` | Ch 5.4–5.9 | 296–327 |
| 7 | 7 Convection: physical concepts | the Module 7 slides | `M7_Convection_Concepts.md` | Ch 6 | 365–408 |
| 8 | 8 Convection: solution methods (Blasius, similarity) | the Module 9 slides | `M9_External_Convection.md` | Ch 6.4–6.5, Ch 7 | 395–440 |
| 9 | 9 Convective mass transfer | the Module 8 slides | `M8_Mass_Transfer.md` | Ch 6.1.3/6.2.2/6.7, Ch 14 | 371–400, 873–895 |
| 10 | 10 Radiative heat transfer | none posted | `M10_Radiation.md` (provisional) | Ch 12 (+13 preview) | 725–770, 809–835 |
| A | — | — | — | equation sheet | — |

**Two numbering traps, both inherited from the course files:**

1. **Module number $\neq$ textbook chapter number.** Module 6 is textbook Chapter 5; [[ME 452 - Module 5 - Numerical Methods (Finite Differences, Ghost Cells, MATLAB)|Module 5]] is spread
   over textbook Ch 4.4–4.5 and 5.10. Off by one.
2. **Modules 8 and 9 are swapped between the deck names and the syllabus.** Syllabus [[ME 452 - Module 8 - Convection Solution Methods (Blasius and Similarity)|Module 8]]
   (Blasius/similarity) is the deck named `the Module 9 slides` and the packet `M9_External_Convection.md`;
   syllabus [[ME 452 - Module 9 - Convective Mass Transfer|Module 9]] (mass transfer) is the deck named `the Module 8 slides` and the packet
   `M8_Mass_Transfer.md`. This document follows the **syllabus** numbering.

**[[ME 452 - Module 5 - Numerical Methods (Finite Differences, Ghost Cells, MATLAB)|Module 5]] is genuinely not in the textbook.** the instructor said so in the the lecture: the book solves
with the finite-volume method and nodes on the boundary; he teaches finite differences on
cell-centered blocks. [[ME 452 - Module 5 - Numerical Methods (Finite Differences, Ghost Cells, MATLAB)|Part 4]] teaches **his** method first and the textbook's version second, because
that is the version that will be graded.
