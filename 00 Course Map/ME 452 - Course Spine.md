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
   +---------------------------+    conduction  q'' = -k dT/dn

   |  E_in - E_out + E_g = E_st|    convection  q'' = h (Ts - T∞)
   |                           |    radiation   q'' = eps σ (Ts^4 - Tsur^4)
   +---------------------------+    generation  E_g = q̇ V
        storage E_st = d/dt(ρ cp V T)          steady state: E_st = 0
```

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

```
Module 3   heat eq + Fourier        ->  resistance circuits        ΔT = q R
Module 4   balance on dx + Fourier + Newton  ->  fin equation      d2θ/dx2 - m^2 θ = 0
Module 5   balance on a block + Fourier      ->  A T = b           (numbers instead of functions)
Module 6   balance with storage active       ->  Bi and Fo, erf(η)
Module 7   Newton + no-slip                  ->  h from the wall gradient, δ and δ_t
Module 8   BL equations                      ->  similarity: PDE collapses to an ODE
Module 9   same again with mass              ->  Fick's law, Sc, Sh
Module 10  Newton replaced by σ T^4          ->  intensity, blackbody, emissivity
```
