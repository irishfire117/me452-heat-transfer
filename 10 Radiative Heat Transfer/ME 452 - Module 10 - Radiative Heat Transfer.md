---
course: ME 452
module: Module 10
part: Part 10
title: "Part 10 — Module 10: Radiative heat transfer"
tags: [me452, module-10, radiation, blackbody, hub]
aliases: [ME 452 - Module 10, Module 10, M10, Part 10]
deck: none posted
textbook: "Bergman 8ed Ch 12 (+13 preview) (PDF 725–770, 809–835)"
packet: M10_Radiation.md (provisional)
up: "[[ME 452 - Home]]"
prev: "[[ME 452 - Module 9 - Convective Mass Transfer]]"
src: 10_M10_radiation.md
---

# ME 452 — Module 10: Radiative heat transfer

> [!info] Source section
> Part 10 — Module 10: Radiative heat transfer

> [!summary] What this module is
> Radiation as a mode of its own: intensity and solid angle, the blackbody laws, emissivity as a family, absorption and reflection, Kirchhoff, net exchange, spectrally selective surfaces.

> [!warning] Before an exam: [[ME 452 - Appendix B - Traps That Cost Marks|the traps that actually cost you marks]]

**Part 10 of 10** · **Syllabus module:** Module 10 · **Deck:** none posted · **Book:** Bergman 8ed Ch 12 (+13 preview) (PDF 725–770, 809–835) · **TeachPacket:** M10_Radiation.md (provisional)

## Units in this module

- [[ME 452 - 10.1 What makes radiation a different mode|10.1 What makes radiation a different mode]]
- [[ME 452 - 10.2 Radiation intensity, and the solid angle|10.2 Radiation intensity, and the solid angle]]
- [[ME 452 - 10.3 Blackbody radiation - Planck, Wien, Stefan–Boltzmann, and bands|10.3 Blackbody radiation: Planck, Wien, Stefan–Boltzmann, and bands]]
- [[ME 452 - 10.4 Emission from real surfaces - the emissivity ladder|10.4 Emission from real surfaces: the emissivity ladder]]
- [[ME 452 - 10.5 Absorption, reflection, transmission - what lands and what leaves|10.5 Absorption, reflection, transmission: what lands and what leaves]]
- [[ME 452 - 10.6 Kirchhoff's law, and the gray surface|10.6 Kirchhoff's law, and the gray surface]]
- [[ME 452 - 10.7 Net exchange with large surroundings, and linearizing radiation|10.7 Net exchange with large surroundings, and linearizing radiation]]
- [[ME 452 - 10.8 Spectrally selective surfaces - where alpha and eps part company|10.8 Spectrally selective surfaces: where `alpha` and `eps` part company]]
- [[ME 452 - 10.P View factors and enclosures (preview, beyond the Module 10 syllabus)|Preview (beyond the Module 10 syllabus, useful for the take-home final): view factors and enclosures]]

## What this module is about

Units 10.1–10.8. Sources: Bergman 8ed Ch 12.1–12.9 (PDF p725–770), with Ch 13.1–13.3 (PDF p809–835)
used only for the closing preview; `M10_Radiation.md` for the unit sequence (no [[ME 452 - Module 10 - Radiative Heat Transfer|Module 10]]
deck was posted, so the textbook is the primary source here). Constants and table values below were
read from the book or recomputed with python.

**Bridge:** you have been using $q'' = \varepsilon\sigma(T_s^4 - T_{sur}^4)$ since [[ME 452 - Modules 1-2 - Modes, Fourier's Law and the Heat Equation|Part 1]] as a given. This module
is where that formula comes from, why it is $T^4$, why it needs kelvin, and why a surface's
$\alpha$ and $\varepsilon$ are properties of the **wavelength** as much as of the surface.

---

## Recap: what you must be able to derive cold

1. $q''_{rad,net} = E - \alpha G$, from "emission leaves, absorbed irradiation enters", plus
   $\alpha + \rho + \tau = 1$ and $\tau = 0$ for opaque surfaces.
2. Solid angle $d\omega = \frac{dA_n}{r^2}$ and $E = \int_{\text{hemisphere}} I \cos\theta\, d\omega = \pi I$ for a diffuse
   emitter — including why the answer is $\pi$ and not $2\pi$.
3. $E_b = \sigma T^4$ as the integral of Planck's law; $I_b = \frac{\sigma T^4}{\pi}$; the radiation constants
   $C_1 = 3.742\times10^{8}\ \mathrm{W\cdot\mu m^4/m^2}$, $C_2 = 1.439\times10^{4}\ \mathrm{\mu m\cdot K}$, $C_3 = 2898\ \mathrm{\mu m\cdot K}$.
4. Wien's law by differentiating Planck's law; the peak wavelengths for $300\,\mathrm{K}$, $1000\,\mathrm{K}$, $5800\,\mathrm{K}$.
5. Band fractions $F(0 \to \lambda)$ as a function of the product $\lambda T$, and $F(\lambda_1 \to \lambda_2)$
   as a difference.
6. The emissivity ladder (spectral-directional → spectral-hemispherical → total-hemispherical) and the
   $E = \varepsilon\sigma T^4$ that the top rung feeds.
7. Kirchhoff's law from a surface in an isothermal cavity at equilibrium, wavelength by wavelength.
8. $\varepsilon\sigma(T_s^4 - T_{sur}^4)$ with its three assumptions, and the linearization
   $h_r = \varepsilon\sigma(T_s + T_{sur})(T_s^2 + T_{sur}^2)$ with its $T_s$-dependence trap.
9. Why $\alpha_{solar}$ and $\varepsilon_{thermal}$ differ, and how glass, snow, white paint and selective coatings
   each follow from Kirchhoff + Wien.

## Equations introduced in this part

| Equation | Applies when | Units / notes | Meaning in one line | Source |
|---|---|---|---|---|
| $E = \varepsilon\sigma T_s^4$ | real surface, total hemispherical | $\mathrm{W/m^2}$ | emission relative to the blackbody maximum | 12.26 |
| $q''_{rad,net} = E - \alpha G$ | any surface | $\mathrm{W/m^2}$ | what leaves minus what is absorbed | 12.1 |
| $J = \varepsilon\sigma T_s^4 + \rho G$ | opaque, diffuse, gray | radiosity, $\mathrm{W/m^2}$ | everything leaving the surface | 12.22 |
| $\alpha + \rho + \tau = 1$ | always (surface energy accounting) | dimensionless | nothing disappears; opaque means $\tau = 0$ | 12.15–12.17 |
| $d\omega = \frac{dA_n}{r^2}$ | geometry of a beam | $\mathrm{sr}$ | the area a cone cuts on a unit sphere | 12.2 |
| $E = \int_{\text{hemisphere}} I_e \cos\theta\, d\omega = \pi I$ | diffuse emitter | $I$: $\mathrm{W/(m^2\cdot sr)}$ | hemisphere of projected directions sums to $\pi$ | 12.14, 12.20 |
| $E_{\lambda,b} = \frac{C_1}{\lambda^5 \left(e^{\frac{C_2}{\lambda T}} - 1\right)}$ | blackbody spectral emission | $C_1 = 3.742\times10^{8}\ \mathrm{W\cdot\mu m^4/m^2}$, $C_2 = 1.439\times10^{4}\ \mathrm{\mu m\cdot K}$, $\lambda$ in $\mathrm{\mu m}$ | the shape of the spectrum | 12.30 |
| $\lambda_{max} T = 2898\ \mathrm{\mu m\cdot K}$ | peak of the Planck curve | $\mathrm{\mu m\cdot K}$ | hotter means shorter peak | 12.31 |
| $E_b = \sigma T^4$, $\sigma = 5.670\times10^{-8}$ | blackbody, integrated | $\mathrm{W/m^2}$ | area under the curve | 12.32 |
| $I_b = \frac{\sigma T^4}{\pi}$ | blackbody (diffuse) | $\mathrm{W/(m^2\cdot sr)}$ | intensity per steradian | 12.33 |
| $F(0\to\lambda) = f(\lambda T)$; $F(\lambda_1\to\lambda_2) = F_2 - F_1$ | band emission | dimensionless | fraction of output below a wavelength | 12.34–12.35, Table 12.2 (PDF p746) |
| $\varepsilon = \frac{E}{E_b}$ (total hemispherical), and the spectral/directional variants | real surfaces | dimensionless | how close to the ideal the emission is | 12.26, 12.36–12.40 |
| $\alpha_{\lambda,\theta} = \varepsilon_{\lambda,\theta}$ at equilibrium | Kirchhoff | — | good absorber = good emitter, per wavelength and direction | 12.44 |
| $q'' = \varepsilon\sigma(T_s^4 - T_{sur}^4)$ | small/convex surface in large black surroundings, gray | $\mathrm{W/m^2}$ | the workhorse net-exchange law | 12.45 |
| $h_r = \varepsilon\sigma(T_s + T_{sur})(T_s^2 + T_{sur}^2)$ | linearization | $\mathrm{W/(m^2\cdot K)}$, depends on $T_s$ | radiation as a circuit element — if $T_s$ is known | 12.46 |
| $A_i F_{i\to j} = A_j F_{j\to i}$, $\sum_j F_{i\to j} = 1$ | enclosure geometry (Ch 13, not examined) | — | reciprocity and the sum rule | 13.1 |
| $R_{surface} = \frac{1-\varepsilon}{\varepsilon A}$, $R_{space} = \frac{1}{A_i F_{i\to j}}$ | two-surface gray enclosure (Ch 13) | $\mathrm{K/W}$ with $\sigma T^4$ as the potential | radiation exchange as a resistance chain | 13.3.3 |

## Traps in this part

- **$T_{sur}$ is not $T_\infty$.** Radiation exchanges with the surrounding *surfaces*; convection with the
  *fluid*. Label both on the sketch before writing any equation. (Logged error.)
- **Kelvin, always, for $T^4$.** And kelvin is not needed for $\frac{dT}{dx}$ or $h\,\Delta T$ — know which term
  requires it.
- **Emission is not net exchange.** A surface at the same temperature as its surroundings emits and
  absorbs heavily and nets zero.
- **$\varepsilon$, $\alpha$ are wavelength- and direction-dependent.** Saying "$\alpha = \varepsilon$" without saying
  "gray, same temperatures" is the misapplication of Kirchhoff.
- **$\alpha + \rho + \tau = 1$ is an arithmetic check**, and an opaque surface with $\alpha + \rho > 1$ is
  impossible, not just suspicious.
- **$E = \pi I$, not $2\pi I$.** The $\cos\theta$ projection is the whole reason.
- **$h_r$ depends on the unknown.** If you are solving for $T_s$, do not precompute $h_r$ and treat it as
  a constant — keep $T^4$ or iterate.
- **Magnitude check:** $\sigma T^4$ at $300\,\mathrm{K}$ is 459 $\mathrm{W/m^2}$; at $1000\,\mathrm{K}$ it is 56,700. If an answer has
  radiation dominating at room temperature under forced flow, or negligible in a furnace, re-examine
  the mode selection.
- **Do not confuse diffuse emission with diffuse reflection**, and do not call a mirror diffuse.
- **Concave surfaces see themselves**: the small-surface-in-large-surroundings formula does not apply
  to a cavity, a cup, or between two facing plates. That is where Ch 13 view factors become necessary.

---

> ← [[ME 452 - Module 9 - Convective Mass Transfer|previous module]] · [[ME 452 - Home|vault home]] · [[ME 452 - A.5 Which Tool To Use|which tool to use]] · [[ME 452 - A.6 The 20 Derivations to Reproduce Cold|the derivations to reproduce cold]]
