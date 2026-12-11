---
course: ME 452
topic: End-term review
problem: ER.4
title: "Naphthalene cylinder — sublimation rate per unit length"
tags: [me452, end-term-review, worked-problem, mass-transfer, convection, units]
aliases: [ER.4, Prob 4, Review Prob 4]
source: "EndTermReviewQuestions.pdf slide 4"
textbook: "Incropera 7th ed Example 6.2 (p. 387); cf. Problems 6.58, 6.61"
module: Module 9
up: "[[ME 452 - End-Term Review - Worked Problems]]"
prev: "[[ME 452 - ER.3 Turbine blade - similarity when Re is unchanged]]"
next: "[[ME 452 - ER.5 Cubic profiles - Cf and h from wall gradients]]"
---

# ME 452 — ER.4 · Naphthalene cylinder: sublimation rate per unit length

> [!summary] Answer
> `N'_A = 1.57 × 10⁻⁸ kmol/(s·m)` → `n'_A = 2.01 × 10⁻⁶ kg/(s·m)` (≈ 7.2 g per hour per metre of cylinder).
> One line: **rate = `h_m` × (surface area per unit length `πD`) × (concentration difference)**.

## The problem, as printed on the slide

> A long circular cylinder 20 mm in diameter is fabricated from solid naphthalene, a common moth repellant, and is exposed to an airstream that provides for an average convection mass transfer coefficient of `h_m = 0.05` m/s. The molar concentration of naphthalene vapor at the cylinder surface is `5 × 10⁻⁶` kmol/m³, and its molecular weight is 128 kg/kmol. **What is the mass sublimation rate per unit length of cylinder?**

Schematic on the slide: the cylinder drawn at an angle with a broken (cut) end and a dash-dot centreline; at the near end a dimension `D = 20 mm`; a dimension line `L` along the axis with break marks (meaning "per unit length"); three arrows from a cloud labelled "Air" carrying the labels `C_A,∞ = 0` and `h_m = 0.05 m/s`; a leader to the surface labelled `C_A,s = 5 × 10⁻⁶ kmol/m³`; and a red arrow pointing away from the surface labelled `n'_A` — the mass rate per unit length you are solving for.

**Exponent check:** whole-page OCR reads the superscript as `10~®` or `107`. A zoomed crop of the schematic label OCRs as `106`/`6` and vision shows `10⁻⁶`. The textbook agrees: `5 × 10⁻⁶ kmol/m³`. (The only `10⁻⁸` in this problem is the *answer* `N'_A = 1.57×10⁻⁸ kmol/s·m` — don't read it back into the data.)

## Given · Find · Assumptions

| | |
|---|---|
| Given | `D = 0.020` m; `h_m = 0.05` m/s (average); `C_A,s = 5×10⁻⁶` kmol/m³; `M_A = 128` kg/kmol |
| Find | `n'_A`, kg/(s·m) |
| Assume | steady state; **`C_A,∞ = 0`** (dry air, stated in the schematic); sublimation only (no liquid, no reaction); `h_m` already averaged over the cylinder |
| Rate law | `N_A = h_m A_s (C_A,s − C_A,∞)` (Incropera Eq. 6.15) |

## Solution

### Step 1 — Write the convective mass-transfer rate law

```
N_A  =  h_m  A_s ( C_A,s − C_A,∞ )        [kmol/s]
```

This is Newton's law of cooling with the mass cast:

```
heat:   q   =  h   A_s ( T_s   − T∞ )   [W]
mass:   N_A =  h_m A_s ( C_A,s − C_A,∞) [kmol/s]
```

`h_m` has units m/s (velocity!) — see [[ME 452 - 9.4 The convective mass transfer coefficient h_m|9.4]]. That is not a coincidence: it is the same "diffusion across a film of thickness δ" argument with `D_AB` in place of `k_f`.

### Step 2 — Area **per unit length** of a cylinder

For a cylinder of length `L`, `A_s = π D L`. Per unit length:

```
A_s / L = π D = π × 0.020 m = 6.283e-2 m2 per m of cylinder
```

This is the step that gets missed. `D` alone is not an area; `π D L` is. The slide's `L` dimension line with break marks is telling you "answer per metre", so divide by `L` immediately.

### Step 3 — Molar rate per unit length

```
N'_A = (pi D) h_m (C_A,s − 0)
     = 0.06283 m × 0.05 m/s × 5e-6 kmol/m3
     = 1.571e-8 kmol/(s·m)
```

### Step 4 — Convert molar → mass with the molecular weight

```
n'_A = M_A N'_A = 128 kg/kmol × 1.571e-8 kmol/(s·m)
     = 2.01e-6 kg/(s·m)       ≈  7.2e-3 kg/(h·m)   (7.2 g per hour per metre)
```

### Step 5 — Units audit (do this every time a mass-transfer number looks "too small")

```
h_m [m/s] × C_A [kmol/m3]                     = kmol/(m2·s)     molar flux
× (pi D) [m]                                  = kmol/(s·m)      molar rate per unit length
× M [kg/kmol]                                  = kg/(s·m)        mass rate per unit length   OK
```

Same route on a mass basis, as an independent check:

```
rho_A,s = C_A,s M_A = 5e-6 kmol/m3 × 128 kg/kmol = 6.4e-4 kg/m3
n''_A   = h_m rho_A,s = 0.05 × 6.4e-4 = 3.20e-5 kg/(m2·s)
n'_A    = n''_A × (pi D) = 3.20e-5 × 0.06283 = 2.01e-6 kg/(s·m)      same  OK
```

### Step 6 — Does the given concentration make physical sense?

```
C_A,s = 5e-6 kmol/m3 = 5e-3 mol/m3        (1 kmol = 1000 mol  -- do not skip this!)
p_A,s = C R T = 5e-3 × 8.314 × 298 ≈ 12 Pa
```

12 Pa is the right order for naphthalene's vapour pressure at room temperature (single-digit to tens of Pa), so the data are a saturated-vapor concentration near ambient temperature. This is the kind of check that tells you you did not misread a power of ten.

And the physical scale: a 1 m length of 20 mm rod holds `ρ π (D/2)² ≈ 1145 × 3.14×10⁻⁴ ≈ 0.36 kg`, so at `2.0×10⁻⁶ kg/(s·m)` it would sublime away in ≈ 5×10⁴ s ≈ 2 days; the radius recedes at `n'_A/(ρ_s π D) ≈ 2.8×10⁻⁸ m/s`. A mothball in *still* air lasts months, so `h_m = 0.05 m/s` is clearly a **forced-flow** value (natural-convection `h_m` is more like 1–3×10⁻³ m/s). The problem statement says "an airstream", which is exactly what licenses it.

> [!warning] Traps in this problem
> - **`π D` vs `D` vs `π D L`.** The area for a cylinder is the *lateral* area, `π D L`; no end faces (the ends are also exposed in reality, but a "long cylinder" means they are negligible — and the problem asks per unit length).
> - **kmol vs mol.** `5×10⁻⁶ kmol/m³ = 5×10⁻³ mol/m³`. Mixing the two moves every answer by 1000. See [[ME 452 - 9.1 Concentration measures, and how to convert between them|9.1 concentration measures]].
> - **`h_m` looks like a heat-transfer coefficient.** It is not W/m²·K; it is m/s. You cannot multiply it by a temperature difference.
> - **`C_A,∞ = 0` is an assumption**, not a measurement: it is "dry air". If the air already carried naphthalene vapor, the driving force is the *difference*, and the answer scales with it.
> - **Sublimation is not evaporation.** There is no liquid, no latent-heat balance to close here, and no interface temperature to solve for — `C_A,s` is handed to you. Contrast [[ME 452 - 9.7 Diffusion through a stagnant layer, and evaporation coupled to energy|9.7]], where the surface temperature *is* unknown and energy and mass must be solved together.
> - **`n'_A` vs `N'_A`.** Lowercase `n` = mass, uppercase `N` = molar. The slide's red arrow is labelled `n'_A`, i.e. it wants the mass rate; give kg/(s·m), not kmol/(s·m).

> [!question]- Check yourself
> 1. If the air were saturated with naphthalene (`C_A,∞ = C_A,s`), what is the sublimation rate? (Zero — the driving force is the difference, not the surface value.)
> 2. The cylinder diameter doubles. What happens to (a) `n'_A` per unit length and (b) the surface recession rate? (`n'_A` ×2 (more area). Recession rate is roughly unchanged: mass per unit length goes as `D²` while area goes as `D`, so lifetime doubles.)
> 3. What would you need to *compute* `h_m` instead of being given it? (`Sh = h_m L/D_AB = f(Re, Sc)` — a correlation, plus `D_AB` for naphthalene–air. See [[ME 452 - 9.6 Correlations, and the heat–mass analogy made explicit|9.6]] and [[ME 452 - ER.7 Gas X and liquid Y - heat-mass analogy|ER.7]].)
> 4. Would the answer change if the cylinder were square rather than round? (Only through the perimeter, and through `h_m` itself, which depends on the shape's correlation.)

## Links

[[ME 452 - 9.4 The convective mass transfer coefficient h_m|9.4 `h_m`]] · [[ME 452 - 9.1 Concentration measures, and how to convert between them|9.1 concentration units]] · [[ME 452 - 9.2 Fick's law - the rate law, and its families|9.2 the rate law family]] · [[ME 452 - 9.5 Sc, Sh, St_m, Le - the dimensionless cast|9.5 `Sc`, `Sh`]] · [[ME 452 - A.4 Units Audit|A.4 units audit]]

Previous: [[ME 452 - ER.3 Turbine blade - similarity when Re is unchanged|ER.3]] · Next: [[ME 452 - ER.5 Cubic profiles - Cf and h from wall gradients|ER.5 — `Cf` and `h` from wall gradients]]

> [!info]- Slide page
> ![[ER-page-4.png]]
