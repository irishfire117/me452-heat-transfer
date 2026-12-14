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

# ME 452 — ER.3 · Turbine blade: similarity when $\mathrm{Re}$ is unchanged

> [!summary] Answer
> Part 1: $q''_1(x^{*}) = 122{,}000\ \mathrm{W/m^2}$. Part 2: $q''_2(x^{*}) = 47{,}500\ \mathrm{W/m^2}$.
> Part 1 works because $h$ does **not** change when only $T_s$ changes. Part 2 works because $\mathrm{Re}_L$ is unchanged, so $\mathrm{Nu}$ is unchanged — and then $h = \frac{\mathrm{Nu}\,k}{L}$ still halves, because $L$ doubled.

## The problem, as printed on the slide

> Experimental tests using air as the working fluid are conducted on a portion of the turbine blade shown in the sketch. The heat flux to the blade at a particular point ($x^{*}$) on the surface is measured to be $q'' = 95{,}000\ \mathrm{W/m^2}$. To maintain a steady-state surface temperature of $800\,^\circ\mathrm{C}$, heat transferred to the blade is removed by circulating a coolant inside the blade.
> 1. Determine the heat flux to the blade at $x^{*}$ if its temperature is reduced to $T_{s,1} = 700$ $^\circ\mathrm{C}$ by increasing the coolant flow.
> 2. Determine the heat flux at the same **dimensionless** location $x^{*}$ for a similar turbine blade having a chord length of $L = 80\ \mathrm{mm}$, when the blade operates in an airflow at $T_\infty = 1150$ $^\circ\mathrm{C}$ and $V = 80\ \mathrm{m/s}$, with $T_s = 800$ $^\circ\mathrm{C}$.

Original conditions (schematic): air, $V = 160\ \mathrm{m/s}$, $T_\infty = 1150$ $^\circ\mathrm{C}$, blade chord $L = 40\ \mathrm{mm}$, $T_s = 800$ $^\circ\mathrm{C}$, red arrow $q''(x^{*}) = 95{,}000\ \mathrm{W/m^2}$ onto the suction side, coolant channel drawn inside the blade.

The slide draws only the original blade; the $L = 40\ \mathrm{mm}$ dimension **is** on the slide (it is the number the second part needs, and it is easy to miss).

## Given · Find · Assumptions

| | |
|---|---|
| Given | $q''(x^*) = 95{,}000\ \mathrm{W/m^2}$ at $T_s = 800$ $^\circ\mathrm{C}$, $T_\infty = 1150$ $^\circ\mathrm{C}$, $V = 160\ \mathrm{m/s}$, $L = 40\ \mathrm{mm}$ |
| Find | $q''_1(x^*)$ at $T_{s,1} = 700$ $^\circ\mathrm{C}$; $q''_2(x^*)$ for a geometrically similar blade, $L_2 = 80\ \mathrm{mm}$, $V_2 = 80\ \mathrm{m/s}$ |
| Assume | steady state; incompressible flow ($\mathrm{Ma} = \frac{160}{736} \approx 0.22$, $\frac{80}{736} \approx 0.11$, both fine); **constant air properties**; the second blade is geometrically similar and $x^*$ is the same *dimensionless* position |

## The idea that does all the work

For a fixed shape, the dimensionless wall gradient — the Nusselt number — is fixed by the dimensionless flow:

$$
\mathrm{Nu} = \frac{hL}{k} = f\left(x^{*},\, \mathrm{Re}_L,\, \mathrm{Pr}\right), \qquad \mathrm{Re}_L = \frac{VL}{\nu} \quad \text{(Incropera Eq. 6.49)}
$$

That is the whole content of boundary-layer **similarity**: the dimensionless boundary-layer equations contain no length and no velocity separately, only $\mathrm{Re}_L$ (and $\mathrm{Pr}$, and the shape). So:

$$
\text{same shape} + \text{same } \mathrm{Re}_L + \text{same } \mathrm{Pr} \implies \text{same } \mathrm{Nu}
$$

and then $h$ follows from $h = \frac{\mathrm{Nu}\cdot k}{L}$. **$\mathrm{Nu}$ unchanged does not mean $h$ unchanged** — $L$ and $k$ still sit on the right-hand side. That single sentence is the difference between the right and wrong answers in part 2.

## Solution — Part 1 ($T_s$ lowered to $700\,^\circ\mathrm{C}$)

Step 1, get $h$ at $x^{*}$ from the measurement (Newton's law of cooling):

$$
\begin{aligned}
q'' &= h\,(T_\infty - T_s) \rightarrow h = \frac{95{,}000}{1150-800} = \frac{95{,}000}{350} = 271\ \mathrm{W/(m^2\cdot K)}
\end{aligned}
$$

Step 2, ask what could change $h$. $h = \frac{\mathrm{Nu}\,k}{L}$, and $\mathrm{Nu} = f(x^{*}, \mathrm{Re}_L, \mathrm{Pr})$:

| quantity | changes with $T_s$? |
|---|---|
| $x^*$ (dimensionless position) | no — same point on the same blade |
| $V$, $L$, $\nu$ | no — same airflow, same blade. $\nu$ would change only if the *film* temperature changed enough to move the properties |
| $\mathrm{Pr}$ (air) | ~no — for gases $\mathrm{Pr} \approx 0.72$ over a huge temperature range (Table A.4: 0.707 at $300\ \mathrm{K}$, 0.728 at $1200\ \mathrm{K}$) |
| $k$ (air) | no — same film temperature region, and it is the same $k$ in $h = \frac{\mathrm{Nu}\,k}{L}$ either way |

So $\mathrm{Nu}$ is unchanged, $L$ and $k$ are unchanged $\Rightarrow$ **$h$ is unchanged** $\Rightarrow$ only $\Delta T$ changed:

$$
\begin{aligned}
q''_1 &= h\,(T_\infty - T_{s,1}) = 271.4 \times (1150-700) = 271.4 \times 450 \\
&= 95{,}000 \times \frac{450}{350} = 122{,}100 \approx 122{,}000\ \mathrm{W/m^2}
\end{aligned}
$$

Sanity check: cooling the blade harder *increases* the heat arriving at it. That is not a paradox — $q'' = h\,\Delta T$ and $h$ is set by the flow, not by how hard you pump the coolant. Remove more heat and the surface moves further from $T_\infty$, so more heat arrives, until the energy balance closes (the extra heat is what the coolant now carries away).

## Solution — Part 2 (bigger blade, slower air)

Step 1, check the Reynolds number. $V$ halves and $L$ doubles:

$$
\begin{aligned}
\mathrm{Re}_{L,2} &= \frac{V_2 L_2}{\nu} = \frac{(V/2)(2L)}{\nu} = \frac{VL}{\nu} = \mathrm{Re}_L \rightarrow \text{unchanged}
\end{aligned}
$$

So $x^{*}$ (dimensionless), $\mathrm{Re}_L$ and $\mathrm{Pr}$ are all unchanged $\Rightarrow$ $\mathrm{Nu}_2 = \mathrm{Nu}$.

Step 2, convert $\mathrm{Nu}$ back to $h$ — this is where $L$ re-enters:

$$
\begin{aligned}
\mathrm{Nu}_2 &= \frac{h_2 L_2}{k} = \frac{hL}{k} \rightarrow h_2 = h\,\frac{L}{L_2} = 271.4 \times \frac{40}{80} = 135.7\ \mathrm{W/(m^2\cdot K)}
\end{aligned}
$$

Step 3, heat flux at the same dimensionless point ($\Delta T = 350$ $^\circ\mathrm{C}$ again, same as the original):

$$
\begin{aligned}
q''_2 &= h_2\,(T_\infty - T_s) = 135.7 \times 350 = 47{,}500\ \mathrm{W/m^2} \\
&\quad (= q'' \times \frac{L}{L_2} = 95{,}000 \times \frac{0.04}{0.08})
\end{aligned}
$$

For scale, at the film temperature $T_f = \frac{800+1150}{2} = 975$ $^\circ\mathrm{C}$ $\approx 1248\ \mathrm{K}$ air has $\nu \approx 1.73\times10^{-4}\ \mathrm{m^2/s}$, $k \approx 0.079\ \mathrm{W/(m\cdot K)}$, $\mathrm{Pr} \approx 0.72$, so $\mathrm{Re}_L \approx 3.7\times10^4$ and $\mathrm{Nu} \approx 140$ — a laminar-ish external-flow value for a blade, consistent with $\mathrm{Nu} = f(x^{*}, \mathrm{Re}_L, \mathrm{Pr})$ being the tool.

## How much does the "constant properties" assumption cost?

The book flags this itself, and it is the kind of comment that earns the "critical thinking" mark. If properties are evaluated at each case's **film temperature** — $T_{f,1} = \frac{700+1150}{2} = 925$ $^\circ\mathrm{C}$ $\approx 1198\ \mathrm{K}$ and $T_{f,2} = \frac{800+1150}{2} = 975$ $^\circ\mathrm{C}$ $\approx 1248\ \mathrm{K}$ — then $\nu$ is *not* identical between the two blades and $\mathrm{Re}_L$ is not *exactly* equal:

$$
\begin{aligned}
\text{case 1:}\quad \nu(1198\ \text{K}) &= 1.62\times10^{-4} \rightarrow \mathrm{Re}_{L,1} = \frac{160\times0.04}{1.62\times10^{-4}} = 3.94\times10^4, \quad k = 0.0762 \\
\text{case 2:}\quad \nu(1248\ \text{K}) &= 1.74\times10^{-4} \rightarrow \mathrm{Re}_{L,2} = \frac{80\times0.08}{1.74\times10^{-4}} = 3.69\times10^4, \quad k = 0.0790
\end{aligned}
$$

$\mathrm{Re}$ differs by 6 %. Propagating that through an assumed $\mathrm{Nu} \propto \mathrm{Re}^m$:

| assumed $m$ | $\mathrm{Nu}_2$ | $h_2 = \frac{\mathrm{Nu}_2 k_2}{L_2}$ | $q''_2$ | vs 47,500 |
|---|---|---|---|---|
| 0.5 (laminar-like) | 137.9 | $136.2\ \mathrm{W/(m^2\cdot K)}$ | 47,700 | +0.4 % |
| 0.85 (turbulent-like) | 134.7 | $133.1\ \mathrm{W/(m^2\cdot K)}$ | 46,600 | $-2\,\%$ |

So the clean answer is right to a few percent, and — as the book's comment says — **if the Reynolds numbers really differed, you could not get $q''_2$ at all** without knowing the actual function $f(x^{*}, \mathrm{Re}_L, \mathrm{Pr})$. This problem is solvable precisely *because* the author chose $V$ and $L$ to change by reciprocal factors. That is the exam lesson: look for the group that stayed constant before reaching for a correlation.

> [!warning] Traps in this problem
> - **"Same $\mathrm{Re}$, so same $h$."** Same $\mathrm{Re}$ gives the same $\mathrm{Nu}$. $h$ carries $\frac{1}{L}$. Part 2's entire answer is that factor of 2.
> - **"Lowering $T_s$ lowers the heat flux."** It raises it. $h$ is set by the flow; $\Delta T$ is what you changed.
> - **$x^{*}$ is a dimensionless location.** For the similar blade you must match $x^{*}/L$, not the distance in mm from the leading edge.
> - **Missing $L = 40\ \mathrm{mm}$ on the slide.** Without it the ratio $L/L_2$ cannot be formed. It is drawn as a dimension line along the chord.
> - **Heat flux vs heat rate.** The problem gives and asks for $q''$ ($\mathrm{W/m^2}$), not $q$ (W). No area is needed — and none is given.
> - **Radiation.** At $1150\,^\circ\mathrm{C}$ radiation is physically present, but the problem is a convection-similarity exercise: the measured $q''$ is treated as the convective flux. Do not add $\varepsilon\sigma T^4$ unless the problem asks.

> [!question]- Check yourself
> 1. In part 1, if the coolant flow is increased so much that $T_s \to 600$ $^\circ\mathrm{C}$, what does $q''$ approach? ($271.4 \times 550 = 149{,}000\ \mathrm{W/m^2}$, as long as properties stay constant.)
> 2. A third blade has $L_3 = 80\ \mathrm{mm}$ but the *same* $V = 160\ \mathrm{m/s}$. Can you find $q''_3$ from the given data? (No: $\mathrm{Re}_{L,3} = 2\,\mathrm{Re}_L$, so $\mathrm{Nu}_3 \neq \mathrm{Nu}$ and the functional form $f$ would be needed.)
> 3. Why is $\mathrm{Pr}$ for air effectively constant here while $k$ and $\nu$ change a lot? (For dilute gases $\nu$ and $\alpha$ both scale roughly like $T^{1.5}/T$, so their ratio barely moves — Table A.4: $\mathrm{Pr} = 0.707$ at $300\ \mathrm{K}$, $0.728$ at $1200\ \mathrm{K}$.)
> 4. What would you have to add to make this a *conduction* problem? (The blade's own conduction and the coolant-side convection — the blade metal is at $T_s$ by assumption here; that is what "internally cooled" is buying you.)

## Links

[[ME 452 - 7.7 Similarity parameters - Re, Pr, Cf, Nu|7.7 $\mathrm{Re}$, $\mathrm{Pr}$, $\mathrm{Nu}$ — the similarity parameters]] · [[ME 452 - 7.1 Convection = conduction at the wall + advection in the fluid|7.1 $h$ is the wall gradient]] · [[ME 452 - 8.1 Similarity - what the word actually means|8.1 what similarity means]] · [[ME 452 - 7.3 The thermal boundary layer and Pr|7.3 $\mathrm{Pr}$]] · [[ME 452 - A.3 Dimensionless Groups|A.3 dimensionless groups]] · [[ME 452 - A.5 Which Tool To Use|A.5 decision tree]]

Previous: [[ME 452 - ER.2 Water over a flat plate - laminar plus turbulent average|ER.2]] · Next: [[ME 452 - ER.4 Naphthalene cylinder - sublimation rate|ER.4 — naphthalene cylinder]]

> [!info]- Slide page
> ![[ER-page-3.png]]
