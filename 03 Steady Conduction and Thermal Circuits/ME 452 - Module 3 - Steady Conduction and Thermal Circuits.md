---
course: ME 452
module: Module 3
part: Part 2
title: "Part 2 — Module 3: One-dimensional steady-state conduction and thermal circuits"
tags: [me452, module-3, steady-conduction, thermal-resistance, hub]
aliases: [ME 452 - Module 3, Module 3, M3, Part 2]
deck: "the Module 3 slides, the Module 3 slides"
textbook: Bergman 8ed Ch 3.1–3.5 (PDF 124–166)
packet: M3_1D_Steady_Conduction.md
up: "[[ME 452 - Home]]"
prev: "[[ME 452 - Modules 1-2 - Modes, Fourier's Law and the Heat Equation]]"
next: "[[ME 452 - Module 4 - Extended Surfaces (Fins)]]"
src: 02_M3_steady.md
---

# ME 452 — Module 3: One-dimensional steady-state conduction and thermal circuits

> [!info] Source section
> Part 2 — Module 3: One-dimensional steady-state conduction and thermal circuits

> [!summary] What this module is
> Steady 1-D conduction: integrate the heat equation, apply the two BCs, then read the answer as a resistance circuit. Where there is generation, the answer stays a profile and no circuit is allowed.

> [!warning] Before an exam: [[ME 452 - Appendix B - Traps That Cost Marks|the traps that actually cost you marks]]

**Part 2 of 10** · **Syllabus module:** Module 3 · **Deck:** the Module 3 slides, the Module 3 slides · **Book:** Bergman 8ed Ch 3.1–3.5 (PDF 124–166) · **TeachPacket:** M3_1D_Steady_Conduction.md

## Units in this module

- [[ME 452 - 3.1 The method, and the plane wall without generation|3.1 The method, and the plane wall without generation]]
- [[ME 452 - 3.2 Thermal resistances and circuits|3.2 Thermal resistances and circuits]]
- [[ME 452 - 3.3 Series-parallel (side-by-side) composite walls|3.3 Series-parallel (side-by-side) composite walls]]
- [[ME 452 - 3.4 Cylindrical wall|3.4 Cylindrical wall]]
- [[ME 452 - 3.5 Spherical shell|3.5 Spherical shell]]
- [[ME 452 - 3.6 Critical radius of insulation (textbook bonus, Bergman Example 3.6, PDF p151-154)|3.6 Critical radius of insulation (textbook bonus, Bergman Example 3.6, PDF p151-154)]]
- [[ME 452 - 3.7 Generation in a plane wall|3.7 Generation in a plane wall]]
- [[ME 452 - 3.8 Generation in radial systems|3.8 Generation in radial systems]]

## What this module is about

[[ME 452 - Module 3 - Steady Conduction and Thermal Circuits|Module 3]] solves the [[ME 452 - Modules 1-2 - Modes, Fourier's Law and the Heat Equation|Part 1]] heat equation for a plane wall, a cylinder and a sphere. Without
generation the answers become resistances. With generation they stay as profiles. Every
the first midterm question had this shape: heat equation -> integrate -> BCs -> energy-balance check.
Sources: Bergman 8ed Ch 3.1-3.5 (PDF p124-166); the Module 3 slides / the Module 3 slides via
`M3_1D_Steady_Conduction.md`; practice problems P5, P9.

Symbols: T temperature (K or C); k W/(m·K); h W/(m^2·K); q W; q' W/m; q'' W/m^2;
q̇ W/m^3. Everything is steady, so time t never appears.

---

## Recap: what you must be able to derive cold

1. Plane wall, q̇ = 0, const k: linear T, q'' = k(Ts,1 - Ts,2)/L, and why q is constant.
2. k(T) wall: k dT/dx = -q''; d2T/dx2 = -(dk/dT)(dT/dx)^2/k; q'' = k_m (Ts,1 - Ts,2)/L.
3. Series circuit from "same q through each element"; UA = 1/R_tot; marching to Ts,1, Ts,2.
4. Side-by-side wall bounds: adding paths (isothermal) vs removing paths (adiabatic).
5. Cylinder: k r dT/dr = C1 -> q_r const, q'' ∝ 1/r, ln profile, R = ln(r2/r1)/(2 pi L k).
6. Sphere: k r^2 dT/dr = C1 -> 1/r profile, R = (1/r1 - 1/r2)/(4 pi k), limit 1/(4 pi k r1).
7. Critical radius: dR'_tot/dr = 0 -> k/h (cylinder), 2k/h (sphere), plus the sign check.
8. Generating slab: parabola, T_max, q''(x) = q̇ x, Ts by global balance, closing check.
9. Generating cylinder/sphere: C1 = 0 at r = 0, Ts via V/A_s, parabolas.
10. Hollow generating cylinder (ln r term survives); core + sleeve circuit with q = q̇ V_core.

## Equations introduced in this part

| Equation | Applies when | Units | Meaning | Source |
|---|---|---|---|---|
| T(x) = Ts,1 + (Ts,2 - Ts,1) x/L | slab, steady, q̇ = 0, const k | K | linear profile | Bergman Eq 3.3, PDF p125 |
| q''_x = k(Ts,1 - Ts,2)/L | same | W/m^2 | flux constant in x | Eq 3.5, PDF p126 |
| q'' = k_m (Ts,1 - Ts,2)/L, k_m = k(T_mean) | slab, k = k0(1 + beta T) | W/m^2 | use k at mean T | from Eq 3.26, PDF p146 |
| R = L/(kA), 1/(hA), 1/(h_r A), R''_tc/A | element with q̇ = 0 | K/W | drop per watt | Eqs 3.6, 3.9, 3.13, 3.20, PDF p126-129 |
| q = (T∞,1 - T∞,2)/R_tot, R_tot = sum R | series, q̇ = 0 | W | drops add, q common | Eqs 3.11-3.14, PDF p127-128 |
| UA = 1/R_tot; U1 A1 = U2 A2 = ... | any circuit | W/K | only UA is fixed | Eqs 3.17-3.19, PDF p128-129; Eq 3.37, PDF p151 |
| R''_tc = (T_A - T_B)/q'' | interface (measured) | m^2·K/W | interface jump | Eq 3.20, PDF p129 |
| T(r) = (Ts,1 - Ts,2) ln(r/r2)/ln(r1/r2) + Ts,2 | tube wall, q̇ = 0, const k | K | log profile | Eq 3.31, PDF p150 |
| q_r = 2 pi L k (Ts,1 - Ts,2)/ln(r2/r1) | same | W | q_r const, q'' ∝ 1/r | Eq 3.32, PDF p150 |
| R = ln(r2/r1)/(2 pi L k); R' = ln(r2/r1)/(2 pi k) | same | K/W; m·K/W | shell sum | Eq 3.33, PDF p150 |
| R'_conv = 1/(2 pi r h) | tube film | m·K/W | film per length | Ex 3.6, PDF p152 |
| T(r) = Ts,1 - (Ts,1 - Ts,2)(1 - r1/r)/(1 - r1/r2) | spherical shell, q̇ = 0 | K | 1/r profile | Table 3.3, PDF p156 |
| R = (1/r1 - 1/r2)/(4 pi k) -> 1/(4 pi k r1) | shell; r2 -> infinity | K/W | finite in infinite medium | Eqs 3.40-3.41, PDF p155 |
| r_cr = k_ins/h (cyl), 2 k_ins/h (sphere) | insulated wire/sphere, const h | m | radius of MAX loss | Ex 3.6, PDF p153; Table 3.3, PDF p156 |
| q̇ = I^2 R_e/V | uniform Joule heating | W/m^3 | generation per volume | Eq 3.43, PDF p156 |
| T(x) = Ts + (q̇ L^2/2k)(1 - x^2/L^2); T_max = Ts + q̇ L^2/(2k) | slab, uniform q̇, dT/dx = 0 at x = 0 | K | parabola, max at center | Eqs 3.47-3.48, PDF p157-158 |
| q''(x) = q̇ x | same | W/m^2 | flux builds with x | derived from Eq 3.47 |
| Ts = T∞ + q̇ L/h | same, convective face | K | generated = convected | Eq 3.51, PDF p158 |
| T(r) = Ts + (q̇ ro^2/4k)(1 - r^2/ro^2); Ts = T∞ + q̇ ro/(2h) | solid cylinder, uniform q̇ | K | V/A_s = ro/2 | Eqs 3.58, 3.60, PDF p163 |
| T(r) = Ts + (q̇ ro^2/6k)(1 - r^2/ro^2); Ts = T∞ + q̇ ro/(3h) | solid sphere, uniform q̇ | K | V/A_s = ro/3 | the Module 3 slides via packet; derived here |
| T = -q̇ r^2/(4k) + C1 ln r + C2 | hollow cylinder with q̇ | K | ln term survives | Eq 3.56, Ex 3.8, PDF p162-166 |
| q' = q̇ pi r1^2 through outer layers | q̇ = 0 layers around a core | W/m | circuit outside the core | Practice P9; Ex 3.7, PDF p158-162 |

## Traps in this module

- **k(T) slope side** (#26): write |dT/dx| = q''/k first. Larger k means a smaller slope.
- **Series vs parallel** (#27): in series, R_tot exceeds the largest R. Radiation goes in
  parallel with convection.
- **Forgotten 1/(hA)** on a fluid side. Writing L/h or 1/k fails the units check.
- **2D cause** (#28): name the y-direction temperature difference, not "thin walls."
- **Cylinder area** (#11): 2 pi r L (∝ r). pi r^2 is the cross-section; 4 pi r^2 is the sphere.
- **"U = 5" with no area**: state the reference area.
- **Sphere limit** (#30, #31): the meaning is "finite, nonzero q, so steady state is
  possible." What converges is the resistance sum, not the flux.
- **"Curved means generation"** holds for the plane wall only.
- **Generating region in a circuit**: never. Only q̇ = 0 layers outside it, carrying q̇ V_core.
- **"Flat at the insulated face"**: the slope is zero AT the face, not everywhere.
- **Heat-equation form** (#29): d/dx(-kA dT/dx) = 0 is dq/dx = 0, not the heat-equation
  form. Write "q̇ = 0" explicitly. Capital T always, never "t(x)."
- **Multi-condition "is this possible"** (the first midterm ): give one verdict per condition.
  Do not let a later failure flip an earlier pass.
- **Cancelling x^2 against L^2** (the first midterm ): x is the variable; L is a constant.

---

> ← [[ME 452 - Modules 1-2 - Modes, Fourier's Law and the Heat Equation|previous module]] · [[ME 452 - Home|vault home]] · [[ME 452 - Module 4 - Extended Surfaces (Fins)|next module]] → · [[ME 452 - A.5 Which Tool Do I Use|which tool to use]] · [[ME 452 - A.6 The 20 Derivations to Reproduce Cold|the derivations to reproduce cold]]
