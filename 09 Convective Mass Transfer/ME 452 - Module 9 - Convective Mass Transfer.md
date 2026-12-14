---
course: ME 452
module: Module 9
part: Part 9
title: "Part 9 — Module 9: Convective mass transfer"
tags: [me452, module-9, mass-transfer, diffusion, hub]
aliases: [ME 452 - Module 9, Module 9, M9, Part 9]
deck: the Module 8 slides
textbook: "Bergman 8ed Ch 6.1.3/6.2.2/6.7, Ch 14 (PDF 371–400, 873–895)"
packet: M8_Mass_Transfer.md
up: "[[ME 452 - Home]]"
prev: "[[ME 452 - Module 8 - Convection Solution Methods (Blasius and Similarity)]]"
next: "[[ME 452 - Module 10 - Radiative Heat Transfer]]"
src: 09_M9_mass.md
---

# ME 452 — Module 9: Convective mass transfer

> [!info] Source section
> Part 9 — Module 9: Convective mass transfer

> [!summary] What this module is
> Heat transfer with species instead of temperature: concentration measures, Fick's law, the concentration boundary layer, $h_m$, $\mathrm{Sc}$ and $\mathrm{Sh}$, the heat-mass analogy, stagnant layers and evaporation.

> [!warning] Before an exam: [[ME 452 - Appendix B - Traps That Cost Marks|the traps that actually cost you marks]]

**Part 9 of 10** · **Syllabus module:** Module 9 · **Deck:** the Module 8 slides · **Book:** Bergman 8ed Ch 6.1.3/6.2.2/6.7, Ch 14 (PDF 371–400, 873–895) · **TeachPacket:** M8_Mass_Transfer.md

## Units in this module

- [[ME 452 - 9.1 Concentration measures, and how to convert between them|9.1 Concentration measures, and how to convert between them]]
- [[ME 452 - 9.2 Fick's law - the rate law, and its families|9.2 Fick's law: the rate law, and its families]]
- [[ME 452 - 9.3 The concentration boundary layer|9.3 The concentration boundary layer]]
- [[ME 452 - 9.4 The convective mass transfer coefficient h_m|9.4 The convective mass transfer coefficient `h_m`]]
- [[ME 452 - 9.5 Sc, Sh, St_m, Le - the dimensionless cast|9.5 `Sc`, `Sh`, `St_m`, `Le`: the dimensionless cast]]
- [[ME 452 - 9.6 Correlations, and the heat–mass analogy made explicit|9.6 Correlations, and the heat–mass analogy made explicit]]
- [[ME 452 - 9.7 Diffusion through a stagnant layer, and evaporation coupled to energy|9.7 Diffusion through a stagnant layer, and evaporation coupled to energy]]

## What this module is about

Units 9.1–9.7. Sources: `M8_Mass_Transfer.md` (deck `the Module 8 slides` — the [[ME 452 - Module 8 - Convection Solution Methods (Blasius and Similarity)|Module 8]]/9 name
swap), Bergman 8ed Ch 6.1.3, 6.2.2, 6.5–6.7 (PDF p371–402) and Ch 14.1–14.4 (PDF p873–895).
Numerical values quoted were taken from the book ($D_{AB}$ values) or recomputed with python.

**Why a heat-transfer course has a mass-transfer module.** Two reasons, and both are exam answers:
(1) evaporation, condensation, drying, combustion, cooling towers, breathing and sweating are all
mass-transfer problems that carry energy with them — you cannot do the energy balance without the mass
balance; (2) the three transport phenomena are the **same equation with a different diffusivity**, so
everything built in [[ME 452 - Module 7 - Convection, Physical Concepts and Boundary Layers|Parts 7–8]] transfers over with a symbol swap. $k$ ↔ $D_{AB}$, $\mathrm{Pr}$ ↔ $\mathrm{Sc}$, $\mathrm{Nu}$ ↔
$\mathrm{Sh}$, $h$ ↔ $h_m$.

---

## Recap: what you must be able to derive cold

1. Concentration conversions: $C_A = \frac{\rho_A}{M_A}$, $x_A = \frac{C_A}{C} = \frac{p_A}{p}$, $C = \frac{p}{\bar{R}T}$ at $298\ \mathrm{K}$ →
   $0.04$ $\mathrm{kmol/m^3}$.
2. Fick's law in mass and molar form, its direction statement, and $D_{AB} \sim \frac{T^{3/2}}{p}$ for gases from
   the mean-free-path argument.
3. $\delta_c \sim \sqrt{\frac{D_{AB} x}{u_\infty}}$ and the $\delta : \delta_t : \delta_c \sim \sqrt{\nu}:\sqrt{\alpha}:\sqrt{D_{AB}}$
   ordering — derived by scaling, exactly as in [[ME 452 - Module 7 - Convection, Physical Concepts and Boundary Layers|Part 7]].
4. $h_m = \frac{-D_{AB}\left.\frac{dC_A}{dy}\right\vert_{0}}{C_{A,s} - C_{A,\infty}}$ from the fact that the wall layer transfers by
   diffusion.
5. $\mathrm{Sc}$, $\mathrm{Sh}$, $\mathrm{St}_m$, $\mathrm{Le}$ from their definitions, and the statement of when the heat–mass analogy is
   exact ($\mathrm{Pr} = 1$, $\mathrm{Le} = 1$) versus Chilton–Colburn approximate.
6. $\mathrm{Sh}_x = 0.332\,\mathrm{Re}_x^{1/2}\,\mathrm{Sc}^{1/3}$ by substitution from [[ME 452 - Module 8 - Convection Solution Methods (Blasius and Similarity)|Part 8]] — no separate memorization.
7. The Stefan factor $\frac{1}{1-x_A}$ from "$B$ cannot cross the interface, so the mixture drifts", and the
   integrated logarithmic flux.
8. The coupled surface balance $h(T_\infty - T_s) + \text{absorbed irradiation} = \text{emitted} + n_A'' h_{fg}$, and why
   the latent term dominates: $h_{fg} \approx 2.45\times10^{6}$ $\mathrm{J/kg}$ versus $c_p \Delta T \approx 1\times10^{4}$ $\mathrm{J/kg}$.

## Equations introduced in this part

| Equation | Applies when | Units / notes | Meaning in one line | Source |
|---|---|---|---|---|
| $C_A = \frac{\rho_A}{M_A}$, $x_A = \frac{C_A}{C} = \frac{p_A}{p}$, $C = \frac{p}{\bar{R}T}$ | ideal-gas mixtures | $\mathrm{kmol/m^3}$, $\mathrm{kg/m^3}$ | interconverting mass and molar concentration | 14.1–14.9 |
| $j_A'' = -\rho D_{AB} \nabla m_A$, $J_A = -C D_{AB} \nabla x_A$ | ordinary diffusion, binary mixture | $\mathrm{kg/(m^2\cdot s)}$, $\mathrm{kmol/(m^2\cdot s)}$ | flux down the gradient; Fick's law is mass's Fourier's law | 14.12–14.13 |
| $D_{AB} \sim \frac{T^{3/2}}{p}$ | dilute gases | $\mathrm{m^2/s}$ | bigger mean free path when hot, shorter when compressed | 14.12 discussion |
| $\delta_c \sim \sqrt{\frac{D_{AB} x}{u_\infty}}$ | laminar BL, species at the wall | $\mathrm{m}$ | concentration layer grows by diffusion over $\frac{x}{u_\infty}$ | 6.1.3 scaling |
| $n_A'' = h_m (C_{A,s} - C_{A,\infty})$, $h_m = \frac{-D_{AB}\left.\frac{dC_A}{dy}\right\vert_{0}}{C_{A,s} - C_{A,\infty}}$ | convective mass transfer | $h_m$: $\mathrm{m/s}$ | the diffusion flux written with a coefficient | 6.2.2 |
| $\mathrm{Sc} = \frac{\nu}{D_{AB}}$, $\mathrm{Sh} = \frac{h_m L}{D_{AB}}$, $\mathrm{St}_m = \frac{h_m}{u_\infty}$, $\mathrm{Le} = \frac{\alpha}{D_{AB}} = \frac{\mathrm{Sc}}{\mathrm{Pr}}$ | definitions | all dimensionless ($h_m$ is not) | mass analogues of $\mathrm{Pr}$, $\mathrm{Nu}$, $\mathrm{St}$ | 6.43, 6.53, Ch 14 |
| $\mathrm{Sh}_x = 0.332\,\mathrm{Re}_x^{1/2}\,\mathrm{Sc}^{1/3}$, $\overline{\mathrm{Sh}} = 0.664\,\mathrm{Re}_L^{1/2}\,\mathrm{Sc}^{1/3}$ | laminar flat plate, $\mathrm{Re}_L < 5\times10^{5}$ | — | the [[ME 452 - Module 8 - Convection Solution Methods (Blasius and Similarity)|Part 8]] law with the symbol swap | 6.7 / Ch 7 |
| $\overline{\mathrm{Sh}} = (0.037\,\mathrm{Re}_L^{4/5} - 871)\,\mathrm{Sc}^{1/3}$ | mixed/turbulent plate | — | turbulent mass transfer | Ch 7.2 analog |
| $j_H = \mathrm{St}\,\mathrm{Pr}^{2/3} = \mathrm{St}_m\,\mathrm{Sc}^{2/3} = j_M$ | $0.6 < \mathrm{Pr}, \mathrm{Sc} < 60$(3000) | — | Chilton–Colburn: the analogy that survives real fluids | 6.7.3 |
| $N_A = \frac{C D_{AB}}{L}(x_{A,1} - x_{A,2})$ | equimolar counterdiffusion, steady, 1D | $\mathrm{kmol/(m^2\cdot s)}$ | linear profile, $R = \frac{L}{C D_{AB} A}$ | 14.4, Table 14.1 |
| $N_A = \frac{C D_{AB}}{L} \ln\left[\frac{1 - x_{A,2}}{1 - x_{A,1}}\right]$ | unimolar through stagnant $B$ | $\mathrm{kmol/(m^2\cdot s)}$ | mixture drift adds to $A$'s flux | 14.4 (Stefan) |
| $h(T_\infty - T_s) + \alpha G = \varepsilon\sigma T_s^4 + n_A'' h_{fg}$ | evaporating/condensing surface | $\mathrm{W/m^2}$ | the latent flux is an energy flux | Ch 6.7.2 style balance |

## Traps in this part

- **Units of $h_m$ are $\mathrm{m/s}$**, not $\mathrm{W/(m^2\cdot K)}$. Multiplying $h_m$ by $h_{fg}$ converts to $\mathrm{W/m^2}$ — check the
  units of that product explicitly ($\mathrm{kg/(m^2\cdot s)} \times \mathrm{J/kg} = \mathrm{W/m^2}$). Logged habit #9 family.
- **Mole fraction vs mass fraction.** $x_A$ and $m_A$ differ by the molecular weights. For water vapour
  in air, $M$ differs by a factor 18 vs 29, so confusing them is a ~1.6 error, not a rounding error.
- **$D_{AB}$ is a pair property**, symmetric, and it changes with $T$ and $p$. Do not reuse a value
  quoted at $298\ \mathrm{K}$ for a $400\ \mathrm{K}$ problem without scaling it.
- **$\mathrm{Sc}$ is $\frac{\nu}{D_{AB}}$, $\mathrm{Pr}$ is $\frac{\nu}{\alpha}$.** Both share $\nu$. If you write $\mathrm{Pr} = \frac{D_{AB}}{\alpha}$ you have invented
  $\frac{1}{\mathrm{Le}}$ and called it a number you know.
- **Equimolar vs stagnant-film.** Using the linear law for evaporation through still air is wrong by
  the Stefan factor (small when dilute — but say you checked).
- **The analogy is not automatically valid.** It needs the same geometry, the same regime, the same
  boundary-condition type, and $\mathrm{Le}$ near 1 or Chilton–Colburn's range. State which you are invoking.
- **Do not impose both temperatures** on an evaporating surface (Check 9.7.3).
- **Boundary-condition law naming:** no penetration (mass) versus no slip (momentum). In an inviscid
  $\psi$ problem, $\psi = \mathrm{const}$ on the body; no-slip belongs to the viscous layer. (#45)

---

> ← [[ME 452 - Module 8 - Convection Solution Methods (Blasius and Similarity)|previous module]] · [[ME 452 - Home|vault home]] · [[ME 452 - Module 10 - Radiative Heat Transfer|next module]] → · [[ME 452 - A.5 Which Tool To Use|which tool to use]] · [[ME 452 - A.6 The 20 Derivations to Reproduce Cold|the derivations to reproduce cold]]
