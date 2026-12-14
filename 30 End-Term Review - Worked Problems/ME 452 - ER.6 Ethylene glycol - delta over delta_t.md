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

# ME 452 — ER.6 · Ethylene glycol: $\delta/\delta_t$

> [!summary] Answer
> $\frac{\delta}{\delta_t} = \mathrm{Pr}^{1/3}$. For ethylene glycol at $20\,^\circ\mathrm{C}$, $\mathrm{Pr} \approx 205$ $\Rightarrow$ **$\delta/\delta_t \approx 5.9$** ($\approx 5.3$ if you use the $300\ \mathrm{K}$ table row, $\mathrm{Pr} = 151$). The velocity boundary layer is about six times thicker than the thermal one.
> The "13 % larger" air datum is not filler: it is what tells you the exponent is $\frac{1}{3}$ and not $\frac{1}{2}$.

## The problem, as printed on the slide

> For laminar boundary layer flow over a flat plate with air at $20\,^\circ\mathrm{C}$ and 1 atm, the thermal boundary layer thickness $\delta_t$ is approximately 13 % larger than the velocity boundary layer thickness $\delta$. Determine the ratio $\delta/\delta_t$ if the fluid is ethylene glycol under the same flow conditions.

Schematic: two panels. **Left** — "Air, $20\,^\circ\mathrm{C}$, 1 atm" cloud, two free-stream arrows, a hatched plate with a bevelled leading edge, and two curves from the leading edge, upper labelled $\delta_t$, lower $\delta$ (so $\delta_t > \delta$, matching the text). **Right** — "Ethylene glycol, $20\,^\circ\mathrm{C}$" cloud, same plate and arrows, but the curves swap order: upper $\delta$, lower $\delta_t$ (so $\delta_t < \delta$). The swap is drawn on the slide and is the answer in picture form: the ratio you are asked for is **greater than 1**.

OCR note: tesseract misreads $\delta$ as `6`/`8`/`0,` and $\delta_t$ as `9,`/$\mathrm{St}$/`é`. The numbers ($20\,^\circ\mathrm{C}$, 1 atm, 13 %, "ethylene glycol") OCR correctly; the Greek letters had to be read visually from crops.

## Given · Find · Assumptions

| | |
|---|---|
| Given | air at $20\,^\circ\mathrm{C}$, 1 atm: $\delta_t/\delta \approx 1.13$; same plate, same laminar flow, fluid now ethylene glycol at $20\,^\circ\mathrm{C}$ |
| Find | $\delta/\delta_t$ for ethylene glycol |
| Assume | laminar, zero pressure gradient, constant properties, both layers starting together at the leading edge |
| Property table | Incropera Table A.5 (saturated liquids). Columns: $T$ (K), $\rho$, $c_p$ ($\mathrm{kJ/(kg\cdot K)}$), $\mu\times10^2$, $\nu\times10^6$, $k\times10^3$, $\alpha\times10^7$, $\mathrm{Pr}$, $\beta\times10^3$ |

Ethylene glycol rows (Table A.5, $\text{C}_2\text{H}_4(\text{OH})_2$):

| $T$ (K) | $\rho$ ($\mathrm{kg/m^3}$) | $c_p$ ($\mathrm{kJ/(kg\cdot K)}$) | $\mu\times10^2$ ($\mathrm{N\cdot s/m^2}$) | $\nu\times10^6$ ($\mathrm{m^2/s}$) | $k\times10^3$ ($\mathrm{W/(m\cdot K)}$) | $\alpha\times10^7$ ($\mathrm{m^2/s}$) | **$\mathrm{Pr}$** |
|---|---|---|---|---|---|---|---|
| 290 | 1118.8 | 2.368 | 2.47 | 22.1 | 248 | 0.936 | **236** |
| 300 | 1114.4 | 2.415 | 1.57 | 14.1 | 252 | 0.939 | **151** |

At $293\ \mathrm{K}$ ($20\,^\circ\mathrm{C}$), interpolating $\nu$ logarithmically against $1/T$ (viscosity is Arrhenius-like, so this is the honest interpolation) and $k$, $\alpha$ linearly:

$$
\begin{aligned}
\nu(293\ \text{K}) &\approx 1.93\times10^{-5}\ \mathrm{m^2/s}, \quad \alpha(293\ \text{K}) \approx 9.37\times10^{-8}\ \mathrm{m^2/s}, \quad k \approx 0.249\ \mathrm{W/(m\cdot K)} \\
\mathrm{Pr} &= \frac{\nu}{\alpha} \approx 205 \quad \text{(table check: 236 at 290 K, 151 at 300 K)}
\end{aligned}
$$

## Solution

### Step 1 — Which relation, and how the slide tells you

For laminar boundary-layer flow over a flat plate, the similarity solution (Incropera Eq. 7.24) gives, for $\mathrm{Pr} \gtrsim 0.6$:

$$
\frac{\delta}{\delta_t} \approx \mathrm{Pr}^{1/3}
$$

The crude **scaling** argument you meet in [[ME 452 - 7.3 The thermal boundary layer and Pr|7.3]] gives $\mathrm{Pr}^{1/2}$ instead ($\delta \sim \sqrt{\nu x/u_\infty}$, $\delta_t \sim \sqrt{\alpha x/u_\infty}$, divide). Test both against the datum the slide hands you:

$$
\begin{aligned}
\text{air, 20 C (293 K):}\quad \nu &= 1.53\times10^{-5}\ \mathrm{m^2/s}, \ \alpha = 2.17\times10^{-5}\ \mathrm{m^2/s} \rightarrow \mathrm{Pr} = 0.704 \\
\mathrm{Pr}^{1/3}\text{:}\quad \frac{\delta_t}{\delta} &= 0.704^{-1/3} = 1.124 \rightarrow \text{12 \% larger} \quad \text{matches ``about 13 \%''} \\
\mathrm{Pr}^{1/2}\text{:}\quad \frac{\delta_t}{\delta} &= 0.704^{-1/2} = 1.192 \rightarrow \text{19 \% larger} \quad \text{does NOT match}
\end{aligned}
$$

The air sentence is a calibration: it is telling you to use $\frac{1}{3}$, the similarity result, not $\frac{1}{2}$, the scaling estimate. If you only ever remember $\mathrm{Pr}^{1/2}$, this problem is the one that catches you.

If you prefer to calibrate the exponent numerically from the datum exactly: $1.13 = 0.707^{-n}$ $\Rightarrow$ $n = \frac{\ln(1.13)}{\ln(1/0.707)} = 0.352$, essentially $\frac{1}{3}$. (Carrying that exponent to glycol changes the answer from 5.9 to 6.5 — a 10 % refinement, not a different physics.)

### Step 2 — Apply it to ethylene glycol

Only the fluid changed, so only $\mathrm{Pr}$ changes. $V$, $L$, $x$ never enter the ratio.

$$
\begin{aligned}
\frac{\delta}{\delta_t} &= \mathrm{Pr}^{1/3} = 205^{1/3} \approx 5.9 \quad \text{(at 293 K, i.e. the 20 C on the slide)} \\
\text{using the 300 K row:}\quad 151^{1/3} &= 5.33 \\
\text{using the 290 K row:}\quad 236^{1/3} &= 6.18
\end{aligned}
$$

**Report $\delta/\delta_t \approx 6$ (5.3 – 6.2 depending on which table row you use)** and say which $\mathrm{Pr}$ you used — the temperature sensitivity here is $\pm 10\ \%$, entirely from the viscosity of a cold liquid. Graders care that you named the $\mathrm{Pr}$ you used, not that you matched one decimal.

### Step 3 — Read the answer physically

$$
\mathrm{Pr} = \frac{\nu}{\alpha} = \frac{\text{(momentum diffusivity)}}{\text{(heat diffusivity)}} = 205 \quad \text{for glycol}
$$

Momentum spreads $200\times$ faster than heat. Viscous influence reaches far out into the flow; thermal influence stays huddled against the wall. So the thermal layer is **buried inside** a much thicker velocity layer — exactly what the right-hand panel of the slide draws ($\delta$ above $\delta_t$). Compare the left panel: for air, $\mathrm{Pr} < 1$, heat slightly outruns momentum, so $\delta_t > \delta$.

This is the same ladder as in [[ME 452 - 7.3 The thermal boundary layer and Pr|7.3]]: liquid metals $\mathrm{Pr} \sim 0.005$ (huge thermal layer), gases $\mathrm{Pr} \sim 0.7$ (nearly equal), oils/glycols $\mathrm{Pr} \sim 10^2$–$10^4$ (thin thermal layer).

### Step 4 — The consequence people get backwards

A thin thermal layer is **not** a small $h$. Through the wall, $h = \frac{-k_f\left.\frac{dT}{dy}\right\vert_{0}}{T_s-T_\infty} \approx \frac{k_f}{\delta_t}$, and glycol's $k_f$ ($0.25\ \mathrm{W/(m\cdot K)}$) is ten times air's while $\delta_t$ is far thinner. Same plate, same speed ($V = 1\ \mathrm{m/s}$, $L = 1\ \mathrm{m}$, laminar):

$$
\begin{aligned}
\text{air:}\quad \mathrm{Re} &= 6.5\times10^4, \quad \mathrm{Nu} = 0.332\,\mathrm{Re}^{0.5}\,\mathrm{Pr}^{1/3} = 75.6, \quad h = \frac{\mathrm{Nu}\,k}{L} = 2.0\ \mathrm{W/(m^2\cdot K)} \\
\text{glycol:}\quad \mathrm{Re} &= 5.2\times10^4, \quad \mathrm{Nu} = 446, \quad h = 111\ \mathrm{W/(m^2\cdot K)}
\end{aligned}
$$

Glycol gives ~$57\times$ the $h$ of air even though its velocity boundary layer is thicker and its $\mathrm{Re}$ is *lower*. "Thick boundary layer $\Rightarrow$ bad heat transfer" is only a within-fluid, within-regime statement.

> [!warning] Traps in this problem
> - **Inverting the ratio.** The datum is $\delta_t/\delta = 1.13$; the question is $\delta/\delta_t$. Write which one you are computing before substituting numbers.
> - **Using $\mathrm{Pr}^{1/2}$.** It is the scaling estimate; the slide's own air number shows $\frac{1}{3}$ is the one in use.
> - **Property temperature.** Air at $20\,^\circ\mathrm{C}$ vs $300\ \mathrm{K}$ changes little; glycol at $20\,^\circ\mathrm{C}$ vs $300\ \mathrm{K}$ changes $\mathrm{Pr}$ by 35 % (205 vs 151) because viscosity of a cold liquid is ferociously temperature-dependent. The schematic says $20\,^\circ\mathrm{C}$ for both fluids.
> - **Thinking the flow speed or plate length matters.** They cancel: the ratio is a function of $\mathrm{Pr}$ only (given both layers start at the leading edge). "Same flow conditions" is doing nothing except fixing $\mathrm{Pr}$'s evaluation temperature and keeping the flow laminar.
> - **Assuming the relation also works for $\mathrm{Pr} \ll 1$** (liquid metals). $\mathrm{Pr}^{1/3}$ is a $\mathrm{Pr} \gtrsim 0.6$ result. For $\mathrm{Pr} \ll 1$ the thermal layer spans the whole velocity layer and the scaling argument takes over — which is precisely the regime where $\frac{1}{2}$ would be defensible.
> - **Laminar assumption.** $\frac{\delta}{\delta_t} = \mathrm{Pr}^{1/3}$ is a laminar (Blasius/Pohlhausen) result; turbulent flat-plate layers have their own structure.

> [!question]- Check yourself
> 1. Which fluid, air or glycol, has the thicker *velocity* boundary layer at the same $V$ and $x$? (Glycol: $\delta \propto \sqrt{\nu}$, and $\nu_{\text{glycol}} = 1.9\times10^{-5} > \nu_{\text{air}} = 1.5\times10^{-5}$.) And the thicker *thermal* one? (Air: $\delta_t = \delta\,\mathrm{Pr}^{-1/3}$ → air $1.12\,\delta$ vs glycol $0.17\,\delta$.)
> 2. Water is $\mathrm{Pr} \approx 6$ at $25\,^\circ\mathrm{C}$. Estimate $\delta/\delta_t$. ($6^{1/3} \approx 1.82$.)
> 3. Glycerin at $300\ \mathrm{K}$ has $\mathrm{Pr} = 6780$ (Table A.5). Estimate $\delta/\delta_t$. ($6780^{1/3} \approx 18.9$ — three orders of magnitude in $\mathrm{Pr}$ become a factor of ~45 in the ratio. Cube roots flatten everything, which is worth remembering for quick estimates.)
> 4. Why does $\mathrm{Pr}^{1/3}$ appear in $\mathrm{Nu} = 0.332\,\mathrm{Re}^{1/2}\,\mathrm{Pr}^{1/3}$ too? (Same physics: the thermal layer thickness sets the wall gradient, and $\delta_t = \delta\,\mathrm{Pr}^{-1/3}$ feeds directly into $\mathrm{Nu}$. See [[ME 452 - 8.5 The thermal problem - heat transfer for the Blasius flow|8.5]].)

## Links

[[ME 452 - 7.2 The velocity boundary layer - delta, and why it grows downstream|7.2 $\delta(x)$]] · [[ME 452 - 7.3 The thermal boundary layer and Pr|7.3 $\delta_t$ and $\mathrm{Pr}$]] · [[ME 452 - 7.7 Similarity parameters - Re, Pr, Cf, Nu|7.7 dimensionless groups]] · [[ME 452 - 8.5 The thermal problem - heat transfer for the Blasius flow|8.5 $\mathrm{Nu}_x$ with $\mathrm{Pr}^{1/3}$]] · [[ME 452 - A.3 Dimensionless Groups|A.3 $\mathrm{Pr}$]]

Previous: [[ME 452 - ER.5 Cubic profiles - Cf and h from wall gradients|ER.5]] · Next: [[ME 452 - ER.7 Gas X and liquid Y - heat-mass analogy|ER.7 — the heat–mass analogy]]

> [!info]- Slide page
> ![[ER-page-6.png]]
