# Credits

The-Anh Vu-Le is the author and responsible maintainer of the Lean formalization. The manuscript is unsigned. Its [source disclosure](https://github.com/vltanh/lean4-quadratic-probing/blob/2f1e040929e6b1dbf9f2f3fe4fbb8187ea2ab4b8/paper/quadratic_probing_manuscript.tex#L2599-L2606) records substantial assistance from OpenAI's ChatGPT in developing proofs, drafting the paper and performing finite checks. The [bibliography](paper/references.tex) and [literature survey](prior-work.md) identify the mathematical sources and related Lean developments.

## Development and review on 19 December 2026

The integration session ran from 11:24 to the local package review at 11:52 Pacific time. The-Anh Vu-Le selected the scope of a self-contained finite formalization and the Apache-2.0 license. OpenAI Codex with GPT-6 used the [formalize-math-paper workflow](https://github.com/vltanh/formalize-math-paper) version 4.8.1, Lean and Mathlib 4.37.0-rc2, Tectonic 0.17.0, Python and C++.

Parallel proof work covered triangular coverage and the arithmetic of square residues. Integration covered insertion histories, finite expectations, the composite obstruction and the Palomar comparison. Separate automated review examined the statement hypotheses, the completion rule, the size of the witness, the literature comparisons and the correspondence of the result index to the paper. The review status is automated. No human peer review of the asymptotic estimates is recorded.

Local checks included the Lean axiom audit, Comparator with Lean and NanoDa, con-ron in verified mode, the Palomar source and metadata checks, typesetting, diagnostic transcripts and simulation data. The [verification guide](verification.md) describes reproduction. Token use and expenditure were not tracked.
