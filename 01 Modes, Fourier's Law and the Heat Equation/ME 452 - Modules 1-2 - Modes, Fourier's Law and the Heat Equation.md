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
> The base layer: the three modes, the rate laws that give every symbol its units, the energy balance, Fourier's law, $k$, the heat equation, radial coordinates, and the boundary/initial conditions that finish every problem.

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
Capital $T$ = temperature, lowercase $t$ = time; read $d/dx$, $d/dt$ as partials when $T = T(x,t)$.

## Recap: what you must be able to derive cold

1. $E_{in} = E_{out}$ at a surface (shrink the CV thickness to zero).
2. Units of $k$, $h$, $\sigma$ from the rate laws.
3. Why radiation needs kelvin.
4. Net radiation (emitted minus absorbed) and $h_r$ by factoring.
5. $q''$ normal to isotherms; $q''_n = -k\frac{dT}{dn}$.
6. The 1D heat equation on a slab $dx$, units-checked, terms named.
7. Cylindrical and spherical radial forms from a shell.
8. Steady, $\dot{q} = 0$: wall $T$ linear, cylinder $T = C_1\ln r + C_2$; $q$ constant, $q'' \sim 1/r$.
9. Given $T(x)$: steady?, $\dot{q}$, face fluxes with directions, energy check.
10. The convective BC at either face from in = out.
11. Two BCs per spatial direction, one IC, from derivative orders.

## Equations introduced in this part

| Equation | Applies when | Units | Meaning | Source |
|---|---|---|---|---|
| $E_{in} - E_{out} + E_g = E_{st}$ | any control volume | $\mathrm{W}$ | in - out + made = stored | PDF p39, Eq 1.12c |
| $E_{st} = \rho c_p V\frac{dT}{dt}$ | fixed mass, no phase change | $\mathrm{W}$ | storage rate | PDF p100 |
| $E_{in} = E_{out}$ | any surface, even transient | $\mathrm{W}$ | surface stores nothing | PDF p49, Eq 1.13 |
| $q'' = -k\nabla T$; $q''_n = -k\frac{dT}{dn}$ | conduction, isotropic | $\mathrm{W/m^2}$ | flux runs down the gradient | PDF p85-86, Eq 2.2-2.4 |
| $q'' = h(T_s - T_\infty)$ | surface to moving fluid | $\mathrm{W/m^2}$ | Newton cooling, $h$ empirical | PDF p32, Eq 1.3a |
| $h = \dfrac{-k_f\,\frac{dT}{dy}\big\vert_{y=0}}{T_s - T_\infty}$ | wall, no slip | $\mathrm{W/(m^2\cdot K)}$ | fluid wall gradient | PDF p30 |
| $E = \varepsilon\sigma T_s^4$; $q''_{rad} = \varepsilon\sigma(T_s^4 - T_{sur}^4)$ | gray surface, large surroundings, $\mathrm{K}$ | $\mathrm{W/m^2}$ | emitted; emitted minus absorbed | PDF p33-34, Eq 1.5, 1.7 |
| $h_r = \varepsilon\sigma(T_s + T_{sur})(T_s^2 + T_{sur}^2)$ | same, linearized | $\mathrm{W/(m^2\cdot K)}$ | radiation as a coefficient | PDF p34, Eq 1.9 |
| $\frac{d}{dx}\left(k\frac{dT}{dx}\right) + \cdots + \dot{q} = \rho c_p\frac{dT}{dt}$ | Cartesian conduction | $\mathrm{W/m^3}$ | net conduction in + gen = storage | PDF p101, Eq 2.19 |
| $\nabla^2 T + \frac{\dot{q}}{k} = \frac{1}{\alpha}\frac{dT}{dt}$ | constant $k$; $\alpha = \frac{k}{\rho c_p}$ | $\mathrm{K/m^2}$ | constant-$k$ form | PDF p101, Eq 2.21 |
| $\frac{1}{r}\frac{d}{dr}\left(kr\frac{dT}{dr}\right) + \dot{q} = \rho c_p\frac{dT}{dt}$ | cylinder, radial | $\mathrm{W/m^3}$ | area $2\pi r L$ | PDF p103, Eq 2.26 |
| $\frac{1}{r^2}\frac{d}{dr}\left(kr^2\frac{dT}{dr}\right) + \dot{q} = \rho c_p\frac{dT}{dt}$ | sphere, radial | $\mathrm{W/m^3}$ | area $4\pi r^2$ | PDF p103, Eq 2.29 |
| $q''_\phi = -\frac{k}{r}\frac{dT}{d\phi}$ | angular direction | $\mathrm{W/m^2}$ | gradient per arc length | PDF p102, Eq 2.25 |
| $T = T_s$; $-k\frac{dT}{dx} = q''_s$; $\frac{dT}{dx} = 0$; $-k\frac{dT}{dx}\big\vert_{x=0} = h(T_\infty - T(0,t))$ | face $x = 0$ | $\mathrm{K}$; $\mathrm{W/m^2}$ | 1st / 2nd / adiabatic / 3rd kind | PDF p107, Eq 2.31-2.34 |

## Traps in this module

1. **Sign without meaning** : say "cooling", say the direction.
2. **$dT/dt$ vs $dT/dx$:** storage is the time derivative (#2); capital $T$, lowercase $t$.
3. **"No $t$ in $T(x)$, so steady**" (#3).
4. **Emission on the in side** (#5).
5. **Wrong face:** convection/radiation act at $T_s = T(L)$, not $T(0)$ (#6).
6. **Literal question:** "what equation?" means write it (#7, #21).
7. **Fourier's law is not the heat equation** (#8).
8. **$h$ in $\mathrm{W/m^3}$:** $h$ $\mathrm{W/(m^2\cdot K)}$, $k$ $\mathrm{W/(m\cdot K)}$, $\dot{q}$ $\mathrm{W/m^3}$ (#9).
9. **Radial area:** cylinder $2\pi r L$, sphere $4\pi r^2$ (#11).
10. **Isotherm direction:** normal, toward **cold** (#22).
11. **"Metals conduct because dense"** (#23).
12. **Missing dx in the Taylor step** (#24).
13. **Curved steady wall profile, $\dot{q} = 0$:** must be linear (#25).
14. **Celsius in radiation.**
15. **"Insulated" = flat everywhere:** zero slope only **at** the face.
16. **Flipping one side of a BC** (#34).

---

> [[ME 452 - Home|vault home]] · [[ME 452 - Module 3 - Steady Conduction and Thermal Circuits|next module]] → · [[ME 452 - A.5 Which Tool To Use|which tool to use]] · [[ME 452 - A.6 The 20 Derivations to Reproduce Cold|the derivations to reproduce cold]]
