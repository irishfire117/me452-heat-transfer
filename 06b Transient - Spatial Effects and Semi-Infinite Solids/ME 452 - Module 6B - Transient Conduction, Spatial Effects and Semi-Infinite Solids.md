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
> Transient conduction with a profile: non-dimensionalize to x*, Fo, Bi; the one-term approximation for Fo > 0.2; and the semi-infinite solid, which is the heart of Module 6.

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

Units 6.4–6.9. [[ME 452 - Module 6A - Transient Conduction, Lumped Capacitance|Part 5]] covered 6.0–6.3 (the lumped derivation, τ, Bi, Fo). This part is what you do
when **lumped is not allowed** — either because Bi is not small (the body has a profile) or because
the body is so big that only the surface cares (semi-infinite).

Sources: the Module 6 slides 10–15 (text version in `M6_Coverage.md`), Bergman 8ed
5.4–5.9 (PDF p296–327), Table 5.1 (PDF p299). Every number below was checked with python; the
Table 5.1 entries quoted were **reproduced from the eigenvalue equations**, not copied blind.

---

## Recap: what you must be able to derive cold

1. Non-dimensionalize `d theta/dt = α d²theta/dx²` with the three boundary conditions into
   `d theta*/d Fo = d²theta*/dx*²`, `d theta*/dx* = Bi theta*`, `theta*(x*,0) = 1` — and state why
   8 variables became 3.
2. Why lumped fails at `Bi ≳ 0.1`, in the two separate senses (a drop appears; the shape changes),
   and the resistor reading of `Bi`.
3. The plane-wall series `Σ Cn exp(-zeta_n² Fo) cos(zeta_n x*)` with `zeta tan zeta = Bi`, and the
   one-term truncation with its `Fo > 0.2` condition — including verifying `zeta_1` from the
   eigenvalue equation instead of trusting the table.
4. `theta*_o = C1 exp(-zeta_1² Fo)`, then `T` anywhere by the shape function, then `Q/Qo` by
   integrating that shape function (wall: `sin zeta/zeta`; cylinder: `2 J1/zeta`; sphere:
   `3(sin − zeta cos)/zeta³`), and the `zeta → 0` check that returns the lumped formula.
5. Why `sqrt(α t)` is the only length a semi-infinite problem can build, and hence `eta`.
6. The chain rule that turns the PDE into `d²T/deta² + 2 eta dT/deta = 0`, the two integrations, the
   appearance of `erf`, and why the initial condition becomes `T(eta → ∞) = Ti`.
7. `q''_s = k(Ts − Ti)/sqrt(π α t)` by differentiating at `x = 0`, and the reason it decays.
8. Case 2 (`Ts ∝ sqrt(t)`) versus Case 1 (`q''_s ∝ t^(-1/2)`) as "what you impose decides what the
   other does".
9. `delta_p = 2.3 sqrt(α t)` ⇒ a wall is semi-infinite for `Fo < 0.2` — the boundary between
   [[ME 452 - Module 6B - Transient Conduction, Spatial Effects and Semi-Infinite Solids|Part 6]]'s two tools.
10. Two bodies in contact: `q''_s,A = q''_s,B` → effusivity-weighted `Ts` (5.66).
11. Periodic heating: amplitude `exp(-x sqrt(ω/2α))`, phase lag, `delta_p ~ sqrt(2α/ω)`.

## Equations introduced in this part

| Equation | Applies when | Units / notes | Meaning in one line | Source |
|---|---|---|---|---|
| `d theta*/d Fo = d²theta*/dx*²` | 1D, constant properties, no generation | all terms dimensionless | heat spreads in units of Fo | Bergman 5.37, PDF p297 |
| `d theta*/dx* = Bi theta*` at surface | convective surface, `Bi = hL/k` with L = half-thickness | dimensionless | surface slope is set by how far the surface is above T∞ | Bergman 5.39 |
| `theta* = Σ Cn exp(-zeta_n²Fo) cos(zeta_n x*)`, `zeta_n tan zeta_n = Bi` | plane wall, symmetric, convective surfaces | zeta in radians | allowed shapes and their decay rates | 5.42, PDF p298 |
| `theta* ≈ C1 exp(-zeta_1²Fo) cos(zeta_1 x*)`, `Fo > 0.2` | one-term approximation | check Fo first | one exponential and one cosine describe the whole body | 5.43a, PDF p299 |
| `theta*_o = C1 exp(-zeta_1²Fo)` | midplane of wall, axis of cylinder/sphere | — | reference value everything else is scaled from | 5.44 |
| `Q/Qo = 1 - theta*_o sin zeta_1/zeta_1` | plane wall, one-term | Qo = ρcpV theta_i | 1 minus the volume average of theta* | 5.45 (derived here) |
| `Q/Qo = 1 - theta*_o 2J1(zeta_1)/zeta_1` | infinite cylinder, one-term | J0,J1 Bessel | same, with area weighting | 5.49 |
| `Q/Qo = 1 - theta*_o 3(sin zeta_1 − zeta_1 cos zeta_1)/zeta_1³` | sphere, one-term | — | same, with volume weighting | 5.53 |
| `zeta J1(zeta)/J0(zeta) = Bi` (`Bi = h ro/k`) | cylinder eigenvalues | — | which Bessel shapes fit the surface condition | 5.50 |
| `1 − zeta cot zeta = Bi` (`Bi = h ro/k`) | sphere eigenvalues | — | ditto | 5.52 |
| `eta = x/(4 alpha t)^(1/2)` | semi-infinite, 1D, constant properties | dimensionless | the only length the problem can build is sqrt(alpha t) | 5.57 discussion, PDF p310 |
| `d²T/deta² + 2 eta dT/deta = 0` | after the similarity substitution | ODE | the PDE has collapsed | 5.57 |
| `(T − Ti)/(Ts − Ti) = erfc(eta)` | Case 1, constant Ts | erf table, [[ME 452 - Appendix B - Traps That Cost Marks|Appendix B]] | penetration profile; 1 far away, 0 at the surface | 5.60 |
| `q''_s = k(Ts − Ti)/sqrt(pi alpha t)` | Case 1 | W/m², decays as t^(-1/2) | surface flux falls as the profile flattens | 5.61 |
| `T − Ti = [2q''_o sqrt(alpha t/pi)/k] exp(-x²/4alpha t) − (q''_o x/k) erfc(...)` | Case 2, constant flux | Ts − Ti = 2q''_o sqrt(alpha t/pi)/k | imposed flux forces Ts to climb like sqrt(t) | 5.62 |
| `(T−Ti)/(T∞−Ti) = erfc(eta) − exp(hx/k + h²alpha t/k²) erfc(eta + h sqrt(alpha t)/k)` | Case 3, convective surface | verified numerically | real quenching; Ts approaches T∞ asymptotically | 5.63 |
| `delta_p = 2.3 (alpha t)^(1/2)`; semi-infinite if `Fo < 0.2` | 90% penetration definition | m | where [[ME 452 - Module 6B - Transient Conduction, Spatial Effects and Semi-Infinite Solids|Part 6]]'s two tools hand off | 5.7 discussion, PDF p311 |
| `Ts = [mA^(1/2)... ]` effusivity-weighted contact temperature, `m = (k rho c)^(1/2)` | two semi-infinite bodies, negligible contact resistance | K | the temperature your skin actually touches | 5.66 |
| `(T − Tm)/(Ts − Tm) = exp(-x sqrt(ω/2α)) sin(ωt − x sqrt(ω/2α))` | periodic surface temperature, semi-infinite | ω in rad/s | damped, lagged temperature wave | 5.72, PDF p326 |

## Traps in this part

- **Which length is in `Bi`?** `L_c = V/A_s` for lumped, `L` (half-thickness) or `ro` for the exact
  and one-term solutions. Write the definition on the line where you use it. Logged trap.
- **`Fo > 0.2` is a validity condition, not a style preference.** Check it before using the one-term
  approximation, and check the ratio of the first two modes if you are near it.
- **`eta = x/(2 sqrt(alpha t))`, not `x/sqrt(alpha t)`.** The packet names this as the trap; every
  table value shifts if you drop the 2.
- **The initial condition for a semi-infinite solid lives at `eta = ∞`.** If you try to apply it at
  `eta = 0` you will produce a solution that satisfies the surface condition twice.
- **`q''_s → ∞` at `t → 0` is a limitation of Fourier's law**, not a mistake you made. Say which.
- **Direction of `q''_s`.** Sign of `k(Ts − Ti)/sqrt(π α t)` tells you into or out of the solid —
  state it in words ([[ME 452 - Appendix B - Traps That Cost Marks|Appendix B]] habit #1).
- **Do not mix the two regimes.** Semi-infinite and one-term are alternatives selected by `Fo`, and
  lumped is selected by `Bi`. A solution that quietly uses both is a common way to get a wrong number
  and the wrong explanation.
- **Doubling a penetration depth means quadrupling the time** (`x ∝ sqrt(t)`).
- **Emission/radiation at a transient surface** (Case 4 in spirit): if the surface also radiates, the
  boundary condition is nonlinear in `T`; there is no closed-form erf answer, and the honest answer is
  "linearize with h_r, or solve numerically ([[ME 452 - Module 5 - Numerical Methods (Finite Differences, Ghost Cells, MATLAB)|Part 4]] [[ME 452 - 5.8 The textbook's method, transient marching, and the sheets|Unit 5.8]])".

---

> ← [[ME 452 - Module 6A - Transient Conduction, Lumped Capacitance|previous module]] · [[ME 452 - Home|vault home]] · [[ME 452 - Module 7 - Convection, Physical Concepts and Boundary Layers|next module]] → · [[ME 452 - A.5 Which Tool Do I Use|which tool to use]] · [[ME 452 - A.6 The 20 Derivations to Reproduce Cold|the derivations to reproduce cold]]
