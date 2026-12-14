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

Symbols: $T$ temperature (K or C); $k$ $\mathrm{W/(m\cdot K)}$; $h$ $\mathrm{W/(m^2\cdot K)}$; $q\ \mathrm{W}$; $q'$ $\mathrm{W/m}$; $q''$ $\mathrm{W/m^2}$;
$\dot{q}$ $\mathrm{W/m^3}$. Everything is steady, so time $t$ never appears.

---

## Recap: what you must be able to derive cold

1. Plane wall, $\dot{q} = 0$, const $k$: linear $T$, $q'' = \frac{k(T_{s,1} - T_{s,2})}{L}$, and why $q$ is constant.
2. $k(T)$ wall: $k\frac{dT}{dx} = -q''$; $\frac{d^2T}{dx^2} = -\frac{\frac{dk}{dT}\left(\frac{dT}{dx}\right)^2}{k}$; $q'' = \frac{k_m(T_{s,1} - T_{s,2})}{L}$.
3. Series circuit from "same $q$ through each element"; $UA = 1/R_{tot}$; marching to $T_{s,1}$, $T_{s,2}$.
4. Side-by-side wall bounds: adding paths (isothermal) vs removing paths (adiabatic).
5. Cylinder: $kr\frac{dT}{dr} = C_1$ -> $q_r$ const, $q'' \propto 1/r$, ln profile, $R = \frac{\ln(r_2/r_1)}{2\pi L k}$.
6. Sphere: $kr^2\frac{dT}{dr} = C_1$ -> 1/r profile, $R = \frac{1/r_1 - 1/r_2}{4\pi k}$, limit $\frac{1}{4\pi k r_1}$.
7. Critical radius: $\frac{dR'_{tot}}{dr} = 0$ -> $k/h$ (cylinder), $2k/h$ (sphere), plus the sign check.
8. Generating slab: parabola, $T_{\max}$, $q''(x) = \dot{q}x$, $T_s$ by global balance, closing check.
9. Generating cylinder/sphere: $C_1 = 0$ at $r = 0$, $T_s$ via $V/A_s$, parabolas.
10. Hollow generating cylinder (ln r term survives); core + sleeve circuit with $q = \dot{q}V_{core}$.

## Equations introduced in this part

| Equation | Applies when | Units | Meaning | Source |
|---|---|---|---|---|
| $T(x) = T_{s,1} + (T_{s,2} - T_{s,1})\frac{x}{L}$ | slab, steady, $\dot{q} = 0$, const $k$ | $\mathrm{K}$ | linear profile | Bergman Eq 3.3, PDF p125 |
| $q''_x = \frac{k(T_{s,1} - T_{s,2})}{L}$ | same | $\mathrm{W/m^2}$ | flux constant in $x$ | Eq 3.5, PDF p126 |
| $q'' = \frac{k_m(T_{s,1} - T_{s,2})}{L}$, $k_m = k(T_{mean})$ | slab, $k = k_0(1 + \beta T)$ | $\mathrm{W/m^2}$ | use $k$ at mean $T$ | from Eq 3.26, PDF p146 |
| $R = \frac{L}{kA}$, $\frac{1}{hA}$, $\frac{1}{h_rA}$, $\frac{R''_{tc}}{A}$ | element with $\dot{q} = 0$ | $\mathrm{K/W}$ | drop per watt | Eqs 3.6, 3.9, 3.13, 3.20, PDF p126-129 |
| $q = \frac{T_{\infty,1} - T_{\infty,2}}{R_{tot}}$, $R_{tot} = \sum R$ | series, $\dot{q} = 0$ | $\mathrm{W}$ | drops add, $q$ common | Eqs 3.11-3.14, PDF p127-128 |
| $UA = 1/R_{tot}$; $U_1A_1 = U_2A_2 = \cdots$ | any circuit | $\mathrm{W/K}$ | only UA is fixed | Eqs 3.17-3.19, PDF p128-129; Eq 3.37, PDF p151 |
| $R''_{tc} = \frac{T_A - T_B}{q''}$ | interface (measured) | $\mathrm{m^2\cdot K/W}$ | interface jump | Eq 3.20, PDF p129 |
| $T(r) = \frac{(T_{s,1} - T_{s,2})\ln(r/r_2)}{\ln(r_1/r_2)} + T_{s,2}$ | tube wall, $\dot{q} = 0$, const $k$ | $\mathrm{K}$ | log profile | Eq 3.31, PDF p150 |
| $q_r = \frac{2\pi L k(T_{s,1} - T_{s,2})}{\ln(r_2/r_1)}$ | same | $\mathrm{W}$ | $q_r$ const, $q'' \propto 1/r$ | Eq 3.32, PDF p150 |
| $R = \frac{\ln(r_2/r_1)}{2\pi L k}$; $R' = \frac{\ln(r_2/r_1)}{2\pi k}$ | same | $\mathrm{K/W}$; $\mathrm{m\cdot K/W}$ | shell sum | Eq 3.33, PDF p150 |
| $R'_{conv} = \frac{1}{2\pi r h}$ | tube film | $\mathrm{m\cdot K/W}$ | film per length | Ex 3.6, PDF p152 |
| $T(r) = T_{s,1} - (T_{s,1} - T_{s,2})\frac{1 - r_1/r}{1 - r_1/r_2}$ | spherical shell, $\dot{q} = 0$ | $\mathrm{K}$ | 1/r profile | Table 3.3, PDF p156 |
| $R = \frac{1/r_1 - 1/r_2}{4\pi k} \to \frac{1}{4\pi k r_1}$ | shell; $r_2 \to \infty$ | $\mathrm{K/W}$ | finite in infinite medium | Eqs 3.40-3.41, PDF p155 |
| $r_{cr} = k_{ins}/h$ (cyl), $2k_{ins}/h$ (sphere) | insulated wire/sphere, const $h$ | $\mathrm{m}$ | radius of MAX loss | Ex 3.6, PDF p153; Table 3.3, PDF p156 |
| $\dot{q} = I^2R_e/V$ | uniform Joule heating | $\mathrm{W/m^3}$ | generation per volume | Eq 3.43, PDF p156 |
| $T(x) = T_s + \frac{\dot{q}L^2}{2k}\left(1 - \frac{x^2}{L^2}\right)$; $T_{\max} = T_s + \frac{\dot{q}L^2}{2k}$ | slab, uniform $\dot{q}$, $\frac{dT}{dx} = 0$ at $x = 0$ | $\mathrm{K}$ | parabola, max at center | Eqs 3.47-3.48, PDF p157-158 |
| $q''(x) = \dot{q}x$ | same | $\mathrm{W/m^2}$ | flux builds with $x$ | derived from Eq 3.47 |
| $T_s = T_\infty + \frac{\dot{q}L}{h}$ | same, convective face | $\mathrm{K}$ | generated = convected | Eq 3.51, PDF p158 |
| $T(r) = T_s + \frac{\dot{q}r_o^2}{4k}\left(1 - \frac{r^2}{r_o^2}\right)$; $T_s = T_\infty + \frac{\dot{q}r_o}{2h}$ | solid cylinder, uniform $\dot{q}$ | $\mathrm{K}$ | $V/A_s = r_o/2$ | Eqs 3.58, 3.60, PDF p163 |
| $T(r) = T_s + \frac{\dot{q}r_o^2}{6k}\left(1 - \frac{r^2}{r_o^2}\right)$; $T_s = T_\infty + \frac{\dot{q}r_o}{3h}$ | solid sphere, uniform $\dot{q}$ | $\mathrm{K}$ | $V/A_s = r_o/3$ | the Module 3 slides via packet; derived here |
| $T = -\frac{\dot{q}r^2}{4k} + C_1\ln r + C_2$ | hollow cylinder with $\dot{q}$ | $\mathrm{K}$ | ln term survives | Eq 3.56, Ex 3.8, PDF p162-166 |
| $q' = \dot{q}\pi r_1^2$ through outer layers | $\dot{q} = 0$ layers around a core | $\mathrm{W/m}$ | circuit outside the core | Practice P9; Ex 3.7, PDF p158-162 |

## Traps in this module

- **$k(T)$ slope side** (#26): write $\left|\frac{dT}{dx}\right| = \frac{q''}{k}$ first. Larger $k$ means a smaller slope.
- **Series vs parallel** (#27): in series, $R_{tot}$ exceeds the largest $R$. Radiation goes in
  parallel with convection.
- **Forgotten $1/(hA)$** on a fluid side. Writing $L/h$ or $1/k$ fails the units check.
- **2D cause** (#28): name the $y$-direction temperature difference, not "thin walls."
- **Cylinder area** (#11): $2\pi r L$ ($\propto r$). $\pi r^2$ is the cross-section; $4\pi r^2$ is the sphere.
- **"U = 5" with no area**: state the reference area.
- **Sphere limit** (#30, #31): the meaning is "finite, nonzero $q$, so steady state is
  possible." What converges is the resistance sum, not the flux.
- **"Curved means generation"** holds for the plane wall only.
- **Generating region in a circuit**: never. Only $\dot{q} = 0$ layers outside it, carrying $\dot{q}V_{core}$.
- **"Flat at the insulated face"**: the slope is zero AT the face, not everywhere.
- **Heat-equation form** (#29): $\frac{d}{dx}\left(-kA\frac{dT}{dx}\right) = 0$ is $\frac{dq}{dx} = 0$, not the heat-equation
  form. Write "$\dot{q} = 0$" explicitly. Capital $T$ always, never "$t(x)$."
- **Multi-condition "is this possible"** (the first midterm ): give one verdict per condition.
  Do not let a later failure flip an earlier pass.
- **Cancelling $x^2$ against $L^2$** (the first midterm ): $x$ is the variable; $L$ is a constant.

---

> ← [[ME 452 - Modules 1-2 - Modes, Fourier's Law and the Heat Equation|previous module]] · [[ME 452 - Home|vault home]] · [[ME 452 - Module 4 - Extended Surfaces (Fins)|next module]] → · [[ME 452 - A.5 Which Tool To Use|which tool to use]] · [[ME 452 - A.6 The 20 Derivations to Reproduce Cold|the derivations to reproduce cold]]
