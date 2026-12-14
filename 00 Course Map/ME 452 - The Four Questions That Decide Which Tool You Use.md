---
course: ME 452
topic: The four questions that decide which tool you use
tags: [me452, course-map]
up: "[[ME 452 - Home]]"
aliases: [ME 452 The four questions that decide which tool you use]
src: "00_front_matter.md#The four questions that decide which tool you use"
---

# ME 452 — The four questions that decide which tool you use

> [!summary] Answer these before writing any equation. Half the marks lost in this course were lost by using the right equation in the wrong one of these four slots.

## The four questions that decide which tool you use

Before writing any equation, answer these. Half the marks lost in this course were lost by using the
right equation in the wrong one of these four slots.

- Is the problem steady or transient? → is $\frac{dT}{dt}$ (storage) in the equation or not?
- Does temperature vary in one direction or along a surface? → plane wall / cylinder / sphere / semi-infinite, and is $q$ constant or a function of position?
- Is the internal conduction resistance small compared with the surface one? → $\mathrm{Bi} = \frac{h L_c}{k}$. $\mathrm{Bi} \le 0.1$: one temperature (lumped). $\mathrm{Bi} > 0.1$: you need the profile.
- Is the boundary layer laminar, turbulent, or is there no fluid at all? → $\mathrm{Re} = \frac{u_\infty L}{\nu}$. $\mathrm{Re}_{crit} \sim 5\times10^{5}$ (flat plate). No fluid → radiation, not convection.

And the three dimensionless numbers that appear in almost every correlation in [[ME 452 - Module 6B - Transient Conduction, Spatial Effects and Semi-Infinite Solids|Parts 6–9]]:

$$
\begin{gathered}
\mathrm{Bi} = \frac{h L}{k} \qquad \text{surface convection vs internal conduction (which temperature controls)} \\
\mathrm{Fo} = \frac{\alpha t}{L^2} \qquad \text{how far heat has diffused vs the body size (how far along the transient you are)} \\
\mathrm{Pr} = \frac{\nu}{\alpha} \qquad \text{momentum diffusion vs heat diffusion (}\delta\text{ vs }\delta_t\text{)}
\end{gathered}
$$

Everything else ($\mathrm{Nu}$, $\mathrm{Re}$, $\mathrm{Sc}$, $\mathrm{Sh}$, $\mathrm{Pe}$, $\mathrm{St}$, $\mathrm{Le}$, $\mathrm{Gr}$) is defined in [[ME 452 - Appendix A - Master Equation Sheet|Appendix A]].
