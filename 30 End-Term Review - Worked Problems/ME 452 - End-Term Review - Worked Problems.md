---
course: ME 452
topic: End-term review
title: "End-term review — the 7 slide problems, worked in full"
tags: [me452, end-term-review, worked-problem, convection, boundary-layer, mass-transfer, hub]
aliases: [End-Term Review, EndTermReviewQuestions, ER set, Review Problems 1-7]
source: "/EndTermReviewQuestions.pdf (7 image-only slides, 792x612 pt)"
decoded: "2026-12-07 — text layer empty; each page read with tesseract OCR on 250-dpi crops + vision. Page images in images/ER-page-1..7.png"
up: "[[ME 452 - Home]]"
---

# ME 452 — End-term review: 7 problems, worked in full

> [!info] What this set is
> `EndTermReviewQuestions.pdf` (Incropera 7th ed. material, posted for the ME 452 end term). Seven slides, one problem each. The PDF has **no text layer** — it is a PowerPoint export, so the numbers live only in the pictures. Each page was read twice (OCR on 250-dpi crops, then vision) before solving, and every value was checked against the textbook.
> Problems 1–4 are **worked textbook examples** (Ex. 6.1, 6.4, 6.5, 6.2); problems 5–7 are **end-of-chapter problems** (6.2, 6.36, 6.57).

> [!summary] The whole set in one line
> Five of the seven problems are decided by **one idea**: write the thing you want as a *dimensionless group*, check which groups did **not** change between the two situations, and let the changed one carry the answer. `Nu = f(Re, Pr)` is the sentence that solves Prob 3 and Prob 7; `h_bar = (1/L)∫h_x dx` solves Prob 1 and 2; `wall gradient` solves Prob 5 and 6.

## The seven answers

| # | Slide problem | Where it comes from | Answer | Note |
|---|---|---|---|---|
| 1 | `h_x = a x^-0.1` on a very rough flat plate; ratio `h_bar_x/h_x` | Ex. 6.1 | **`h_bar_x / h_x = 1/0.9 = 1.11`**, constant in `x` | `1.11`, **not** 2 — 2 is only for `x^-1/2` |
| 2 | Water, 1 m/s, `L = 0.6` m, `T = 300 K` and `350 K`; average `h` | Ex. 6.4 | **1620 W/m²·K** (300 K), **3710 W/m²·K** (350 K) | slide never states the question; transition at `x_c = 0.43` / `0.19` m |
| 3 | Turbine blade, `q'' = 95,000` W/m², `T∞ = 1150 °C` | Ex. 6.5 | **`q''_1 = 122,000 W/m²`** (`T_s = 700 °C`), **`q''_2 = 47,500 W/m²`** (`L_2 = 80` mm, `V_2 = 80` m/s) | `Nu` unchanged ≠ `h` unchanged |
| 4 | Naphthalene cylinder, `D = 20` mm, `h_m = 0.05` m/s | Ex. 6.2 | **`n'_A = 2.01 × 10⁻⁶ kg/(s·m)`** | area per unit length is `πD`, not `D` |
| 5 | `u = Ay + By² − Cy³`, `T = D + Ey + Fy² − Gy³`; find `Cf`, `h` | Prob. 6.2 | **`Cf = 2 mu A/(rho u_inf^2)`**, **`h = -k_f E/(T_s - T_inf)`** | only the `y = 0` slopes (`A`, `E`) matter |
| 6 | Air `δ_t` 13 % > `δ`; find `δ/δ_t` for ethylene glycol | Prob. 6.36 | **`δ/δ_t = Pr^(1/3) ≈ 5.3 – 6.0`** (`Pr = 151` at 300 K, `≈210` at 293 K) | ask is the *inverse* of the given ratio |
| 7 | Gas X over an object, `h_bar = 25` W/m²·K; object now wet with liquid Y | Prob. 6.57 | **`h_m = 0.024 m/s`** | `Liquid Y` row is a distractor |

## The four moves this set drills

1. **Local → average is an integral, never an arithmetic mean.**
   `h_bar = (1/L)∫_0^L h_x dx`. If `h_x = a x^-m`, then `h_bar/h_x = 1/(1−m)` (Prob 1: `m = 0.1` → 1.11). If the law *changes partway* (laminar→turbulent), split the integral at `x_c`, and get `x_c` from `Re_x,c = 5×10⁵`, not from the geometry (Prob 2).
2. **`Nu = f(x*, Re_L, Pr)` is a lock.** Same shape + same `Re` + same `Pr` ⇒ same `Nu`. Then `h = Nu·k/L`: `h` can still change because `L` or `k` changed. That single step is the whole of Prob 3, and its mass-transfer twin is the whole of Prob 7.
3. **`h` and `Cf` are wall gradients.** `h = -k_f (dT/dy)|_0/(T_s − T∞)`, `tau_s = mu (du/dy)|_0`, `Cf = tau_s/(rho u_inf^2/2)`. Everything about the profile away from the wall is decoration; only the slope at `y = 0` is asked for (Prob 5). And `delta/delta_t = Pr^(1/3)` is the same idea stated for thicknesses instead of slopes (Prob 6).
4. **Heat ↔ mass is a substitution table** (`k→D_AB`, `h→h_m`, `Pr→Sc`, `Nu→Sh`, same `C`, same `m`), valid for `0.6 < Pr, Sc < ~60` with small net mass transfer (Prob 7).

## The traps this set is built to catch

- Reading a superscript off a slide as `-1/2` out of habit (Prob 1) or as `-0.2` for the laminar law (Prob 2). Both were re-read from 250–800 % zoom crops before use.
- Averaging two *constants* instead of integrating two *functions* (Prob 2).
- Saying "same `Re`, so same `h`" (Prob 3, part 2) — same `Re` gives same `Nu`; `h` still carries `1/L`.
- Forgetting the perimeter `πD` when a rate is asked **per unit length** (Prob 4).
- Using the far-field (`y = δ`) conditions to compute `h` (Prob 5) — the gradient is at the wall.
- Inverting the ratio that is asked for (Prob 6: given `δ_t/δ = 1.13`, find `δ/δ_t`).
- Grabbing the properties of the *liquid* row when the boundary layer is a *gas* (Prob 7).

## The seven notes

- [[ME 452 - ER.1 Local vs average h on a rough plate|ER.1 — local vs average `h` on a rough plate]]
- [[ME 452 - ER.2 Water over a flat plate - laminar plus turbulent average|ER.2 — water over a flat plate: laminar + turbulent average]]
- [[ME 452 - ER.3 Turbine blade - similarity when Re is unchanged|ER.3 — turbine blade: similarity when `Re` is unchanged]]
- [[ME 452 - ER.4 Naphthalene cylinder - sublimation rate|ER.4 — naphthalene cylinder: sublimation rate]]
- [[ME 452 - ER.5 Cubic profiles - Cf and h from wall gradients|ER.5 — cubic profiles: `Cf` and `h` from wall gradients]]
- [[ME 452 - ER.6 Ethylene glycol - delta over delta_t|ER.6 — ethylene glycol: `δ/δ_t`]]
- [[ME 452 - ER.7 Gas X and liquid Y - heat-mass analogy|ER.7 — gas X and liquid Y: the heat–mass analogy]]

Drill version (questions first, answers folded shut): [[ME 452 - End-Term Review - Self-Test Sheet|End-term review — self-test sheet]]

Folder: `30 End-Term Review - Worked Problems/` — this hub, 7 problem notes, 1 self-test sheet, and `images/ER-page-1..7.png` (the slides at 140 dpi, embedded in each note).

## Which course unit each problem is testing

| Problem | Units to read first |
|---|---|
| ER.1, ER.2 | [[ME 452 - 7.4 Local and average coefficients|7.4]], [[ME 452 - 7.5 Laminar, transition, turbulent — and why h jumps at transition|7.5]], [[ME 452 - 8.6 Turbulent and mixed boundary layers|8.6]] |
| ER.3 | [[ME 452 - 7.7 Similarity parameters - Re, Pr, Cf, Nu|7.7]], [[ME 452 - 7.1 Convection = conduction at the wall + advection in the fluid|7.1]] |
| ER.4, ER.7 | [[ME 452 - 9.4 The convective mass transfer coefficient h_m|9.4]], [[ME 452 - 9.5 Sc, Sh, St_m, Le - the dimensionless cast|9.5]], [[ME 452 - 9.6 Correlations, and the heat–mass analogy made explicit|9.6]] |
| ER.5 | [[ME 452 - 7.1 Convection = conduction at the wall + advection in the fluid|7.1]], [[ME 452 - 7.6 The boundary-layer equations, term by term|7.6]], [[ME 452 - 7.8 Boundary-layer analogies - measuring drag to get heat transfer|7.8]] |
| ER.6 | [[ME 452 - 7.3 The thermal boundary layer and Pr|7.3]], [[ME 452 - 7.2 The velocity boundary layer - delta, and why it grows downstream|7.2]] |

Related exam-prep notes: [[ME 452 - Appendix B - Traps That Cost Marks|Appendix B — the traps that cost marks]] · [[ME 452 - A.1 The One-Page Sheet|A.1 — the one-page sheet]] · [[ME 452 - A.5 Which Tool Do I Use|A.5 — which tool do I use]] · [[ME 452 - A.6 The 20 Derivations to Reproduce Cold|A.6 — the 20 derivations]].

---

> [!info]- How these slides were decoded (provenance)
> `pdftotext` on the PDF returns only `Prob1 … Prob7` — every other character is inside the slide images (PowerPoint export, 792 × 612 pt). Each page was rendered at 250 dpi (`pdftoppm -r 250`), OCR'd with tesseract (`--psm 4`, `--psm 6`, `--psm 7` on crops), then superscripts, Greek letters and table cells were cropped at 300–800 % and re-OCR'd, and finally read by vision. Numbers below come from OCR where OCR and vision agreed; the exponent in ER.1 (`−0.1`, and the units `W/m^1.9·K`), the `29 × 10⁻⁶` in ER.7, and every `δ`, `δ_t` in ER.6 came from zoomed crops plus vision, because whole-page OCR mangles superscripts and Greek letters. Every problem was then matched to its textbook source and the textbook's own arithmetic re-derived independently.
>
> Two slide defects found while decoding, both worth knowing before an exam:
> - **ER.2's slide never states the question.** It stops after the four constants. The textbook sentence is "Determine the average convection coefficient, `h_bar`, over the entire plate for the two water temperatures."
> - **ER.7's schematic prints `Re_L = 1×10⁻⁴`** while the problem text says `1 × 10⁴`. Use `10⁴` (it cancels anyway, since the two situations share the same `Re`).

> [!info]- Page images
> ![[ER-page-1.png]]
> ![[ER-page-2.png]]
> ![[ER-page-3.png]]
> ![[ER-page-4.png]]
> ![[ER-page-5.png]]
> ![[ER-page-6.png]]
> ![[ER-page-7.png]]
