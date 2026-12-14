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
> $\bar{h} = 1620\,\mathrm{W/(m^2\cdot K)}$ at $300\,\mathrm{K}$ and $\bar{h} = 3710\,\mathrm{W/(m^2\cdot K)}$ at $350\,\mathrm{K}$. The transition sits at $x_c = 0.43\,\mathrm{m}$ ($300\,\mathrm{K}$) and $x_c = 0.19\,\mathrm{m}$ ($350\,\mathrm{K}$) — warming the water moves transition up the plate by a factor 2.3, and that is most of the $2.3\times$ jump in $\bar{h}$.

## The problem, as printed on the slide

> Water flows at a velocity $u_\infty = 1\,\mathrm{m/s}$ over a flat plate of length $L = 0.6\,\mathrm{m}$. Consider two cases, one for which the water temperature is approximately $300\,\mathrm{K}$ and the other for an approximate water temperature of $350\,\mathrm{K}$. In the laminar and turbulent regions, experimental measurements show that the local convection coefficients are well described by
> $h_{\text{lam}}(x) = C_{\text{lam}}x^{-0.5}$  and  $h_{\text{turb}}(x) = C_{\text{turb}}x^{-0.2}$
> where $x$ has units of $\mathrm{m}$.

| constant | value | units |
|---|---|---|
| $C_{\text{lam},300}$ | 395 | $\mathrm{W/m^{1.5}\cdot K}$ |
| $C_{\text{turb},300}$ | 2330 | $\mathrm{W/m^{1.8}\cdot K}$ |
| $C_{\text{lam},350}$ | 477 | $\mathrm{W/m^{1.5}\cdot K}$ |
| $C_{\text{turb},350}$ | 3600 | $\mathrm{W/m^{1.8}\cdot K}$ |

> [!warning] The slide has no question on it
> The slide stops after the constants and goes straight to the schematic. The textbook sentence that belongs there (p. 392) is: **"Determine the average convection coefficient, $\bar{h}$, over the entire plate for the two water temperatures."** Answer that, because it is the only thing these four constants plus two power laws can be used for.

**Reading the slide.** Whole-page OCR mangles the superscripts on the metres (`m'5`, `m'8`, `m1.S`, `m'®`) but reads every mantissa right (395, 2330, 477, 3600); zoomed crops give $x^{-0.5}$ (laminar) and $x^{-0.2}$ (turbulent) and the units $\mathrm{W/m^{1.5}\cdot K}$, $\mathrm{W/m^{1.8}\cdot K}$. Those units are a built-in check on the exponents:

$$
\begin{aligned}
\mathrm{W\,m^{-1.5}\,K^{-1}} \times \mathrm{m}^{-0.5} &= \mathrm{W\,m^{-2}\,K^{-1}} \rightarrow \mathrm{W/(m^2\cdot K)} \quad \text{OK (laminar, } -0.5\text{)} \\
\mathrm{W\,m^{-1.8}\,K^{-1}} \times \mathrm{m}^{-0.2} &= \mathrm{W\,m^{-2}\,K^{-1}} \rightarrow \mathrm{W/(m^2\cdot K)} \quad \text{OK (turbulent, } -0.2\text{)}
\end{aligned}
$$

## Given · Find · Assumptions

| | |
|---|---|
| Given | $u_\infty = 1\,\mathrm{m/s}$, $L = 0.6\,\mathrm{m}$, the four constants, the two local laws |
| Find | $\bar{h}$ over the whole plate, each temperature |
| Assume | steady state; **transition at $\mathrm{Re}_{x,c} = 5\times10^5$** (the standard flat-plate value); properties at the stated water temperature |
| Properties (Incropera Table A.6, saturated water) | $300\,\mathrm{K}$: $\rho = 997\,\mathrm{kg/m^3}$ ($v_f = 1.003\times10^{-3}$), $\mu = 855\times10^{-6}\,\mathrm{N\cdot s/m^2}$, $k = 0.613\,\mathrm{W/(m\cdot K)}$, $\mathrm{Pr} = 5.83$<br>$350\,\mathrm{K}$: $\rho = 974\,\mathrm{kg/m^3}$, $\mu = 365\times10^{-6}\,\mathrm{N\cdot s/m^2}$, $k = 0.668\,\mathrm{W/(m\cdot K)}$, $\mathrm{Pr} = 2.29$ |

## Solution

### Step 1 — Find out how much of the plate is laminar, from $\mathrm{Re}$, not from the picture

$$
\begin{aligned}
\mathrm{Re}_x &= \frac{u_\infty x}{\nu} \qquad \text{transition when } \mathrm{Re}_x = \mathrm{Re}_{x,c} = 5\times10^5 \\
x_c &= \frac{\mathrm{Re}_{x,c}\,\nu}{u_\infty} = \frac{\mathrm{Re}_{x,c}\,\mu}{\rho\,u_\infty}
\end{aligned}
$$

$$
\begin{aligned}
\text{300 K:}\quad \nu &= \frac{855\times10^{-6}}{997} = 8.58\times10^{-7}\ \mathrm{m^2/s} \rightarrow x_c = \frac{5\times10^5 \times 8.58\times10^{-7}}{1} = 0.429\ \mathrm{m} \\
\text{350 K:}\quad \nu &= \frac{365\times10^{-6}}{974} = 3.75\times10^{-7}\ \mathrm{m^2/s} \rightarrow x_c = \frac{5\times10^5 \times 3.75\times10^{-7}}{1} = 0.187\ \mathrm{m}
\end{aligned}
$$

Both are $< L = 0.6\,\mathrm{m}$, so **both cases are mixed** — a laminar leading part and a turbulent rest. If you had found $x_c > L$ the whole plate would be laminar and only $C_{\text{lam}}$ would matter; if $x_c \approx 0$ you would skip the laminar integral.

Note the physics: heating water from $300\,\mathrm{K}$ to $350\,\mathrm{K}$ drops $\mu$ by a factor 2.3, so $\nu$ drops by the same factor, so the same velocity reaches $\mathrm{Re}_x = 5\times10^5$ a factor 2.3 sooner. Transition moves from 72 % of the plate to 31 % of the plate.

### Step 2 — Average by integrating, split at $x_c$

$$
\begin{aligned}
\bar{h} &= \frac{1}{L}\int_0^L h\,dx \\
&= \frac{1}{L}\left[\int_0^{x_c} C_{\text{lam}}\,x^{-0.5}\,dx + \int_{x_c}^L C_{\text{turb}}\,x^{-0.2}\,dx\right] \\
\int x^{-0.5}\,dx &= 2x^{0.5} \quad \text{(exponent } -0.5 \to +0.5\text{, divide by } 0.5\text{)} \\
\int x^{-0.2}\,dx &= \frac{x^{0.8}}{0.8} \quad \text{(exponent } -0.2 \to +0.8\text{, divide by } 0.8\text{)} \\
\bar{h} &= \frac{1}{L}\left[\frac{C_{\text{lam}}}{0.5}\,x_c^{0.5} + \frac{C_{\text{turb}}}{0.8}\left(L^{0.8} - x_c^{0.8}\right)\right]
\end{aligned}
$$

Each term is *the area under that region's curve*, so it is automatically length-weighted. That is why you never average $C_{\text{lam}}$ and $C_{\text{turb}}$ and never weight by "fraction of plate" separately — the integral does the weighting.

### Step 3 — Numbers

**$300\,\mathrm{K}$** ($x_c = 0.429\,\mathrm{m}$):

$$
\begin{aligned}
\text{laminar area} &= \frac{395}{0.5} \times 0.429^{0.5} = 790 \times 0.655 = 517 \\
\text{turbulent area} &= \frac{2330}{0.8}\left(0.6^{0.8} - 0.429^{0.8}\right) = 2912.5 \times 0.1563 = 456 \\
\text{total} &= 973 \\
\bar{h} &= \frac{973}{0.6\ \mathrm{m}} = 1622 \approx 1620\ \mathrm{W/(m^2\cdot K)}
\end{aligned}
$$

**$350\,\mathrm{K}$** ($x_c = 0.187\,\mathrm{m}$):

$$
\begin{aligned}
\text{laminar area} &= \frac{477}{0.5} \times 0.187^{0.5} = 954 \times 0.432 = 413 \\
\text{turbulent area} &= \frac{3600}{0.8}\left(0.6^{0.8} - 0.187^{0.8}\right) = 4500 \times 0.403 = 1812 \\
\text{total} &= 2225 \\
\bar{h} &= \frac{2225}{0.6\ \mathrm{m}} = 3708 \approx 3710\ \mathrm{W/(m^2\cdot K)}
\end{aligned}
$$

(If you round $x_c$ to $0.19\,\mathrm{m}$ you get $\approx$ 3690 — the book's 3710 comes from keeping $x_c$ unrounded. Carry $x_c$ to three figures.)

### Step 4 — Sanity checks (do these on an exam; they are cheap)

**Bracket the answer.** The true $\bar{h}$ must sit between the all-laminar and all-turbulent values:

| case | whole plate laminar | actual (mixed) | whole plate turbulent |
|---|---|---|---|
| $300\,\mathrm{K}$ | $2C_{\text{lam}}L^{-0.5}$ = 1020 | **1622** | $\left(\frac{C_{\text{turb}}}{0.8}\right)L^{-0.2}$ = 3226 |
| $350\,\mathrm{K}$ | 1232 | **3708** | 4984 |

**Check the jump at transition.** $h$ is discontinuous at $x_c$ in this model, and it must jump **up**:

$$
\begin{aligned}
\text{300 K:}\quad h_{\text{lam}}(x_c) &= 395 \times 0.429^{-0.5} = 603\ \mathrm{W/(m^2\cdot K)} \\
h_{\text{turb}}(x_c) &= 2330 \times 0.429^{-0.2} = 2760\ \mathrm{W/(m^2\cdot K)} \quad \text{(4.6}\times\text{ jump)} \\
\text{350 K:}\quad 1102 &\rightarrow 5032\ \mathrm{W/(m^2\cdot K)} \quad \text{(4.6}\times\text{ jump)}
\end{aligned}
$$

Reason: the turbulent boundary layer has a thin viscous sublayer, so the wall temperature gradient — which *is* $h$ — is much steeper. See [[ME 452 - 7.5 Laminar, transition, turbulent — and why h jumps at transition|7.5]]. Thicker layer does **not** mean lower $h$ across transition.

**Independent cross-check with the flat-plate correlation** ([[ME 452 - 8.6 Turbulent and mixed boundary layers|8.6]]), $\mathrm{Nu}_L = \left(0.037\,\mathrm{Re}_L^{4/5} - 871\right)\mathrm{Pr}^{1/3}$:

$$
\begin{aligned}
\text{300 K:}\quad \mathrm{Re}_L &= \frac{0.6}{8.58\times10^{-7}} = 7.00\times10^5, \quad \mathrm{Nu} = 1590, \quad h = \frac{\mathrm{Nu}\,k}{L} = \frac{1590\times0.613}{0.6} = 1624 \quad \text{(vs 1622)} \\
\text{350 K:}\quad \mathrm{Re}_L &= \frac{0.6}{3.75\times10^{-7}} = 1.60\times10^6, \quad \mathrm{Nu} = 3337, \quad h = \frac{3337\times0.668}{0.6} = 3715 \quad \text{(vs 3708)}
\end{aligned}
$$

The slide's experimental power laws and the textbook correlation agree to 0.2 % and 0.2 %. If your answer had landed far from these, you would have a sign or split-point error.

### Step 5 — What the two cases *mean*

$\bar{h}$ more than doubles from $300\,\mathrm{K}$ to $350\,\mathrm{K}$. Two separate causes, both real:

1. **The constants themselves are bigger** ($C_{\text{lam}}$ $\times 1.21$, $C_{\text{turb}}$ $\times 1.55$) — warmer water is less viscous and more conductive, so $\mathrm{Nu}$ is bigger at the same $\mathrm{Re}$.
2. **The turbulent fraction of the plate grows** from 28 % to 69 % of the length, and the turbulent region is where the big $h$ lives.

Second-order point worth being able to say: the *laminar* contribution to the integral actually **falls** (517 → 413) because the laminar region is shorter, even though $C_{\text{lam}}$ rose. Which effect dominates is decided by the numbers, not by intuition.

> [!warning] Traps in this problem
> - **The slide's drawing is not to scale.** It shows the laminar/turbulent split about 40 % along the plate. The computed value at $300\,\mathrm{K}$ is $x_c = 0.43\,\mathrm{m}$ = 72 % of $L$. Trust the $\mathrm{Re}$ calculation, never the picture.
> - **Averaging the constants.** $\bar{h} \neq \frac{C_{\text{lam}}+C_{\text{turb}}}{2}\cdot(\text{something})$. Only the integral over $x$ is legitimate.
> - **Assuming the whole plate is laminar** (or all turbulent). $\mathrm{Re}_L = 7.0\times10^5 > 5\times10^5$ at $300\,\mathrm{K}$, so the plate is *mixed*. Compute $x_c$ first.
> - **Getting $x_c$ from $L$** ("transition at 40 % of the plate"). $x_c$ comes from $\nu$ and $u_\infty$; it changes with water temperature, which is the whole point of the two cases.
> - **Losing 0.5 / 0.8 in the integration.** $\int x^{-0.5}\,dx = 2x^{0.5}$ and $\int x^{-0.2}\,dx = 1.25\,x^{0.8}$. Sign errors here are the most common arithmetic loss in this problem.
> - **Units of $C$.** They are $\mathrm{W/m^{1.5}\cdot K}$ and $\mathrm{W/m^{1.8}\cdot K}$, not $\mathrm{W/(m^2\cdot K)}$. See [[ME 452 - A.4 Units Audit|A.4 units audit]].
> - **Forgetting $h$ jumps at transition** when sketching the plot the textbook asks for: $h$ falls through the laminar region, jumps up at $x_c$, then falls again (more gently) in the turbulent region; $\bar{h}$ rises monotonically toward its final value.

> [!question]- Check yourself
> 1. Which changes more when the water is heated: $x_c$ or $C_{\text{turb}}$? ($x_c$: $0.429 \to 0.187\,\mathrm{m}$, $\times 0.44$; $C_{\text{turb}}$: $\times 1.55$. The transition shift is the bigger lever.)
> 2. If $u_\infty$ doubled to $2\,\mathrm{m/s}$, would the $300\,\mathrm{K}$ plate be more or less than half turbulent? (More: $x_c$ halves to $0.21\,\mathrm{m}$, so 65 % of the plate is turbulent.)
> 3. Why does $h$ fall with $x$ *inside* each region even though the boundary layer is thickening in one region and eddies are mixing in the other? (In both regimes the wall gradient still flattens downstream; turbulent mixing keeps the gradient large but it still decays with $x$ — that is why the exponent is $-0.2$ rather than $-0.5$.)
> 4. Would $\bar{h}$ be larger if the plate were turned so the flow saw $0.3\,\mathrm{m}$ instead of $0.6\,\mathrm{m}$? (Yes — shorter plate, higher local $h$ everywhere and a larger laminar-to-turbulent ratio; cf. [[ME 452 - 7.4 Local and average coefficients|7.4]].)

## Links

[[ME 452 - 7.4 Local and average coefficients|7.4 local vs average]] · [[ME 452 - 7.5 Laminar, transition, turbulent — and why h jumps at transition|7.5 transition]] · [[ME 452 - 8.6 Turbulent and mixed boundary layers|8.6 mixed-plate correlation]] · [[ME 452 - A.3 Dimensionless Groups|A.3 $\mathrm{Re}$, $\mathrm{Pr}$, $\mathrm{Nu}$]] · [[ME 452 - A.4 Units Audit|A.4 units audit]]

Previous: [[ME 452 - ER.1 Local vs average h on a rough plate|ER.1 — one power law, ratio 1.11]] · Next: [[ME 452 - ER.3 Turbine blade - similarity when Re is unchanged|ER.3 — similarity when $\mathrm{Re}$ is unchanged]]

> [!info]- Slide page
> ![[ER-page-2.png]]
