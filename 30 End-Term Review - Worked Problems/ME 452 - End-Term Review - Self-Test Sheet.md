---
course: ME 452
topic: End-term review
title: "End-term review — self-test sheet (blank first, answers folded)"
tags: [me452, end-term-review, self-test, exam-prep]
aliases: [ER self-test, End-term quiz, Review set blank]
source: "derived from EndTermReviewQuestions.pdf slides 1-7"
up: "[[ME 452 - End-Term Review - Worked Problems]]"
---

# ME 452 — End-term review: self-test sheet

> [!summary] How to use this
> Read only the **Ask** line of each item, solve it on paper, then open the folded answer block. Time-box it: 7 items, 45 minutes, no notes. If you cannot state *which dimensionless group stayed constant* for items 3 and 7, that is the gap to work on.

## 1. Rough plate

`h_x(x) = a x^-0.1`, `a` in W/m^1.9·K, `x` from the leading edge.
**Ask:** `h_bar_x / h_x` for a plate of length `x`? Plot both vs `x`.

> [!success]- Answer 1
> `h_bar_x/h_x = 1/(1 − 0.1) = 1.11`, constant in `x`. General: `1/(1−m)`. Full note: [[ME 452 - ER.1 Local vs average h on a rough plate|ER.1]]

## 2. Water over a flat plate

`u∞ = 1` m/s, `L = 0.6` m, water at 300 K and at 350 K. `h_lam = C_lam x^-0.5`, `h_turb = C_turb x^-0.2`; `C_lam = 395`, `C_turb = 2330` (300 K); `C_lam = 477`, `C_turb = 3600` (350 K), W/m^1.5·K and W/m^1.8·K.
**Ask:** average `h` over the whole plate, each temperature.

> [!success]- Answer 2
> `x_c = Re_x,c nu/u∞` = 0.429 m (300 K), 0.187 m (350 K); `h_bar = 1620` and `3710 W/m²·K`. Full note: [[ME 452 - ER.2 Water over a flat plate - laminar plus turbulent average|ER.2]]

## 3. Turbine blade

Air, `V = 160` m/s, `T∞ = 1150 °C`, blade chord `L = 40` mm, `T_s = 800 °C`, measured `q''(x*) = 95,000 W/m²`.
**Ask (a):** `q''(x*)` when `T_s = 700 °C`. **(b):** `q''(x*)` for a similar blade, `L₂ = 80` mm, `V₂ = 80` m/s, `T_s = 800 °C`.

> [!success]- Answer 3
> (a) `h` unchanged (`Nu = f(x*, Re_L, Pr)` fixed) → `q''₁ = 95,000 × 450/350 = 122,000 W/m²`. (b) `Re_L` unchanged → `Nu` unchanged → `h₂ = h L/L₂` → `q''₂ = 47,500 W/m²`. Full note: [[ME 452 - ER.3 Turbine blade - similarity when Re is unchanged|ER.3]]

## 4. Naphthalene cylinder

`D = 20` mm solid naphthalene cylinder, `h_m = 0.05` m/s, `C_A,s = 5×10⁻⁶ kmol/m³`, `C_A,∞ = 0`, `M = 128` kg/kmol.
**Ask:** mass sublimation rate per unit length.

> [!success]- Answer 4
> `N'_A = (πD) h_m C_A,s = 1.57×10⁻⁸ kmol/(s·m)` → `n'_A = 2.01×10⁻⁶ kg/(s·m)`. Full note: [[ME 452 - ER.4 Naphthalene cylinder - sublimation rate|ER.4]]

## 5. Cubic profiles

`u = Ay + By² − Cy³`, `T = D + Ey + Fy² − Gy³`.
**Ask:** `Cf` and `h` in terms of `u∞`, `T∞`, profile coefficients, fluid properties.

> [!success]- Answer 5
> `Cf = 2 mu A/(rho u_inf²)`; `h = −k_f E/(T_s − T∞)` with `T_s = D`. Only wall slopes count; `B, C, F, G` are fixed by the edge conditions. Full note: [[ME 452 - ER.5 Cubic profiles - Cf and h from wall gradients|ER.5]]

## 6. Air vs ethylene glycol

Air at 20 °C, 1 atm, laminar flat plate: `δ_t` ≈ 13 % larger than `δ`.
**Ask:** `δ/δ_t` for ethylene glycol at 20 °C, same flow.

> [!success]- Answer 6
> The 13 % datum fixes the exponent at `1/3`: `δ/δ_t = Pr^(1/3)`. Glycol `Pr ≈ 205` at 293 K (`151` at 300 K) → **`δ/δ_t ≈ 5.9`** (5.3–6.2). Full note: [[ME 452 - ER.6 Ethylene glycol - delta over delta_t|ER.6]]

## 7. Gas X / liquid Y

Object, `L = 0.1` m, `Re_L = 1×10⁴`, gas X: `ν = 21×10⁻⁶`, `k = 0.030`, `α = 29×10⁻⁶`; `h = 25 W/m²·K`. Object then wet with liquid Y; mixture `Sc = 0.72`; `T_sat = T∞`.
**Ask:** average `h_m`.

> [!success]- Answer 7
> `Nu = 83.3`, `Pr = 0.724`, `Sh = Nu(Sc/Pr)^{1/3} = 83.2`, `D_AB = ν/Sc = 2.92×10⁻⁵` → `h_m = 0.024 m/s`. Liquid Y and Vapor Y rows are distractors. Full note: [[ME 452 - ER.7 Gas X and liquid Y - heat-mass analogy|ER.7]]

---

## The four things to have ready before the exam

```
1. h_bar = (1/L) integral h_x dx          -> 1/(1-m) for h_x ~ x^-m ; split at x_c from Re_x,c = 5e5
2. Nu = f(x*, Re_L, Pr)                   -> same shape + Re + Pr => same Nu ; h = Nu k/L
3. h = -k_f (dT/dy)|_0/(T_s - T_inf) ;  tau_s = mu (du/dy)|_0 ;  Cf = tau_s/(rho u_inf^2/2)
4. Nu <-> Sh, Pr <-> Sc, k <-> D_AB       -> h_m = h (D_AB/k)(Sc/Pr)^(1/3)
```

Back to the set: [[ME 452 - End-Term Review - Worked Problems|End-term review hub]] · [[ME 452 - Appendix B - Traps That Cost Marks|Appendix B traps]] · [[ME 452 - A.1 The One-Page Sheet|A.1 one-page sheet]]
