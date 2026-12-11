---
course: ME 452
topic: End-term review
problem: ER.3
title: "Turbine blade — similarity when `Re` is unchanged"
tags: [me452, end-term-review, worked-problem, convection, similarity, nusselt, boundary-layer]
aliases: [ER.3, Prob 3, Review Prob 3]
source: "EndTermReviewQuestions.pdf slide 3"
textbook: "Incropera 7th ed Example 6.5 (p. 403–404); cf. Problem 6.28"
module: Module 7
up: "[[ME 452 - End-Term Review - Worked Problems]]"
prev: "[[ME 452 - ER.2 Water over a flat plate - laminar plus turbulent average]]"
next: "[[ME 452 - ER.4 Naphthalene cylinder - sublimation rate]]"
---

# ME 452 — ER.3 · Turbine blade: similarity when `Re` is unchanged

> [!summary] Answer
> Part 1: `q''_1(x*) = 122,000 W/m²`. Part 2: `q''_2(x*) = 47,500 W/m²`.
> Part 1 works because `h` does **not** change when only `T_s` changes. Part 2 works because `Re_L` is unchanged, so `Nu` is unchanged — and then `h = Nu k/L` still halves, because `L` doubled.

## The problem, as printed on the slide

> Experimental tests using air as the working fluid are conducted on a portion of the turbine blade shown in the sketch. The heat flux to the blade at a particular point (`x*`) on the surface is measured to be `q'' = 95,000 W/m²`. To maintain a steady-state surface temperature of 800 °C, heat transferred to the blade is removed by circulating a coolant inside the blade.
> 1. Determine the heat flux to the blade at `x*` if its temperature is reduced to `T_s,1 = 700 °C` by increasing the coolant flow.
> 2. Determine the heat flux at the same **dimensionless** location `x*` for a similar turbine blade having a chord length of `L = 80 mm`, when the blade operates in an airflow at `T∞ = 1150 °C` and `V = 80 m/s`, with `T_s = 800 °C`.

Original conditions (schematic): air, `V = 160 m/s`, `T∞ = 1150 °C`, blade chord `L = 40 mm`, `T_s = 800 °C`, red arrow `q''(x*) = 95,000 W/m²` onto the suction side, coolant channel drawn inside the blade.

The slide draws only the original blade; the `L = 40 mm` dimension **is** on the slide (it is the number the second part needs, and it is easy to miss).

## Given · Find · Assumptions

| | |
|---|---|
| Given | `q''(x*) = 95,000` W/m² at `T_s = 800 °C`, `T∞ = 1150 °C`, `V = 160` m/s, `L = 40` mm |
| Find | `q''_1(x*)` at `T_s,1 = 700 °C`; `q''_2(x*)` for a geometrically similar blade, `L₂ = 80` mm, `V₂ = 80` m/s |
| Assume | steady state; incompressible flow (`Ma = 160/736 ≈ 0.22`, `80/736 ≈ 0.11`, both fine); **constant air properties**; the second blade is geometrically similar and `x*` is the same *dimensionless* position |

## The idea that does all the work

For a fixed shape, the dimensionless wall gradient — the Nusselt number — is fixed by the dimensionless flow:

```
Nu = h L / k = f( x*,  Re_L ,  Pr )        Re_L = V L / nu        (Incropera Eq. 6.49)
```

That is the whole content of boundary-layer **similarity**: the dimensionless boundary-layer equations contain no length and no velocity separately, only `Re_L` (and `Pr`, and the shape). So:

```
same shape  +  same Re_L  +  same Pr   ==>   same Nu
```

and then `h` follows from `h = Nu · k / L`. **`Nu` unchanged does not mean `h` unchanged** — `L` and `k` still sit on the right-hand side. That single sentence is the difference between the right and wrong answers in part 2.

## Solution — Part 1 (`T_s` lowered to 700 °C)

Step 1, get `h` at `x*` from the measurement (Newton's law of cooling):

```
q'' = h (T∞ − T_s)     ->     h = 95,000 / (1150 − 800) = 95,000/350 = 271 W/m2 K
```

Step 2, ask what could change `h`. `h = Nu k / L`, and `Nu = f(x*, Re_L, Pr)`:

| quantity | changes with `T_s`? |
|---|---|
| `x*` (dimensionless position) | no — same point on the same blade |
| `V`, `L`, `ν` | no — same airflow, same blade. `ν` would change only if the *film* temperature changed enough to move the properties |
| `Pr` (air) | ~no — for gases `Pr ≈ 0.72` over a huge temperature range (Table A.4: 0.707 at 300 K, 0.728 at 1200 K) |
| `k` (air) | no — same film temperature region, and it is the same `k` in `h = Nu k/L` either way |

So `Nu` is unchanged, `L` and `k` are unchanged ⇒ **`h` is unchanged** ⇒ only `ΔT` changed:

```
q''_1 = h (T∞ − T_s,1) = 271.4 × (1150 − 700) = 271.4 × 450
      = 95,000 × 450/350  =  122,100  ≈  122,000 W/m2
```

Sanity check: cooling the blade harder *increases* the heat arriving at it. That is not a paradox — `q'' = h ΔT` and `h` is set by the flow, not by how hard you pump the coolant. Remove more heat and the surface moves further from `T∞`, so more heat arrives, until the energy balance closes (the extra heat is what the coolant now carries away).

## Solution — Part 2 (bigger blade, slower air)

Step 1, check the Reynolds number. `V` halves and `L` doubles:

```
Re_L,2 = V2 L2 / nu = (V/2)(2L)/nu = V L / nu = Re_L      -> unchanged
```

So `x*` (dimensionless), `Re_L` and `Pr` are all unchanged ⇒ `Nu₂ = Nu`.

Step 2, convert `Nu` back to `h` — this is where `L` re-enters:

```
Nu2 = h2 L2 / k = h L / k    ->    h2 = h (L / L2) = 271.4 × (40/80) = 135.7 W/m2 K
```

Step 3, heat flux at the same dimensionless point (`ΔT = 350 °C` again, same as the original):

```
q''_2 = h2 (T∞ − T_s) = 135.7 × 350 = 47,500 W/m2
        (= q'' × L/L2 = 95,000 × 0.04/0.08)
```

For scale, at the film temperature `T_f = (800 + 1150)/2 = 975 °C ≈ 1248 K` air has `ν ≈ 1.73×10⁻⁴ m²/s`, `k ≈ 0.079 W/m·K`, `Pr ≈ 0.72`, so `Re_L ≈ 3.7×10⁴` and `Nu ≈ 140` — a laminar-ish external-flow value for a blade, consistent with `Nu = f(x*, Re_L, Pr)` being the tool.

## How much does the "constant properties" assumption cost?

The book flags this itself, and it is the kind of comment that earns the "critical thinking" mark. If properties are evaluated at each case's **film temperature** — `T_f,1 = (700+1150)/2 = 925 °C ≈ 1198 K` and `T_f,2 = (800+1150)/2 = 975 °C ≈ 1248 K` — then `ν` is *not* identical between the two blades and `Re_L` is not *exactly* equal:

```
case 1: nu(1198 K) = 1.62e-4 -> Re_L,1 = 160×0.04/1.62e-4 = 3.94e4,  k = 0.0762
case 2: nu(1248 K) = 1.74e-4 -> Re_L,2 =  80×0.08/1.74e-4 = 3.69e4,  k = 0.0790
```

`Re` differs by 6 %. Propagating that through an assumed `Nu ∝ Re^m`:

| assumed `m` | `Nu₂` | `h₂ = Nu₂ k₂/L₂` | `q''₂` | vs 47,500 |
|---|---|---|---|---|
| 0.5 (laminar-like) | 137.9 | 136.2 W/m²·K | 47,700 | +0.4 % |
| 0.85 (turbulent-like) | 134.7 | 133.1 W/m²·K | 46,600 | −2 % |

So the clean answer is right to a few percent, and — as the book's comment says — **if the Reynolds numbers really differed, you could not get `q''₂` at all** without knowing the actual function `f(x*, Re_L, Pr)`. This problem is solvable precisely *because* the author chose `V` and `L` to change by reciprocal factors. That is the exam lesson: look for the group that stayed constant before reaching for a correlation.

> [!warning] Traps in this problem
> - **"Same `Re`, so same `h`."** Same `Re` gives the same `Nu`. `h` carries `1/L`. Part 2's entire answer is that factor of 2.
> - **"Lowering `T_s` lowers the heat flux."** It raises it. `h` is set by the flow; `ΔT` is what you changed.
> - **`x*` is a dimensionless location.** For the similar blade you must match `x*/L`, not the distance in mm from the leading edge.
> - **Missing `L = 40 mm` on the slide.** Without it the ratio `L/L₂` cannot be formed. It is drawn as a dimension line along the chord.
> - **Heat flux vs heat rate.** The problem gives and asks for `q''` (W/m²), not `q` (W). No area is needed — and none is given.
> - **Radiation.** At 1150 °C radiation is physically present, but the problem is a convection-similarity exercise: the measured `q''` is treated as the convective flux. Do not add `εσT⁴` unless the problem asks.

> [!question]- Check yourself
> 1. In part 1, if the coolant flow is increased so much that `T_s → 600 °C`, what does `q''` approach? (`271.4 × 550 = 149,000 W/m²`, as long as properties stay constant.)
> 2. A third blade has `L₃ = 80` mm but the *same* `V = 160 m/s`. Can you find `q''₃` from the given data? (No: `Re_L,₃ = 2 Re_L`, so `Nu₃ ≠ Nu` and the functional form `f` would be needed.)
> 3. Why is `Pr` for air effectively constant here while `k` and `ν` change a lot? (For dilute gases `ν` and `α` both scale roughly like `T^1.5/T`, so their ratio barely moves — Table A.4: `Pr = 0.707` at 300 K, `0.728` at 1200 K.)
> 4. What would you have to add to make this a *conduction* problem? (The blade's own conduction and the coolant-side convection — the blade metal is at `T_s` by assumption here; that is what "internally cooled" is buying you.)

## Links

[[ME 452 - 7.7 Similarity parameters - Re, Pr, Cf, Nu|7.7 `Re`, `Pr`, `Nu` — the similarity parameters]] · [[ME 452 - 7.1 Convection = conduction at the wall + advection in the fluid|7.1 `h` is the wall gradient]] · [[ME 452 - 8.1 Similarity - what the word actually means|8.1 what similarity means]] · [[ME 452 - 7.3 The thermal boundary layer and Pr|7.3 `Pr`]] · [[ME 452 - A.3 Dimensionless Groups|A.3 dimensionless groups]] · [[ME 452 - A.5 Which Tool Do I Use|A.5 decision tree]]

Previous: [[ME 452 - ER.2 Water over a flat plate - laminar plus turbulent average|ER.2]] · Next: [[ME 452 - ER.4 Naphthalene cylinder - sublimation rate|ER.4 — naphthalene cylinder]]

> [!info]- Slide page
> ![[ER-page-3.png]]
