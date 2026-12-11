---
course: ME 452
topic: End-term review
problem: ER.6
title: "Ethylene glycol — `δ/δ_t`"
tags: [me452, end-term-review, worked-problem, boundary-layer, prandtl-number, thermal-boundary-layer]
aliases: [ER.6, Prob 6, Review Prob 6]
source: "EndTermReviewQuestions.pdf slide 6"
textbook: "Incropera 7th ed Problem 6.36; thickness ratio from Eq. 7.24"
module: Module 7
up: "[[ME 452 - End-Term Review - Worked Problems]]"
prev: "[[ME 452 - ER.5 Cubic profiles - Cf and h from wall gradients]]"
next: "[[ME 452 - ER.7 Gas X and liquid Y - heat-mass analogy]]"
---

# ME 452 — ER.6 · Ethylene glycol: `δ/δ_t`

> [!summary] Answer
> `δ/δ_t = Pr^(1/3)`. For ethylene glycol at 20 °C, `Pr ≈ 205` ⇒ **`δ/δ_t ≈ 5.9`** (`≈ 5.3` if you use the 300 K table row, `Pr = 151`). The velocity boundary layer is about six times thicker than the thermal one.
> The "13 % larger" air datum is not filler: it is what tells you the exponent is `1/3` and not `1/2`.

## The problem, as printed on the slide

> For laminar boundary layer flow over a flat plate with air at 20 °C and 1 atm, the thermal boundary layer thickness `δ_t` is approximately 13 % larger than the velocity boundary layer thickness `δ`. Determine the ratio `δ/δ_t` if the fluid is ethylene glycol under the same flow conditions.

Schematic: two panels. **Left** — "Air, 20 °C, 1 atm" cloud, two free-stream arrows, a hatched plate with a bevelled leading edge, and two curves from the leading edge, upper labelled `δ_t`, lower `δ` (so `δ_t > δ`, matching the text). **Right** — "Ethylene glycol, 20 °C" cloud, same plate and arrows, but the curves swap order: upper `δ`, lower `δ_t` (so `δ_t < δ`). The swap is drawn on the slide and is the answer in picture form: the ratio you are asked for is **greater than 1**.

OCR note: tesseract misreads `δ` as `6`/`8`/`0,` and `δ_t` as `9,`/`St`/`é`. The numbers (`20 °C`, `1 atm`, `13 %`, "ethylene glycol") OCR correctly; the Greek letters had to be read visually from crops.

## Given · Find · Assumptions

| | |
|---|---|
| Given | air at 20 °C, 1 atm: `δ_t/δ ≈ 1.13`; same plate, same laminar flow, fluid now ethylene glycol at 20 °C |
| Find | `δ/δ_t` for ethylene glycol |
| Assume | laminar, zero pressure gradient, constant properties, both layers starting together at the leading edge |
| Property table | Incropera Table A.5 (saturated liquids). Columns: `T(K)`, `ρ`, `cp(kJ/kg·K)`, `μ×10²`, `ν×10⁶`, `k×10³`, `α×10⁷`, `Pr`, `β×10³` |

Ethylene glycol rows (Table A.5, `[C₂H₄(OH)₂]`):

| T (K) | ρ (kg/m³) | cp (kJ/kg·K) | μ×10² (N·s/m²) | ν×10⁶ (m²/s) | k×10³ (W/m·K) | α×10⁷ (m²/s) | **Pr** |
|---|---|---|---|---|---|---|---|
| 290 | 1118.8 | 2.368 | 2.47 | 22.1 | 248 | 0.936 | **236** |
| 300 | 1114.4 | 2.415 | 1.57 | 14.1 | 252 | 0.939 | **151** |

At 293 K (20 °C), interpolating `ν` logarithmically against `1/T` (viscosity is Arrhenius-like, so this is the honest interpolation) and `k`, `α` linearly:

```
nu(293 K) ≈ 1.93e-5 m2/s      alpha(293 K) ≈ 9.37e-8 m2/s      k ≈ 0.249 W/m·K
Pr = nu/alpha ≈ 205        (table-check: 236 at 290 K, 151 at 300 K)
```

## Solution

### Step 1 — Which relation, and how the slide tells you

For laminar boundary-layer flow over a flat plate, the similarity solution (Incropera Eq. 7.24) gives, for `Pr ≳ 0.6`:

```
delta / delta_t  ≈  Pr^(1/3)
```

The crude **scaling** argument you meet in [[ME 452 - 7.3 The thermal boundary layer and Pr|7.3]] gives `Pr^(1/2)` instead (`delta ~ √(νx/u∞)`, `delta_t ~ √(αx/u∞)`, divide). Test both against the datum the slide hands you:

```
air, 20 C (293 K):  nu = 1.53e-5 m2/s, alpha = 2.17e-5 m2/s  ->  Pr = 0.704

Pr^(1/3):  delta_t/delta = 0.704^(-1/3) = 1.124   ->  12 % larger      matches "about 13 %"
Pr^(1/2):  delta_t/delta = 0.704^(-1/2) = 1.192   ->  19 % larger      does NOT match
```

The air sentence is a calibration: it is telling you to use `1/3`, the similarity result, not `1/2`, the scaling estimate. If you only ever remember `Pr^(1/2)`, this problem is the one that catches you.

If you prefer to calibrate the exponent numerically from the datum exactly: `1.13 = 0.707^(−n)` ⇒ `n = ln(1.13)/ln(1/0.707) = 0.352`, essentially `1/3`. (Carrying that exponent to glycol changes the answer from 5.9 to 6.5 — a 10 % refinement, not a different physics.)

### Step 2 — Apply it to ethylene glycol

Only the fluid changed, so only `Pr` changes. `V`, `L`, `x` never enter the ratio.

```
delta/delta_t = Pr^(1/3) = 205^(1/3) ≈ 5.9        (at 293 K, i.e. the 20 C on the slide)

   using the 300 K row:  151^(1/3) = 5.33
   using the 290 K row:  236^(1/3) = 6.18
```

**Report `δ/δ_t ≈ 6` (5.3 – 6.2 depending on which table row you use)** and say which `Pr` you used — the temperature sensitivity here is ±10 %, entirely from the viscosity of a cold liquid. Graders care that you named the `Pr` you used, not that you matched one decimal.

### Step 3 — Read the answer physically

```
Pr = nu/alpha = (momentum diffusivity)/(heat diffusivity) = 205  for glycol
```

Momentum spreads 200× faster than heat. Viscous influence reaches far out into the flow; thermal influence stays huddled against the wall. So the thermal layer is **buried inside** a much thicker velocity layer — exactly what the right-hand panel of the slide draws (`δ` above `δ_t`). Compare the left panel: for air, `Pr < 1`, heat slightly outruns momentum, so `δ_t > δ`.

This is the same ladder as in [[ME 452 - 7.3 The thermal boundary layer and Pr|7.3]]: liquid metals `Pr ~ 0.005` (huge thermal layer), gases `Pr ~ 0.7` (nearly equal), oils/glycols `Pr ~ 10²–10⁴` (thin thermal layer).

### Step 4 — The consequence people get backwards

A thin thermal layer is **not** a small `h`. Through the wall, `h = −k_f(dT/dy)|_0/(T_s − T∞) ≈ k_f/δ_t`, and glycol's `k_f` (0.25 W/m·K) is ten times air's while `δ_t` is far thinner. Same plate, same speed (`V = 1 m/s`, `L = 1 m`, laminar):

```
air :  Re = 6.5e4   Nu = 0.332 Re^0.5 Pr^(1/3) =  75.6   h = Nu k/L =   2.0 W/m2 K
glycol:Re = 5.2e4   Nu =                       = 446       h =          111 W/m2 K
```

Glycol gives ~57× the `h` of air even though its velocity boundary layer is thicker and its `Re` is *lower*. "Thick boundary layer ⇒ bad heat transfer" is only a within-fluid, within-regime statement.

> [!warning] Traps in this problem
> - **Inverting the ratio.** The datum is `δ_t/δ = 1.13`; the question is `δ/δ_t`. Write which one you are computing before substituting numbers.
> - **Using `Pr^(1/2)`.** It is the scaling estimate; the slide's own air number shows `1/3` is the one in use.
> - **Property temperature.** Air at 20 °C vs 300 K changes little; glycol at 20 °C vs 300 K changes `Pr` by 35 % (205 vs 151) because viscosity of a cold liquid is ferociously temperature-dependent. The schematic says 20 °C for both fluids.
> - **Thinking the flow speed or plate length matters.** They cancel: the ratio is a function of `Pr` only (given both layers start at the leading edge). "Same flow conditions" is doing nothing except fixing `Pr`'s evaluation temperature and keeping the flow laminar.
> - **Assuming the relation also works for `Pr << 1`** (liquid metals). `Pr^(1/3)` is a `Pr ≳ 0.6` result. For `Pr << 1` the thermal layer spans the whole velocity layer and the scaling argument takes over — which is precisely the regime where `1/2` would be defensible.
> - **Laminar assumption.** `δ/δ_t = Pr^(1/3)` is a laminar (Blasius/Pohlhausen) result; turbulent flat-plate layers have their own structure.

> [!question]- Check yourself
> 1. Which fluid, air or glycol, has the thicker *velocity* boundary layer at the same `V` and `x`? (Glycol: `δ ∝ √ν`, and `ν_glycol = 1.9×10⁻⁵ > ν_air = 1.5×10⁻⁵`.) And the thicker *thermal* one? (Air: `δ_t = δ Pr^(−1/3)` → air 1.12 δ vs glycol 0.17 δ.)
> 2. Water is `Pr ≈ 6` at 25 °C. Estimate `δ/δ_t`. (`6^(1/3) ≈ 1.82`.)
> 3. Glycerin at 300 K has `Pr = 6780` (Table A.5). Estimate `δ/δ_t`. (`6780^(1/3) ≈ 18.9` — three orders of magnitude in `Pr` become a factor of ~45 in the ratio. Cube roots flatten everything, which is worth remembering for quick estimates.)
> 4. Why does `Pr^(1/3)` appear in `Nu = 0.332 Re^(1/2) Pr^(1/3)` too? (Same physics: the thermal layer thickness sets the wall gradient, and `δ_t = δ Pr^(−1/3)` feeds directly into `Nu`. See [[ME 452 - 8.5 The thermal problem - heat transfer for the Blasius flow|8.5]].)

## Links

[[ME 452 - 7.2 The velocity boundary layer - delta, and why it grows downstream|7.2 `δ(x)`]] · [[ME 452 - 7.3 The thermal boundary layer and Pr|7.3 `δ_t` and `Pr`]] · [[ME 452 - 7.7 Similarity parameters - Re, Pr, Cf, Nu|7.7 dimensionless groups]] · [[ME 452 - 8.5 The thermal problem - heat transfer for the Blasius flow|8.5 `Nu_x` with `Pr^(1/3)`]] · [[ME 452 - A.3 Dimensionless Groups|A.3 `Pr`]]

Previous: [[ME 452 - ER.5 Cubic profiles - Cf and h from wall gradients|ER.5]] · Next: [[ME 452 - ER.7 Gas X and liquid Y - heat-mass analogy|ER.7 — the heat–mass analogy]]

> [!info]- Slide page
> ![[ER-page-6.png]]
