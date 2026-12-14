---
course: ME 452
module: Module 4
part: Part 3
title: "Part 3 — Module 4: Extended surfaces (fins)"
tags: [me452, module-4, fins, extended-surfaces, hub]
aliases: [ME 452 - Module 4, Module 4, M4, Part 3]
deck: the Module 4 slides
textbook: Bergman 8ed Ch 3.6 (PDF 167–186)
packet: M4b_Fins_Remainder.md
up: "[[ME 452 - Home]]"
prev: "[[ME 452 - Module 3 - Steady Conduction and Thermal Circuits]]"
next: "[[ME 452 - Module 5 - Numerical Methods (Finite Differences, Ghost Cells, MATLAB)]]"
src: 03_M4_fins.md
---

# ME 452 — Module 4: Extended surfaces (fins)

> [!info] Source section
> Part 3 — Module 4: Extended surfaces (fins)

> [!summary] What this module is
> Fins: one ODE ($\frac{d^2\theta}{dx^2} = m^2\theta$) and four tip conditions; decay length $1/m$, efficiency versus effectiveness, $\tanh(mL)$ diminishing returns, corrected length, arrays.

> [!warning] Before an exam: [[ME 452 - Appendix B - Traps That Cost Marks|the traps that actually cost you marks]]

**Part 3 of 10** · **Syllabus module:** Module 4 · **Deck:** the Module 4 slides · **Book:** Bergman 8ed Ch 3.6 (PDF 167–186) · **TeachPacket:** M4b_Fins_Remainder.md

## Units in this module

- [[ME 452 - 4.1 Why fins exist, and the fin equation|4.1 Why fins exist, and the fin equation]]
- [[ME 452 - 4.2 Solving it - exponentials, decay length 1∕m, the leaky hose|4.2 Solving it: exponentials, decay length 1/m, the leaky hose]]
- [[ME 452 - 4.3 The four tip cases - one equation, four second BCs|4.3 The four tip cases: one equation, four second BCs]]
- [[ME 452 - 4.4 Fin efficiency vs fin effectiveness (never confuse them)|4.4 Fin efficiency vs fin effectiveness (never confuse them)]]
- [[ME 452 - 4.5 Diminishing returns - tanh(mL)|4.5 Diminishing returns: tanh(mL)]]
- [[ME 452 - 4.6 Corrected length Lc|4.6 Corrected length Lc]]
- [[ME 452 - 4.7 Fin arrays, do fins ever hurt, spacing|4.7 Fin arrays, "do fins ever hurt?", spacing]]
- [[ME 452 - 4.8 Symmetry tricks, and fins on a cylinder|4.8 Symmetry tricks, and fins on a cylinder]]

## What this module is about

Sources: Bergman 8ed section 3.6 (PDF p167-186), `M4b_Fins_Remainder.md`, the  fin
quiz (`Module4_Quiz_Session_2026-10-23.md`), -#19. Notation: $\theta = T - T_\infty$ (K) is the
excess temperature; Greek is spelled out (theta, eta, eps).

---

## Recap: what you must be able to derive cold

1. Fin equation from a balance on dx, to $m^2 = \frac{hP}{kA_c}$, naming each step's assumption.
2. $\mathrm{Bi} = \frac{h(t/2)}{k}$ as inside/outside series resistances, from the side-surface balance.
3. General solution; why $e^{-mx}$ makes $1/m$ a decay length.
4. $\frac{dq_x}{dx} = -hP\theta$: why $q_x$ falls, and why the curve arrives flat at an adiabatic tip.
5. Case D: $\theta = \theta_b e^{-mx}$, $q_f = M$.
6. Case B: $\frac{\cosh m(L-x)}{\cosh mL}$, $q_f = M\tanh mL$, plus the energy check integrating $hP\theta$.
7. Case A tip BC from a tip-face balance; proof $q_A > q_B$.
8. $mL \ge 2.65$ from $\tanh mL \ge 0.99$ ($mL > 4.6$ for the profile).
9. $\eta_f = \frac{\tanh(mL)}{mL}$ and why $\eta_f \le 1$.
10. $\varepsilon_f = R_{t,b}/R_{t,f}$; $\sqrt{\frac{kP}{hA_c}}$ for the infinite fin; $\varepsilon_f = \eta_f A_f/A_{c,b}$.
11. $\Delta L = D/4$ and $t/2$ from tip area = added side area.
12. $\eta_o$ and $R_{t,o}$ from the parallel paths.
13. Fin-hurts criterion $\frac{kP}{hA_c} < 1$ from $\frac{d(q_A)}{dL} \propto (1 - a^2)$.
14. Symmetry: $2M$ for a mid-wire source; $2M\tanh(mL/2)$ for a rod between equal walls.
15. $r_{cr} = k/h$ and why it is the same test as item 13.

## Equations introduced in this part

| Equation | Applies when | Units | Meaning | Source |
|---|---|---|---|---|
| $\frac{d^2\theta}{dx^2} - m^2\theta = 0$, $m^2 = \frac{hP}{kA_c}$ | 1D, steady, const $k$, $A_c$, $P$, $h$; no $\dot{q}$ | $m$: $\mathrm{1/m}$ | curvature $\propto$ excess $T$ (leak vs carry) | Bergman 8ed PDF p171-172, Eqs. 3.69-3.70 |
| $\theta = C_1 e^{mx} + C_2 e^{-mx}$ | uniform fin | $\mathrm{K}$ | general solution | PDF p172, Eq. 3.71 |
| $M = \sqrt{hPkA_c}\,\theta_b$ | uniform fin | $\mathrm{W}$ | infinite-fin ceiling | PDF p174, Table 3.4 |
| $h\theta(L) = -k\frac{d\theta}{dx}$ at $L$ | Case A | $\mathrm{W/m^2}$ | tip: conduction in = convection out | PDF p172, Eq. 3.73 |
| $q_f = M\frac{\sinh mL + (h/mk)\cosh mL}{\cosh mL + (h/mk)\sinh mL}$ | Case A | $\mathrm{W}$ | convective-tip rate | PDF p173, Eq. 3.77 |
| $\frac{\theta}{\theta_b} = \frac{\cosh m(L-x)}{\cosh mL}$; $q_f = M\tanh mL$ | Case B | -, W | capped hose | PDF p174, Eqs. 3.80-3.81 |
| $q_f = M\frac{\cosh mL - \theta_L/\theta_b}{\sinh mL}$ | Case C | $\mathrm{W}$ | base rate only | PDF p174, Eq. 3.83 |
| $\theta = \theta_b e^{-mx}$; $q_f = M$ | Case D, $mL \ge 2.65$ | K, W | nothing reaches tip | PDF p174, Eqs. 3.84-3.85 |
| $\eta_f = \frac{q_f}{hA_f\theta_b} = \frac{\tanh mL}{mL}$ | adiabatic straight fin | - | fraction of perfect fin | PDF p178, Eqs. 3.91-3.92 |
| $\varepsilon_f = \frac{q_f}{hA_{c,b}\theta_b} = R_{t,b}/R_{t,f}$ | any fin | - | fin vs no fin | PDF p177-178, Eqs. 3.86, 3.90 |
| $\varepsilon_f = \sqrt{\frac{kP}{hA_c}}$ | infinite fin | - | effectiveness ceiling | PDF p177, Eq. 3.87 |
| $R_{t,f} = \frac{\theta_b}{q_f} = \frac{1}{hA_f\eta_f}$; $R_{t,b} = \frac{1}{hA_{c,b}}$ | any fin | $\mathrm{K/W}$ | fin, bare-patch resistances | PDF p178, Eqs. 3.88-3.89, 3.93 |
| $L_c = L + D/4$ (pin), $L + t/2$ (rect) | $ht/k$, $hD/2k \le 0.0625$ | $\mathrm{m}$ | tip area moved to side | PDF p179, Eqs. 3.94-3.95 |
| $q_t = N\eta_f hA_f\theta_b + hA_b\theta_b = \eta_o hA_t\theta_b$ | array, same $h$ | $\mathrm{W}$ | fins parallel with prime surface | PDF p183, Eqs. 3.104-3.106 |
| $\eta_o = 1 - \frac{NA_f}{A_t}(1 - \eta_f)$; $R_{t,o} = \frac{1}{\eta_o hA_t}$ | array | -, $\mathrm{K/W}$ | array efficiency, resistance | PDF p183-184, Eqs. 3.107-3.108 |
| fin helps iff $\frac{kP}{hA_c} > 1$ | Case A | - | from $\frac{dq_A}{dL} \propto 1 - \frac{hA_c}{kP}$ | derived here from Eq. 3.77 |
| $q_{total} = 2M\tanh(mL/2)$ | rod between two $T_b$ walls | $\mathrm{W}$ | two adiabatic half-fins | packet Unit 4b.5 |
| $\frac{d^2\theta}{dr^2} + \frac{1}{r}\frac{d\theta}{dr} - m^2\theta = 0$, $m^2 = \frac{2h}{kt}$ | annular fin | $\mathrm{K/m^2}$ | Bessel; $\eta_f$ from chart | PDF p180 |

## Traps in this module

- **Effectiveness vs efficiency (#16).** Name the ratio. $\eta_f$ vs perfect fin, capped at 1; $\varepsilon_f$ vs no
  fin, uncapped. $\varepsilon_f < 1$ is possible; $\eta_f > 1$ is not.
- **Why $\eta_f \le 1$ (#15):** $q_{\max}$ is a hypothetical fin all at $T_b$, not "the heat that entered."
- **"Approaches 1," not "gets large" (#14).**
- **$\varepsilon_f < 1$ does not heat the wall (#17):** it removes less than the bare patch, so it insulates.
- **Flipped headlines (#13, #18, #19):** larger $m$ → tip **closer** to $T_\infty$ (steel); fins pay most in
  **low-$h$ gas**. Reread the name or order you wrote against your reasoning.
- **"Flat at the tip," not "flat" (#12).**
- **"Both conduction and convection happen" is not a why (#10):** name the surface balance.
- **Case D without checking $mL$.** "Long" in the wording is not a license.
- **Case C:** $q_f$ is the base rate; heat also leaves through the tip.
- **"Double $L$, double $q$":** false past $mL \approx 2$; added area sits at $T \approx T_\infty$.
- **Array areas:** include exposed $A_b$; don't also count the footprints under the fins.
- **Thin-fin test uses half-thickness:** $\mathrm{Bi} = \frac{h(t/2)}{k}$.
- **Lowercase $t$ here is fin thickness** (and time elsewhere); capital $T$ is temperature.

---

> ← [[ME 452 - Module 3 - Steady Conduction and Thermal Circuits|previous module]] · [[ME 452 - Home|vault home]] · [[ME 452 - Module 5 - Numerical Methods (Finite Differences, Ghost Cells, MATLAB)|next module]] → · [[ME 452 - A.5 Which Tool To Use|which tool to use]] · [[ME 452 - A.6 The 20 Derivations to Reproduce Cold|the derivations to reproduce cold]]
