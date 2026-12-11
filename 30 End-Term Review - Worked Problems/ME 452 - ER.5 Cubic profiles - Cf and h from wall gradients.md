---
course: ME 452
topic: End-term review
problem: ER.5
title: "Cubic profiles — `Cf` and `h` from wall gradients"
tags: [me452, end-term-review, worked-problem, boundary-layer, friction-coefficient, wall-gradient]
aliases: [ER.5, Prob 5, Review Prob 5]
source: "EndTermReviewQuestions.pdf slide 5 (text only, no schematic)"
textbook: "Incropera 7th ed Problem 6.2; cf. Problems 6.3, 6.56"
module: Module 7
up: "[[ME 452 - End-Term Review - Worked Problems]]"
prev: "[[ME 452 - ER.4 Naphthalene cylinder - sublimation rate]]"
next: "[[ME 452 - ER.6 Ethylene glycol - delta over delta_t]]"
---

# ME 452 — ER.5 · Cubic profiles: `Cf` and `h` from wall gradients

> [!summary] Answer
> `Cf = 2 mu A / (rho u_inf^2)`  and  `h = − k_f E / (T_s − T∞) = k_f E/(T∞ − T_s)`, with `T_s = D`.
> Only the **wall slopes** `A = (du/dy)|_0` and `E = (dT/dy)|_0` matter. `B, C, F, G` are needed only to make the profiles satisfy the conditions at the edge of the layer.

## The problem, as printed on the slide

> In flow over a surface, velocity and temperature profiles are of the forms
> `u(y) = Ay + By² − Cy³`  and  `T(y) = D + Ey + Fy² − Gy³`
> where the coefficients `A` through `G` are constants. Obtain expressions for the friction coefficient `Cf` and the convection coefficient `h` in terms of `u∞`, `T∞`, and appropriate profile coefficients and fluid properties.

Signs and powers, verified by cropping the terms to 400 % and OCR'ing them (`By2 — Cy3`, `Fy2 — Gy3`) and then reading the crops: `+By²`, `−Cy³`, `+Fy²`, `−Gy³`. Whole-page OCR flattens the superscripts to apostrophes, so this is a "crop it or guess it" slide. There is no schematic — `y` is the coordinate **normal to the surface**, measured from the wall (`y = 0`), and the boundary-layer edge is at `y = δ`.

## Given · Find · Assumptions

| | |
|---|---|
| Given | the two cubic profiles, `u∞`, `T∞` |
| Find | `Cf`, `h` |
| Assume | steady incompressible flow over a surface; Newtonian fluid (so `tau = mu du/dy`); constant fluid properties `mu`, `k_f`, `rho`, `cp`; `y = 0` at the wall, `y = δ` at the edge of the boundary layer |
| Definitions doing the work | `tau_s = mu (du/dy)|_0`; `Cf = tau_s/(rho u_inf²/2)`; `h = q''_s/(T_s − T∞)` with `q''_s = −k_f (dT/dy)|_0` |

## Solution — the two quantities are wall slopes, nothing else

### Step 1 — Wall shear stress from the velocity profile

```
u(y)  = Ay + By^2 − Cy^3
du/dy = A  + 2By − 3Cy^2

at y = 0:  (du/dy)|_0 = A            (the B and C terms vanish: they carry a factor y)

tau_s = mu (du/dy)|_0 = mu A
```

Note the structure: at the wall the fluid is **at rest** (no-slip), so there is no convection there — momentum reaches the wall by diffusion alone, and the wall shear *is* the velocity slope. Same story for heat in Step 3. That is [[ME 452 - 7.1 Convection = conduction at the wall + advection in the fluid|7.1]] in symbols.

Check no-slip: `u(0) = 0` ✓ automatically, because the profile has no constant term. (A profile written with a constant term would be asserting slip at the wall — a common wrong-form trap.)

### Step 2 — Friction coefficient

```
Cf = tau_s / ( rho u_inf² / 2 )  =  2 mu A / ( rho u_inf² )        [dimensionless]
```

`Cf` is wall shear measured in units of the flow's dynamic pressure. If you want the *local* value on a flat plate, this is `Cf_x`; the plate average is `Cf = (1/L)∫_0^L Cf_x dx` (see [[ME 452 - 8.4 What the numerical solution gives you, and how friction follows|8.4]]).

Units check: `mu A` = (kg/m·s)(1/s) = kg/(m·s²) = N/m² = Pa ✓, and `rho u_inf²` = kg/m³ × m²/s² = Pa ✓.

### Step 3 — Surface heat flux from the temperature profile

Fourier at the wall, in the `+y` (into the fluid) direction:

```
T(y)  = D + Ey + Fy^2 − Gy^3
dT/dy = E  + 2Fy − 3Gy^2

q''_s (into the fluid) = − k_f (dT/dy)|_0 = − k_f E
```

Newton's law of cooling on the same surface:

```
q''_s = h ( T_s − T∞ ),   with  T_s = T(0) = D
```

Equate and solve:

```
h = − k_f E / (T_s − T∞) = − k_f E / (D − T∞) = k_f E / (T∞ − T_s)      [W/m2 K]
```

**Sign discipline (this is where most attempts go wrong).** `h` must come out positive:

| situation | `T_s` vs `T∞` | required sign of `E` | `h` |
|---|---|---|---|
| surface being **cooled** | `T_s > T∞` | `E < 0` (temperature falls away from the wall) | `−k_f E/(T_s−T∞) > 0` ✓ |
| surface being **heated** | `T_s < T∞` | `E > 0` | `k_f E/(T∞−T_s) > 0` ✓ |

If your `h` comes out negative, you have either flipped Fourier's sign or written Newton's law as `h(T∞−T_s)`. Equivalent safe form: `h = k_f |E| / |T_s − T∞|`, then state which side of the wall the heat goes.

`k_f` is the **fluid's** conductivity, not the solid's. That distinction is a standing trap in this course ([[ME 452 - Appendix B - Traps That Cost Marks|Appendix B]]: "`k_f` in `h` and `Nu`; the solid's `k` in `Bi`").

### Step 4 — Why the other four coefficients are not in the answer

`B, C, F, G` shape the profile *away from the wall*. They still have to obey the boundary-layer edge conditions, and those are worth writing down because they are what makes the seven constants seven instead of free:

```
no slip:            u(0) = 0                    -> satisfied (no constant term in u)
wall temperature:   T(0) = D = T_s
edge of layer:      u(δ) = u∞        ->  A δ + B δ² − C δ³ = u∞
                    u'(δ) = 0        ->  A + 2Bδ − 3Cδ² = 0        (no shear at the edge)
                    T(δ) = T∞        ->  E δ + F δ² − G δ³ = T∞ − T_s
                    T'(δ) = 0        ->  E + 2Fδ − 3Gδ² = 0
```

Solving the last pair for `B`, `C` in terms of `A`, `u∞`, `δ`:

```
C δ² = 2 u∞ − A δ                ->   C = (2u∞ − A δ)/δ³
B δ  = 3 u∞ − 2A δ               ->   B = (3u∞ − 2A δ)/δ²
```

and identically for the thermal trio (`F δ = 3(T∞−T_s) − 2Eδ`, `G δ² = 2(T∞−T_s) − Eδ`).

**Key structural point:** the edge conditions remove *two* of the three unknowns per profile, but they do **not** fix `A` (or `E`). The wall slope is a result of solving the whole boundary-layer problem — that is exactly why the question says "in terms of … appropriate profile coefficients" instead of asking for a number. `A` and `E` are what a boundary-layer solution (Blasius, an integral method, or a CFD run) ultimately hands you.

### Step 5 — What `A` and `E` look like for real profiles (sanity check on the machinery)

The classic Pohlhausen cubic for laminar flat-plate flow is `u/u∞ = (3/2)(y/δ) − (1/2)(y/δ)³`, i.e. `A = 1.5 u∞/δ`, `B = 0`, `C = 0.5 u∞/δ³` — and indeed Step 4's formulas give `B = 3u∞/δ − 2(1.5u∞/δ) = 0` ✓ and `C = (2u∞ − 1.5u∞)/δ³ ✓`. Plugging in `δ = 5x/√Re_x`:

```
Cf_x = 2 mu A/(rho u_inf²) = 3 mu/(rho u_inf δ) = (3/5) mu/(rho u_inf x) √Re_x = 0.60 / √Re_x
```

Blasius gives `Cf_x = 0.664/√Re_x` — the cubic approximation is 10 % low, which is exactly the expected quality of a cubic profile ([[ME 452 - 8.3 The Blasius transformation, derived|8.3]], [[ME 452 - 8.4 What the numerical solution gives you, and how friction follows|8.4]]).

Same for heat with `T(y) = T_s + (T∞−T_s)[(3/2)(y/δ_t) − (1/2)(y/δ_t)³]`, so `E = 1.5(T∞−T_s)/δ_t`:

```
h  = k_f E/(T∞ − T_s) = 1.5 k_f / δ_t
Nu_x = h x/k_f = 1.5 (x/δ_t) = 1.5 (√Re_x/5) Pr^(1/3) = 0.30 Re_x^(1/2) Pr^(1/3)
```

against the exact `Nu_x = 0.332 Re_x^(1/2) Pr^(1/3)` — again 10 % low, same cubic-profile accuracy. **`h ∝ 1/δ_t`** is the physical content: the whole question of `h` is the thickness of the layer the heat must diffuse through.

### Step 6 — The consistency check the problem is quietly testing

Divide the two answers. With the "heated surface" sign convention (`E > 0`, `T∞ > T_s`):

```
Cf/2 = mu A / (rho u_inf^2)
St   = h/(rho cp u_inf) = k_f E / [ rho cp u_inf (T_inf − T_s) ]
St · Pr = mu E / [ rho u_inf (T_inf − T_s) ]

(Cf/2) / St  =  Pr · [ A / (u_inf/delta) ] / [ E / ((T_inf − T_s)/delta) ]
             =  Pr · (dimensionless velocity slope) / (dimensionless temperature slope)
```

So `Cf/2 = St` (the Reynolds analogy, [[ME 452 - 7.8 Boundary-layer analogies - measuring drag to get heat transfer|7.8]]) holds **iff `Pr = 1` and the two dimensionless profiles are the same function of `y/delta`** — same thickness, same wall slope. Then drag and heat transfer are the same measurement, which is why the two halves of this problem were assigned together. Check it against Blasius at `Pr = 1`: `Cf_x = 0.664/√Re_x`, `St_x = Nu_x/(Re_x Pr) = 0.332√Re_x/Re_x = 0.332/√Re_x = Cf_x/2` ✓.

> [!warning] Traps in this problem
> - **Differentiating and then evaluating at `y = δ`.** The gradient is wanted at `y = 0`. `dT/dy|_δ = 0` is a *boundary condition*, not the answer.
> - **`h = −k_f E/(T_s − T∞)` written as `+k_f E/(T_s − T∞)`.** Sign errors here make `h` negative, which is an unmistakable red flag.
> - **Using the solid's `k`.** It is the fluid's `k_f`: the conduction happens in the fluid's stagnant film.
> - **`Cf` definition.** `Cf = tau_s/(½ rho u∞²)`; forgetting the `½` gives an answer off by a factor 2 (compare `Cf = mu A/(rho u∞²)`).
> - **Assuming `A` can be found from the profile alone.** It cannot; the edge conditions leave it free. If a later part of a question gives you `u∞` and `δ`, *then* you can use the cubic to get `A = 1.5u∞/δ`-style values.
> - **Mixing `Cf` (skin friction) with `C_d`** or with `Nu`/`St`. Each is a different normalisation of the same wall slope.

> [!question]- Check yourself
> 1. For a cooled surface with `T_s > T∞`, what must be true of `E` and of `G`'s contribution near the wall? (`E < 0`; `G` only bends the profile so that `T'(δ)=0`, it cannot change the wall slope.)
> 2. Two profiles with the same `u∞`, same `δ`, but different `B`: is `Cf` different? (No — `Cf` depends only on `A`; `B` and `C` are then slaved to `A` by the edge conditions.)
> 3. If `Pr = 1` and you set `T(y) = T_s + (T∞−T_s)u(y)/u∞`, what does the ratio `Cf/2 = St` predict for `h`, and does it match `h = k_f E/(T∞−T_s)`? (Yes, identically: `E = (T∞−T_s)A/u∞`.)
> 4. Why is there no `cp` in `h` but there is one hidden in `St`? (Because `h` is a conductive-flux statement at the wall; `cp` enters only when you compare `h` to the flow's heat-carrying capacity.)

## Links

[[ME 452 - 7.1 Convection = conduction at the wall + advection in the fluid|7.1 why `h` is a wall gradient]] · [[ME 452 - 7.6 The boundary-layer equations, term by term|7.6 the boundary-layer equations]] · [[ME 452 - 7.7 Similarity parameters - Re, Pr, Cf, Nu|7.7 `Cf`, `Nu`, `St`]] · [[ME 452 - 7.8 Boundary-layer analogies - measuring drag to get heat transfer|7.8 Reynolds / Chilton–Colburn analogies]] · [[ME 452 - 8.5 The thermal problem - heat transfer for the Blasius flow|8.5 exact `Nu_x`]] · [[ME 452 - A.6 The 20 Derivations to Reproduce Cold|A.6 derivations]]

Previous: [[ME 452 - ER.4 Naphthalene cylinder - sublimation rate|ER.4]] · Next: [[ME 452 - ER.6 Ethylene glycol - delta over delta_t|ER.6 — `δ/δ_t` for ethylene glycol]]

> [!info]- Slide page
> ![[ER-page-5.png]]
