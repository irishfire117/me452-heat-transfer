---
course: ME 452
module: Module 6B
part: Part 6
title: "Part 6 — Module 6B: Transient conduction — spatial effects, one-term approximation, semi-infinite solids"
tags: [me452, module-6, transient-conduction, semi-infinite, one-term-approximation, hub]
aliases: [ME 452 - Module 6B, Module 6B, Part 6]
deck: the Module 6 slides
textbook: Bergman 8ed Ch 5.4–5.9 (PDF 296–327)
packet: M6_Transient.md
up: "[[ME 452 - Home]]"
prev: "[[ME 452 - Module 6A - Transient Conduction, Lumped Capacitance]]"
next: "[[ME 452 - Module 7 - Convection, Physical Concepts and Boundary Layers]]"
src: 06_M6b_spatial.md
---

# ME 452 — Module 6B: Transient conduction — spatial effects, one-term approximation, semi-infinite solids

> [!info] Source section
> Part 6 — Module 6B: Transient conduction — spatial effects, one-term approximation, semi-infinite solids

> [!summary] What this module is
> Transient conduction with a profile: non-dimensionalize to $x^{*}$, $\mathrm{Fo}$, $\mathrm{Bi}$; the one-term approximation for $\mathrm{Fo} > 0.2$; and the semi-infinite solid, which is the heart of Module 6.

> [!warning] Before an exam: [[ME 452 - Appendix B - Traps That Cost Marks|the traps that actually cost you marks]]

**Part 6 of 10** · **Syllabus module:** Module 6B · **Deck:** the Module 6 slides · **Book:** Bergman 8ed Ch 5.4–5.9 (PDF 296–327) · **TeachPacket:** M6_Transient.md

## Units in this module

- [[ME 452 - 6.4 Non-dimensionalizing the transient heat equation|6.4 Non-dimensionalizing the transient heat equation]]
- [[ME 452 - 6.5 Spatial effects - what lumped throws away, and what replaces it|6.5 Spatial effects: what lumped throws away, and what replaces it]]
- [[ME 452 - 6.6 The one-term approximation (the deck skips this; the exam will not care)|6.6 The one-term approximation (the deck skips this; the exam will not care)]]
- [[ME 452 - 6.7 Radial systems with convection (cylinder, sphere)|6.7 Radial systems with convection (cylinder, sphere)]]
- [[ME 452 - 6.8 The semi-infinite solid, and the similarity variable (the heart of Module 6)|6.8 The semi-infinite solid, and the similarity variable (the heart of Module 6)]]
- [[ME 452 - 6.9 Periodic heating (surface temperature oscillating)|6.9 Periodic heating (surface temperature oscillating)]]

## What this module is about

Units 6.4–6.9. [[ME 452 - Module 6A - Transient Conduction, Lumped Capacitance|Part 5]] covered 6.0–6.3 (the lumped derivation, $\tau$, $\mathrm{Bi}$, $\mathrm{Fo}$). This part is what you do
when **lumped is not allowed** — either because $\mathrm{Bi}$ is not small (the body has a profile) or because
the body is so big that only the surface cares (semi-infinite).

Sources: the Module 6 slides 10–15 (text version in `M6_Coverage.md`), Bergman 8ed
5.4–5.9 (PDF p296–327), Table 5.1 (PDF p299). Every number below was checked with python; the
Table 5.1 entries quoted were **reproduced from the eigenvalue equations**, not copied blind.

---

## Recap: what you must be able to derive cold

1. Non-dimensionalize $\frac{d\theta}{dt} = \alpha\frac{d^2\theta}{dx^2}$ with the three boundary conditions into
   $\frac{d\theta^{*}}{d\mathrm{Fo}} = \frac{d^2\theta^{*}}{dx^{*2}}$, $\frac{d\theta^{*}}{dx^{*}} = \mathrm{Bi}\,\theta^{*}$, $\theta^{*}(x^{*},0) = 1$ — and state why
   8 variables became 3.
2. Why lumped fails at $\mathrm{Bi} \gtrsim 0.1$, in the two separate senses (a drop appears; the shape changes),
   and the resistor reading of $\mathrm{Bi}$.
3. The plane-wall series $\sum C_n e^{-\zeta_n^2\mathrm{Fo}}\cos(\zeta_n x^{*})$ with $\zeta\tan\zeta = \mathrm{Bi}$, and the
   one-term truncation with its $\mathrm{Fo} > 0.2$ condition — including verifying $\zeta_1$ from the
   eigenvalue equation instead of trusting the table.
4. $\theta^{*}_o = C_1 e^{-\zeta_1^2\mathrm{Fo}}$, then $T$ anywhere by the shape function, then $Q/Q_o$ by
   integrating that shape function (wall: $\sin\zeta/\zeta$; cylinder: $2J_1/\zeta$; sphere:
   $3(\sin\zeta - \zeta\cos\zeta)/\zeta^3$), and the $\zeta \to 0$ check that returns the lumped formula.
5. Why $\sqrt{\alpha t}$ is the only length a semi-infinite problem can build, and hence $\eta$.
6. The chain rule that turns the PDE into $\frac{d^2T}{d\eta^2} + 2\eta\frac{dT}{d\eta} = 0$, the two integrations, the
   appearance of $\operatorname{erf}$, and why the initial condition becomes $T(\eta \to \infty) = T_i$.
7. $q''_s = k(T_s - T_i)/\sqrt{\pi\alpha t}$ by differentiating at $x = 0$, and the reason it decays.
8. Case 2 ($T_s \propto \sqrt{t}$) versus Case 1 ($q''_s \propto t^{-1/2}$) as "what you impose decides what the
   other does".
9. $\delta_p = 2.3\sqrt{\alpha t}$ $\Rightarrow$ a wall is semi-infinite for $\mathrm{Fo} < 0.2$ — the boundary between
   [[ME 452 - Module 6B - Transient Conduction, Spatial Effects and Semi-Infinite Solids|Part 6]]'s two tools.
10. Two bodies in contact: $q''_{s,A} = q''_{s,B}$ → effusivity-weighted $T_s$ (5.66).
11. Periodic heating: amplitude $e^{-x\sqrt{\omega/2\alpha}}$, phase lag, $\delta_p \sim \sqrt{2\alpha/\omega}$.

## Equations introduced in this part

| Equation | Applies when | Units / notes | Meaning in one line | Source |
|---|---|---|---|---|
| $\frac{d\theta^*}{d\mathrm{Fo}} = \frac{d^2\theta^*}{dx^{*2}}$ | 1D, constant properties, no generation | all terms dimensionless | heat spreads in units of $\mathrm{Fo}$ | Bergman 5.37, PDF p297 |
| $\frac{d\theta^*}{dx^*} = \mathrm{Bi}\,\theta^*$ at surface | convective surface, $\mathrm{Bi} = hL/k$ with $L$ = half-thickness | dimensionless | surface slope is set by how far the surface is above $T_\infty$ | Bergman 5.39 |
| $\theta^* = \sum C_n e^{-\zeta_n^2\mathrm{Fo}}\cos(\zeta_n x^*)$, $\zeta_n\tan\zeta_n = \mathrm{Bi}$ | plane wall, symmetric, convective surfaces | $\zeta$ in radians | allowed shapes and their decay rates | 5.42, PDF p298 |
| $\theta^* \approx C_1 e^{-\zeta_1^2\mathrm{Fo}}\cos(\zeta_1 x^*)$, $\mathrm{Fo} > 0.2$ | one-term approximation | check $\mathrm{Fo}$ first | one exponential and one cosine describe the whole body | 5.43a, PDF p299 |
| $\theta^*_o = C_1 e^{-\zeta_1^2\mathrm{Fo}}$ | midplane of wall, axis of cylinder/sphere | — | reference value everything else is scaled from | 5.44 |
| $Q/Q_o = 1 - \theta^*_o\frac{\sin\zeta_1}{\zeta_1}$ | plane wall, one-term | $Q_o = \rho c_p V\theta_i$ | 1 minus the volume average of $\theta^*$ | 5.45 (derived here) |
| $Q/Q_o = 1 - \theta^*_o\frac{2J_1(\zeta_1)}{\zeta_1}$ | infinite cylinder, one-term | $J_0, J_1$ Bessel | same, with area weighting | 5.49 |
| $Q/Q_o = 1 - \theta^*_o\frac{3(\sin\zeta_1 - \zeta_1\cos\zeta_1)}{\zeta_1^3}$ | sphere, one-term | — | same, with volume weighting | 5.53 |
| $\zeta J_1(\zeta)/J_0(\zeta) = \mathrm{Bi}$ ($\mathrm{Bi} = hr_o/k$) | cylinder eigenvalues | — | which Bessel shapes fit the surface condition | 5.50 |
| $1 - \zeta\cot\zeta = \mathrm{Bi}$ ($\mathrm{Bi} = hr_o/k$) | sphere eigenvalues | — | ditto | 5.52 |
| $\eta = x/(4\alpha t)^{1/2}$ | semi-infinite, 1D, constant properties | dimensionless | the only length the problem can build is $\sqrt{\alpha t}$ | 5.57 discussion, PDF p310 |
| $\frac{d^2T}{d\eta^2} + 2\eta\frac{dT}{d\eta} = 0$ | after the similarity substitution | ODE | the PDE has collapsed | 5.57 |
| $\frac{T - T_i}{T_s - T_i} = \operatorname{erfc}(\eta)$ | Case 1, constant $T_s$ | erf table, [[ME 452 - Appendix B - Traps That Cost Marks|Appendix B]] | penetration profile; 1 far away, 0 at the surface | 5.60 |
| $q''_s = \frac{k(T_s - T_i)}{\sqrt{\pi\alpha t}}$ | Case 1 | $\mathrm{W/m^2}$, decays as $t^{-1/2}$ | surface flux falls as the profile flattens | 5.61 |
| $T - T_i = \left[\frac{2q''_o\sqrt{\alpha t/\pi}}{k}\right]e^{-x^2/4\alpha t} - \frac{q''_o x}{k}\operatorname{erfc}(\ldots)$ | Case 2, constant flux | $T_s - T_i = \frac{2q''_o\sqrt{\alpha t/\pi}}{k}$ | imposed flux forces $T_s$ to climb like $\sqrt{t}$ | 5.62 |
| $\frac{T-T_i}{T_\infty-T_i} = \operatorname{erfc}(\eta) - e^{hx/k + h^2\alpha t/k^2}\operatorname{erfc}\!\left(\eta + \frac{h\sqrt{\alpha t}}{k}\right)$ | Case 3, convective surface | verified numerically | real quenching; $T_s$ approaches $T_\infty$ asymptotically | 5.63 |
| $\delta_p = 2.3(\alpha t)^{1/2}$; semi-infinite if $\mathrm{Fo} < 0.2$ | 90% penetration definition | $\mathrm{m}$ | where [[ME 452 - Module 6B - Transient Conduction, Spatial Effects and Semi-Infinite Solids|Part 6]]'s two tools hand off | 5.7 discussion, PDF p311 |
| $T_s = [m_A^{1/2}\ldots]$ effusivity-weighted contact temperature, $m = (k\rho c)^{1/2}$ | two semi-infinite bodies, negligible contact resistance | $\mathrm{K}$ | the temperature your skin actually touches | 5.66 |
| $\frac{T - T_m}{T_s - T_m} = e^{-x\sqrt{\omega/2\alpha}}\sin(\omega t - x\sqrt{\omega/2\alpha})$ | periodic surface temperature, semi-infinite | $\omega$ in $\mathrm{rad/s}$ | damped, lagged temperature wave | 5.72, PDF p326 |

## Traps in this part

- **Which length is in $\mathrm{Bi}$?** $L_c = V/A_s$ for lumped, $L$ (half-thickness) or $r_o$ for the exact
  and one-term solutions. Write the definition on the line where you use it. Logged trap.
- **$\mathrm{Fo} > 0.2$ is a validity condition, not a style preference.** Check it before using the one-term
  approximation, and check the ratio of the first two modes if you are near it.
- **$\eta = x/(2\sqrt{\alpha t})$, not $x/\sqrt{\alpha t}$.** The packet names this as the trap; every
  table value shifts if you drop the 2.
- **The initial condition for a semi-infinite solid lives at $\eta = \infty$.** If you try to apply it at
  $\eta = 0$ you will produce a solution that satisfies the surface condition twice.
- **$q''_s \to \infty$ at $t \to 0$ is a limitation of Fourier's law**, not a mistake you made. Say which.
- **Direction of $q''_s$.** Sign of $k(T_s - T_i)/\sqrt{\pi\alpha t}$ tells you into or out of the solid —
  state it in words ([[ME 452 - Appendix B - Traps That Cost Marks|Appendix B]] habit #1).
- **Do not mix the two regimes.** Semi-infinite and one-term are alternatives selected by $\mathrm{Fo}$, and
  lumped is selected by $\mathrm{Bi}$. A solution that quietly uses both is a common way to get a wrong number
  and the wrong explanation.
- **Doubling a penetration depth means quadrupling the time** ($x \propto \sqrt{t}$).
- **Emission/radiation at a transient surface** (Case 4 in spirit): if the surface also radiates, the
  boundary condition is nonlinear in $T$; there is no closed-form erf answer, and the honest answer is
  "linearize with $h_r$, or solve numerically ([[ME 452 - Module 5 - Numerical Methods (Finite Differences, Ghost Cells, MATLAB)|Part 4]] [[ME 452 - 5.8 The textbook's method, transient marching, and the sheets|Unit 5.8]])".

---

> ← [[ME 452 - Module 6A - Transient Conduction, Lumped Capacitance|previous module]] · [[ME 452 - Home|vault home]] · [[ME 452 - Module 7 - Convection, Physical Concepts and Boundary Layers|next module]] → · [[ME 452 - A.5 Which Tool To Use|which tool to use]] · [[ME 452 - A.6 The 20 Derivations to Reproduce Cold|the derivations to reproduce cold]]
