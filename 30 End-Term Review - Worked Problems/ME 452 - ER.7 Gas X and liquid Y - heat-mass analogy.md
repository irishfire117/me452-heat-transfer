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
> $h_m \approx 0.024\,\mathrm{m/s}$.
> $\mathrm{Nu}_L = 83.3$ and $\mathrm{Sh}_L = 83.2$ — almost identical, because this gas mixture happens to have $\mathrm{Pr} \approx \mathrm{Sc} \approx 0.72$ ($\mathrm{Le} \approx 1$). The whole job is (a) borrow $C\,\mathrm{Re}^m$ from the heat case, (b) get $\mathrm{Sh}$ from $\mathrm{Nu}$ by the $\left(\frac{\mathrm{Sc}}{\mathrm{Pr}}\right)^{1/3}$ swap, (c) convert $\mathrm{Sh}$ to $h_m$ with $D_{AB} = \frac{\nu}{\mathrm{Sc}}$.

## The problem, as printed on the slide

> Consider cross flow of gas X over an object having a characteristic length of $L = 0.1\,\mathrm{m}$. For a Reynolds number of $1 \times 10^4$, the average heat transfer coefficient is $h = 25\,\mathrm{W/(m^2\cdot K)}$. The same object is then impregnated with liquid Y and subjected to the same flow conditions. Given the following thermophysical properties, what is the average convection mass transfer coefficient?

| | $\nu$ ($\mathrm{m^2/s}$) | $k$ ($\mathrm{W/(m\cdot K)}$) | $\alpha$ ($\mathrm{m^2/s}$) |
|---|---|---|---|
| **Gas X** | $21 \times 10^{-6}$ | 0.030 | **$29 \times 10^{-6}$** |
| Liquid Y | $3.75 \times 10^{-7}$ | 0.665 | $1.65 \times 10^{-7}$ |
| Vapor Y | $4.25 \times 10^{-5}$ | 0.023 | $4.55 \times 10^{-5}$ |

> Mixture of gas X–vapor Y: $\mathrm{Sc} = 0.72$

Schematic: gas cloud "X(gas), $T_\infty$", flow arrows, a teardrop object wrapped in a thin wavy film (the liquid Y coating), $L = 0.1\,\mathrm{m}$ across the object, a callout "Dry, $h_L = 25\,\mathrm{W/(m^2\cdot K)}$ / or liquid Y, $h_{m,L}$", and a surface label **$T_{\text{sat}} = T_\infty$**.

**Two slide defects worth knowing:**
1. The drawing labels $\mathrm{Re}_L = 1\times10^{-4}$. The problem text says $1 \times 10^4$. Use $10^4$ — and note that $\mathrm{Re}$ cancels in this problem anyway, since both situations share it.
2. Whole-page OCR reads Gas X's $\alpha$ as `20 × 10⁻⁶`. A digits-only OCR of the zoomed mantissa returns `29` every time, vision shows a closed-loop 9, and the textbook table says $29 \times 10^{-6}$. This mattered: $\alpha = 20\times10^{-6}$ would give $\mathrm{Pr} = 1.05$ and $h_m = 0.021\,\mathrm{m/s}$ (12 % low). Powers of ten in the table read `10°°`, `1077`, `107>` under ordinary OCR; cropping each superscript at 800 % gives $-6$, $-7$, $-5$ as printed.

## Given · Find · Assumptions

| | |
|---|---|
| Given | $L = 0.1\,\mathrm{m}$, $\mathrm{Re}_L = 1\times10^4$, $h_L = 25\,\mathrm{W/(m^2\cdot K)}$ in gas X; properties above; $\mathrm{Sc}_{\text{mixture}} = 0.72$ |
| Find | average $h_m$ for sublimation/evaporation of Y into gas X, same object, same flow |
| Assume | same geometry and flow $\Rightarrow$ same $C$ and $m$ in $\mathrm{Nu} = C\,\mathrm{Re}^m\,\mathrm{Pr}^{1/3}$ and $\mathrm{Sh} = C\,\mathrm{Re}^m\,\mathrm{Sc}^{1/3}$; **low mass-transfer rate** (the vapor blowing does not thicken the layer); steady; $T_{\text{sat}} = T_\infty$ (drawn on the slide) so there is no latent-heat temperature drop to solve for |

## Solution

### Step 1 — Turn the given heat-transfer number into a dimensionless one

$$
\begin{aligned}
\mathrm{Nu}_L &= \frac{hL}{k_{\text{gasX}}} = \frac{25\ \mathrm{W/(m^2\cdot K)} \times 0.1\ \mathrm{m}}{0.030\ \mathrm{W/(m\cdot K)}} = 83.3 \\
\mathrm{Pr}_X &= \frac{\nu_X}{\alpha_X} = \frac{21\times10^{-6}}{29\times10^{-6}} = 0.724
\end{aligned}
$$

You cannot carry $h = 25\,\mathrm{W/(m^2\cdot K)}$ into a mass-transfer problem — its units belong to heat. Non-dimensionalising is what makes the transfer legal. This is the same move as [[ME 452 - ER.3 Turbine blade - similarity when Re is unchanged|ER.3]].

### Step 2 — Write the two correlations and delete what is common

$$
\begin{aligned}
\text{heat:}\quad \mathrm{Nu}_L &= C\,\mathrm{Re}_L^m\,\mathrm{Pr}^{1/3} \\
\text{mass:}\quad \mathrm{Sh}_L &= C\,\mathrm{Re}_L^m\,\mathrm{Sc}^{1/3} \quad \text{same object, same flow} \rightarrow \text{same } C, m \\
\frac{\mathrm{Sh}_L}{\mathrm{Nu}_L} &= \left(\frac{\mathrm{Sc}}{\mathrm{Pr}}\right)^{1/3} \\
\mathrm{Sh}_L &= 83.3 \times \left(\frac{0.72}{0.724}\right)^{1/3} = 83.2
\end{aligned}
$$

The ratio $\mathrm{Sh}/\mathrm{Nu} = \left(\frac{\mathrm{Sc}}{\mathrm{Pr}}\right)^{1/3}$ is the entire analogy in one line. Here $\mathrm{Sc} \approx \mathrm{Pr}$, so $\mathrm{Sh} \approx \mathrm{Nu}$ — which is not a coincidence: a gas mixture with $\mathrm{Sc} = \mathrm{Pr}$ has $\mathrm{Le} = \frac{\alpha}{D_{AB}} = \frac{\mathrm{Pr}}{\mathrm{Sc}} \approx 1$, meaning heat and momentum *and* mass all diffuse at the same rate and the energy and species equations are literally the same dimensionless equation. That is why this problem can be solved with no correlation at all.

Equivalent statement through the Colburn $j$-factors ([[ME 452 - 9.6 Correlations, and the heat–mass analogy made explicit|9.6]]), which is the version to quote if the examiner asks "on what grounds?":

$$
\begin{aligned}
j_H &= \mathrm{St}_H\,\mathrm{Pr}^{2/3} = \frac{\mathrm{Nu}_L}{\mathrm{Re}_L\,\mathrm{Pr}^{1/3}} = \frac{83.3}{10^4 \times 0.898} = 9.28\times10^{-3} \\
j_M &= j_H \rightarrow \mathrm{Sh}_L = j_H\,\mathrm{Re}_L\,\mathrm{Sc}^{1/3} = 9.28\times10^{-3} \times 10^4 \times 0.896 = 83.2 \quad \text{same}
\end{aligned}
$$

### Step 3 — Get $D_{AB}$ from the Schmidt number

$\mathrm{Sc}$ is given but $D_{AB}$ is not, and $\mathrm{Sh}$ is useless without $D_{AB}$:

$$
\begin{aligned}
\mathrm{Sc} &= \frac{\nu_{\text{gas}}}{D_{AB}} \rightarrow D_{AB} = \frac{\nu_{\text{gas}}}{\mathrm{Sc}} = \frac{21\times10^{-6}}{0.72} = 2.92\times10^{-5}\ \mathrm{m^2/s}
\end{aligned}
$$

$\nu_{\text{gas}}$ is the kinematic viscosity of the **boundary-layer fluid**, i.e. gas X (the vapor Y is dilute, so the mixture's $\nu$ is gas X's $\nu$). $D_{AB} = 2.9\times10^{-5}\,\mathrm{m^2/s}$ is a perfectly ordinary vapor-in-gas diffusivity — a useful plausibility check on the arithmetic.

### Step 4 — Convert $\mathrm{Sh}$ to $h_m$

$$
\begin{aligned}
h_m &= \frac{\mathrm{Sh}_L\,D_{AB}}{L} = \frac{83.2 \times 2.92\times10^{-5}\ \mathrm{m^2/s}}{0.1\ \mathrm{m}} = 0.0243\ \mathrm{m/s} \approx 0.024\ \mathrm{m/s}
\end{aligned}
$$

### Step 5 — The one-line version of the whole problem

Chain Steps 1–4 and the intermediate dimensionless numbers vanish:

$$
\begin{aligned}
h_m &= h\,\frac{D_{AB}}{k}\left(\frac{\mathrm{Sc}}{\mathrm{Pr}}\right)^{1/3} \\
&= 25 \times \frac{2.92\times10^{-5}}{0.030} \times \left(\frac{0.72}{0.724}\right)^{1/3} \\
&= 25 \times 9.72\times10^{-4} \times 0.998 = 0.0243\ \mathrm{m/s}
\end{aligned}
$$

Memorise the *pattern*, not the number: **heat coefficient $\times$ (diffusivity ratio) $\times$ (property-group correction)**. Units fall out correctly: $\mathrm{(W/(m^2\cdot K))(m^2/s)/(W/(m\cdot K))} = \mathrm{m/s}$, the same units as $h_m$ — a fast self-check that you divided, not multiplied, by $k$.

## What the Liquid Y and Vapor Y rows are for (they are not for $h_m$)

| row | $\frac{\nu}{\alpha}$ | role in this problem |
|---|---|---|
| Gas X | 0.724 | **the only one used** — the boundary layer is gas (gas X + dilute vapor Y) |
| Liquid Y | 2.27 | distractor. The liquid's viscosity, conductivity and thermal diffusivity never enter a gas-side convective coefficient. Liquid Y's job is to *supply* the vapor and fix the surface concentration $C_{A,s}$ |
| Vapor Y | 0.93 | distractor, unless you were asked to build mixture properties yourself. Vapor Y's $k$, $\nu$ are not the mixture's |

If you accidentally use the liquid row you get a number in a completely different regime (liquid-side $h_m$ is typically $10^{-4}$–$10^{-3}\,\mathrm{m/s}$, gas-side $10^{-2}$–$10^{-1}\,\mathrm{m/s}$), and the answer lands near $0.1\ \mathrm{m/s}$ — an order of magnitude too big. If you mistake vapor Y's $\alpha = 4.55\times10^{-5}$ for the mass diffusivity $D_{AB}$, you get $h_m = 0.038\,\mathrm{m/s}$, 56 % high. Note also that **$\alpha$ is thermal diffusivity; $D_{AB}$ is mass diffusivity. They are different quantities that happen to have the same units** — which is what makes that mistake possible. See [[ME 452 - 9.5 Sc, Sh, St_m, Le - the dimensionless cast|9.5]].

$C_{A,s}$ is never needed here: $h_m$ is a *coefficient*. To get a *rate* you would then write $N_A = h_m A_s (C_{A,s} - C_{A,\infty})$ — that is [[ME 452 - ER.4 Naphthalene cylinder - sublimation rate|ER.4]], where the coefficient was handed over and the concentration was not.

> [!warning] Traps in this problem
> - **Reaching for the properties of the liquid.** Decide which *fluid* the boundary layer is in, and use only its properties.
> - **Reporting $\mathrm{Sh} = 83$ as the answer.** $\mathrm{Sh}$ is dimensionless; the question asks for a coefficient in $\mathrm{m/s}$. Always convert back at the end and state the units.
> - **Using $k$ where $D_{AB}$ belongs** (or $\alpha$ where $D_{AB}$ belongs). Three different diffusivities, three different groups: $\mathrm{Pr} = \frac{\nu}{\alpha}$, $\mathrm{Sc} = \frac{\nu}{D_{AB}}$, $\mathrm{Le} = \frac{\alpha}{D_{AB}}$.
> - **Assuming the analogy is free.** It requires the same geometry, the same $\mathrm{Re}$, the same boundary-layer equations, and a *small* net mass-transfer rate. Evaporating a lot of vapor blows the layer outward and lowers both $h$ and $h_m$.
> - **Assuming you can transfer $h$ itself.** Only dimensionless groups transfer. $h = 25$ is meaningless for mass.
> - **Missing $T_{\text{sat}} = T_\infty$ on the schematic.** That label is the licence to ignore the energy balance at the interface (no evaporative cooling). Without it, this becomes the coupled evaporation problem of [[ME 452 - 9.7 Diffusion through a stagnant layer, and evaporation coupled to energy|9.7]].

> [!question]- Check yourself
> 1. If gas X's conductivity $k$ doubled, what happens to $h_m$? (Nothing — mass transfer does not know about $k$. $\mathrm{Nu}$ would halve, and $h$ would halve; $h_m$ is untouched.)
> 2. If the flow speed doubled (same gas, same object), what happens to $h_m$? (It rises with $\mathrm{Re}^m$: with $m \approx 0.85$, $\times 1.8$. It does **not** stay the same — $h_m$ is a property of the flow, not of the fluid.)
> 3. If instead the object were impregnated with a liquid whose vapor gave $\mathrm{Sc} = 2.88$ in gas X, how would $h_m$ change? ($\mathrm{Sh}$ $\times\left(\frac{2.88}{0.72}\right)^{1/3} = 1.587$, and $D_{AB}$ falls by 4: net $h_m$ $\times\frac{1.587}{4} = 0.40$. Higher Schmidt means thinner concentration layer but slower diffusion — the net effect on $h_m$ is a decrease.)
> 4. Why is $\mathrm{Le} \approx 1$ here, and what would it let you skip? ($\mathrm{Le} = \frac{\alpha}{D_{AB}} = \frac{\mathrm{Pr}}{\mathrm{Sc}} \approx 1.0$: the energy and species equations coincide, so $\mathrm{Sh} = \mathrm{Nu}$ exactly — you could skip Step 2 entirely.)

## Links

[[ME 452 - 9.4 The convective mass transfer coefficient h_m|9.4 `h_m`]] · [[ME 452 - 9.5 Sc, Sh, St_m, Le - the dimensionless cast|9.5 `Sc`, `Sh`, `Le`]] · [[ME 452 - 9.6 Correlations, and the heat–mass analogy made explicit|9.6 the substitution table]] · [[ME 452 - 7.8 Boundary-layer analogies - measuring drag to get heat transfer|7.8 Reynolds/Chilton–Colburn]] · [[ME 452 - A.3 Dimensionless Groups|A.3 groups]] · [[ME 452 - ER.4 Naphthalene cylinder - sublimation rate|ER.4 coefficient → rate]]

Previous: [[ME 452 - ER.6 Ethylene glycol - delta over delta_t|ER.6]] · Back to the set: [[ME 452 - End-Term Review - Worked Problems|End-term review hub]]

> [!info]- Slide page
> ![[ER-page-7.png]]
