---
course: ME 452
topic: End-term review
problem: ER.1
title: "Local vs average `h` on a rough plate"
tags: [me452, end-term-review, worked-problem, convection, boundary-layer, local-vs-average]
aliases: [ER.1, Prob 1, Review Prob 1]
source: "EndTermReviewQuestions.pdf slide 1"
textbook: "Incropera 7th ed Example 6.1 (7th ed. p. 385–386); cf. Problems 6.32, 6.35"
module: Module 7
up: "[[ME 452 - End-Term Review - Worked Problems]]"
next: "[[ME 452 - ER.2 Water over a flat plate - laminar plus turbulent average]]"
---

# ME 452 — ER.1 · Local vs average $h$ on a rough plate

> [!summary] Answer
> $\frac{\bar{h}_x}{h_x} = \frac{1}{0.9} = 1.11$, **everywhere** — it does not depend on $x$. Both coefficients fall with $x$; the average is always 11 % above the local value.

## The problem, as printed on the slide

> Experimental results for the local heat transfer coefficient $h_x$ for flow over a flat plate with an extremely rough surface were found to fit the relation
> $h_x(x) = a x^{-0.1}$
> where $a$ is a coefficient ($\mathrm{W/m^{1.9}\cdot K}$) and $x$ ($\mathrm{m}$) is the distance from the leading edge of the plate.
> 1. Develop an expression for the ratio of the average heat transfer coefficient $\bar{h}_x$ for a plate of length $x$ to the local heat transfer coefficient $h_x$ at $x$.
> 2. Plot the variation of $\bar{h}_x$ and $h_x$ as a function of $x$.

**Reading the exponent (this is where the slide bites).** Whole-page OCR of this slide returns `h(x)=ax !` or `ax?!`; a 800 % zoom crop of the superscript reads $-0.1$, and the printed units of $a$ are **$\mathrm{W/m^{1.9}\cdot K}$** (not $\mathrm{W/m^{1.5}\cdot K}$). Those two readings agree with each other and with the textbook, and they rule out the reflex answer $x^{-1/2}$:

$$
\begin{aligned}
a\,\text{W/m}^{1.9}\,\text{K}^{-1} \times x^{-0.1}\,\text{m}^{-0.1} &= \text{W m}^{-2.0}\,\text{K}^{-1} = \text{W/m}^2\text{K} \quad \text{[units close]} \\
a\,\text{W/m}^{1.5}\,\text{K}^{-1} \times x^{-1/2}\,\text{m}^{-0.5} &= \text{W m}^{-2.0}\,\text{K}^{-1} \quad \text{[would also close]}
\end{aligned}
$$

Units alone cannot pick the exponent (both are dimensionally consistent), so it must be *read* off the slide. Here the printed units $1.9$ and the printed superscript $-0.1$ say the same thing: $2-0.1=1.9$.

**Schematic on the slide.** Free stream $T_\infty$ (three arrows) meeting a flat plate with a bevelled leading edge; a curve growing from the leading edge labelled $\delta_t(x)$; a leader from inside that curve to "Boundary layer / $h_x = a x^{-0.1}$"; a leader from the plate surface to $T_s$; an $x$ axis along the plate. No plate length is drawn — $x$ *is* the length in question.

## Given · Find · Assumptions

| | |
|---|---|
| Given | $h_x(x) = a x^{-0.1}$, $a$ in $\mathrm{W/m^{1.9}\cdot K}$ |
| Find | $\bar{h}_x / h_x$; sketch $\bar{h}_x(x)$ and $h_x(x)$ |
| Assume | steady state; the power law holds over $0 < \xi \le x$ (it cannot hold at $x = 0$, where $h_x \to a$, and the correlation is an empirical fit for a rough surface) |
| Definition doing the work | $\bar{h}_x = \frac{1}{x}\int_0^x h_x(\xi)\,d\xi$ — the average of a function *over a length* |

## Solution

### Step 1 — Write the definition before writing any algebra

$$
\begin{aligned}
\bar{h}_x &= \frac{1}{x}\int_0^x h_x(\xi)\,d\xi
\end{aligned}
$$

This is the *only* definition of an average convection coefficient. Everything else — $1.11$, $2$, $1.25$ — is a consequence of the exponent.

### Step 2 — Substitute and integrate

$$
\begin{aligned}
\bar{h}_x &= \frac{1}{x}\int_0^x a\,\xi^{-0.1}\,d\xi \\
&= \frac{a}{x}\left[\frac{\xi^{0.9}}{0.9}\right]_0^x \\
&= \frac{a}{x}\cdot\frac{x^{0.9}}{0.9} \\
&= \frac{1}{0.9}\,a\,x^{-0.1} \\
&= 1.111\,h_x(x)
\end{aligned}
$$

$$
\begin{aligned}
\frac{\bar{h}_x}{h_x} &= \frac{1}{1-0.1} = 1.11 \quad \text{(independent of } x\text{)}
\end{aligned}
$$

The $x$ cancels because both $\bar{h}_x$ and $h_x$ are proportional to $x^{-0.1}$. A power law averages to the *same* power law.

### Step 3 — Generalise (this is the exam-grade version of the question)

For any local law $h_x = a x^{-m}$ with $m < 1$:

$$
\begin{aligned}
\bar{h}_x &= \frac{a}{x}\cdot\frac{x^{1-m}}{1-m} = \frac{h_x}{1-m} \\
\frac{\bar{h}_x}{h_x} &= \frac{1}{1-m}
\end{aligned}
$$

| local law $h_x \propto$ | $m$ | $\bar{h}/h_x$ | where you meet it |
|---|---|---|---|
| $x^{-0.1}$ | 0.1 | **1.11** | this problem (very rough plate) |
| $x^{-1/2}$ | 0.5 | **2.00** | laminar flat plate, Blasius ([[ME 452 - 8.5 The thermal problem - heat transfer for the Blasius flow|8.5]]): $\mathrm{Nu}_x = 0.332\,\mathrm{Re}_x^{1/2}\,\mathrm{Pr}^{1/3}$, $\overline{\mathrm{Nu}}_L = 0.664\,\mathrm{Re}_L^{1/2}\,\mathrm{Pr}^{1/3}$ |
| $x^{-0.2}$ | 0.2 | 1.25 | turbulent-ish local law (used in [[ME 452 - ER.2 Water over a flat plate - laminar plus turbulent average|ER.2]]) |
| $x^{-0.25}$ | 0.25 | 1.33 | laminar free convection, $h_x = C x^{-1/4}$ |
| $x^0$ (constant) | 0 | 1.00 | fully developed internal flow ([[ME 452 - Module 8 - Convection Solution Methods (Blasius and Similarity)|Part 8]] preview) |

$m \to 1$ makes the average diverge: $h_x \propto x^{-1}$ is not integrable at the leading edge, which is why $m < 1$ is a real condition, not bookkeeping.

### Step 4 — The plot (part 2)

Both curves decrease; $\bar{h}_x$ sits exactly 11 % above $h_x$ at every $x$. The *relative* gap is constant; the *absolute* gap shrinks with $x$, because both curves are falling: $\bar{h}_x - h_x = 0.111\,a\,x^{-0.1}$, the same shape as $h_x$ itself. Textbook plot: $y$ axis $h_x$, $\bar{h}_x$ in units of $a$ (ticks $0.5a$, $1.0a$, $1.5a$), $x$ axis 0 → 4 $\mathrm{m}$.

```
 h_x, h_bar_x (W/m2 K)
  1.5 a |
        |  \  h_bar_x = 1.11 h_x
  1.0 a |   \···················
        |    \  \  h_x = a x^-0.1
  0.5 a |     \··\····
        |      \__\________
    0   |________________________  x (m)
        0    1    2    3    4
```

**Why $\bar{h}_x > h_x$ must be true** (this is the "explain it cold" part): $h_x$ decreases monotonically with $x$, so the running average of all the values from $0$ to $x$ includes values larger than the value at $x$. The average of a decreasing function always exceeds its current value. Because the decay is gentle ($m = 0.1$), the excess is only 11 %; for the laminar plate ($m = 0.5$) it is 100 %.

> [!warning] Traps in this problem
> - **$\bar{h} = 2h_x$ from memory.** True only for $h_x \propto x^{-1/2}$. Read the exponent first. This is the single most common way to lose marks here.
> - **Averaging means integrating.** Not $\frac{h(0)+h(x)}{2}$, not $h$ at $x/2$.
> - **Which $x$ is which.** $\bar{h}_x$ is the average over $0 \to x$, and $h_x$ is the local value *at the same* $x$. The problem asks for that pair, not the average over the plate divided by the local value at some other station.
> - **$h_x$ at $x = 0$** is not infinite in the model ($h_x(0) = a$), but the *laminar theory* diverges there; empirical rough-surface fits are given for $x > 0$. Never quote $h$ at exactly $x = 0$.

> [!question]- Check yourself
> 1. A rough plate gives $h_x = a x^{-0.1}$. A smooth plate in laminar flow gives $h_x \propto x^{-1/2}$. Which plate has the *flatter* coefficient distribution, and which has the larger $\bar{h}/h_x$? (Rough: flatter, 1.11. Smooth laminar: steeper, 2.00 — the steeper the decay, the bigger the average overshoots the tail.)
> 2. Why is $h_x$ smaller farther downstream at fixed $T_s - T_\infty$? ($\delta_t$ thickens → the wall gradient $\frac{T_s-T_\infty}{\delta_t}$ shallows → $h = \frac{-k_f\,(dT/dy)_0}{T_s-T_\infty}$ falls. See [[ME 452 - 7.3 The thermal boundary layer and Pr|7.3]] and [[ME 452 - 7.1 Convection = conduction at the wall + advection in the fluid|7.1]].)
> 3. If instead $h_x = a x^{-0.9}$, what is $\bar{h}/h_x$? (1/0.1 = 10 — and that is a warning that the local law is very steep near the leading edge.)

## Links

Definition and use: [[ME 452 - 7.4 Local and average coefficients|7.4 Local and average coefficients]] · [[ME 452 - 7.2 The velocity boundary layer - delta, and why it grows downstream|7.2 `delta`(x)]] · [[ME 452 - 8.5 The thermal problem - heat transfer for the Blasius flow|8.5 Blasius thermal problem]] · [[ME 452 - A.1 The One-Page Sheet|A.1 one-page sheet]] · [[ME 452 - Appendix B - Traps That Cost Marks|Appendix B traps]]

Next in the set: [[ME 452 - ER.2 Water over a flat plate - laminar plus turbulent average|ER.2 — the same integral, split at the transition point]]

> [!info]- Slide page
> ![[ER-page-1.png]]
