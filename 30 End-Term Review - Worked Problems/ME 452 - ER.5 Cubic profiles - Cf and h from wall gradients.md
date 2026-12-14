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

# ME 452 — ER.5 · Cubic profiles: $\mathrm{Cf}$ and $h$ from wall gradients

> [!summary] Answer
> $C_f = \frac{2\mu A}{\rho u_\infty^2}$  and  $h = \frac{-k_f E}{T_s-T_\infty} = \frac{k_f E}{T_\infty-T_s}$, with $T_s = D$.
> Only the **wall slopes** $A = \left.\frac{du}{dy}\right\vert_{0}$ and $E = \left.\frac{dT}{dy}\right\vert_{0}$ matter. $B$, $C$, $F$, $G$ are needed only to make the profiles satisfy the conditions at the edge of the layer.

## The problem, as printed on the slide

> In flow over a surface, velocity and temperature profiles are of the forms
> $u(y) = Ay + By^2 - Cy^3$  and  $T(y) = D + Ey + Fy^2 - Gy^3$
> where the coefficients $A$ through $G$ are constants. Obtain expressions for the friction coefficient $C_f$ and the convection coefficient $h$ in terms of $u_\infty$, $T_\infty$, and appropriate profile coefficients and fluid properties.

Signs and powers, verified by cropping the terms to 400 % and OCR'ing them (`By2 — Cy3`, `Fy2 — Gy3`) and then reading the crops: $+By^2$, $-Cy^3$, $+Fy^2$, $-Gy^3$. Whole-page OCR flattens the superscripts to apostrophes, so this is a "crop it or guess it" slide. There is no schematic — $y$ is the coordinate **normal to the surface**, measured from the wall ($y = 0$), and the boundary-layer edge is at $y = \delta$.

## Given · Find · Assumptions

| | |
|---|---|
| Given | the two cubic profiles, $u_\infty$, $T_\infty$ |
| Find | $C_f$, $h$ |
| Assume | steady incompressible flow over a surface; Newtonian fluid (so $\tau = \mu\,\frac{du}{dy}$); constant fluid properties $\mu$, $k_f$, $\rho$, $c_p$; $y = 0$ at the wall, $y = \delta$ at the edge of the boundary layer |
| Definitions doing the work | $\tau_s = \mu\left.\frac{du}{dy}\right\vert_{0}$; $C_f = \frac{\tau_s}{\rho u_\infty^2/2}$; $h = \frac{q''_s}{T_s-T_\infty}$ with $q''_s = -k_f\left.\frac{dT}{dy}\right\vert_0$ |

## Solution — the two quantities are wall slopes, nothing else

### Step 1 — Wall shear stress from the velocity profile

$$
\begin{aligned}
u(y) &= Ay + By^2 - Cy^3 \\
\frac{du}{dy} &= A + 2By - 3Cy^2 \\
\text{at } y = 0:\quad \left.\frac{du}{dy}\right\vert_0 &= A \quad \text{(the B and C terms vanish: they carry a factor } y\text{)} \\
\tau_s &= \mu\left.\frac{du}{dy}\right\vert_0 = \mu A
\end{aligned}
$$

Note the structure: at the wall the fluid is **at rest** (no-slip), so there is no convection there — momentum reaches the wall by diffusion alone, and the wall shear *is* the velocity slope. Same story for heat in Step 3. That is [[ME 452 - 7.1 Convection = conduction at the wall + advection in the fluid|7.1]] in symbols.

Check no-slip: $u(0) = 0$ ✓ automatically, because the profile has no constant term. (A profile written with a constant term would be asserting slip at the wall — a common wrong-form trap.)

### Step 2 — Friction coefficient

$$
\begin{aligned}
C_f &= \frac{\tau_s}{\rho u_\infty^2/2} = \frac{2\mu A}{\rho u_\infty^2} \quad \text{[dimensionless]}
\end{aligned}
$$

$C_f$ is wall shear measured in units of the flow's dynamic pressure. If you want the *local* value on a flat plate, this is $C_{f,x}$; the plate average is $C_f = \frac{1}{L}\int_0^L C_{f,x}\,dx$ (see [[ME 452 - 8.4 What the numerical solution gives you, and how friction follows|8.4]]).

Units check: $\mu A = \mathrm{(kg/m\cdot s)(1/s)} = \mathrm{kg/(m\cdot s^2)} = \mathrm{N/m^2} = \mathrm{Pa}$ ✓, and $\rho u_\infty^2 = \mathrm{kg/m^3} \times \mathrm{m^2/s^2} = \mathrm{Pa}$ ✓.

### Step 3 — Surface heat flux from the temperature profile

Fourier at the wall, in the $+y$ (into the fluid) direction:

$$
\begin{aligned}
T(y) &= D + Ey + Fy^2 - Gy^3 \\
\frac{dT}{dy} &= E + 2Fy - 3Gy^2 \\
q''_s\ \text{(into the fluid)} &= -k_f\left.\frac{dT}{dy}\right\vert_0 = -k_f E
\end{aligned}
$$

Newton's law of cooling on the same surface:

$$
\begin{aligned}
q''_s &= h\,(T_s - T_\infty), \quad \text{with } T_s = T(0) = D
\end{aligned}
$$

Equate and solve:

$$
\begin{aligned}
h &= \frac{-k_f E}{T_s - T_\infty} = \frac{-k_f E}{D - T_\infty} = \frac{k_f E}{T_\infty - T_s}\ \mathrm{[W/m^2K]}
\end{aligned}
$$

**Sign discipline (this is where most attempts go wrong).** $h$ must come out positive:

| situation | $T_s$ vs $T_\infty$ | required sign of $E$ | $h$ |
|---|---|---|---|
| surface being **cooled** | $T_s > T_\infty$ | $E < 0$ (temperature falls away from the wall) | $-\frac{k_f E}{T_s-T_\infty} > 0$ ✓ |
| surface being **heated** | $T_s < T_\infty$ | $E > 0$ | $\frac{k_f E}{T_\infty-T_s} > 0$ ✓ |

If your $h$ comes out negative, you have either flipped Fourier's sign or written Newton's law as $h(T_\infty-T_s)$. Equivalent safe form: $h = \frac{k_f \lvert E\rvert}{\lvert T_s-T_\infty\rvert}$, then state which side of the wall the heat goes.

$k_f$ is the **fluid's** conductivity, not the solid's. That distinction is a standing trap in this course ([[ME 452 - Appendix B - Traps That Cost Marks|Appendix B]]: "$k_f$ in $h$ and $\mathrm{Nu}$; the solid's $k$ in $\mathrm{Bi}$").

### Step 4 — Why the other four coefficients are not in the answer

$B$, $C$, $F$, $G$ shape the profile *away from the wall*. They still have to obey the boundary-layer edge conditions, and those are worth writing down because they are what makes the seven constants seven instead of free:

$$
\begin{aligned}
\text{no slip:}\quad u(0) &= 0 \quad \text{(satisfied: no constant term in } u\text{)} \\
\text{wall temperature:}\quad T(0) &= D = T_s \\
\text{edge of layer:}\quad u(\delta) &= u_\infty \rightarrow A\delta + B\delta^2 - C\delta^3 = u_\infty \\
u'(\delta) &= 0 \rightarrow A + 2B\delta - 3C\delta^2 = 0 \quad \text{(no shear at the edge)} \\
T(\delta) &= T_\infty \rightarrow E\delta + F\delta^2 - G\delta^3 = T_\infty - T_s \\
T'(\delta) &= 0 \rightarrow E + 2F\delta - 3G\delta^2 = 0
\end{aligned}
$$

Solving the last pair for $B$, $C$ in terms of $A$, $u_\infty$, $\delta$:

$$
\begin{aligned}
C\delta^2 &= 2u_\infty - A\delta \rightarrow C = \frac{2u_\infty - A\delta}{\delta^3} \\
B\delta &= 3u_\infty - 2A\delta \rightarrow B = \frac{3u_\infty - 2A\delta}{\delta^2}
\end{aligned}
$$

and identically for the thermal trio ($F\delta = 3(T_\infty-T_s) - 2E\delta$, $G\delta^2 = 2(T_\infty-T_s) - E\delta$).

**Key structural point:** the edge conditions remove *two* of the three unknowns per profile, but they do **not** fix $A$ (or $E$). The wall slope is a result of solving the whole boundary-layer problem — that is exactly why the question says "in terms of … appropriate profile coefficients" instead of asking for a number. $A$ and $E$ are what a boundary-layer solution (Blasius, an integral method, or a CFD run) ultimately hands you.

### Step 5 — What $A$ and $E$ look like for real profiles (sanity check on the machinery)

The classic Pohlhausen cubic for laminar flat-plate flow is $\frac{u}{u_\infty} = \frac{3}{2}\left(\frac{y}{\delta}\right) - \frac{1}{2}\left(\frac{y}{\delta}\right)^3$, i.e. $A = \frac{1.5\,u_\infty}{\delta}$, $B = 0$, $C = \frac{0.5\,u_\infty}{\delta^3}$ — and indeed Step 4's formulas give $B = \frac{3u_\infty}{\delta} - 2\left(\frac{1.5u_\infty}{\delta}\right) = 0$ ✓ and $C = \frac{2u_\infty - 1.5u_\infty}{\delta^3}$ ✓. Plugging in $\delta = \frac{5x}{\sqrt{\mathrm{Re}_x}}$:

$$
\begin{aligned}
C_{f,x} &= \frac{2\mu A}{\rho u_\infty^2} = \frac{3\mu}{\rho u_\infty \delta} = \frac{3}{5}\,\frac{\mu}{\rho u_\infty x}\sqrt{\mathrm{Re}_x} = \frac{0.60}{\sqrt{\mathrm{Re}_x}}
\end{aligned}
$$

Blasius gives $C_{f,x} = \frac{0.664}{\sqrt{\mathrm{Re}_x}}$ — the cubic approximation is 10 % low, which is exactly the expected quality of a cubic profile ([[ME 452 - 8.3 The Blasius transformation, derived|8.3]], [[ME 452 - 8.4 What the numerical solution gives you, and how friction follows|8.4]]).

Same for heat with $T(y) = T_s + (T_\infty-T_s)\left[\frac{3}{2}\frac{y}{\delta_t} - \frac{1}{2}\left(\frac{y}{\delta_t}\right)^3\right]$, so $E = \frac{1.5(T_\infty-T_s)}{\delta_t}$:

$$
\begin{aligned}
h &= \frac{k_f E}{T_\infty - T_s} = \frac{1.5\,k_f}{\delta_t} \\
\mathrm{Nu}_x &= \frac{h x}{k_f} = 1.5\,\frac{x}{\delta_t} = 1.5\,\frac{\sqrt{\mathrm{Re}_x}}{5}\,\mathrm{Pr}^{1/3} = 0.30\,\mathrm{Re}_x^{1/2}\,\mathrm{Pr}^{1/3}
\end{aligned}
$$

against the exact $\mathrm{Nu}_x = 0.332\,\mathrm{Re}_x^{1/2}\,\mathrm{Pr}^{1/3}$ — again 10 % low, same cubic-profile accuracy. **$h \propto 1/\delta_t$** is the physical content: the whole question of $h$ is the thickness of the layer the heat must diffuse through.

### Step 6 — The consistency check the problem is quietly testing

Divide the two answers. With the "heated surface" sign convention ($E > 0$, $T_\infty > T_s$):

$$
\begin{aligned}
\frac{C_f}{2} &= \frac{\mu A}{\rho u_\infty^2} \\
\mathrm{St} &= \frac{h}{\rho c_p u_\infty} = \frac{k_f E}{\rho c_p u_\infty (T_\infty - T_s)} \\
\mathrm{St}\cdot\mathrm{Pr} &= \frac{\mu E}{\rho u_\infty (T_\infty - T_s)} \\
\frac{C_f/2}{\mathrm{St}} &= \mathrm{Pr}\,\frac{A/(u_\infty/\delta)}{E/((T_\infty - T_s)/\delta)} \\
&= \mathrm{Pr}\cdot\frac{\text{dimensionless velocity slope}}{\text{dimensionless temperature slope}}
\end{aligned}
$$

So $C_f/2 = \mathrm{St}$ (the Reynolds analogy, [[ME 452 - 7.8 Boundary-layer analogies - measuring drag to get heat transfer|7.8]]) holds **iff $\mathrm{Pr} = 1$ and the two dimensionless profiles are the same function of $y/\delta$** — same thickness, same wall slope. Then drag and heat transfer are the same measurement, which is why the two halves of this problem were assigned together. Check it against Blasius at $\mathrm{Pr} = 1$: $C_{f,x} = \frac{0.664}{\sqrt{\mathrm{Re}_x}}$, $\mathrm{St}_x = \frac{\mathrm{Nu}_x}{\mathrm{Re}_x\mathrm{Pr}} = \frac{0.332\sqrt{\mathrm{Re}_x}}{\mathrm{Re}_x} = \frac{0.332}{\sqrt{\mathrm{Re}_x}} = \frac{C_{f,x}}{2}$ ✓.

> [!warning] Traps in this problem
> - **Differentiating and then evaluating at $y = \delta$.** The gradient is wanted at $y = 0$. $\left.\frac{dT}{dy}\right\vert_{\delta} = 0$ is a *boundary condition*, not the answer.
> - **$h = \frac{-k_f E}{T_s-T_\infty}$ written as $+\frac{k_f E}{T_s-T_\infty}$.** Sign errors here make $h$ negative, which is an unmistakable red flag.
> - **Using the solid's $k$.** It is the fluid's $k_f$: the conduction happens in the fluid's stagnant film.
> - **$C_f$ definition.** $C_f = \frac{\tau_s}{\frac{1}{2}\rho u_\infty^2}$; forgetting the $\frac{1}{2}$ gives an answer off by a factor 2 (compare $C_f = \frac{\mu A}{\rho u_\infty^2}$).
> - **Assuming $A$ can be found from the profile alone.** It cannot; the edge conditions leave it free. If a later part of a question gives you $u_\infty$ and $\delta$, *then* you can use the cubic to get $A = \frac{1.5\,u_\infty}{\delta}$-style values.
> - **Mixing $C_f$ (skin friction) with $C_d$** or with $\mathrm{Nu}$/$\mathrm{St}$. Each is a different normalisation of the same wall slope.

> [!question]- Check yourself
> 1. For a cooled surface with $T_s > T_\infty$, what must be true of $E$ and of $G$'s contribution near the wall? ($E < 0$; $G$ only bends the profile so that $T'(\delta)=0$, it cannot change the wall slope.)
> 2. Two profiles with the same $u_\infty$, same $\delta$, but different $B$: is $C_f$ different? (No — $C_f$ depends only on $A$; $B$ and $C$ are then slaved to $A$ by the edge conditions.)
> 3. If $\mathrm{Pr} = 1$ and you set $T(y) = T_s + (T_\infty-T_s)\frac{u(y)}{u_\infty}$, what does the ratio $C_f/2 = \mathrm{St}$ predict for $h$, and does it match $h = \frac{k_f E}{T_\infty-T_s}$? (Yes, identically: $E = \frac{(T_\infty-T_s)A}{u_\infty}$.)
> 4. Why is there no $c_p$ in $h$ but there is one hidden in $\mathrm{St}$? (Because $h$ is a conductive-flux statement at the wall; $c_p$ enters only when you compare $h$ to the flow's heat-carrying capacity.)

## Links

[[ME 452 - 7.1 Convection = conduction at the wall + advection in the fluid|7.1 why $h$ is a wall gradient]] · [[ME 452 - 7.6 The boundary-layer equations, term by term|7.6 the boundary-layer equations]] · [[ME 452 - 7.7 Similarity parameters - Re, Pr, Cf, Nu|7.7 $\mathrm{Cf}$, $\mathrm{Nu}$, $\mathrm{St}$]] · [[ME 452 - 7.8 Boundary-layer analogies - measuring drag to get heat transfer|7.8 Reynolds / Chilton–Colburn analogies]] · [[ME 452 - 8.5 The thermal problem - heat transfer for the Blasius flow|8.5 exact $\mathrm{Nu}_x$]] · [[ME 452 - A.6 The 20 Derivations to Reproduce Cold|A.6 derivations]]

Previous: [[ME 452 - ER.4 Naphthalene cylinder - sublimation rate|ER.4]] · Next: [[ME 452 - ER.6 Ethylene glycol - delta over delta_t|ER.6 — $\delta/\delta_t$ for ethylene glycol]]

> [!info]- Slide page
> ![[ER-page-5.png]]
