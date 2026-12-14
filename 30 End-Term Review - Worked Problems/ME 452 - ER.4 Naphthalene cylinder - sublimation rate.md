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
> $N'_A = 1.57 \times 10^{-8}\,\mathrm{kmol/(s\cdot m)}$ → $n'_A = 2.01 \times 10^{-6}\,\mathrm{kg/(s\cdot m)}$ ($\approx 7.2\ \mathrm{g}$ per hour per metre of cylinder).
> One line: **rate = $h_m$ $\times$ (surface area per unit length $\pi D$) $\times$ (concentration difference)**.

## The problem, as printed on the slide

> A long circular cylinder 20 mm in diameter is fabricated from solid naphthalene, a common moth repellant, and is exposed to an airstream that provides for an average convection mass transfer coefficient of $h_m = 0.05\,\mathrm{m/s}$. The molar concentration of naphthalene vapor at the cylinder surface is $5 \times 10^{-6}\,\mathrm{kmol/m^3}$, and its molecular weight is $128\ \mathrm{kg/kmol}$. **What is the mass sublimation rate per unit length of cylinder?**

Schematic on the slide: the cylinder drawn at an angle with a broken (cut) end and a dash-dot centreline; at the near end a dimension $D = 20\ \mathrm{mm}$; a dimension line $L$ along the axis with break marks (meaning "per unit length"); three arrows from a cloud labelled "Air" carrying the labels $C_{A,\infty} = 0$ and $h_m = 0.05\,\mathrm{m/s}$; a leader to the surface labelled $C_{A,s} = 5 \times 10^{-6}\,\mathrm{kmol/m^3}$; and a red arrow pointing away from the surface labelled $n'_A$ — the mass rate per unit length you are solving for.

**Exponent check:** whole-page OCR reads the superscript as `10~®` or `107`. A zoomed crop of the schematic label OCRs as `106`/`6` and vision shows $10^{-6}$. The textbook agrees: $5 \times 10^{-6}\,\mathrm{kmol/m^3}$. (The only $10^{-8}$ in this problem is the *answer* $N'_A = 1.57\times10^{-8}\,\mathrm{kmol/(s\cdot m)}$ — don't read it back into the data.)

## Given · Find · Assumptions

| | |
|---|---|
| Given | $D = 0.020\,\mathrm{m}$; $h_m = 0.05\,\mathrm{m/s}$ (average); $C_{A,s} = 5\times10^{-6}\,\mathrm{kmol/m^3}$; $M_A = 128\,\mathrm{kg/kmol}$ |
| Find | $n'_A$, $\mathrm{kg/(s\cdot m)}$ |
| Assume | steady state; **$C_{A,\infty} = 0$** (dry air, stated in the schematic); sublimation only (no liquid, no reaction); $h_m$ already averaged over the cylinder |
| Rate law | $N_A = h_m A_s (C_{A,s} - C_{A,\infty})$ (Incropera Eq. 6.15) |

## Solution

### Step 1 — Write the convective mass-transfer rate law

$$
\begin{aligned}
N_A &= h_m\,A_s\,(C_{A,s} - C_{A,\infty}) \quad [\text{kmol/s}]
\end{aligned}
$$

This is Newton's law of cooling with the mass cast:

$$
\begin{aligned}
\text{heat:}\quad q &= h\,A_s\,(T_s - T_\infty) \quad [\text{W}] \\
\text{mass:}\quad N_A &= h_m\,A_s\,(C_{A,s} - C_{A,\infty}) \quad [\text{kmol/s}]
\end{aligned}
$$

$h_m$ has units $\mathrm{m/s}$ (velocity!) — see [[ME 452 - 9.4 The convective mass transfer coefficient h_m|9.4]]. That is not a coincidence: it is the same "diffusion across a film of thickness $\delta$" argument with $D_{AB}$ in place of $k_f$.

### Step 2 — Area **per unit length** of a cylinder

For a cylinder of length $L$, $A_s = \pi D L$. Per unit length:

$$
\begin{aligned}
\frac{A_s}{L} &= \pi D = \pi \times 0.020\ \text{m} = 6.283\times10^{-2}\ \text{m}^2\text{ per m of cylinder}
\end{aligned}
$$

This is the step that gets missed. $D$ alone is not an area; $\pi D L$ is. The slide's $L$ dimension line with break marks is telling you "answer per metre", so divide by $L$ immediately.

### Step 3 — Molar rate per unit length

$$
\begin{aligned}
N'_A &= (\pi D)\,h_m\,(C_{A,s} - 0) \\
&= 0.06283\ \text{m} \times 0.05\ \text{m/s} \times 5\times10^{-6}\ \text{kmol/m}^3 \\
&= 1.571\times10^{-8}\ \text{kmol/(s·m)}
\end{aligned}
$$

### Step 4 — Convert molar → mass with the molecular weight

$$
\begin{aligned}
n'_A &= M_A\,N'_A = 128\ \text{kg/kmol} \times 1.571\times10^{-8}\ \text{kmol/(s·m)} \\
&= 2.01\times10^{-6}\ \text{kg/(s·m)} \approx 7.2\times10^{-3}\ \text{kg/(h·m)} \quad \text{(7.2 g per hour per metre)}
\end{aligned}
$$

### Step 5 — Units audit (do this every time a mass-transfer number looks "too small")

$$
\begin{aligned}
h_m\,[\text{m/s}] \times C_A\,[\text{kmol/m}^3] &= \text{kmol/(m}^2\text{·s)} \quad \text{molar flux} \\
\times\ (\pi D)\,[\text{m}] &= \text{kmol/(s·m)} \quad \text{molar rate per unit length} \\
\times\ M\,[\text{kg/kmol}] &= \text{kg/(s·m)} \quad \text{mass rate per unit length, OK}
\end{aligned}
$$

Same route on a mass basis, as an independent check:

$$
\begin{aligned}
\rho_{A,s} &= C_{A,s}\,M_A = 5\times10^{-6}\ \text{kmol/m}^3 \times 128\ \text{kg/kmol} = 6.4\times10^{-4}\ \text{kg/m}^3 \\
n''_A &= h_m\,\rho_{A,s} = 0.05 \times 6.4\times10^{-4} = 3.20\times10^{-5}\ \text{kg/(m}^2\text{·s)} \\
n'_A &= n''_A\,(\pi D) = 3.20\times10^{-5} \times 0.06283 = 2.01\times10^{-6}\ \text{kg/(s·m)} \quad \text{same, OK}
\end{aligned}
$$

### Step 6 — Does the given concentration make physical sense?

$$
\begin{aligned}
C_{A,s} &= 5\times10^{-6}\ \text{kmol/m}^3 = 5\times10^{-3}\ \text{mol/m}^3 \quad \text{(1 kmol = 1000 mol -- do not skip this!)} \\
p_{A,s} &= C\,R\,T = 5\times10^{-3} \times 8.314 \times 298 \approx 12\ \text{Pa}
\end{aligned}
$$

12 Pa is the right order for naphthalene's vapour pressure at room temperature (single-digit to tens of Pa), so the data are a saturated-vapor concentration near ambient temperature. This is the kind of check that tells you you did not misread a power of ten.

And the physical scale: a $1\ \mathrm{m}$ length of 20 mm rod holds $\rho\pi(D/2)^2 \approx 1145 \times 3.14\times10^{-4} \approx 0.36\ \mathrm{kg}$, so at $2.0\times10^{-6}\,\mathrm{kg/(s\cdot m)}$ it would sublime away in $\approx 1.8\times10^{5}\ \mathrm{s}$ $\approx 50\ \mathrm{h}$ $\approx$ 2 days; the radius recedes at $\frac{n'_A}{\rho_s \pi D} \approx 2.8\times10^{-8}\,\mathrm{m/s}$. A mothball in *still* air lasts months, so $h_m = 0.05\ \mathrm{m/s}$ is clearly a **forced-flow** value (natural-convection $h_m$ is more like $1$–$3\times10^{-3}\,\mathrm{m/s}$). The problem statement says "an airstream", which is exactly what licenses it.

> [!warning] Traps in this problem
> - **$\pi D$ vs $D$ vs $\pi D L$.** The area for a cylinder is the *lateral* area, $\pi D L$; no end faces (the ends are also exposed in reality, but a "long cylinder" means they are negligible — and the problem asks per unit length).
> - **kmol vs mol.** $5\times10^{-6}\,\mathrm{kmol/m^3}$ = $5\times10^{-3}\,\mathrm{mol/m^3}$. Mixing the two moves every answer by 1000. See [[ME 452 - 9.1 Concentration measures, and how to convert between them|9.1 concentration measures]].
> - **$h_m$ looks like a heat-transfer coefficient.** It is not $\mathrm{W/(m^2\cdot K)}$; it is $\mathrm{m/s}$. You cannot multiply it by a temperature difference.
> - **$C_{A,\infty} = 0$ is an assumption**, not a measurement: it is "dry air". If the air already carried naphthalene vapor, the driving force is the *difference*, and the answer scales with it.
> - **Sublimation is not evaporation.** There is no liquid, no latent-heat balance to close here, and no interface temperature to solve for — $C_{A,s}$ is handed to you. Contrast [[ME 452 - 9.7 Diffusion through a stagnant layer, and evaporation coupled to energy|9.7]], where the surface temperature *is* unknown and energy and mass must be solved together.
> - **$n'_A$ vs $N'_A$.** Lowercase $n$ = mass, uppercase $N$ = molar. The slide's red arrow is labelled $n'_A$, i.e. it wants the mass rate; give $\mathrm{kg/(s\cdot m)}$, not $\mathrm{kmol/(s\cdot m)}$.

> [!question]- Check yourself
> 1. If the air were saturated with naphthalene ($C_{A,\infty} = C_{A,s}$), what is the sublimation rate? (Zero — the driving force is the difference, not the surface value.)
> 2. The cylinder diameter doubles. What happens to (a) $n'_A$ per unit length and (b) the surface recession rate? ($n'_A$ $\times 2$ (more area). Recession rate is roughly unchanged: mass per unit length goes as $D^2$ while area goes as $D$, so lifetime doubles.)
> 3. What would you need to *compute* $h_m$ instead of being given it? ($\mathrm{Sh} = \frac{h_m L}{D_{AB}} = f(\mathrm{Re}, \mathrm{Sc})$ — a correlation, plus $D_{AB}$ for naphthalene–air. See [[ME 452 - 9.6 Correlations, and the heat–mass analogy made explicit|9.6]] and [[ME 452 - ER.7 Gas X and liquid Y - heat-mass analogy|ER.7]].)
> 4. Would the answer change if the cylinder were square rather than round? (Only through the perimeter, and through $h_m$ itself, which depends on the shape's correlation.)

## Links

[[ME 452 - 9.4 The convective mass transfer coefficient h_m|9.4 `h_m`]] · [[ME 452 - 9.1 Concentration measures, and how to convert between them|9.1 concentration units]] · [[ME 452 - 9.2 Fick's law - the rate law, and its families|9.2 the rate law family]] · [[ME 452 - 9.5 Sc, Sh, St_m, Le - the dimensionless cast|9.5 `Sc`, `Sh`]] · [[ME 452 - A.4 Units Audit|A.4 units audit]]

Previous: [[ME 452 - ER.3 Turbine blade - similarity when Re is unchanged|ER.3]] · Next: [[ME 452 - ER.5 Cubic profiles - Cf and h from wall gradients|ER.5 — $\mathrm{Cf}$ and $h$ from wall gradients]]

> [!info]- Slide page
> ![[ER-page-4.png]]
