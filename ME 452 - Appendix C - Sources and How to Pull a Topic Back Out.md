---
course: ME 452
topic: "Appendix C — Sources, and how to pull a topic back out"
tags: [me452, sources, appendix-c]
aliases: [Appendix C, Sources]
up: "[[ME 452 - Home]]"
src: 92_appendix_sources.md
---

# ME 452 — Appendix C — Sources, and how to pull a topic back out

Everything in this document came from files already on disk in `/`. Nothing here needs
the internet, and nothing here requires re-rendering a slide deck.

## C.1 The primary source (the textbook)

`` — Bergman 8th ed., 1046 PDF pages.
**PDF page = printed page + 24.** Pull only the range you need:

```
pdftotext -f 296 -l 312 "" -     # Ch 5.4-5.6
pdftotext -f 299 -l 300 "" -     # Table 5.1 (zeta_1, C_1)
pdftotext -f 423 -l 434 "" -     # Blasius, flat plate
```

The text layer is clean, so no OCR and no images. Do **not** open the whole book at once.

| Module | Chapter | PDF p |
|---|---|---|
| 1–2 | 1 (Introduction), 2 (Conduction and the heat equation) | 25–54, 59–119 |
| 3 | 3.1–3.5 (1D steady conduction) | 124–166 |
| 4 | 3.6 (Extended surfaces) | 167–186 |
| 5 | **not in the book**; nearest: 4.4–4.5 (finite-difference equations and solving them), 5.10 (transient finite differences) | 245–260, 328–341 |
| 6 | 5.1–5.11 (Transient conduction) | 278–342 |
| 7 | 6 (Introduction to convection) | 365–408 |
| 8 | 6.4–6.5 (boundary-layer equations, similarity), 7.1–7.5 (external flow) | 395–440 |
| 9 | 6.1.3, 6.2.2, 6.7 (concentration BL, analogies), 14.1–14.4 (diffusion) | 371–400, 873–895 |
| 10 | 12 (Radiation: processes and properties); 13.1–13.3 for enclosures (not examined) | 725–770, 809–835 |

**Gaps in the slides that the textbook fills** (the reason Parts 6 and 10 exist beyond the decks):
the one-term approximation and Table 5.1 (deck skips it, textbook PDF p299), radial transient systems
(5.6), semi-infinite Cases 2 and 3 (5.7), periodic heating (5.9), general lumped analysis with
generation/radiation (5.3), and all of Module 10, for which no deck was ever posted.

`solution manual 8ed.pdf` is **Chapter 1 only** despite its name. The worked examples inside each
chapter are the substitute. `7TH EDITION.pdf` is a fallback with slightly different section numbering.
`HeatTransferBooklet.pdf` (31 pages, Tarawneh) is an equation sheet: p1 energy balances and the
transient storage term, p2 lumped capacitance including the general lumped analysis, later pages
convection correlations and an erf table.

## C.2 Course material (what the class actually said)

| File | What it is |
|---|---|
| `the Module 1 slides`, `the Module 2 slides`, `the Module 4 slides`, `the Module 6 slides`, `the Module 7 slides` | slide decks (PDF export). **`the Module 6 slides` is image-only** — its equations are pictures. Do not re-render it: the text version already exists in `M6_Coverage.md` |
| `the Module 3 slides`, `the Module 3 slides`, `the Module 8 slides`, `the Module 9 slides` | same, note the Module 8/9 name swap (see Part 0) |
| `class notes` | the instructor's own handwritten Module 5 derivation pages — the authority for cell-centered blocks and ghost cells |
| `the lecture recording` | the  lecture: ghost cells for the convection / flux / adiabatic boundary conditions, then the handoff into Module 6. Also where he says the book uses finite volume and he teaches finite differences |
| `the in-class MATLAB code` | his in-class MATLAB code from that lecture |
| `the course syllabus` | syllabus: module list (pages 3–5), grading (Homework 25 / MT1 20 / MT2 20 / take-home final 35), and the line "Exams are conceptual and requires thinking (no plug-and-chug type of questions)" |
| `the first midterm`, `the second midterm` | the graded exams: finite-volume/ghost cell, lumped capacitance, semi-infinite with constant surface temperature |
| `the midterm review`, `the first-midterm practice` + `_Key.md`, `the second-midterm practice`, `the second-midterm practice`, `the first homework`, `the second homework` | practice sets and keys |

## C.3 The teaching scaffold built this semester

| File | What it is |
|---|---|
| `README.md` | lesson format + the slide-file ↔ syllabus-module numbering map |
| `M1_M2_Modes_Fourier_HeatEq.md`, `M3_1D_Steady_Conduction.md`, `M4b_Fins_Remainder.md`, `M5_Numerical.md`, `M6_Transient.md`, `M6_Coverage.md`, `M7_Convection_Concepts.md`, `M8_Mass_Transfer.md`, `M9_External_Convection.md`, `M10_Radiation.md` | teach → check units, one packet per module |
| `Keys.md` | answers to every check question (tutor side) |
|  | the accumulated mistakes, with the rule for next time and cold-retry status — the raw material for Appendix B |
| `Textbook_Map.md` | the page map above, plus the on-disk inventory |
| `the midterm assistance`, `the Module 6 review plan`, `the study plan` | concept spine, 40-question self-test, dated checkpoints |
| `the session records`, `transcripts/` | session records and readable session transcripts |

## C.4 The solvers you built yourself (do not lose these)

These are the thing that made ghost cells and boundary layers click, so they are cited inside Part 4
and Part 7.

| File | What it solves | What it teaches |
|---|---|---|
| `the finite-difference solver` | steady 1D conduction in a rod, cell-centered blocks, boundary conditions by ghost cells | the four boundary rows and the `A T = b` assembly, done by hand in a spreadsheet |
| `the finite-difference solver` | steady **2D** 10×10 plate, `k = 1`, all faces held at 0, variable source `q(x,y) = 8[x(1-x) + y(1-y)]`, with the exact solution and an error column | the 5-point stencil in 2D, and what a grid-convergence check looks like |
| `the flow solver` (+ ``) | steady fully-developed 1D viscous flow between two plates, `mu = 2 Pa·s`, `dp/dx = -500 Pa/m`, no-slip both walls | **the same machinery with a different rate law**: `tau = mu du/dy`, so the wall shear and the force balance fall out of the ghost rows. Momentum diffusion is the twin of heat diffusion |
| `the flow solver` (+ ``, ``) | 2D inviscid flow around a square block via the stream function, `u = dpsi/dy`, `v = -dpsi/dx` | continuity built in by construction, Laplace's equation for irrotational flow, and why a body surface is a **streamline** (mass law) rather than a no-slip wall (momentum law) |
| `the finite-difference solver code` | the generic "a and b" finite-difference solver: all four boundary conditions by editing two lines | verified against the Module 3 hand solutions; halving Δx cuts the error by exactly 4.00 |
| ``, ``, `` | the same solver in C++ | the same algorithm without MATLAB |

Run them, break them on purpose, and check the conservation statement (heat out of the faces equals
total generation inside) against the printed fluxes. That check is an exam question in itself.

## C.5 This document itself

`the master lecture document` (the file you are reading) is assembled from ``:

```
00_front_matter.md          Part 0  (spine, notation, module map, the 4 questions)
01..10_*.md                 Parts 1-10 (one per module; unit numbering matches the
                                             TeachPackets unit numbering)
A1_equation_sheet.md        Appendix A (its A.2 tables are extracted from the Parts'
                                             "Equations introduced" tables)
91_appendix_traps.md        Appendix B
92_appendix_sources.md      this appendix
assemble.sh                 concatenates them in order and rebuilds the Contents block
make_appendix_a.sh          rebuilds Appendix A from the Parts' equation tables
```

If a Part is revised, run `bash make_appendix_a.sh` then
`bash assemble.sh` and the master document and its Contents regenerate.

**Read `STYLE.md` first if you are editing or adding a Part.** It states the rules the
scripts depend on: the file `ORDER` list inside `assemble.sh`; units at `##` and everything else at
`###` (the Contents block is generated from those, with Recap/Equations/Traps headings filtered out);
and the fact that Appendix A.2 is **extracted** from each Part's `Equations introduced in this part`
table by `make_appendix_a.sh` — change a formula in a Part and you must change its table row too, or
Appendix A and the lecture disagree. The session record `MasterDoc_Session_.md` holds the
resume checklist and where the original subagent briefs still sit on disk.

Provenance note, so you know what to trust: Parts 1-5 were drafted by five subagents (Claude Opus 5.5)
reading the packets, the class notes and the textbook, each self-verified with python. Parts 6-10 were
written directly after the Claude quota ran out, with the textbook pulled by page for each claim. All
ten then went through one verification pass by the tutor: two real errors were found and corrected (a
mis-transcribed pair of Table 5.1 rows for the cylinder and sphere at `Bi = 2` and `Bi = 10`, and a
wrong second eigenvalue used to argue the `Fo > 0.2` limit; the corrected passage now carries the
computed one-term accuracy: 4.7% at `Fo = 0.1`, 1.5% at 0.2, 0.5% at 0.3, 0.1% at `Fo = 0.5`). No
independent second reviewer has read Parts 6-10, so treat any number in them as "checked once".

---

> [[ME 452 - Home|vault home]]
