---
course: ME 452
topic: End-term review
title: "End-term review — self-test sheet (blank first, answers folded)"
tags: [me452, end-term-review, self-test, exam-prep]
aliases: [ER self-test, End-term quiz, Review set blank]
source: "derived from EndTermReviewQuestions.pdf slides 1-7"
up: "[[ME 452 - End-Term Review - Worked Problems]]"
---

# ME 452 — End-term review: self-test sheet

> [!summary] How to use this
> Read only the **Ask** line of each item, solve it on paper, then open the folded answer block. Time-box it: 7 items, 45 minutes, no notes. If you cannot state *which dimensionless group stayed constant* for items 3 and 7, that is the gap to work on.

## 1. Rough plate

$h_x(x) = a x^{-0.1}$, $a$ in $\mathrm{W/(m^{1.9}\cdot K)}$, $x$ from the leading edge.
**Ask:** $\bar{h}_x / h_x$ for a plate of length $x$? Plot both vs $x$.

> [!success]- Answer 1
> $\bar{h}_x/h_x = \frac{1}{1-0.1} = 1.11$, constant in $x$. General: $\frac{1}{1-m}$. Full note: [[ME 452 - ER.1 Local vs average h on a rough plate|ER.1]]

## 2. Water over a flat plate

$u_\infty = 1\ \mathrm{m/s}$, $L = 0.6\ \mathrm{m}$, water at $300\ \mathrm{K}$ and at $350\ \mathrm{K}$. $h_{\text{lam}} = C_{\text{lam}}x^{-0.5}$, $h_{\text{turb}} = C_{\text{turb}}x^{-0.2}$; $C_{\text{lam}} = 395$, $C_{\text{turb}} = 2330$ ($300\ \mathrm{K}$); $C_{\text{lam}} = 477$, $C_{\text{turb}} = 3600$ ($350\ \mathrm{K}$), $\mathrm{W/(m^{1.5}\cdot K)}$ and $\mathrm{W/(m^{1.8}\cdot K)}$.
**Ask:** average $h$ over the whole plate, each temperature.

> [!success]- Answer 2
> $x_c = \frac{\mathrm{Re}_{x,c}\,\nu}{u_\infty}$ = $0.429\ \mathrm{m}$ ($300\ \mathrm{K}$), $0.187\ \mathrm{m}$ ($350\ \mathrm{K}$); $\bar{h} = 1620$ and $3710\ \mathrm{W/(m^2\cdot K)}$. Full note: [[ME 452 - ER.2 Water over a flat plate - laminar plus turbulent average|ER.2]]

## 3. Turbine blade

Air, $V = 160\ \mathrm{m/s}$, $T_\infty = 1150$ $^\circ\mathrm{C}$, blade chord $L = 40\ \mathrm{mm}$, $T_s = 800$ $^\circ\mathrm{C}$, measured $q''(x^{*}) = 95{,}000\ \mathrm{W/m^2}$.
**Ask (a):** $q''(x^{*})$ when $T_s = 700$ $^\circ\mathrm{C}$. **(b):** $q''(x^{*})$ for a similar blade, $L_2 = 80\ \mathrm{mm}$, $V_2 = 80\ \mathrm{m/s}$, $T_s = 800$ $^\circ\mathrm{C}$.

> [!success]- Answer 3
> (a) $h$ unchanged ($\mathrm{Nu} = f(x^{*}, \mathrm{Re}_L, \mathrm{Pr})$ fixed) → $q''_1 = 95{,}000 \times \frac{450}{350} = 122{,}000\ \mathrm{W/m^2}$. (b) $\mathrm{Re}_L$ unchanged → $\mathrm{Nu}$ unchanged → $h_2 = \frac{h L}{L_2}$ → $q''_2 = 47{,}500\ \mathrm{W/m^2}$. Full note: [[ME 452 - ER.3 Turbine blade - similarity when Re is unchanged|ER.3]]

## 4. Naphthalene cylinder

$D = 20\ \mathrm{mm}$ solid naphthalene cylinder, $h_m = 0.05\ \mathrm{m/s}$, $C_{A,s} = 5\times10^{-6}\ \mathrm{kmol/m^3}$, $C_{A,\infty} = 0$, $M = 128\ \mathrm{kg/kmol}$.
**Ask:** mass sublimation rate per unit length.

> [!success]- Answer 4
> $N'_A = (\pi D)\,h_m\,C_{A,s} = 1.57\times10^{-8}\ \mathrm{kmol/(s\cdot m)}$ → $n'_A = 2.01\times10^{-6}\ \mathrm{kg/(s\cdot m)}$. Full note: [[ME 452 - ER.4 Naphthalene cylinder - sublimation rate|ER.4]]

## 5. Cubic profiles

$u = Ay + By^2 - Cy^3$, $T = D + Ey + Fy^2 - Gy^3$.
**Ask:** $C_f$ and $h$ in terms of $u_\infty$, $T_\infty$, profile coefficients, fluid properties.

> [!success]- Answer 5
> $C_f = \frac{2\mu A}{\rho u_\infty^2}$; $h = \frac{-k_f E}{T_s-T_\infty}$ with $T_s = D$. Only wall slopes count; $B$, $C$, $F$, $G$ are fixed by the edge conditions. Full note: [[ME 452 - ER.5 Cubic profiles - Cf and h from wall gradients|ER.5]]

## 6. Air vs ethylene glycol

Air at $20\,^\circ\mathrm{C}$, 1 atm, laminar flat plate: $\delta_t$ $\approx$ 13 % larger than $\delta$.
**Ask:** $\delta/\delta_t$ for ethylene glycol at $20\,^\circ\mathrm{C}$, same flow.

> [!success]- Answer 6
> The 13 % datum fixes the exponent at $\frac{1}{3}$: $\frac{\delta}{\delta_t} = \mathrm{Pr}^{1/3}$. Glycol $\mathrm{Pr} \approx 205$ at $293\ \mathrm{K}$ (151 at $300\ \mathrm{K}$) → **$\delta/\delta_t \approx 5.9$** (5.3–6.2). Full note: [[ME 452 - ER.6 Ethylene glycol - delta over delta_t|ER.6]]

## 7. Gas X / liquid Y

Object, $L = 0.1\ \mathrm{m}$, $\mathrm{Re}_L = 1\times10^4$, gas X: $\nu = 21\times10^{-6}\ \mathrm{m^2/s}$, $k = 0.030\ \mathrm{W/(m\cdot K)}$, $\alpha = 29\times10^{-6}\ \mathrm{m^2/s}$; $h = 25\ \mathrm{W/(m^2\cdot K)}$. Object then wet with liquid Y; mixture $\mathrm{Sc} = 0.72$; $T_{\text{sat}} = T_\infty$.
**Ask:** average $h_m$.

> [!success]- Answer 7
> $\mathrm{Nu} = 83.3$, $\mathrm{Pr} = 0.724$, $\mathrm{Sh} = \mathrm{Nu}\left(\frac{\mathrm{Sc}}{\mathrm{Pr}}\right)^{1/3} = 83.2$, $D_{AB} = \frac{\nu}{\mathrm{Sc}} = 2.92\times10^{-5}$ → $h_m = 0.024\ \mathrm{m/s}$. Liquid Y and Vapor Y rows are distractors. Full note: [[ME 452 - ER.7 Gas X and liquid Y - heat-mass analogy|ER.7]]

---

## The four things to have ready before the exam

$$
\begin{aligned}
\text{1.}\quad \bar{h} &= \frac{1}{L}\int h_x\,dx \rightarrow \frac{1}{1-m} \text{ for } h_x \sim x^{-m}\text{; split at } x_c \text{ from } \mathrm{Re}_{x,c} = 5\times10^5 \\
\text{2.}\quad \mathrm{Nu} &= f(x^{*}, \mathrm{Re}_L, \mathrm{Pr}) \rightarrow \text{same shape} + \mathrm{Re} + \mathrm{Pr} \Rightarrow \text{same } \mathrm{Nu}\text{; } h = \frac{\mathrm{Nu}\,k}{L} \\
\text{3.}\quad h &= \frac{-k_f\left.\frac{dT}{dy}\right\vert_0}{T_s - T_\infty}\text{; }\ \tau_s = \mu\left.\frac{du}{dy}\right\vert_0\text{; }\ C_f = \frac{\tau_s}{\frac{\rho u_\infty^2}{2}} \\
\text{4.}\quad \mathrm{Nu} &\leftrightarrow \mathrm{Sh},\ \mathrm{Pr} \leftrightarrow \mathrm{Sc},\ k \leftrightarrow D_{AB} \rightarrow h_m = h\,\frac{D_{AB}}{k}\left(\frac{\mathrm{Sc}}{\mathrm{Pr}}\right)^{1/3}
\end{aligned}
$$

Back to the set: [[ME 452 - End-Term Review - Worked Problems|End-term review hub]] · [[ME 452 - Appendix B - Traps That Cost Marks|Appendix B traps]] · [[ME 452 - A.1 The One-Page Sheet|A.1 one-page sheet]]
