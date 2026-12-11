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
> Heat transfer with species instead of temperature: concentration measures, Fick's law, the concentration boundary layer, h_m, Sc and Sh, the heat-mass analogy, stagnant layers and evaporation.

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
Numerical values quoted were taken from the book (D_AB values) or recomputed with python.

**Why a heat-transfer course has a mass-transfer module.** Two reasons, and both are exam answers:
(1) evaporation, condensation, drying, combustion, cooling towers, breathing and sweating are all
mass-transfer problems that carry energy with them — you cannot do the energy balance without the mass
balance; (2) the three transport phenomena are the **same equation with a different diffusivity**, so
everything built in [[ME 452 - Module 7 - Convection, Physical Concepts and Boundary Layers|Parts 7–8]] transfers over with a symbol swap. `k` ↔ `D_AB`, `Pr` ↔ `Sc`, `Nu` ↔
`Sh`, `h` ↔ `h_m`.

---

## Recap: what you must be able to derive cold

1. Concentration conversions: `C_A = rho_A/M_A`, `x_A = C_A/C = p_A/p`, `C = p/(Rbar T)` at 298 K →
   `0.04 kmol/m³`.
2. Fick's law in mass and molar form, its direction statement, and `D_AB ~ T^{3/2}/p` for gases from
   the mean-free-path argument.
3. `delta_c ~ sqrt(D_AB x/u∞)` and the `delta : delta_t : delta_c ~ sqrt(nu):sqrt(alpha):sqrt(D_AB)`
   ordering — derived by scaling, exactly as in [[ME 452 - Module 7 - Convection, Physical Concepts and Boundary Layers|Part 7]].
4. `h_m = -D_AB (dC_A/dy)|_0/(C_A,s − C_A,inf)` from the fact that the wall layer transfers by
   diffusion.
5. `Sc`, `Sh`, `St_m`, `Le` from their definitions, and the statement of when the heat–mass analogy is
   exact (`Pr = 1`, `Le = 1`) versus Chilton–Colburn approximate.
6. `Sh_x = 0.332 Re_x^{1/2} Sc^{1/3}` by substitution from [[ME 452 - Module 8 - Convection Solution Methods (Blasius and Similarity)|Part 8]] — no separate memorization.
7. The Stefan factor `1/(1 − x_A)` from "B cannot cross the interface, so the mixture drifts", and the
   integrated logarithmic flux.
8. The coupled surface balance `h(T_inf − T_s) + absorbed irradiation = emitted + n_A'' h_fg`, and why
   the latent term dominates: `h_fg ≈ 2.45e6 J/kg` versus `cp ΔT ≈ 1e4 J/kg`.

## Equations introduced in this part

| Equation | Applies when | Units / notes | Meaning in one line | Source |
|---|---|---|---|---|
| `C_A = rho_A/M_A`, `x_A = C_A/C = p_A/p`, `C = p/(Rbar T)` | ideal-gas mixtures | kmol/m³, kg/m³ | interconverting mass and molar concentration | 14.1–14.9 |
| `j_A'' = −rho D_AB grad m_A`, `J_A = −C D_AB grad x_A` | ordinary diffusion, binary mixture | kg/(m²s), kmol/(m²s) | flux down the gradient; Fick's law is mass's Fourier's law | 14.12–14.13 |
| `D_AB ~ T^{3/2}/p` | dilute gases | m²/s | bigger mean free path when hot, shorter when compressed | 14.12 discussion |
| `delta_c ~ sqrt(D_AB x/u_inf)` | laminar BL, species at the wall | m | concentration layer grows by diffusion over `x/u∞` | 6.1.3 scaling |
| `n_A'' = h_m (C_A,s − C_A,inf)`, `h_m = −D_AB(dC_A/dy)\|_0/(C_A,s − C_A,inf)` | convective mass transfer | `h_m`: m/s | the diffusion flux written with a coefficient | 6.2.2 |
| `Sc = nu/D_AB`, `Sh = h_m L/D_AB`, `St_m = h_m/u_inf`, `Le = alpha/D_AB = Sc/Pr` | definitions | all dimensionless (`h_m` is not) | mass analogues of Pr, Nu, St | 6.43, 6.53, Ch 14 |
| `Sh_x = 0.332Re_x^{1/2}Sc^{1/3}`, `Sh_bar = 0.664Re_L^{1/2}Sc^{1/3}` | laminar flat plate, `Re_L < 5e5` | — | the [[ME 452 - Module 8 - Convection Solution Methods (Blasius and Similarity)|Part 8]] law with the symbol swap | 6.7 / Ch 7 |
| `Sh_bar = (0.037Re_L^{4/5} − 871)Sc^{1/3}` | mixed/turbulent plate | — | turbulent mass transfer | Ch 7.2 analog |
| `j_H = St Pr^{2/3} = St_m Sc^{2/3} = j_M` | 0.6 < Pr, Sc < 60(3000) | — | Chilton–Colburn: the analogy that survives real fluids | 6.7.3 |
| `N_A = (C D_AB/L)(x_A,1 − x_A,2)` | equimolar counterdiffusion, steady, 1D | kmol/(m²s) | linear profile, `R = L/(C D_AB A)` | 14.4, Table 14.1 |
| `N_A = (C D_AB/L) ln[(1 − x_A,2)/(1 − x_A,1)]` | unimolar through stagnant B | kmol/(m²s) | mixture drift adds to A's flux | 14.4 (Stefan) |
| `h(T_inf − T_s) + alpha G = eps sigma(...) + n_A'' h_fg` | evaporating/condensing surface | W/m² | the latent flux is an energy flux | Ch 6.7.2 style balance |

## Traps in this part

- **Units of `h_m` are m/s**, not W/m²K. Multiplying `h_m` by `h_fg` converts to W/m² — check the
  units of that product explicitly (`kg/(m²s) × J/kg = W/m²`). Logged habit #9 family.
- **Mole fraction vs mass fraction.** `x_A` and `m_A` differ by the molecular weights. For water vapour
  in air, `M` differs by a factor 18 vs 29, so confusing them is a ~1.6 error, not a rounding error.
- **`D_AB` is a pair property**, symmetric, and it changes with `T` and `p`. Do not reuse a value
  quoted at 298 K for a 400 K problem without scaling it.
- **`Sc` is `ν/D_AB`, `Pr` is `ν/α`.** Both share `ν`. If you write `Pr = D_AB/α` you have invented
  `1/Le` and called it a number you know.
- **Equimolar vs stagnant-film.** Using the linear law for evaporation through still air is wrong by
  the Stefan factor (small when dilute — but say you checked).
- **The analogy is not automatically valid.** It needs the same geometry, the same regime, the same
  boundary-condition type, and `Le` near 1 or Chilton–Colburn's range. State which you are invoking.
- **Do not impose both temperatures** on an evaporating surface (Check 9.7.3).
- **Boundary-condition law naming:** no penetration (mass) versus no slip (momentum). In an inviscid
  `psi` problem, `psi = const` on the body; no-slip belongs to the viscous layer. (#45)

---

> ← [[ME 452 - Module 8 - Convection Solution Methods (Blasius and Similarity)|previous module]] · [[ME 452 - Home|vault home]] · [[ME 452 - Module 10 - Radiative Heat Transfer|next module]] → · [[ME 452 - A.5 Which Tool Do I Use|which tool to use]] · [[ME 452 - A.6 The 20 Derivations to Reproduce Cold|the derivations to reproduce cold]]
