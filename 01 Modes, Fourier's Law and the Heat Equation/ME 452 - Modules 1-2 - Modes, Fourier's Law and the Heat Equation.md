---
course: ME 452
module: Modules 1-2
part: Part 1
title: "Part 1 — Modules 1-2: Heat-transfer modes, rate laws, Fourier's law, the heat equation"
tags: [me452, module-1, module-2, conduction, heat-equation, hub]
aliases: [ME 452 - Modules 1-2, Module 1, Module 2, M1, M2, Part 1]
deck: "the Module 1 slides, the Module 2 slides"
textbook: "Bergman 8ed Ch 1–2 (PDF 25–54, 59–119)"
packet: M1_M2_Modes_Fourier_HeatEq.md
up: "[[ME 452 - Home]]"
next: "[[ME 452 - Module 3 - Steady Conduction and Thermal Circuits]]"
src: 01_M1_M2.md
---

# ME 452 — Modules 1-2: Heat-transfer modes, rate laws, Fourier's law, the heat equation

> [!info] Source section
> Part 1 — Modules 1-2: Heat-transfer modes, rate laws, Fourier's law, the heat equation

> [!summary] What this module is
> The base layer: the three modes, the rate laws that give every symbol its units, the energy balance, Fourier's law, k, the heat equation, radial coordinates, and the boundary/initial conditions that finish every problem.

> [!warning] Before an exam: [[ME 452 - Appendix B - Traps That Cost Marks|the traps that actually cost you marks]]

**Part 1 of 10** · **Syllabus module:** Modules 1-2 · **Deck:** the Module 1 slides, the Module 2 slides · **Book:** Bergman 8ed Ch 1–2 (PDF 25–54, 59–119) · **TeachPacket:** M1_M2_Modes_Fourier_HeatEq.md

## Units in this module

- [[ME 452 - 1.1 What heat transfer is, and the three modes|Unit 1.1: What heat transfer is, and the three modes]]
- [[ME 452 - 1.2 Rate laws, symbols and units|Unit 1.2: Rate laws, symbols and units]]
- [[ME 452 - 1.3 The energy balance (control volume and surface)|Unit 1.3: The energy balance (control volume and surface)]]
- [[ME 452 - 1.4 Radiation basics (Module 1 version)|Unit 1.4: Radiation basics (Module 1 version)]]
- [[ME 452 - 2.1 Fourier's law|Unit 2.1: Fourier's law]]
- [[ME 452 - 2.2 Thermal conductivity|Unit 2.2: Thermal conductivity]]
- [[ME 452 - 2.3 The heat equation|Unit 2.3: The heat equation]]
- [[ME 452 - 2.4 Using the heat equation backwards (given T(x))|Unit 2.4: Using the heat equation backwards (given T(x))]]
- [[ME 452 - 2.5 Radial coordinates|Unit 2.5: Radial coordinates]]
- [[ME 452 - 2.6 Boundary and initial conditions|Unit 2.6: Boundary and initial conditions]]

## What this module is about

Spine for Modules 1-4: **an energy balance plus a rate law for each way energy crosses the
boundary.** Every the first midterm question was heat equation -> integrate -> BCs -> energy check.
Capital T = temperature, lowercase t = time; read d/dx, d/dt as partials when T = T(x,t).

## Recap: what you must be able to derive cold

1. E_in = E_out at a surface (shrink the CV thickness to zero).
2. Units of k, h, sigma from the rate laws.
3. Why radiation needs kelvin.
4. Net radiation (emitted minus absorbed) and h_r by factoring.
5. q'' normal to isotherms; q_n'' = -k dT/dn.
6. The 1D heat equation on a slab dx, units-checked, terms named.
7. Cylindrical and spherical radial forms from a shell.
8. Steady, q̇ = 0: wall T linear, cylinder T = C1 ln r + C2; q constant, q'' ~ 1/r.
9. Given T(x): steady?, q̇, face fluxes with directions, energy check.
10. The convective BC at either face from in = out.
11. Two BCs per spatial direction, one IC, from derivative orders.

## Equations introduced in this part

| Equation | Applies when | Units | Meaning | Source |
|---|---|---|---|---|
| E_in - E_out + E_g = E_st | any control volume | W | in - out + made = stored | PDF p39, Eq 1.12c |
| E_st = rho cp V dT/dt | fixed mass, no phase change | W | storage rate | PDF p100 |
| E_in = E_out | any surface, even transient | W | surface stores nothing | PDF p49, Eq 1.13 |
| q'' = -k grad T; q_n'' = -k dT/dn | conduction, isotropic | W/m^2 | flux runs down the gradient | PDF p85-86, Eq 2.2-2.4 |
| q'' = h (Ts - T∞) | surface to moving fluid | W/m^2 | Newton cooling, h empirical | PDF p32, Eq 1.3a |
| h = -k_f (dT/dy at 0)/(Ts - T∞) | wall, no slip | W/(m^2 K) | fluid wall gradient | PDF p30 |
| E = eps sigma Ts^4; q''_rad = eps sigma (Ts^4 - Tsur^4) | gray surface, large surroundings, K | W/m^2 | emitted; emitted minus absorbed | PDF p33-34, Eq 1.5, 1.7 |
| h_r = eps sigma (Ts + Tsur)(Ts^2 + Tsur^2) | same, linearized | W/(m^2 K) | radiation as a coefficient | PDF p34, Eq 1.9 |
| d/dx(k dT/dx) + ... + q̇ = rho cp dT/dt | Cartesian conduction | W/m^3 | net conduction in + gen = storage | PDF p101, Eq 2.19 |
| del^2 T + q̇/k = (1/alpha) dT/dt | constant k; alpha = k/(rho cp) | K/m^2 | constant-k form | PDF p101, Eq 2.21 |
| (1/r) d/dr(k r dT/dr) + q̇ = rho cp dT/dt | cylinder, radial | W/m^3 | area 2 pi r L | PDF p103, Eq 2.26 |
| (1/r^2) d/dr(k r^2 dT/dr) + q̇ = rho cp dT/dt | sphere, radial | W/m^3 | area 4 pi r^2 | PDF p103, Eq 2.29 |
| q_phi'' = -(k/r) dT/dphi | angular direction | W/m^2 | gradient per arc length | PDF p102, Eq 2.25 |
| T = Ts; -k dT/dx = q_s''; dT/dx = 0; -k dT/dx at 0 = h (T∞ - T(0,t)) | face x = 0 | K; W/m^2 | 1st / 2nd / adiabatic / 3rd kind | PDF p107, Eq 2.31-2.34 |

## Traps in this module

1. **Sign without meaning** : say "cooling", say the direction.
2. **dT/dt vs dT/dx:** storage is the time derivative (#2); capital T, lowercase t.
3. **"No t in T(x), so steady"** (#3).
4. **Emission on the in side** (#5).
5. **Wrong face:** convection/radiation act at Ts = T(L), not T(0) (#6).
6. **Literal question:** "what equation?" means write it (#7, #21).
7. **Fourier's law is not the heat equation** (#8).
8. **h in W/m^3:** h W/(m^2 K), k W/(m K), q̇ W/m^3 (#9).
9. **Radial area:** cylinder 2 pi r L, sphere 4 pi r^2 (#11).
10. **Isotherm direction:** normal, toward **cold** (#22).
11. **"Metals conduct because dense"** (#23).
12. **Missing dx in the Taylor step** (#24).
13. **Curved steady wall profile, q̇ = 0:** must be linear (#25).
14. **Celsius in radiation.**
15. **"Insulated" = flat everywhere:** zero slope only **at** the face.
16. **Flipping one side of a BC** (#34).

---

> [[ME 452 - Home|vault home]] · [[ME 452 - Module 3 - Steady Conduction and Thermal Circuits|next module]] → · [[ME 452 - A.5 Which Tool Do I Use|which tool to use]] · [[ME 452 - A.6 The 20 Derivations to Reproduce Cold|the derivations to reproduce cold]]
