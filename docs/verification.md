# Verification

## Lean

Run from the repository root with Elan and Bubblewrap on Linux. The [toolchain](../lean-toolchain) and [Lake manifest](../lake-manifest.json) pin Lean and Mathlib to `v4.37.0-rc2`.

| Command | Check |
| --- | --- |
| `lake exe cache get` | Fetch the Mathlib build cache. |
| `lake build` | Compile the library and Palomar modules. |
| `lake env lean scripts/Audit.lean` | Inspect axiom dependencies of library and Solution declarations, including private proofs. |
| `lake env lake comparator --config=Palomar/comparator.json` | Compare the statements and replay the Solution with the Lean and NanoDa kernels. |

The [Challenge](../Palomar/Challenge.lean) imports Mathlib directly. Its `sorry` placeholders specify the goals for Comparator. The [Solution](../Palomar/Solution.lean) imports the proof library independently. The [audit](../scripts/Audit.lean) rejects imports of the Challenge and dependencies on axioms other than `propext`, `Classical.choice` and `Quot.sound`. The [proof notes](proofs/section-1.md) explain the finite expectations, bounds and exclusions.

## Paper and numerical checks

The [manuscript build](paper/README.md) uses Tectonic. Use Python 3.10 or later with PyYAML for the package check. The diagnostic scripts and diagram generator use the standard library.

```sh
python3 scripts/check_package.py
python3 scripts/check.py
python3 docs/figures/probes.py | diff -u docs/figures/probes.svg -
```

[check_package.py](../scripts/check_package.py) follows the LaTeX inputs in typesetting order and compares numbered statements, questions and source locations with the [index](results.md). It checks the means in Table 2 against the [CSV](research/locality/results.csv), compares the Challenge definitions to the library, checks the module imports and matches the declarations to the metadata and Comparator list.

[check.py](../scripts/check.py) runs the fixed-order diagnostics and compares their outputs to the saved transcripts. The [locality protocol](research/locality/README.md) covers the grouped occupancy checks, randomized gap generator and C++17 simulation separately. These experiments concern finite cases.

## Palomar

| Field | Value |
| --- | --- |
| Repository | [vltanh/lean4-quadratic-probing](https://github.com/vltanh/lean4-quadratic-probing) |
| Project root | `.` |
| Comparator configuration | [Palomar/comparator.json](../Palomar/comparator.json) |
| Formalization metadata | [Palomar/formalization.yaml](../Palomar/formalization.yaml) |
| Statement module | `Palomar.Challenge` |
| Proof module | `Palomar.Solution` |

The [manual preflight workflow](../.github/workflows/palomar-preflight.yml) checks a publicly accessible commit using the [pinned Palomar verifier](https://github.com/PalomarRegistry/PalomarSubmission/tree/376657d4d8127a301358b3f10bbcf535307ef954) in full mode. The [Lean workflow](../.github/workflows/lean.yml) runs the build, audit and finite checks.
