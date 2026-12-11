---
course: ME 452
topic: Appendix B — The traps that actually cost you marks in this course
tags: [me452, traps, error-patterns, exam-prep]
aliases: [Appendix B, Traps]
up: "[[ME 452 - Home]]"
src: 91_appendix_traps.md
---

# ME 452 — Appendix B — The traps that actually cost you marks in this course

Built from  (), the graded the first midterm , and the second midterm .
Every item below is a mistake that was actually made and graded, not a generic warning. Read this
before each exam, and read the Traps subsection at the end of the matching Part.

---

## B.1 The six habits that carry across every module

Your setup and your math have been strong all semester. The marks lost have been lost at the
**reading, wording, and "why" step** — which is exactly what a conceptual, no-plug-and-chug exam
grades.

```
1. SAY THE DIRECTION AND THE SIGN IN WORDS        (#1, #4, #5, #22)
   A flux answer is not finished until it names which way the heat goes.
   "q'' = -140 W/m^2, so heat flows in the -x direction, i.e. upward out of the wall."

2. ANSWER THE LITERAL QUESTION BEFORE ELABORATING  (#7, #21)
   "What can you say about x = 0?"  ->  "dT/dx = 0 there, so that face is adiabatic."
   Not a derivation, not the sketch. The sentence first.

3. NAME THE CONSEQUENCE, NOT JUST THE MECHANISM    (#17, #30)
   "Bi < 0.1 means internal conduction is easy" is the mechanism.
   "...so there is no T(x), only T(t), so one ODE and one initial condition" is the consequence.

4. UNITS CHECK EVERY TERM, EVERY TIME              (#9, #24)
   Bi and Fo MUST come out dimensionless. If they don't, a resistance or a length is wrong.
   h is W/(m^2 K), never W/m^3. k is W/(m K). h_m is m/s.

5. CAPITAL T IS TEMPERATURE, LOWERCASE t IS TIME   (#2, #33, #44)
   Live hazard, not a retired one: every equation in Module 6 contains both.
   Storage is rho cp dT/dt. rho cp dT/dx is a different equation.

6. DO NOT SKIP SUB-PARTS                           (#3, #45, the first midterm )
   Multi-part questions were skipped repeatedly. Count the parts, answer each, tick each off.
```

---

## B.2 The live one: "why" answers that name an activity instead of an operation

This is the pattern of Round 6 and Round 7 — the verdict right, the reason not a reason.

> **Self-test:** finish the sentence **"… because the step that does it is ___."**
> If the blank holds an **activity** ("chopping it up", "accounting for the ratio", "because of
> convection"), it is not an answer yet.
> If it holds an **operation** ("substituting the ghost relation, whose −T_1 term lands on the
> diagonal"; "the wall slope u∞/δ shallows as δ grows"), it is.

Three real cases:

| # | Question | Answer given | What the answer had to be |
|---|---|---|---|
| 32 | Why does chopping the rod turn a differential equation into a matrix? | "tiny individual numbers give a real number" | A derivative at a point is **replaced by a difference between stored neighbour values**, so each block's equation is **algebraic** in 2–3 unknowns; N of those stacked **is** a matrix. "Tiny" is not the operative word — a coarse grid gives a matrix too, just a bad answer |
| 41 | Why does δ grow downstream? | "less surface shear stress further from the plate" | Backwards **and** wrong axis. τ_s falling is a **consequence** of δ growing; "further from the plate" is y, the question is x. Mechanism: no-slip stops the wall fluid → ν diffuses that slowdown outward → a parcel at x has been exposed for t = x/u∞ → longer exposure, deeper penetration → δ ~ sqrt(ν x/u∞) |
| 43 | Higher u∞: thicker or thinner δ? | "thinner, because it develops at a smaller distance from the plate" | Circular — "smaller distance from the plate" is a synonym of thinner. Reason: less exposure time (t = x/u∞) → less viscous diffusion → thinner δ |

Two more tests worth carrying:

- **Cause-before-effect test.** If your "because" is something the result *produces*, it is
  backwards. Ask which of the two happens first. (#41)
- **Circular check.** If the "because" is a synonym of the answer, it is not a reason. (#43)

---

## B.3 Sign and boundary-condition traps

- **Arrow first, then write every term to match it, then let the sign tell you the real direction.**
  Do not flip one term because of which side is hotter. (#34) If the fluid is colder than the wall,
  `h(T∞ − Ts) = −k dT/dx` simply comes out **negative on both sides** — that IS the answer. To
  reverse the arrow you must flip **both** sides.
- **Emission leaves, absorbed irradiation enters.** `αG + q̇L = h(Ts − T∞) + εσTs^4`. Writing
  `+ εσTs^4` on the in-side produces an equation with no solution even when your arithmetic is
  right — the grader reads the line. (#5)
- **`Ts` is the surface.** Convection and radiation happen at `T(L)` (or `T(r_o)`), not at `T(0)`,
  which is the hottest interior point. Label the sketch `x = 0` and `x = L` before writing any `T`. (#6)
- **`T∞` (fluid) and `Tsur` (surroundings) are different reservoirs**; radiation sees `Tsur`.
- **The RHS of a finite-difference row may contain only knowns.** A `T_i` on the right-hand side is a
  red flag. (#37: the wall term `2k/Δx² · T_L` belongs on the RHS evaluated at the known 100 °C.)
- **Before writing a reason about a block, draw the two arrows.** A block hotter than both neighbours
  **loses** heat out both faces and drains — it cannot be a peak unless `q̇ > 0`. (#36)

---

## B.4 Numerical-method traps (Part 4)

- **Accuracy and cost have different exponents.** Error ~ Δx² (4× finer → 16× better), cost ~ N in
  1D (4× finer → 4× the system), N² in 2D. Answer "how much better" and "how much more work" as two
  separate questions. (#33 — missed cold twice)
- **Read a matrix row as an equation first** (`9T_1 − 18T_2 + 9T_3 = −100`), then interpret:
  off-diagonal = conductance `k/Δx²` to a neighbour, diagonal = −(sum of conductances), RHS = −source.
  That is nodal analysis from circuits. (#35)
- **Ghost cells are not decoration:** the whole module hangs on the face sitting **half a cell**
  outside the first block, so the face temperature is `(T_0 + T_1)/2`.
- **Gauss's theorem acts only on the interior-conduction term.** Storage stays a volume integral and
  is handled later, when the lumped assumption pulls `T` out of it. (#38)

---

## B.5 Transient-conduction traps (Parts 5–6)

- With generation, the lumped balance is `ρ cp V dT/dt = −h A_s (T − T∞) + q̇ V`, and `q̇` does **not**
  disappear; `T_final = T∞ + q̇ V/(h A_s)`. Writing the equation is part of the answer. (#40)
- **Sanity-check the sign after writing a balance:** with `q̇ = 0` and `T > T∞`, you must get
  `dT/dt < 0`.
- **"Uniform" — uniform in what, space or time?** Lumped means uniform in **space** while changing in
  time. Phase change is constant temperature in **time**. Different axes. (#39)
- **A lumped body cannot overshoot or undershoot `T∞`** without a source: the solution is monotone.
- **T(x) is a snapshot.** The absence of `t` in a given `T(x)` proves nothing about steadiness; only
  substituting into the heat equation decides. (#3)

---

## B.6 Convection traps (Parts 7–8)

- **τ_s ≈ μ u∞/δ decreases with x** in the laminar region (δ ~ x^(1/2)), so the wall slope gets
  *shallower*. Saying τ_s increases, or is independent of x, is the logged slip. (#42)
- **`δ` is a function of x**, `δ(x)` — not "delta x".
- **Name the law behind a boundary condition:** mass (no penetration → ψ = constant, valid even in
  inviscid flow) or momentum (no-slip → u = 0 at the wall, viscous only). "No-slip" inside an
  inviscid problem is a red flag. (#45)
- **Assumptions are a kill list.** Run the problem statement through the equation term by term
  (steady, fully developed, no body force, u = u(y)) before listing which terms survive. Reciting the
  generic Navier–Stokes form instead of the problem's equation is a red flag. (#44)

---

## B.7 the first midterm  — the two things that would have cost real marks

Both were graded full credit anyway; do not repeat them on the take-home final.

1.  cancelled `x²` against `L²` without stating why the nondimensional group appears.
2. **** answered "does not satisfy" when the proposed `T(r)` **does** satisfy the heat equation
   and the symmetry condition. The lesson: run the check by substitution and report what the
   substitution gives, even when you suspect the intended answer is "no".

The exam pattern to train against, from the first midterm  and the second midterm
(one finite-volume/ghost-cell problem, one lumped capacitance, one semi-infinite solid):

```
heat equation  ->  integrate  ->  boundary + initial conditions  ->  Fourier fluxes
                 ->  energy-balance closure (heat out = total generated)   [asked twice on MT1]
```

---

> [[ME 452 - Home|vault home]]
