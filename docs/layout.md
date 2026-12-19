# Repository layout

Import the proof library through [QuadraticProbing.lean](../QuadraticProbing.lean). The comparison statements and proofs live in separate modules.

| Path | Contents |
| --- | --- |
| [QuadraticProbing/](../QuadraticProbing/) | Free sets, probe sequences, coverage, square counts, first-hit cost and insertion history |
| [Palomar/](../Palomar/) | Challenge, Solution, Comparator configuration and formalization metadata |
| [docs/paper/](paper/) | Unsigned AMS manuscript, PDF, sections, appendices and bibliography |
| [docs/results.md](results.md) | Results by source and scope, sufficient conditions, open questions and companion estimates |
| [docs/prior-work.md](prior-work.md) | Comparison of probe conventions, load ranges and Lean formalizations |
| [docs/proofs/](proofs/section-1.md) | Mathematical interpretation of the Lean declarations in Section 1 |
| [docs/figures/](figures/) | Probe trace and reproducible SVG generator |
| [docs/research/](research/) | Companion notes, diagnostics and saved transcripts, indexed by [topic](results.md#companion-results) |
| [docs/research/locality/](research/locality/) | Simulation, generator checks, grouped probing note and data for Table 2 |
| [scripts/](../scripts/) | Lean axiom audit, transcript verification and package checks |

[Verification](verification.md) · [Credits](CREDITS.md)
