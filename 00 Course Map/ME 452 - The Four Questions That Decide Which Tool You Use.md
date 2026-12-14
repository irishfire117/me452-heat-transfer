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

```
  Is the problem steady or transient?      -> is dT/dt (storage) in the equation or not?
  Does temperature vary in one direction    -> plane wall / cylinder / sphere / semi-infinite,
    or along a surface?                          and is q constant or a function of position?
  Is the internal conduction resistance     -> Bi = h L_c / k.  Bi <= 0.1: one temperature
    small compared with the surface one?          (lumped).  Bi > 0.1: you need the profile.
  Is the boundary layer laminar, turbulent,  -> Re = u∞ L / ν.  Re_crit ~ 5e5 (flat plate).
    or is there no fluid at all?                 No fluid -> radiation, not convection.
```

And the three dimensionless numbers that appear in almost every correlation in [[ME 452 - Module 6B - Transient Conduction, Spatial Effects and Semi-Infinite Solids|Parts 6–9]]:

```
Bi = h L / k        surface convection vs internal conduction   (which temperature controls)
Fo = α t / L^2      how far heat has diffused vs the body size  (how far along the transient you are)
Pr = ν / α          momentum diffusion vs heat diffusion        (δ vs δ_t)
```

Everything else ($\mathrm{Nu}$, $\mathrm{Re}$, $\mathrm{Sc}$, $\mathrm{Sh}$, $\mathrm{Pe}$, $\mathrm{St}$, $\mathrm{Le}$, $\mathrm{Gr}$) is defined in [[ME 452 - Appendix A - Master Equation Sheet|Appendix A]].
