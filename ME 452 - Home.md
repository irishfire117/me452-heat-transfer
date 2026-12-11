---
course: ME 452
topic: Home
tags: [me452, index]
aliases: [ME 452, ME452, Heat Transfer]
src:  (all Parts)
---

# ME 452 — Principles of Heat Transfer: master lectures, segmented

> [!info] Source document
> ME 452 — PRINCIPLES OF HEAT TRANSFER: MASTER LECTURES AND EQUATION SHEET
> compiled  as the single file `the master lecture document`, segmented into this vault.

> [!summary] What this vault is
> `the master lecture document` (one file, 6,004 lines) cut into one note per lecture unit, one folder per module. The lecture text is copied unchanged; what is added is a key-idea callout per unit, folded check questions, frontmatter for Obsidian's properties, and wikilinks between units, module hubs and the equation sheet.

## Start here

1. [[ME 452 - Course Spine|The spine of the course]] — the five-step recipe every problem uses.
2. [[ME 452 - The Four Questions That Decide Which Tool You Use|The four questions]] — which tool to reach for.
3. The module hubs below, in order. Each hub holds that module's recap (the derivations to reproduce cold), its equation table, and its traps.
4. Exam-day reading: [[ME 452 - A.1 The One-Page Sheet|A.1 the one-page sheet]], [[ME 452 - A.5 Which Tool Do I Use|A.5 the decision tree]], [[ME 452 - A.6 The 20 Derivations to Reproduce Cold|A.6 the 20 derivations]], [[ME 452 - Appendix B - Traps That Cost Marks|Appendix B: the traps that cost you marks]].

## Modules

### [[ME 452 - Modules 1-2 - Modes, Fourier's Law and the Heat Equation|Modules 1-2 — Modes, Fourier's Law and the Heat Equation]]

Part 1 · Bergman 8ed Ch 1–2 (PDF 25–54, 59–119) · deck the Module 1 slides, the Module 2 slides · folder `01 Modes, Fourier's Law and the Heat Equation`

[[ME 452 - 1.1 What heat transfer is, and the three modes|1.1 What heat transfer is, and the three modes]] · [[ME 452 - 1.2 Rate laws, symbols and units|1.2 Rate laws, symbols and units]] · [[ME 452 - 1.3 The energy balance (control volume and surface)|1.3 The energy balance (control volume and surface)]] · [[ME 452 - 1.4 Radiation basics (Module 1 version)|1.4 Radiation basics (Module 1 version)]] · [[ME 452 - 2.1 Fourier's law|2.1 Fourier's law]] · [[ME 452 - 2.2 Thermal conductivity|2.2 Thermal conductivity]] · [[ME 452 - 2.3 The heat equation|2.3 The heat equation]] · [[ME 452 - 2.4 Using the heat equation backwards (given T(x))|2.4 Using the heat equation backwards (given T(x))]] · [[ME 452 - 2.5 Radial coordinates|2.5 Radial coordinates]] · [[ME 452 - 2.6 Boundary and initial conditions|2.6 Boundary and initial conditions]]

### [[ME 452 - Module 3 - Steady Conduction and Thermal Circuits|Module 3 — Steady Conduction and Thermal Circuits]]

Part 2 · Bergman 8ed Ch 3.1–3.5 (PDF 124–166) · deck the Module 3 slides, the Module 3 slides · folder `03 Steady Conduction and Thermal Circuits`

[[ME 452 - 3.1 The method, and the plane wall without generation|3.1 The method, and the plane wall without generation]] · [[ME 452 - 3.2 Thermal resistances and circuits|3.2 Thermal resistances and circuits]] · [[ME 452 - 3.3 Series-parallel (side-by-side) composite walls|3.3 Series-parallel (side-by-side) composite walls]] · [[ME 452 - 3.4 Cylindrical wall|3.4 Cylindrical wall]] · [[ME 452 - 3.5 Spherical shell|3.5 Spherical shell]] · [[ME 452 - 3.6 Critical radius of insulation (textbook bonus, Bergman Example 3.6, PDF p151-154)|3.6 Critical radius of insulation (textbook bonus, Bergman Example 3.6, PDF p151-154)]] · [[ME 452 - 3.7 Generation in a plane wall|3.7 Generation in a plane wall]] · [[ME 452 - 3.8 Generation in radial systems|3.8 Generation in radial systems]]

### [[ME 452 - Module 4 - Extended Surfaces (Fins)|Module 4 — Extended Surfaces (Fins)]]

Part 3 · Bergman 8ed Ch 3.6 (PDF 167–186) · deck the Module 4 slides · folder `04 Extended Surfaces - Fins`

[[ME 452 - 4.1 Why fins exist, and the fin equation|4.1 Why fins exist, and the fin equation]] · [[ME 452 - 4.2 Solving it - exponentials, decay length 1∕m, the leaky hose|4.2 Solving it - exponentials, decay length 1∕m, the leaky hose]] · [[ME 452 - 4.3 The four tip cases - one equation, four second BCs|4.3 The four tip cases - one equation, four second BCs]] · [[ME 452 - 4.4 Fin efficiency vs fin effectiveness (never confuse them)|4.4 Fin efficiency vs fin effectiveness (never confuse them)]] · [[ME 452 - 4.5 Diminishing returns - tanh(mL)|4.5 Diminishing returns - tanh(mL)]] · [[ME 452 - 4.6 Corrected length Lc|4.6 Corrected length Lc]] · [[ME 452 - 4.7 Fin arrays, do fins ever hurt, spacing|4.7 Fin arrays, do fins ever hurt, spacing]] · [[ME 452 - 4.8 Symmetry tricks, and fins on a cylinder|4.8 Symmetry tricks, and fins on a cylinder]]

### [[ME 452 - Module 5 - Numerical Methods (Finite Differences, Ghost Cells, MATLAB)|Module 5 — Numerical Methods (Finite Differences, Ghost Cells, MATLAB)]]

Part 4 · Bergman 8ed not in the book; cf. Ch 4.4–4.5 and 5.10 (PDF 245–260, 328–341) · deck class notes + the lecture · folder `05 Numerical Methods - FD and Ghost Cells`

[[ME 452 - 5.1 The setup - blocks, not nodes (the course version)|5.1 The setup - blocks, not nodes (the course version)]] · [[ME 452 - 5.2 The interior block equation, derived two ways|5.2 The interior block equation, derived two ways]] · [[ME 452 - 5.3 Ghost cells and the prescribed-temperature face|5.3 Ghost cells and the prescribed-temperature face]] · [[ME 452 - 5.4 Convection at the face (and why radiation breaks linearity)|5.4 Convection at the face (and why radiation breaks linearity)]] · [[ME 452 - 5.5 Prescribed flux and adiabatic faces|5.5 Prescribed flux and adiabatic faces]] · [[ME 452 - 5.6 Assembling A T = b and solving in MATLAB|5.6 Assembling A T = b and solving in MATLAB]] · [[ME 452 - 5.7 Verification - hand solution, grid refinement, conservation|5.7 Verification - hand solution, grid refinement, conservation]] · [[ME 452 - 5.8 The textbook's method, transient marching, and the sheets|5.8 The textbook's method, transient marching, and the sheets]]

### [[ME 452 - Module 6A - Transient Conduction, Lumped Capacitance|Module 6A — Transient Conduction, Lumped Capacitance]]

Part 5 · Bergman 8ed Ch 5.1–5.3 (PDF 278–296) · deck the Module 6 slides (image-only deck) · folder `06a Transient - Lumped Capacitance`

[[ME 452 - 6.0 Why transient is different, and where the lumped equation comes from|6.0 Why transient is different, and where the lumped equation comes from]] · [[ME 452 - 6.1 Solving the lumped ODE - exponential decay and the time constant|6.1 Solving the lumped ODE - exponential decay and the time constant]] · [[ME 452 - 6.2 When is lumped valid - The Biot number|6.2 When is lumped valid - The Biot number]] · [[ME 452 - 6.3 Thermal diffusivity and the Fourier number|6.3 Thermal diffusivity and the Fourier number]]

### [[ME 452 - Module 6B - Transient Conduction, Spatial Effects and Semi-Infinite Solids|Module 6B — Transient Conduction, Spatial Effects and Semi-Infinite Solids]]

Part 6 · Bergman 8ed Ch 5.4–5.9 (PDF 296–327) · deck the Module 6 slides · folder `06b Transient - Spatial Effects and Semi-Infinite Solids`

[[ME 452 - 6.4 Non-dimensionalizing the transient heat equation|6.4 Non-dimensionalizing the transient heat equation]] · [[ME 452 - 6.5 Spatial effects - what lumped throws away, and what replaces it|6.5 Spatial effects - what lumped throws away, and what replaces it]] · [[ME 452 - 6.6 The one-term approximation (the deck skips this; the exam will not care)|6.6 The one-term approximation (the deck skips this; the exam will not care)]] · [[ME 452 - 6.7 Radial systems with convection (cylinder, sphere)|6.7 Radial systems with convection (cylinder, sphere)]] · [[ME 452 - 6.8 The semi-infinite solid, and the similarity variable (the heart of Module 6)|6.8 The semi-infinite solid, and the similarity variable (the heart of Module 6)]] · [[ME 452 - 6.9 Periodic heating (surface temperature oscillating)|6.9 Periodic heating (surface temperature oscillating)]]

### [[ME 452 - Module 7 - Convection, Physical Concepts and Boundary Layers|Module 7 — Convection, Physical Concepts and Boundary Layers]]

Part 7 · Bergman 8ed Ch 6 (PDF 365–408) · deck the Module 7 slides · folder `07 Convection - Physical Concepts and Boundary Layers`

[[ME 452 - 7.1 Convection = conduction at the wall + advection in the fluid|7.1 Convection = conduction at the wall + advection in the fluid]] · [[ME 452 - 7.2 The velocity boundary layer - delta, and why it grows downstream|7.2 The velocity boundary layer - delta, and why it grows downstream]] · [[ME 452 - 7.3 The thermal boundary layer and Pr|7.3 The thermal boundary layer and Pr]] · [[ME 452 - 7.4 Local and average coefficients|7.4 Local and average coefficients]] · [[ME 452 - 7.5 Laminar, transition, turbulent — and why h jumps at transition|7.5 Laminar, transition, turbulent — and why h jumps at transition]] · [[ME 452 - 7.6 The boundary-layer equations, term by term|7.6 The boundary-layer equations, term by term]] · [[ME 452 - 7.7 Similarity parameters - Re, Pr, Cf, Nu|7.7 Similarity parameters - Re, Pr, Cf, Nu]] · [[ME 452 - 7.8 Boundary-layer analogies - measuring drag to get heat transfer|7.8 Boundary-layer analogies - measuring drag to get heat transfer]]

### [[ME 452 - Module 8 - Convection Solution Methods (Blasius and Similarity)|Module 8 — Convection Solution Methods (Blasius and Similarity)]]

Part 8 · Bergman 8ed Ch 6.4–6.5, Ch 7 (PDF 395–440) · deck the Module 9 slides · folder `08 Convection - Solution Methods, Blasius and Similarity`

[[ME 452 - 8.1 Similarity - what the word actually means|8.1 Similarity - what the word actually means]] · [[ME 452 - 8.2 The stream function - why it is introduced|8.2 The stream function - why it is introduced]] · [[ME 452 - 8.3 The Blasius transformation, derived|8.3 The Blasius transformation, derived]] · [[ME 452 - 8.4 What the numerical solution gives you, and how friction follows|8.4 What the numerical solution gives you, and how friction follows]] · [[ME 452 - 8.5 The thermal problem - heat transfer for the Blasius flow|8.5 The thermal problem - heat transfer for the Blasius flow]] · [[ME 452 - 8.6 Turbulent and mixed boundary layers|8.6 Turbulent and mixed boundary layers]] · [[ME 452 - 8.7 The methodology (the seven steps), and life beyond the flat plate|8.7 The methodology (the seven steps), and life beyond the flat plate]]

### [[ME 452 - Module 9 - Convective Mass Transfer|Module 9 — Convective Mass Transfer]]

Part 9 · Bergman 8ed Ch 6.1.3/6.2.2/6.7, Ch 14 (PDF 371–400, 873–895) · deck the Module 8 slides · folder `09 Convective Mass Transfer`

[[ME 452 - 9.1 Concentration measures, and how to convert between them|9.1 Concentration measures, and how to convert between them]] · [[ME 452 - 9.2 Fick's law - the rate law, and its families|9.2 Fick's law - the rate law, and its families]] · [[ME 452 - 9.3 The concentration boundary layer|9.3 The concentration boundary layer]] · [[ME 452 - 9.4 The convective mass transfer coefficient h_m|9.4 The convective mass transfer coefficient h_m]] · [[ME 452 - 9.5 Sc, Sh, St_m, Le - the dimensionless cast|9.5 Sc, Sh, St_m, Le - the dimensionless cast]] · [[ME 452 - 9.6 Correlations, and the heat–mass analogy made explicit|9.6 Correlations, and the heat–mass analogy made explicit]] · [[ME 452 - 9.7 Diffusion through a stagnant layer, and evaporation coupled to energy|9.7 Diffusion through a stagnant layer, and evaporation coupled to energy]]

### [[ME 452 - Module 10 - Radiative Heat Transfer|Module 10 — Radiative Heat Transfer]]

Part 10 · Bergman 8ed Ch 12 (+13 preview) (PDF 725–770, 809–835) · deck none posted · folder `10 Radiative Heat Transfer`

[[ME 452 - 10.1 What makes radiation a different mode|10.1 What makes radiation a different mode]] · [[ME 452 - 10.2 Radiation intensity, and the solid angle|10.2 Radiation intensity, and the solid angle]] · [[ME 452 - 10.3 Blackbody radiation - Planck, Wien, Stefan–Boltzmann, and bands|10.3 Blackbody radiation - Planck, Wien, Stefan–Boltzmann, and bands]] · [[ME 452 - 10.4 Emission from real surfaces - the emissivity ladder|10.4 Emission from real surfaces - the emissivity ladder]] · [[ME 452 - 10.5 Absorption, reflection, transmission - what lands and what leaves|10.5 Absorption, reflection, transmission - what lands and what leaves]] · [[ME 452 - 10.6 Kirchhoff's law, and the gray surface|10.6 Kirchhoff's law, and the gray surface]] · [[ME 452 - 10.7 Net exchange with large surroundings, and linearizing radiation|10.7 Net exchange with large surroundings, and linearizing radiation]] · [[ME 452 - 10.8 Spectrally selective surfaces - where alpha and eps part company|10.8 Spectrally selective surfaces - where alpha and eps part company]] · [[ME 452 - 10.P View factors and enclosures (preview, beyond the Module 10 syllabus)|10.P View factors and enclosures (preview, beyond the Module 10 syllabus)]]

## Appendices

- [[ME 452 - Appendix A - Master Equation Sheet|Appendix A — master equation sheet]] (A.1 the one-page sheet, A.3 dimensionless groups, A.4 units audit, A.5 decision tree, A.6 the 20 derivations, A.7 where each module lives in the book; A.2 is the module-by-module index, whose tables now live in the hubs)
- [[ME 452 - Appendix B - Traps That Cost Marks|Appendix B — the traps that actually cost marks]]
- [[ME 452 - Appendix C - Sources and How to Pull a Topic Back Out|Appendix C — sources, and how to pull a topic back out]]

## How the vault is organised

| folder | contents |
|---|---|
| `00 Course Map` | how to use this vault, the course spine, the module/deck/textbook map, the four questions |
| `01 Modes, Fourier's Law and the Heat Equation` | hub + 10 unit notes |
| `03 Steady Conduction and Thermal Circuits` | hub + 8 unit notes |
| `04 Extended Surfaces - Fins` | hub + 8 unit notes |
| `05 Numerical Methods - FD and Ghost Cells` | hub + 8 unit notes |
| `06a Transient - Lumped Capacitance` | hub + 4 unit notes |
| `06b Transient - Spatial Effects and Semi-Infinite Solids` | hub + 6 unit notes |
| `07 Convection - Physical Concepts and Boundary Layers` | hub + 8 unit notes |
| `08 Convection - Solution Methods, Blasius and Similarity` | hub + 7 unit notes |
| `09 Convective Mass Transfer` | hub + 7 unit notes |
| `10 Radiative Heat Transfer` | hub + 9 unit notes |
| `20 Appendix A - Master Equation Sheet` | Appendix A hub + 6 equation-sheet notes |
| (root) | this note, Appendix B, Appendix C |

## Rebuild this vault

The source of truth stays in `/`. Never edit these notes as the original: edit the Part file, then

```bash
cd the vault directory
bash make_appendix_a.sh && bash assemble.sh
python3 to_obsidian.py
```

The script copies the lecture text verbatim, then prints an audit proving every source line landed in a note. Notes it generated carry a `src:` line in their frontmatter; anything without that line is yours and is never overwritten.

**Source document:** `the master lecture document` — 56515 words, 99 notes in this vault.
