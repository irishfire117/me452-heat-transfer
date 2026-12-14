---
course: ME 452
module: Module 8
part: Part 8
title: "Part 8 — Module 8: Convection solution methods — the Blasius and similarity solutions"
tags: [me452, module-8, convection, similarity-solution, blasius, hub]
aliases: [ME 452 - Module 8, Module 8, M8, Part 8]
deck: the Module 9 slides
textbook: "Bergman 8ed Ch 6.4–6.5, Ch 7 (PDF 395–440)"
packet: M9_External_Convection.md
up: "[[ME 452 - Home]]"
prev: "[[ME 452 - Module 7 - Convection, Physical Concepts and Boundary Layers]]"
next: "[[ME 452 - Module 9 - Convective Mass Transfer]]"
src: 08_M8_blasius.md
---

# ME 452 — Module 8: Convection solution methods — the Blasius and similarity solutions

> [!info] Source section
> Part 8 — Module 8: Convection solution methods — the Blasius and similarity solutions

> [!summary] What this module is
> How a boundary-layer problem is actually solved: similarity, the stream function, the Blasius transformation and its numbers, the thermal problem, turbulent and mixed layers.

> [!warning] Before an exam: [[ME 452 - Appendix B - Traps That Cost Marks|the traps that actually cost you marks]]

**Part 8 of 10** · **Syllabus module:** Module 8 · **Deck:** the Module 9 slides · **Book:** Bergman 8ed Ch 6.4–6.5, Ch 7 (PDF 395–440) · **TeachPacket:** M9_External_Convection.md

## Units in this module

- [[ME 452 - 8.1 Similarity - what the word actually means|8.1 Similarity: what the word actually means]]
- [[ME 452 - 8.2 The stream function - why it is introduced|8.2 The stream function: why it is introduced]]
- [[ME 452 - 8.3 The Blasius transformation, derived|8.3 The Blasius transformation, derived]]
- [[ME 452 - 8.4 What the numerical solution gives you, and how friction follows|8.4 What the numerical solution gives you, and how friction follows]]
- [[ME 452 - 8.5 The thermal problem - heat transfer for the Blasius flow|8.5 The thermal problem: heat transfer for the Blasius flow]]
- [[ME 452 - 8.6 Turbulent and mixed boundary layers|8.6 Turbulent and mixed boundary layers]]
- [[ME 452 - 8.7 The methodology (the seven steps), and life beyond the flat plate|8.7 The methodology (the seven steps), and life beyond the flat plate]]

## What this module is about

Units 8.1–8.7. Sources: `M9_External_Convection.md` (deck `the Module 9 slides` — remember the
[[ME 452 - Module 8 - Convection Solution Methods (Blasius and Similarity)|Module 8]]/9 name swap), Bergman 8ed Ch 7.1–7.5 (PDF p419–452), Ch 6.4–6.5 for the dimensionless
boundary-layer equations, and his `the flow solver` stream-function sheet. Correlation constants quoted
here were checked against the textbook text.

**What this module is for.** [[ME 452 - Module 7 - Convection, Physical Concepts and Boundary Layers|Part 7]] explained what $h$ *is*. This module explains how people actually
*get* a number for it. The boundary-layer equations are PDEs, and in general you solve them
numerically ([[ME 452 - Module 5 - Numerical Methods (Finite Differences, Ghost Cells, MATLAB)|Part 4]]). The flat plate is the one case where they collapse into a single ODE — and
every correlation you will ever be handed is anchored to that case.

---

## Recap: what you must be able to derive cold

1. Why $\eta = y\sqrt{\frac{u_\infty}{\nu x}}$ is the right similarity variable (only length available:
   $\delta \sim \sqrt{\nu x/u_\infty}$).
2. That $u = \psi_y$, $v = -\psi_x$ makes continuity an identity, and that constant-$\psi$ lines are
   streamlines.
3. The Blasius substitution $\psi = \sqrt{\nu x u_\infty}\,f(\eta)$ into the BL equations →
   $f''' + \frac{1}{2}ff'' = 0$ with $f(0)=0$, $f'(0)=0$, $f'(\infty)=1$, and what each BC means physically.
4. $\tau_s = \mu u_\infty f''(0)\sqrt{\frac{u_\infty}{\nu x}}$ → $C_{f,x} = 0.664\,\mathrm{Re}_x^{-1/2}$; then integrate to get
   $\overline{C}_f = 1.328\,\mathrm{Re}_L^{-1/2}$ and the plate drag.
5. Why $\mathrm{Nu}_x = 0.332\,\mathrm{Re}_x^{1/2}\mathrm{Pr}^{1/3}$ reproduces $C_f/2 = \mathrm{St}$ when $\mathrm{Pr} = 1$ (consistency with
   [[ME 452 - Module 7 - Convection, Physical Concepts and Boundary Layers|Part 7]]'s Reynolds analogy).
6. Why $h$ falls as $x^{-1/2}$ laminar and only as $x^{-1/5}$ turbulent, and what that means for
   design.
7. The mixed-plate correction $A = 0.037\,\mathrm{Re}_{x,c}^{4/5} - 0.664\,\mathrm{Re}_{x,c}^{1/2} = 871$ as "the split integral
   already done for you".
8. The 7-step convection calculation, with the film temperature.
9. Why a cylinder in cross flow has no similarity solution: varying $u_\infty(x)$, a pressure gradient, and
   separation — and why a turbulent layer separates later than a laminar one.

## Equations introduced in this part

| Equation | Applies when | Units / notes | Meaning in one line | Source |
|---|---|---|---|---|
| $u = \psi_y$, $v = -\psi_x$ | 2D incompressible | $\psi$: $\mathrm{m^2/s}$ | continuity built into the definition | Ch 7.2 / `the flow solver` |
| $\eta = y\left(\frac{u_\infty}{\nu x}\right)^{1/2}$ | laminar flat plate | dimensionless | distance measured in boundary-layer thicknesses | 7.2 |
| $\psi = \sqrt{\nu x u_\infty}\,f(\eta)$ | similarity form | $\mathrm{m^2/s}$ | the amplitude that makes the ODE $x$-free | 7.15 |
| $f''' + \frac{1}{2}ff'' = 0$, $f(0)=0$, $f'(0)=0$, $f'(\infty)=1$ | Blasius, zero pressure gradient | — | the BL momentum equation as one ODE | 7.17–7.19 |
| $\delta = 5.0\left(\frac{\nu x}{u_\infty}\right)^{1/2}$, $\delta^* = 1.7209(\ldots)$ | Blasius numerical result | $\mathrm{m}$ | $\frac{u}{u_\infty} = 0.99$ at $\eta = 5$ | 7.20–7.22 |
| $C_{f,x} = 0.664\,\mathrm{Re}_x^{-1/2}$, $\overline{C}_f = 1.328\,\mathrm{Re}_L^{-1/2}$ | laminar flat plate, $\mathrm{Re}_{x,c} \approx 5\times10^{5}$ upper limit | — | wall shear in dynamic-pressure units; $2\times$ from the average | 7.24–7.26 |
| $\mathrm{Nu}_x = 0.332\,\mathrm{Re}_x^{1/2}\mathrm{Pr}^{1/3}$ | laminar, uniform $T_s$, $0.6 \le \mathrm{Pr} \le 10$ | $k_f$ of the fluid | the isothermal-plate heat transfer law | 7.29 |
| $\overline{\mathrm{Nu}} = 0.664\,\mathrm{Re}_L^{1/2}\mathrm{Pr}^{1/3}$ | same, averaged $0\ldots L$ | — | twice the local trailing-edge value | 7.30 |
| $\mathrm{Nu}_x = \frac{0.332\,\mathrm{Re}_x^{1/2}\mathrm{Pr}^{1/3}}{\left[1 - \left(\frac{\xi}{x}\right)^{3/4}\right]^{2/3}}$ | unheated starting length $\xi$ | $\mathrm{Re}_x$ from the leading edge | heating starts into an already-thick layer | 7.33 |
| $C_{f,x} = 0.0592\,\mathrm{Re}_x^{-1/5}$, $\mathrm{Nu}_x = 0.0296\,\mathrm{Re}_x^{4/5}\mathrm{Pr}^{1/3}$ | local turbulent, $5\times10^{5} < \mathrm{Re}_x < 10^{8}$ | empirical | eddy mixing keeps $h$ high and slow to decay | 7.34–7.37 |
| $\overline{\mathrm{Nu}} = (0.037\,\mathrm{Re}_L^{4/5} - A)\,\mathrm{Pr}^{1/3}$, $A = 0.037\,\mathrm{Re}_{x,c}^{4/5} - 0.664\,\mathrm{Re}_{x,c}^{1/2} = 871$ | mixed BL, $\mathrm{Re}_{x,c} = 5\times10^{5}$, $\mathrm{Re}_L < 10^{7}$ | — | laminar front section subtracted from the turbulent integral | 7.38–7.40 |
| $T_f = \frac{T_s + T_\infty}{2}$ | property evaluation | $\mathrm{K}$ | properties at the layer's average temperature | 7.2 |
| $\overline{\mathrm{Nu}} = C\,\mathrm{Re}_D^{m}\mathrm{Pr}^{1/3}$ (Hilpert-type), $\mathrm{Nu}_D = 2 + 0.6\,\mathrm{Re}_D^{1/2}\mathrm{Pr}^{1/3}$ (sphere) | cylinder / sphere in cross flow | empirical, $C,m$ from the book's table | average over a separated, curved body; the $2$ is the conduction limit | 7.42–7.55, PDF p452 |

## Traps in this part

- **"Similarity" is not "laminar".** It means the profiles collapse onto one curve; a turbulent layer
  is laminar-looking in none of these senses.
- **$\mathrm{Re}_x$ versus $\mathrm{Re}_L$.** Local correlations use the distance to the point; averages use the full
  length; the unheated-starting-length correction still measures from the **leading edge**. Logged
  family: which length is in which number (same habit as $\mathrm{Bi}$ in [[ME 452 - Module 6B - Transient Conduction, Spatial Effects and Semi-Infinite Solids|Part 6]]).
- **Correlation validity ranges are part of the answer.** A correlation quoted outside its $\mathrm{Re}$ or
  $\mathrm{Pr}$ range is wrong even if the arithmetic is perfect. Write the range.
- **$T_s$-type versus $q''$-type correlations.** Different numbers (0.332 vs 0.4587). Pick by the
  boundary condition you actually imposed and say which.
- **Do not apply $A = 871$** to a plate that is laminar throughout or tripped at the leading edge.
- **Empirical vs derived.** Blasius: exact similarity solution, evaluated numerically. Turbulent
  correlations: fits to experiments. Say which you are using.
- **Two sides of a plate.** Drag and area: say which surfaces are exposed.
- **$\mathrm{Nu} = 2$ for a sphere in still fluid** is not a coincidence; it is conduction around a sphere
  ([[ME 452 - Module 3 - Steady Conduction and Thermal Circuits|Part 2]]'s $R = \frac{1}{4\pi k r_1}$ limit). Explain it rather than recite it.

---

> ← [[ME 452 - Module 7 - Convection, Physical Concepts and Boundary Layers|previous module]] · [[ME 452 - Home|vault home]] · [[ME 452 - Module 9 - Convective Mass Transfer|next module]] → · [[ME 452 - A.5 Which Tool To Use|which tool to use]] · [[ME 452 - A.6 The 20 Derivations to Reproduce Cold|the derivations to reproduce cold]]
