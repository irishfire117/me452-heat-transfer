---
course: ME 452
module: Module 5
part: Part 4
title: "Part 4 — Module 5: Numerical methods — finite differences, ghost cells, MATLAB"
tags: [me452, module-5, numerical-methods, finite-differences, ghost-cells, hub]
aliases: [ME 452 - Module 5, Module 5, M5, Part 4]
deck: class notes + the lecture
textbook: "Bergman 8ed not in the book; cf. Ch 4.4–4.5 and 5.10 (PDF 245–260, 328–341)"
packet: M5_Numerical.md
up: "[[ME 452 - Home]]"
prev: "[[ME 452 - Module 4 - Extended Surfaces (Fins)]]"
next: "[[ME 452 - Module 6A - Transient Conduction, Lumped Capacitance]]"
src: 04_M5_numerical.md
---

# ME 452 — Module 5: Numerical methods — finite differences, ghost cells, MATLAB

> [!info] Source section
> Part 4 — Module 5: Numerical methods — finite differences, ghost cells, MATLAB

> [!summary] What this module is
> the instructor's finite differences on cell-centred blocks with a ghost cell for every boundary condition, assembled into A T = b; then the textbook's finite-volume version for contrast.

> [!warning] Before an exam: [[ME 452 - Appendix B - Traps That Cost Marks|the traps that actually cost you marks]]

**Part 4 of 10** · **Syllabus module:** Module 5 · **Deck:** class notes + the lecture · **Book:** Bergman 8ed not in the book; cf. Ch 4.4–4.5 and 5.10 (PDF 245–260, 328–341) · **TeachPacket:** M5_Numerical.md

## Units in this module

- [[ME 452 - 5.1 The setup - blocks, not nodes (the course version)|5.1 The setup: blocks, not nodes (the course version)]]
- [[ME 452 - 5.2 The interior block equation, derived two ways|5.2 The interior block equation, derived two ways]]
- [[ME 452 - 5.3 Ghost cells and the prescribed-temperature face|5.3 Ghost cells and the prescribed-temperature face]]
- [[ME 452 - 5.4 Convection at the face (and why radiation breaks linearity)|5.4 Convection at the face (and why radiation breaks linearity)]]
- [[ME 452 - 5.5 Prescribed flux and adiabatic faces|5.5 Prescribed flux and adiabatic faces]]
- [[ME 452 - 5.6 Assembling A T = b and solving in MATLAB|5.6 Assembling A T = b and solving in MATLAB]]
- [[ME 452 - 5.7 Verification - hand solution, grid refinement, conservation|5.7 Verification: hand solution, grid refinement, conservation]]
- [[ME 452 - 5.8 The textbook's method, transient marching, and the sheets|5.8 The textbook's method, transient marching, and the sheets]]

## What this module is about

Course version first (class notes, the lecture, his .m files), then Bergman 8ed Ch 4.4-4.5
and 5.10 as the second method. Δx = block width (m), Δt = time step (s).

---

## Recap: what you must be able to derive cold

1. x_i = (i - 0.5)Δx; why no unknown sits on a face.
2. The interior row by Taylor (with error) and by block balance; telescoping conservation.
3. Dirichlet ghost 2T_s - T_1 and the -3 diagonal.
4. Convective ghost a = (2 - Bi)/(2 + Bi), b = 2BiT∞/(2 + Bi), with both limits.
5. Flux ghost T_1 + q''_0Δx/k (sign rule); adiabatic T_0 = T_1 as centred dT/dx = 0.
6. Rows 1 and N from (a, b); MATLAB assembly; A\b.
7. Ratio 4 per halving and error Δx^2q̇/(8k); heat out = total generation.
8. Eq 4.35 and Eq 4.42 by energy balance.
9. Explicit update; Fo <= 1/2, 1/4, Fo(1+Bi) <= 1/2 from non-negative weights.
10. Implicit row (5.97); the lumped equation as the Bi -> 0 sum over blocks.

## Equations introduced in this part

| Equation | Applies when | Units | Meaning | Source |
|---|---|---|---|---|
| x_i = (i - 0.5)Δx, Δx = L/N | course grid | m | unknowns at centres | Class notes M5 p1 |
| (k/Δx^2)(T_(i-1) - 2T_i + T_(i+1)) = -q̇_i | interior, steady | W/m^3 | block balance | Class notes M5 p1 |
| q''_(i+1/2) = -k(T_(i+1) - T_i)/Δx | any face | W/m^2 | centred Fourier | derived |
| T_0 = 2T_s - T_1 | given face T | °C | face = midpoint | Class notes M5 p2 |
| T_0 = [(2-Bi)/(2+Bi)]T_1 + 2BiT∞/(2+Bi) | convective face | °C | face stores nothing | Class notes M5 p4 |
| T_0 = T_1 + q''_0Δx/k; T_0 = T_1 | flux in; adiabatic | °C | slope at face | Class notes M5 p4 |
| A(1,1) = c(a-2), b(1) = -q̇_1 - c·b | generic row 1 | W/m^3 | only BC lines | the finite-difference solver code |
| error = Δx^2q̇/(8k) | parabolic T, Dirichlet | °C | 2nd-order face error | derived |
| Σ face outflow = Σq̇_iΔx | steady, any N | W/m^2 | exact conservation | derived |
| 4 neighbours + q̇Δx^2/k - 4T = 0 | 2D interior | °C | 5-point stencil | Bergman PDF p248 (4.35) |
| 2T_(m-1,n) + T_(m,n+1) + T_(m,n-1) + 2BiT∞ - 2(Bi+2)T = 0 | plane convective node | °C | half-cell balance | PDF p250 (4.42) |
| T_i^(p+1) = Fo(T_(i-1)^p + T_(i+1)^p) + (1-2Fo)T_i^p | 1D explicit | °C | march in time | PDF p329 (5.81) |
| Fo <= 1/2 (1D), 1/4 (2D); Fo(1+Bi) <= 1/2 | explicit | - | weights >= 0 | PDF p330-331 |
| (1+2Fo)T_i^(p+1) - Fo(T_(i-1)^(p+1) + T_(i+1)^(p+1)) = T_i^p | 1D implicit | °C | always stable | PDF p336 (5.97) |
| u = ∂ψ/∂y, v = -∂ψ/∂x; ψ_xx + ψ_yy = 0 | 2D inviscid | m/s | continuity built in |  |

## Traps in this module

- **Node on the boundary:** T_1 is at Δx/2; the face is (T_0 + T_1)/2. T_1 = T_s makes
  the scheme first-order (ratio 2).
- **-3 is Dirichlet only.** Convection gives c(a - 2), adiabatic -c.
- **RHS = -q̇_i plus knowns only.** A T_i on the right is a red flag (#37).
- **Arrow first; never flip only the convection side** (#34).
- **q̇ (W/m^3) vs q'' (W/m^2):** on 11/17 a 2 W/m^2 flux was read as "T_L = 2".
- **Error ∝ Δx^2; unknowns ∝ N, N^2, N^3** (#33).
- **"Why" = an operation** ("substituting the ghost puts -T_1 on the diagonal"), not
  an activity (#32, #37). A block hotter than both neighbours **loses** heat (#36).
- **Convective node:** Fo(1 + Bi) <= 1/2 is stricter than Fo <= 1/2.
- **Radiation BC:** T^4 in kelvin, nonlinear; linearize with h_r and iterate.

---

> ← [[ME 452 - Module 4 - Extended Surfaces (Fins)|previous module]] · [[ME 452 - Home|vault home]] · [[ME 452 - Module 6A - Transient Conduction, Lumped Capacitance|next module]] → · [[ME 452 - A.5 Which Tool Do I Use|which tool to use]] · [[ME 452 - A.6 The 20 Derivations to Reproduce Cold|the derivations to reproduce cold]]
