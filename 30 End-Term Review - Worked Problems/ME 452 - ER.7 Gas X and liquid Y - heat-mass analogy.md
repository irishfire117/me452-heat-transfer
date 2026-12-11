---
course: ME 452
topic: End-term review
problem: ER.7
title: "Gas X and liquid Y — the heat–mass analogy"
tags: [me452, end-term-review, worked-problem, mass-transfer, heat-mass-analogy, sherwood, schmidt]
aliases: [ER.7, Prob 7, Review Prob 7]
source: "EndTermReviewQuestions.pdf slide 7"
textbook: "Incropera 7th ed Problem 6.57; analogy from Eq. 6.49 / Sec. 6.7"
module: Module 9
up: "[[ME 452 - End-Term Review - Worked Problems]]"
prev: "[[ME 452 - ER.6 Ethylene glycol - delta over delta_t]]"
---

# ME 452 — ER.7 · Gas X and liquid Y: the heat–mass analogy

> [!summary] Answer
> `h_m ≈ 0.024 m/s`.
> `Nu_L = 83.3` and `Sh_L = 83.2` — almost identical, because this gas mixture happens to have `Pr ≈ Sc ≈ 0.72` (`Le ≈ 1`). The whole job is (a) borrow `C Re^m` from the heat case, (b) get `Sh` from `Nu` by the `(Sc/Pr)^(1/3)` swap, (c) convert `Sh` to `h_m` with `D_AB = ν/Sc`.

## The problem, as printed on the slide

> Consider cross flow of gas X over an object having a characteristic length of `L = 0.1 m`. For a Reynolds number of `1 × 10⁴`, the average heat transfer coefficient is `h = 25 W/m²·K`. The same object is then impregnated with liquid Y and subjected to the same flow conditions. Given the following thermophysical properties, what is the average convection mass transfer coefficient?

| | `ν` (m²/s) | `k` (W/m·K) | `α` (m²/s) |
|---|---|---|---|
| **Gas X** | 21 × 10⁻⁶ | 0.030 | **29 × 10⁻⁶** |
| Liquid Y | 3.75 × 10⁻⁷ | 0.665 | 1.65 × 10⁻⁷ |
| Vapor Y | 4.25 × 10⁻⁵ | 0.023 | 4.55 × 10⁻⁵ |

> Mixture of gas X–vapor Y: `Sc = 0.72`

Schematic: gas cloud "X(gas), `T∞`", flow arrows, a teardrop object wrapped in a thin wavy film (the liquid Y coating), `L = 0.1 m` across the object, a callout "Dry, `h_L = 25 W/m²·K` / or liquid Y, `h_m,L`", and a surface label **`T_sat = T∞`**.

**Two slide defects worth knowing:**
1. The drawing labels `Re_L = 1×10⁻⁴`. The problem text says `1 × 10⁴`. Use `10⁴` — and note that `Re` cancels in this problem anyway, since both situations share it.
2. Whole-page OCR reads Gas X's `α` as `20 × 10⁻⁶`. A digits-only OCR of the zoomed mantissa returns `29` every time, vision shows a closed-loop 9, and the textbook table says `29 × 10⁻⁶`. This mattered: `α = 20e-6` would give `Pr = 1.05` and `h_m = 0.021 m/s` (12 % low). Powers of ten in the table read `10°°`, `1077`, `107>` under ordinary OCR; cropping each superscript at 800 % gives −6, −7, −5 as printed.

## Given · Find · Assumptions

| | |
|---|---|
| Given | `L = 0.1` m, `Re_L = 1×10⁴`, `h_L = 25` W/m²·K in gas X; properties above; `Sc(mixture) = 0.72` |
| Find | average `h_m` for sublimation/evaporation of Y into gas X, same object, same flow |
| Assume | same geometry and flow ⇒ same `C` and `m` in `Nu = C Re^m Pr^(1/3)` and `Sh = C Re^m Sc^(1/3)`; **low mass-transfer rate** (the vapor blowing does not thicken the layer); steady; `T_sat = T∞` (drawn on the slide) so there is no latent-heat temperature drop to solve for |

## Solution

### Step 1 — Turn the given heat-transfer number into a dimensionless one

```
Nu_L = h L / k_gasX = 25 W/m2K × 0.1 m / 0.030 W/mK = 83.3
Pr_X = nu_X / alpha_X = 21e-6 / 29e-6 = 0.724
```

You cannot carry `h = 25 W/m²·K` into a mass-transfer problem — its units belong to heat. Non-dimensionalising is what makes the transfer legal. This is the same move as [[ME 452 - ER.3 Turbine blade - similarity when Re is unchanged|ER.3]].

### Step 2 — Write the two correlations and delete what is common

```
heat:   Nu_L = C Re_L^m Pr^(1/3)
mass:   Sh_L = C Re_L^m Sc^(1/3)          same object, same flow -> same C, same m

Sh_L / Nu_L = (Sc/Pr)^(1/3)
Sh_L = 83.3 × (0.72/0.724)^(1/3) = 83.2
```

The ratio `Sh/Nu = (Sc/Pr)^{1/3}` is the entire analogy in one line. Here `Sc ≈ Pr`, so `Sh ≈ Nu` — which is not a coincidence: a gas mixture with `Sc = Pr` has `Le = α/D_AB = Pr/Sc ≈ 1`, meaning heat and momentum *and* mass all diffuse at the same rate and the energy and species equations are literally the same dimensionless equation. That is why this problem can be solved with no correlation at all.

Equivalent statement through the Colburn `j`-factors ([[ME 452 - 9.6 Correlations, and the heat–mass analogy made explicit|9.6]]), which is the version to quote if the examiner asks "on what grounds?":

```
j_H = St_H Pr^(2/3) = Nu_L/(Re_L Pr^(1/3)) = 83.3/(1e4 × 0.898) = 9.28e-3
j_M = j_H           ->  Sh_L = j_H Re_L Sc^(1/3) = 9.28e-3 × 1e4 × 0.896 = 83.2   same
```

### Step 3 — Get `D_AB` from the Schmidt number

`Sc` is given but `D_AB` is not, and `Sh` is useless without `D_AB`:

```
Sc = nu_gas / D_AB     ->     D_AB = nu_gas/Sc = 21e-6 / 0.72 = 2.92e-5 m2/s
```

`nu_gas` is the kinematic viscosity of the **boundary-layer fluid**, i.e. gas X (the vapor Y is dilute, so the mixture's `ν` is gas X's `ν`). `D_AB = 2.9×10⁻⁵ m²/s` is a perfectly ordinary vapor-in-gas diffusivity — a useful plausibility check on the arithmetic.

### Step 4 — Convert `Sh` to `h_m`

```
h_m = Sh_L D_AB / L = 83.2 × 2.92e-5 m2/s / 0.1 m  =  0.0243 m/s   ≈  0.024 m/s
```

### Step 5 — The one-line version of the whole problem

Chain Steps 1–4 and the intermediate dimensionless numbers vanish:

```
h_m = h × (D_AB / k) × (Sc/Pr)^(1/3)
    = 25 × (2.92e-5 / 0.030) × (0.72/0.724)^(1/3)
    = 25 × 9.72e-4 × 0.998  =  0.0243 m/s
```

Memorise the *pattern*, not the number: **heat coefficient × (diffusivity ratio) × (property-group correction)**. Units fall out correctly: `(W/m²K)(m²/s)/(W/mK) = m/s`, the same units as `h_m` — a fast self-check that you divided, not multiplied, by `k`.

## What the Liquid Y and Vapor Y rows are for (they are not for `h_m`)

| row | `ν/α` | role in this problem |
|---|---|---|
| Gas X | 0.724 | **the only one used** — the boundary layer is gas (gas X + dilute vapor Y) |
| Liquid Y | 2.27 | distractor. The liquid's viscosity, conductivity and thermal diffusivity never enter a gas-side convective coefficient. Liquid Y's job is to *supply* the vapor and fix the surface concentration `C_A,s` |
| Vapor Y | 0.93 | distractor, unless you were asked to build mixture properties yourself. Vapor Y's `k`, `ν` are not the mixture's |

If you accidentally use the liquid row you get a number in a completely different regime (liquid-side `h_m` is typically 10⁻⁴–10⁻³ m/s, gas-side 10⁻²–10⁻¹ m/s), and the answer lands near 0.1 m/s — an order of magnitude too big. If you mistake vapor Y's `α = 4.55×10⁻⁵` for the mass diffusivity `D_AB`, you get `h_m = 0.038 m/s`, 56 % high. Note also that **`α` is thermal diffusivity; `D_AB` is mass diffusivity. They are different quantities that happen to have the same units** — which is what makes that mistake possible. See [[ME 452 - 9.5 Sc, Sh, St_m, Le - the dimensionless cast|9.5]].

`C_A,s` is never needed here: `h_m` is a *coefficient*. To get a *rate* you would then write `N_A = h_m A_s (C_A,s − C_A,∞)` — that is [[ME 452 - ER.4 Naphthalene cylinder - sublimation rate|ER.4]], where the coefficient was handed over and the concentration was not.

> [!warning] Traps in this problem
> - **Reaching for the properties of the liquid.** Decide which *fluid* the boundary layer is in, and use only its properties.
> - **Reporting `Sh = 83` as the answer.** `Sh` is dimensionless; the question asks for a coefficient in m/s. Always convert back at the end and state the units.
> - **Using `k` where `D_AB` belongs** (or `α` where `D_AB` belongs). Three different diffusivities, three different groups: `Pr = ν/α`, `Sc = ν/D_AB`, `Le = α/D_AB`.
> - **Assuming the analogy is free.** It requires the same geometry, the same `Re`, the same boundary-layer equations, and a *small* net mass-transfer rate. Evaporating a lot of vapor blows the layer outward and lowers both `h` and `h_m`.
> - **Assuming you can transfer `h` itself.** Only dimensionless groups transfer. `h = 25` is meaningless for mass.
> - **Missing `T_sat = T∞` on the schematic.** That label is the licence to ignore the energy balance at the interface (no evaporative cooling). Without it, this becomes the coupled evaporation problem of [[ME 452 - 9.7 Diffusion through a stagnant layer, and evaporation coupled to energy|9.7]].

> [!question]- Check yourself
> 1. If gas X's conductivity `k` doubled, what happens to `h_m`? (Nothing — mass transfer does not know about `k`. `Nu` would halve, and `h` would halve; `h_m` is untouched.)
> 2. If the flow speed doubled (same gas, same object), what happens to `h_m`? (It rises with `Re^m`: with `m ≈ 0.85`, ×1.8. It does **not** stay the same — `h_m` is a property of the flow, not of the fluid.)
> 3. If instead the object were impregnated with a liquid whose vapor gave `Sc = 2.88` in gas X, how would `h_m` change? (`Sh` ×`(2.88/0.72)^{1/3} = 1.587`, and `D_AB` falls by 4: net `h_m` ×`1.587/4 = 0.40`. Higher Schmidt means thinner concentration layer but slower diffusion — the net effect on `h_m` is a decrease.)
> 4. Why is `Le ≈ 1` here, and what would it let you skip? (`Le = α/D_AB = Pr/Sc ≈ 1.0`: the energy and species equations coincide, so `Sh = Nu` exactly — you could skip Step 2 entirely.)

## Links

[[ME 452 - 9.4 The convective mass transfer coefficient h_m|9.4 `h_m`]] · [[ME 452 - 9.5 Sc, Sh, St_m, Le - the dimensionless cast|9.5 `Sc`, `Sh`, `Le`]] · [[ME 452 - 9.6 Correlations, and the heat–mass analogy made explicit|9.6 the substitution table]] · [[ME 452 - 7.8 Boundary-layer analogies - measuring drag to get heat transfer|7.8 Reynolds/Chilton–Colburn]] · [[ME 452 - A.3 Dimensionless Groups|A.3 groups]] · [[ME 452 - ER.4 Naphthalene cylinder - sublimation rate|ER.4 coefficient → rate]]

Previous: [[ME 452 - ER.6 Ethylene glycol - delta over delta_t|ER.6]] · Back to the set: [[ME 452 - End-Term Review - Worked Problems|End-term review hub]]

> [!info]- Slide page
> ![[ER-page-7.png]]
