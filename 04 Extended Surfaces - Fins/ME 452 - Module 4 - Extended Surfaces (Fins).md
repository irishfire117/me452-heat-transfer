---
course: ME 452
module: Module 4
part: Part 3
title: "Part 3 — Module 4: Extended surfaces (fins)"
tags: [me452, module-4, fins, extended-surfaces, hub]
aliases: [ME 452 - Module 4, Module 4, M4, Part 3]
deck: the Module 4 slides
textbook: Bergman 8ed Ch 3.6 (PDF 167–186)
packet: M4b_Fins_Remainder.md
up: "[[ME 452 - Home]]"
prev: "[[ME 452 - Module 3 - Steady Conduction and Thermal Circuits]]"
next: "[[ME 452 - Module 5 - Numerical Methods (Finite Differences, Ghost Cells, MATLAB)]]"
src: 03_M4_fins.md
---

# ME 452 — Module 4: Extended surfaces (fins)

> [!info] Source section
> Part 3 — Module 4: Extended surfaces (fins)

> [!summary] What this module is
> Fins: one ODE (d2theta/dx2 = m^2 theta) and four tip conditions; decay length 1/m, efficiency versus effectiveness, tanh(mL) diminishing returns, corrected length, arrays.

> [!warning] Before an exam: [[ME 452 - Appendix B - Traps That Cost Marks|the traps that actually cost you marks]]

**Part 3 of 10** · **Syllabus module:** Module 4 · **Deck:** the Module 4 slides · **Book:** Bergman 8ed Ch 3.6 (PDF 167–186) · **TeachPacket:** M4b_Fins_Remainder.md

## Units in this module

- [[ME 452 - 4.1 Why fins exist, and the fin equation|4.1 Why fins exist, and the fin equation]]
- [[ME 452 - 4.2 Solving it - exponentials, decay length 1∕m, the leaky hose|4.2 Solving it: exponentials, decay length 1/m, the leaky hose]]
- [[ME 452 - 4.3 The four tip cases - one equation, four second BCs|4.3 The four tip cases: one equation, four second BCs]]
- [[ME 452 - 4.4 Fin efficiency vs fin effectiveness (never confuse them)|4.4 Fin efficiency vs fin effectiveness (never confuse them)]]
- [[ME 452 - 4.5 Diminishing returns - tanh(mL)|4.5 Diminishing returns: tanh(mL)]]
- [[ME 452 - 4.6 Corrected length Lc|4.6 Corrected length Lc]]
- [[ME 452 - 4.7 Fin arrays, do fins ever hurt, spacing|4.7 Fin arrays, "do fins ever hurt?", spacing]]
- [[ME 452 - 4.8 Symmetry tricks, and fins on a cylinder|4.8 Symmetry tricks, and fins on a cylinder]]

## What this module is about

Sources: Bergman 8ed section 3.6 (PDF p167-186), `M4b_Fins_Remainder.md`, the  fin
quiz (`Module4_Quiz_Session_2026-10-23.md`), -#19. Notation: theta = T - T∞ (K) is the
excess temperature; Greek is spelled out (theta, eta, eps).

---

## Recap: what you must be able to derive cold

1. Fin equation from a balance on dx, to m^2 = hP/(kAc), naming each step's assumption.
2. Bi = h(t/2)/k as inside/outside series resistances, from the side-surface balance.
3. General solution; why e^(-mx) makes 1/m a decay length.
4. dq_x/dx = -hP theta: why q_x falls, and why the curve arrives flat at an adiabatic tip.
5. Case D: theta = theta_b e^(-mx), q_f = M.
6. Case B: cosh m(L-x)/cosh mL, q_f = M tanh mL, plus the energy check integrating hP theta.
7. Case A tip BC from a tip-face balance; proof q_A > q_B.
8. mL ≥ 2.65 from tanh mL ≥ 0.99 (mL > 4.6 for the profile).
9. eta_f = tanh(mL)/(mL) and why eta_f ≤ 1.
10. eps_f = R_t,b/R_t,f; sqrt(kP/(hAc)) for the infinite fin; eps_f = eta_f A_f/A_c,b.
11. ΔL = D/4 and t/2 from tip area = added side area.
12. eta_o and R_t,o from the parallel paths.
13. Fin-hurts criterion kP/(hAc) < 1 from d(q_A)/dL ∝ (1 - a^2).
14. Symmetry: 2M for a mid-wire source; 2M tanh(mL/2) for a rod between equal walls.
15. r_cr = k/h and why it is the same test as item 13.

## Equations introduced in this part

| Equation | Applies when | Units | Meaning | Source |
|---|---|---|---|---|
| d^2theta/dx^2 - m^2 theta = 0, m^2 = hP/(kAc) | 1D, steady, const k, Ac, P, h; no q̇ | m: 1/m | curvature ∝ excess T (leak vs carry) | Bergman 8ed PDF p171-172, Eqs. 3.69-3.70 |
| theta = C1 e^(mx) + C2 e^(-mx) | uniform fin | K | general solution | PDF p172, Eq. 3.71 |
| M = sqrt(hPkAc) theta_b | uniform fin | W | infinite-fin ceiling | PDF p174, Table 3.4 |
| h theta(L) = -k dtheta/dx at L | Case A | W/m^2 | tip: conduction in = convection out | PDF p172, Eq. 3.73 |
| q_f = M (sinh mL + (h/mk) cosh mL)/(cosh mL + (h/mk) sinh mL) | Case A | W | convective-tip rate | PDF p173, Eq. 3.77 |
| theta/theta_b = cosh m(L-x)/cosh mL; q_f = M tanh mL | Case B | -, W | capped hose | PDF p174, Eqs. 3.80-3.81 |
| q_f = M (cosh mL - theta_L/theta_b)/sinh mL | Case C | W | base rate only | PDF p174, Eq. 3.83 |
| theta = theta_b e^(-mx); q_f = M | Case D, mL ≥ 2.65 | K, W | nothing reaches tip | PDF p174, Eqs. 3.84-3.85 |
| eta_f = q_f/(h A_f theta_b) = tanh mL/(mL) | adiabatic straight fin | - | fraction of perfect fin | PDF p178, Eqs. 3.91-3.92 |
| eps_f = q_f/(h A_c,b theta_b) = R_t,b/R_t,f | any fin | - | fin vs no fin | PDF p177-178, Eqs. 3.86, 3.90 |
| eps_f = sqrt(kP/(hAc)) | infinite fin | - | effectiveness ceiling | PDF p177, Eq. 3.87 |
| R_t,f = theta_b/q_f = 1/(h A_f eta_f); R_t,b = 1/(h A_c,b) | any fin | K/W | fin, bare-patch resistances | PDF p178, Eqs. 3.88-3.89, 3.93 |
| Lc = L + D/4 (pin), L + t/2 (rect) | ht/k, hD/2k ≤ 0.0625 | m | tip area moved to side | PDF p179, Eqs. 3.94-3.95 |
| q_t = N eta_f h A_f theta_b + h A_b theta_b = eta_o h A_t theta_b | array, same h | W | fins parallel with prime surface | PDF p183, Eqs. 3.104-3.106 |
| eta_o = 1 - (N A_f/A_t)(1 - eta_f); R_t,o = 1/(eta_o h A_t) | array | -, K/W | array efficiency, resistance | PDF p183-184, Eqs. 3.107-3.108 |
| fin helps iff kP/(hAc) > 1 | Case A | - | from d(q_A)/dL ∝ 1 - hAc/(kP) | derived here from Eq. 3.77 |
| q_total = 2M tanh(mL/2) | rod between two Tb walls | W | two adiabatic half-fins | packet Unit 4b.5 |
| d^2theta/dr^2 + (1/r) dtheta/dr - m^2 theta = 0, m^2 = 2h/(kt) | annular fin | K/m^2 | Bessel; eta_f from chart | PDF p180 |

## Traps in this module

- **Effectiveness vs efficiency (#16).** Name the ratio. eta_f vs perfect fin, capped at 1; eps_f vs no
  fin, uncapped. eps_f < 1 is possible; eta_f > 1 is not.
- **Why eta_f ≤ 1 (#15):** q_max is a hypothetical fin all at Tb, not "the heat that entered."
- **"Approaches 1," not "gets large" (#14).**
- **eps_f < 1 does not heat the wall (#17):** it removes less than the bare patch, so it insulates.
- **Flipped headlines (#13, #18, #19):** larger m → tip **closer** to T∞ (steel); fins pay most in
  **low-h gas**. Reread the name or order you wrote against your reasoning.
- **"Flat at the tip," not "flat" (#12).**
- **"Both conduction and convection happen" is not a why (#10):** name the surface balance.
- **Case D without checking mL.** "Long" in the wording is not a license.
- **Case C:** q_f is the base rate; heat also leaves through the tip.
- **"Double L, double q":** false past mL ≈ 2; added area sits at T ≈ T∞.
- **Array areas:** include exposed A_b; don't also count the footprints under the fins.
- **Thin-fin test uses half-thickness:** Bi = h(t/2)/k.
- **Lowercase t here is fin thickness** (and time elsewhere); capital T is temperature.

---

> ← [[ME 452 - Module 3 - Steady Conduction and Thermal Circuits|previous module]] · [[ME 452 - Home|vault home]] · [[ME 452 - Module 5 - Numerical Methods (Finite Differences, Ghost Cells, MATLAB)|next module]] → · [[ME 452 - A.5 Which Tool Do I Use|which tool to use]] · [[ME 452 - A.6 The 20 Derivations to Reproduce Cold|the derivations to reproduce cold]]
