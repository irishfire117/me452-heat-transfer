---
course: ME 452
topic: End-term review
problem: ER.2
title: "Water over a flat plate — laminar plus turbulent average"
tags: [me452, end-term-review, worked-problem, convection, boundary-layer, local-vs-average, transition]
aliases: [ER.2, Prob 2, Review Prob 2]
source: "EndTermReviewQuestions.pdf slide 2"
textbook: "Incropera 7th ed Example 6.4 (p. 392–393); cf. Problem 6.47"
module: Module 7
up: "[[ME 452 - End-Term Review - Worked Problems]]"
prev: "[[ME 452 - ER.1 Local vs average h on a rough plate]]"
next: "[[ME 452 - ER.3 Turbine blade - similarity when Re is unchanged]]"
---

# ME 452 — ER.2 · Water over a flat plate: laminar + turbulent average

> [!summary] Answer
> `h_bar = 1620 W/m²·K` at 300 K and `h_bar = 3710 W/m²·K` at 350 K. The transition sits at `x_c = 0.43 m` (300 K) and `x_c = 0.19 m` (350 K) — warming the water moves transition up the plate by a factor 2.3, and that is most of the 2.3× jump in `h_bar`.

## The problem, as printed on the slide

> Water flows at a velocity `u∞ = 1 m/s` over a flat plate of length `L = 0.6 m`. Consider two cases, one for which the water temperature is approximately 300 K and the other for an approximate water temperature of 350 K. In the laminar and turbulent regions, experimental measurements show that the local convection coefficients are well described by
> `h_lam(x) = C_lam x^-0.5`  and  `h_turb(x) = C_turb x^-0.2`
> where `x` has units of m.

| constant | value | units |
|---|---|---|
| `C_lam,300` | 395 | W/m^1.5·K |
| `C_turb,300` | 2330 | W/m^1.8·K |
| `C_lam,350` | 477 | W/m^1.5·K |
| `C_turb,350` | 3600 | W/m^1.8·K |

> [!warning] The slide has no question on it
> The slide stops after the constants and goes straight to the schematic. The textbook sentence that belongs there (p. 392) is: **"Determine the average convection coefficient, `h_bar`, over the entire plate for the two water temperatures."** Answer that, because it is the only thing these four constants plus two power laws can be used for.

**Reading the slide.** Whole-page OCR mangles the superscripts on the metres (`m'5`, `m'8`, `m1.S`, `m'®`) but reads every mantissa right (395, 2330, 477, 3600); zoomed crops give `x^-0.5` (laminar) and `x^-0.2` (turbulent) and the units `W/m^1.5·K`, `W/m^1.8·K`. Those units are a built-in check on the exponents:

```
W m^-1.5 K^-1 × m^-0.5  =  W m^-2 K^-1  ->  W/m^2 K      OK (laminar, -0.5)
W m^-1.8 K^-1 × m^-0.2  =  W m^-2 K^-1  ->  W/m^2 K      OK (turbulent, -0.2)
```

## Given · Find · Assumptions

| | |
|---|---|
| Given | `u∞ = 1` m/s, `L = 0.6` m, the four constants, the two local laws |
| Find | `h_bar` over the whole plate, each temperature |
| Assume | steady state; **transition at `Re_x,c = 5 × 10⁵`** (the standard flat-plate value); properties at the stated water temperature |
| Properties (Incropera Table A.6, saturated water) | 300 K: `ρ = 997` kg/m³ (`v_f = 1.003×10⁻³`), `μ = 855×10⁻⁶` N·s/m², `k = 0.613` W/m·K, `Pr = 5.83`<br>350 K: `ρ = 974` kg/m³, `μ = 365×10⁻⁶` N·s/m², `k = 0.668` W/m·K, `Pr = 2.29` |

## Solution

### Step 1 — Find out how much of the plate is laminar, from `Re`, not from the picture

```
Re_x = u_inf x / nu           transition when Re_x = Re_x,c = 5e5

x_c = Re_x,c nu / u_inf = Re_x,c mu / (rho u_inf)
```

```
300 K:  nu = 855e-6 / 997 = 8.58e-7 m2/s   ->  x_c = 5e5 × 8.58e-7 / 1 = 0.429 m
350 K:  nu = 365e-6 / 974 = 3.75e-7 m2/s   ->  x_c = 5e5 × 3.75e-7 / 1 = 0.187 m
```

Both are `< L = 0.6 m`, so **both cases are mixed** — a laminar leading part and a turbulent rest. If you had found `x_c > L` the whole plate would be laminar and only `C_lam` would matter; if `x_c ≈ 0` you would skip the laminar integral.

Note the physics: heating water from 300 K to 350 K drops `μ` by a factor 2.3, so `ν` drops by the same factor, so the same velocity reaches `Re_x = 5×10⁵` a factor 2.3 sooner. Transition moves from 72 % of the plate to 31 % of the plate.

### Step 2 — Average by integrating, split at `x_c`

```
h_bar = (1/L) integral_0^L h dx
      = (1/L) [ integral_0^xc  C_lam  x^-0.5 dx  +  integral_xc^L  C_turb x^-0.2 dx ]

integral x^-0.5 dx = 2 x^0.5          (exponent -0.5 -> +0.5, divide by 0.5)
integral x^-0.2 dx = x^0.8 / 0.8      (exponent -0.2 -> +0.8, divide by 0.8)

h_bar = (1/L) [ (C_lam/0.5) x_c^0.5  +  (C_turb/0.8) ( L^0.8 - x_c^0.8 ) ]
```

Each term is *the area under that region's curve*, so it is automatically length-weighted. That is why you never average `C_lam` and `C_turb` and never weight by "fraction of plate" separately — the integral does the weighting.

### Step 3 — Numbers

**300 K** (`x_c = 0.429 m`):

```
laminar area  = (395/0.5) × 0.429^0.5                = 790   × 0.655  =  517
turbulent area= (2330/0.8) × (0.6^0.8 − 0.429^0.8)   = 2912.5× 0.1563 =  456
                                                    total        =  973
h_bar = 973 / 0.6 m  =  1622  ≈  1620 W/m2 K
```

**350 K** (`x_c = 0.187 m`):

```
laminar area  = (477/0.5) × 0.187^0.5                = 954   × 0.432  =  413
turbulent area= (3600/0.8) × (0.6^0.8 − 0.187^0.8)   = 4500  × 0.403  = 1812
                                                    total        = 2225
h_bar = 2225 / 0.6 m  =  3708  ≈  3710 W/m2 K
```

(If you round `x_c` to 0.19 m you get ≈ 3690 — the book's 3710 comes from keeping `x_c` unrounded. Carry `x_c` to three figures.)

### Step 4 — Sanity checks (do these on an exam; they are cheap)

**Bracket the answer.** The true `h_bar` must sit between the all-laminar and all-turbulent values:

| case | whole plate laminar | actual (mixed) | whole plate turbulent |
|---|---|---|---|
| 300 K | `2C_lam L^-0.5` = 1020 | **1622** | `(C_turb/0.8) L^-0.2` = 3226 |
| 350 K | 1232 | **3708** | 4984 |

**Check the jump at transition.** `h` is discontinuous at `x_c` in this model, and it must jump **up**:

```
300 K:  h_lam(x_c)  = 395 × 0.429^-0.5  =  603 W/m2 K
        h_turb(x_c) = 2330 × 0.429^-0.2 = 2760 W/m2 K   (4.6x jump)
350 K:  1102  ->  5032 W/m2 K                            (4.6x jump)
```

Reason: the turbulent boundary layer has a thin viscous sublayer, so the wall temperature gradient — which *is* `h` — is much steeper. See [[ME 452 - 7.5 Laminar, transition, turbulent — and why h jumps at transition|7.5]]. Thicker layer does **not** mean lower `h` across transition.

**Independent cross-check with the flat-plate correlation** ([[ME 452 - 8.6 Turbulent and mixed boundary layers|8.6]]), `Nu_L = (0.037 Re_L^4/5 − 871) Pr^(1/3)`:

```
300 K:  Re_L = 0.6/8.58e-7 = 7.00e5   Nu = 1590   h = Nu k/L = 1590×0.613/0.6 = 1624  (vs 1622)
350 K:  Re_L = 0.6/3.75e-7 = 1.60e6   Nu = 3337   h = 3337×0.668/0.6           = 3715  (vs 3708)
```

The slide's experimental power laws and the textbook correlation agree to 0.2 % and 0.2 %. If your answer had landed far from these, you would have a sign or split-point error.

### Step 5 — What the two cases *mean*

`h_bar` more than doubles from 300 K to 350 K. Two separate causes, both real:

1. **The constants themselves are bigger** (`C_lam` ×1.21, `C_turb` ×1.55) — warmer water is less viscous and more conductive, so `Nu` is bigger at the same `Re`.
2. **The turbulent fraction of the plate grows** from 28 % to 69 % of the length, and the turbulent region is where the big `h` lives.

Second-order point worth being able to say: the *laminar* contribution to the integral actually **falls** (517 → 413) because the laminar region is shorter, even though `C_lam` rose. Which effect dominates is decided by the numbers, not by intuition.

> [!warning] Traps in this problem
> - **The slide's drawing is not to scale.** It shows the laminar/turbulent split about 40 % along the plate. The computed value at 300 K is `x_c = 0.43 m` = 72 % of `L`. Trust the `Re` calculation, never the picture.
> - **Averaging the constants.** `h_bar ≠ (C_lam + C_turb)/2 · (something)`. Only the integral over `x` is legitimate.
> - **Assuming the whole plate is laminar** (or all turbulent). `Re_L = 7.0×10⁵ > 5×10⁵` at 300 K, so the plate is *mixed*. Compute `x_c` first.
> - **Getting `x_c` from `L`** ("transition at 40 % of the plate"). `x_c` comes from `ν` and `u∞`; it changes with water temperature, which is the whole point of the two cases.
> - **Losing 0.5 / 0.8 in the integration.** `∫x^-0.5 = 2x^0.5` and `∫x^-0.2 = 1.25 x^0.8`. Sign errors here are the most common arithmetic loss in this problem.
> - **Units of `C`.** They are W/m^1.5·K and W/m^1.8·K, not W/m²·K. See [[ME 452 - A.4 Units Audit|A.4 units audit]].
> - **Forgetting `h` jumps at transition** when sketching the plot the textbook asks for: `h` falls through the laminar region, jumps up at `x_c`, then falls again (more gently) in the turbulent region; `h_bar` rises monotonically toward its final value.

> [!question]- Check yourself
> 1. Which changes more when the water is heated: `x_c` or `C_turb`? (`x_c`: 0.429 → 0.187 m, ×0.44; `C_turb`: ×1.55. The transition shift is the bigger lever.)
> 2. If `u∞` doubled to 2 m/s, would the 300 K plate be more or less than half turbulent? (More: `x_c` halves to 0.21 m, so 65 % of the plate is turbulent.)
> 3. Why does `h` fall with `x` *inside* each region even though the boundary layer is thickening in one region and eddies are mixing in the other? (In both regimes the wall gradient still flattens downstream; turbulent mixing keeps the gradient large but it still decays with `x` — that is why the exponent is −0.2 rather than −0.5.)
> 4. Would `h_bar` be larger if the plate were turned so the flow saw 0.3 m instead of 0.6 m? (Yes — shorter plate, higher local `h` everywhere and a larger laminar-to-turbulent ratio; cf. [[ME 452 - 7.4 Local and average coefficients|7.4]].)

## Links

[[ME 452 - 7.4 Local and average coefficients|7.4 local vs average]] · [[ME 452 - 7.5 Laminar, transition, turbulent — and why h jumps at transition|7.5 transition]] · [[ME 452 - 8.6 Turbulent and mixed boundary layers|8.6 mixed-plate correlation]] · [[ME 452 - A.3 Dimensionless Groups|A.3 `Re`, `Pr`, `Nu`]] · [[ME 452 - A.4 Units Audit|A.4 units audit]]

Previous: [[ME 452 - ER.1 Local vs average h on a rough plate|ER.1 — one power law, ratio 1.11]] · Next: [[ME 452 - ER.3 Turbine blade - similarity when Re is unchanged|ER.3 — similarity when `Re` is unchanged]]

> [!info]- Slide page
> ![[ER-page-2.png]]
