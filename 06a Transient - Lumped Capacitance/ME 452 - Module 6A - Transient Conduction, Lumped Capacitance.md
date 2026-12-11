---
course: ME 452
module: Module 6A
part: Part 5
title: "Part 5 — Module 6A: Transient conduction — the lumped capacitance method, Biot and Fourier numbers"
tags: [me452, module-6, transient-conduction, lumped-capacitance, hub]
aliases: [ME 452 - Module 6A, Module 6A, Part 5]
deck: the Module 6 slides (image-only deck)
textbook: Bergman 8ed Ch 5.1–5.3 (PDF 278–296)
packet: "M6_Transient.md, M6_Coverage.md"
up: "[[ME 452 - Home]]"
prev: "[[ME 452 - Module 5 - Numerical Methods (Finite Differences, Ghost Cells, MATLAB)]]"
next: "[[ME 452 - Module 6B - Transient Conduction, Spatial Effects and Semi-Infinite Solids]]"
src: 05_M6a_lumped.md
---

# ME 452 — Module 6A: Transient conduction — the lumped capacitance method, Biot and Fourier numbers

> [!info] Source section
> Part 5 — Module 6A: Transient conduction — the lumped capacitance method, Biot and Fourier numbers

> [!summary] What this module is
> Transient conduction with one temperature: derive the lumped ODE from the heat equation, integrate to an exponential with time constant tau, and check validity with Bi = h Lc/k.

> [!warning] Before an exam: [[ME 452 - Appendix B - Traps That Cost Marks|the traps that actually cost you marks]]

**Part 5 of 10** · **Syllabus module:** Module 6A · **Deck:** the Module 6 slides (image-only deck) · **Book:** Bergman 8ed Ch 5.1–5.3 (PDF 278–296) · **TeachPacket:** M6_Transient.md, M6_Coverage.md

## Units in this module

- [[ME 452 - 6.0 Why transient is different, and where the lumped equation comes from|Unit 6.0 — Why transient is different, and where the lumped equation comes from]]
- [[ME 452 - 6.1 Solving the lumped ODE - exponential decay and the time constant|Unit 6.1 — Solving the lumped ODE: exponential decay and the time constant]]
- [[ME 452 - 6.2 When is lumped valid - The Biot number|Unit 6.2 — When is lumped valid? The Biot number]]
- [[ME 452 - 6.3 Thermal diffusivity and the Fourier number|Unit 6.3 — Thermal diffusivity and the Fourier number]]

## What this module is about

Scope: Bergman 8ed 5.1-5.3 (PDF p278-296), the Module 6 slides 2-9, the the lecture, booklet p2.

Notation. **Capital T = temperature (K or C). Lowercase t = time (s).** rho (kg/m^3), c_p
(J/kg.K), V (m^3), A_s = surface area (m^2), h (W/m^2.K), k = conductivity of the SOLID (W/m.K),
q̇ (W/m^3), T∞ = fluid temperature, Tsur = radiating surroundings, eps = emissivity (-),
sigma = 5.67e-8 W/m^2.K^4. Bergman writes c for c_p in Chapter 5; a solid is effectively
incompressible, so c_p = c_v = c.

---

## Recap: what you must be able to derive cold

1. Why a transient needs an IC plus two BCs per direction (6.0.1).
2. The 7-step chain from (1) to (6), Gauss on conduction only, outward surface balance, T pulled
   out last, then the sign check (6.0.2-6.0.3).
3. T_final = T∞ + q̇V/(h A_s) from dT/dt = 0, **as an equation** (6.0.4).
4. Separation → exp(-t/tau), tau = R_t C_t, t = tau ln(theta_i/theta), 63/95/99% (6.1.1).
5. No overshoot, from the ODE and from the physics (6.1.2).
6. Q(t) two ways: integrating q, and the whole-process balance (13) (6.1.3).
7. (14); the b/a shift → (15), (16); deep-space (17); h_r factorization (6.1.4).
8. Bi = R_cond/R_conv from the wall balance; Lc for wall, cylinder, sphere (6.2).
9. tau = rho c_p D/(6h); doubling D or raising h → tau and Bi (6.2.4).
10. alpha from (1), t_d ~ Lc^2/alpha, exponent = Bi.Fo (6.3).

## Equations introduced in this part

| Equation | Applies when | Units | Meaning | Source |
|---|---|---|---|---|
| rho c_p V dT/dt = q̇V - h A_s (T - T∞) | Bi < 0.1, T∞ const | W | storage = generation - convection | the lecture; Bergman Eq 5.2, PDF p279 |
| theta/theta_i = exp(-t/tau); t = tau ln(theta_i/theta) | lumped, q̇ = 0 | -, s | exponential decay; time to a given T | Eqs 5.5-5.6, PDF p280; slide 3 |
| tau = rho c_p V/(h A_s) = R_t C_t | lumped | s | capacitance x convection resistance | Eq 5.7, PDF p280; slide 5 |
| Q = rho c_p V theta_i (1 - exp(-t/tau)) | lumped, q̇ = 0 | J | heat released by time t | Eq 5.8a, PDF p281; slide 4 |
| rho c_p V (T - Ti) = q̇V t - ∫0^t h A_s (T - T∞) dt | any lumped process | J | integrated storage = integrated transfers | (6) integrated |
| T_final = T∞ + q̇V/(h A_s) | const q̇ | K | convection removes what is generated | dT/dt = 0 in (6) |
| rho c_p V dT/dt = q_s''A_s,h + q̇V - [h(T - T∞) + eps sigma(T^4 - Tsur^4)]A_s(c,r) | general lumped | W | heater + generation - conv - rad | Eq 5.15, PDF p285; booklet p2 |
| (T - T∞ - b/a)/(Ti - T∞ - b/a) = exp(-a t), a = 1/tau, b = (q_s''A_s,h + q̇V)/(rho c_p V) | no radiation | - | decay toward T∞ + b/a | Eq 5.24, PDF p287 |
| t = rho c_p V/(3 eps A_s,r sigma) (1/T^3 - 1/Ti^3) | radiation only, Tsur = 0 | s | cooling time to deep space | Eq 5.19, PDF p286 |
| h_r = eps sigma (T + Tsur)(T^2 + Tsur^2) | linearized radiation | W/m^2.K | radiation as a conductance | booklet p1; PDF p289-290 |
| Bi = h Lc/k = R_cond/R_conv < 0.1; Lc = V/A_s (L, ro/2, ro/3) | lumped validity | - | inside drop / outside drop | Eqs 5.9-5.10, PDF p281-283; slides 6, 8 |
| alpha = k/(rho c_p) | conduction | m^2/s | conduction / storage per volume | booklet p1 |
| Fo = alpha t/Lc^2; theta/theta_i = exp(-Bi Fo) | transient; lumped | - | time in diffusion times | Eqs 5.12-5.13, PDF p283; slide 9 |

## Traps in this module

- **T vs t.** dT/dt contains both. Check every line.
- **Convection sign** (#40, #34). Heat leaving a hot body is -h A_s (T - T∞); +h theta A_s makes
  a hot ball heat itself. Check: q̇ = 0, T > T∞ → dT/dt < 0.
- **Describing instead of writing** (#40). "Levels off above T∞" is half credit; write
  T_final = T∞ + q̇V/(h A_s).
- **Answering the old setup** (#40). On "New setup:" or "now with...", underline the change and
  rerun the chain.
- **Gauss converts conduction only** (#38). **"Uniform" in space, not time** (#39).
- **h and tau move oppositely**; a bigger h also means a bigger Bi.
- **Whose k?** Bi uses the solid's k; Nu uses the fluid's.
- **Wrong Lc.** Half-thickness for a two-sided wall, full thickness if one face is insulated,
  ro/2 for a cylinder, ro/3 = D/6 for a sphere. Never the diameter.
- **A_s vs V** in tau: V on top; units must give s. **Kelvin** in T^4 and h_r.
- **Heating problems**: theta and theta_i are both negative; leave the signs alone.
- **Undershoot**: give the operation (slope ∝ theta; convection is zero at T∞), not "it's lumped."
- **Thick wall**: at fixed Fo, t ~ L^2. Double the thickness means 4x the time.

---

> ← [[ME 452 - Module 5 - Numerical Methods (Finite Differences, Ghost Cells, MATLAB)|previous module]] · [[ME 452 - Home|vault home]] · [[ME 452 - Module 6B - Transient Conduction, Spatial Effects and Semi-Infinite Solids|next module]] → · [[ME 452 - A.5 Which Tool Do I Use|which tool to use]] · [[ME 452 - A.6 The 20 Derivations to Reproduce Cold|the derivations to reproduce cold]]
