---
course: ME 452
topic: The spine of the whole course
tags: [me452, course-map]
up: "[[ME 452 - Home]]"
aliases: [ME 452 The spine of the whole course]
src: "00_front_matter.md#The spine of the whole course"
---

# ME 452 — The spine of the whole course

> [!summary] One recipe answers most of the symbolic exam questions. Every module hub is this spine with a different rate law bolted on.

## The spine of the whole course

**Every problem in this course is an energy balance plus a rate law for each way energy crosses the
boundary of a region you chose.**

```
        region (control volume)                 rate laws
   +---------------------------+    conduction

   |                           |    convection
   |                           |    radiation
   +---------------------------+    generation
        storage                                steady state:
```

$$
\begin{aligned}
E_{in} - E_{out} + E_g &= E_{st} \\
\text{conduction:}\quad q'' &= -k\frac{dT}{dn} \\
\text{convection:}\quad q'' &= h (T_s - T_\infty) \\
\text{radiation:}\quad q'' &= \varepsilon\sigma (T_s^4 - T_{sur}^4) \\
\text{generation:}\quad E_g &= \dot{q} V \\
\text{storage:}\quad E_{st} &= \frac{d}{dt}(\rho c_p V T) \quad\text{steady state: } E_{st} = 0
\end{aligned}
$$

The single recipe that answers most of the symbolic exam questions:

```
 1. write the right form of the HEAT EQUATION for the geometry and the assumptions
 2. integrate it (as many times as the highest derivative demands)
 3. apply the BOUNDARY CONDITIONS (and the initial condition, if transient)
 4. get the fluxes with FOURIER'S LAW, and state each direction in words
 5. CLOSE WITH AN ENERGY-BALANCE CHECK: heat out of the faces = total generation inside
```

Step 5 is not a nicety. the first midterm asked for it twice, and it is the fastest way to discover a sign
error before the grader does.

The same spine reappears, with a different rate law, in every later module:

- Module 3 heat eq + Fourier -> resistance circuits $\Delta T = q R$
- Module 4 balance on $dx$ + Fourier + Newton -> fin equation $\frac{d^2\theta}{dx^2} - m^2 \theta = 0$
- Module 5 balance on a block + Fourier -> $A\,T = b$ (numbers instead of functions)
- Module 6 balance with storage active -> $\mathrm{Bi}$ and $\mathrm{Fo}$, $\mathrm{erf}(\eta)$
- Module 7 Newton + no-slip -> $h$ from the wall gradient, $\delta$ and $\delta_t$
- Module 8 BL equations -> similarity: PDE collapses to an ODE
- Module 9 same again with mass -> Fick's law, $\mathrm{Sc}$, $\mathrm{Sh}$
- Module 10 Newton replaced by $\sigma T^4$ -> intensity, blackbody, emissivity
