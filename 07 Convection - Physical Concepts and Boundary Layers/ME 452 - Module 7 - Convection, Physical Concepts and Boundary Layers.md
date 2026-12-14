---
course: ME 452
module: Module 7
part: Part 7
title: "Part 7 — Module 7: Convection — physical concepts and boundary layers"
tags: [me452, module-7, convection, boundary-layer, hub]
aliases: [ME 452 - Module 7, Module 7, M7, Part 7]
deck: the Module 7 slides
textbook: Bergman 8ed Ch 6 (PDF 365–408)
packet: M7_Convection_Concepts.md
up: "[[ME 452 - Home]]"
prev: "[[ME 452 - Module 6B - Transient Conduction, Spatial Effects and Semi-Infinite Solids]]"
next: "[[ME 452 - Module 8 - Convection Solution Methods (Blasius and Similarity)]]"
src: 07_M7_concepts.md
---

# ME 452 — Module 7: Convection — physical concepts and boundary layers

> [!info] Source section
> Part 7 — Module 7: Convection — physical concepts and boundary layers

> [!summary] What this module is
> What convection physically is: conduction at the wall plus advection in the fluid, the velocity and thermal boundary layers, $\mathrm{Pr}$, local versus average $h$, laminar versus turbulent.

> [!warning] Before an exam: [[ME 452 - Appendix B - Traps That Cost Marks|the traps that actually cost you marks]]

**Part 7 of 10** · **Syllabus module:** Module 7 · **Deck:** the Module 7 slides · **Book:** Bergman 8ed Ch 6 (PDF 365–408) · **TeachPacket:** M7_Convection_Concepts.md

## Units in this module

- [[ME 452 - 7.1 Convection = conduction at the wall + advection in the fluid|7.1 Convection = conduction at the wall + advection in the fluid]]
- [[ME 452 - 7.2 The velocity boundary layer - delta, and why it grows downstream|7.2 The velocity boundary layer: `delta`, and why it grows downstream]]
- [[ME 452 - 7.3 The thermal boundary layer and Pr|7.3 The thermal boundary layer and $\mathrm{Pr}$]]
- [[ME 452 - 7.4 Local and average coefficients|7.4 Local and average coefficients]]
- [[ME 452 - 7.5 Laminar, transition, turbulent — and why h jumps at transition|7.5 Laminar, transition, turbulent — and why $h$ jumps at transition]]
- [[ME 452 - 7.6 The boundary-layer equations, term by term|7.6 The boundary-layer equations, term by term]]
- [[ME 452 - 7.7 Similarity parameters - Re, Pr, Cf, Nu|7.7 Similarity parameters: $\mathrm{Re}$, $\mathrm{Pr}$, $\mathrm{Cf}$, $\mathrm{Nu}$]]
- [[ME 452 - 7.8 Boundary-layer analogies - measuring drag to get heat transfer|7.8 Boundary-layer analogies: measuring drag to get heat transfer]]

## What this module is about

Units 7.1–7.8. Sources: the Module 7 slides via `M7_Convection_Concepts.md`, Bergman 8ed Ch 6
(PDF p365–408), and his `the flow solver` sheet (wall shear from ghost-cell rows). $h$ ranges quoted from
Bergman Table 1.1 (PDF p46).

**The big picture to hold onto:** in Modules 1–6, $h$ was a number somebody handed you. This module
explains **where it comes from** — and therefore why it changes with speed, with position along a
surface, and with which fluid you use. $h$ is not a property of a fluid. It is a property of a
**flow**, and the flow organizes itself into a boundary layer.

---

## Recap: what you must be able to derive cold

1. $h = \frac{-k_f\left.\frac{dT}{dy}\right\vert_{y=0}}{T_s - T_\infty}$ from no-slip plus the fact that the wall-adjacent fluid is
   stationary, so it transfers heat by conduction.
2. $\delta(x) \sim \sqrt{\nu x/u_\infty}$ and $\frac{\delta}{L} \sim \mathrm{Re}^{-1/2}$ by **scaling** the BL momentum equation:
   inertia $\sim\frac{V^2}{L}$ balances viscous diffusion $\sim\frac{\nu V}{\delta^2}$.
3. The same scaling on the energy equation: $\delta_t \sim \sqrt{\alpha x/V}$ and $\frac{\delta}{\delta_t} \sim \mathrm{Pr}^{1/2}$.
4. $\tau_s = \mu\left.\frac{du}{dy}\right\vert_{y=0}$ decreases downstream in laminar flow, as a chain: $\delta$ up → slope down
   → $\tau_s$ down.
5. $\overline{h} = 2h(L)$ for $h_x \propto x^{-1/2}$, by doing the integral.
6. Why $h$ jumps at transition (wall gradient through a thin sublayer), and why $\mathrm{Re}$ decides
   transition (inertia vs viscous damping of disturbances).
7. $C_f$ and $\mathrm{Nu}$ from the dimensionless wall gradients, and the three readings of $\mathrm{Nu}$.
8. $\mathrm{Nu}$ vs $\mathrm{Bi}$: which $k$, and which question is being answered.
9. Reynolds analogy $C_f/2 = \mathrm{St}$ from the two conditions ($\frac{dp^{*}}{dx^{*}} \approx 0$, $\mathrm{Pr} = 1$) — and
   Chilton–Colburn $C_f/2 = \mathrm{St}\,\mathrm{Pr}^{2/3}$ as its repair.

## Equations introduced in this part

| Equation | Applies when | Units / notes | Meaning in one line | Source |
|---|---|---|---|---|
| $h = \frac{-k_f\left.\frac{dT}{dy}\right\vert_{y=0}}{T_s - T_\infty}$ | any convective surface; Newtonian fluid in the layer | $h$: $\mathrm{W/(m^2\cdot K)}$; $k_f$ is the **fluid's** | $h$ is the wall temperature gradient, normalized | Bergman 6.9 / Module7 deck |
| $\tau_s = \mu\left.\frac{du}{dy}\right\vert_{y=0}$ | Newtonian fluid, no-slip wall | $\mathrm{Pa}$ | wall shear from the velocity slope | Ch 6.1.1 |
| $\delta \sim \sqrt{\nu x/u_\infty}$, $\frac{\delta}{L} \sim \mathrm{Re}^{-1/2}$ | laminar BL, zero pressure gradient | $\mathrm{m}$ | momentum diffuses over $\sqrt{\nu \times \text{travel time}}$ | scaling of 6.24–6.25 |
| $\delta_t \sim \sqrt{\alpha x/u_\infty}$, $\frac{\delta}{\delta_t} \sim \mathrm{Pr}^{1/2}$ | laminar, same starting point | — | which diffusivity spreads faster decides which layer is thicker | Ch 6.5 |
| $\mathrm{Pr} = \frac{\nu}{\alpha}$ | any fluid | dimensionless | momentum diffusivity over heat diffusivity | 6.6 |
| $\mathrm{Re}_x = \frac{u_\infty x}{\nu}$, $\mathrm{Re}_{x,c} \approx 5\times10^{5}$ | flat plate transition | — | inertia over viscous damping | Ch 6.3 |
| $\mathrm{Pe} = \mathrm{Re}\,\mathrm{Pr}$, $\mathrm{St} = \frac{\mathrm{Nu}}{\mathrm{Re}\,\mathrm{Pr}} = \frac{h}{\rho V c_p}$ | defined from $\mathrm{Re}$, $\mathrm{Pr}$, $\mathrm{Nu}$ | — | carried vs diffused; absorbed vs available | Ch 6.5–6.6 |
| $C_f = \frac{\tau_s}{\frac{\rho V^2}{2}}$ | any external flow | — | wall shear in units of the flow's dynamic pressure | 6.8 |
| $\mathrm{Nu} = \frac{hL}{k_f}$ | any convective surface | — | convection / conduction-across-a-layer; the dimensionless wall gradient | 6.7 |
| BL equations: mass, $u\frac{\partial u}{\partial x} + v\frac{\partial u}{\partial y} = -\frac{1}{\rho}\frac{dp_\infty}{dx} + \nu\frac{\partial^2 u}{\partial y^2}$, $u\frac{\partial T}{\partial x} + v\frac{\partial T}{\partial y} = \alpha\frac{\partial^2 T}{\partial y^2} + \frac{\nu}{c_p}\left(\frac{\partial u}{\partial y}\right)^2$ | steady 2D incompressible laminar BL | — | parcel carrying momentum/heat; pressure imposed by the outer flow; diffusion across the layer; friction heating | 6.24–6.26 |
| $C_f/2 = \mathrm{St}$ (Reynolds) | $\frac{dp^*}{dx^*} \approx 0$ and $\mathrm{Pr} = 1$ | — | identical equations give identical wall gradients | 6.33 |
| $C_f/2 = \mathrm{St}\,\mathrm{Pr}^{2/3}$ (Chilton–Colburn) | $0.6 < \mathrm{Pr} < 60$, laminar or turbulent | — | the analogy repaired for real fluids | 6.35 |

## Traps in this part

- **$k_f$ in $h$ and $\mathrm{Nu}$; the solid's $k$ in $\mathrm{Bi}$.** Say which before you compute.
- **$h$ is not a fluid property.** Quoting "$h$ for air = 25" is meaningless without the flow.
- **Direction words:** $\tau_s$ and $h$ **decrease** with $x$ in the laminar region; $\delta$ and
  $\delta_t$ **increase**. Get the axis right: $x$ along the plate, $y$ away from it. (#41, #42)
- **Circular "because".** "Thinner because it develops closer to the plate" restates the answer.
  The reason must be less exposure time → less diffusion. (#43)
- **$\delta$ is a function**, $\delta(x)$ — not the product "$\delta x$".
- **Thicker layer $\neq$ lower $h$, across transition.** Gradient through the sublayer is what matters.
- **Scaling arguments must balance like with like:** inertia $\frac{V^2}{L}$ against $\frac{\nu V}{\delta^2}$ — a common
  slip is to compare $\frac{\nu V}{\delta^2}$ with $\frac{V^2}{\delta}$, which gives a different exponent.
- **No-slip is a viscous condition.** In an inviscid ([[ME 452 - Module 9 - Convective Mass Transfer|Part 9]] preview / `the flow solver`) problem the wall
  condition is *no penetration*, not *no slip*. (#45)

---

> ← [[ME 452 - Module 6B - Transient Conduction, Spatial Effects and Semi-Infinite Solids|previous module]] · [[ME 452 - Home|vault home]] · [[ME 452 - Module 8 - Convection Solution Methods (Blasius and Similarity)|next module]] → · [[ME 452 - A.5 Which Tool To Use|which tool to use]] · [[ME 452 - A.6 The 20 Derivations to Reproduce Cold|the derivations to reproduce cold]]
