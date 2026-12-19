# Quadratic probing outside the square-root window

[Manuscript (PDF)](main.pdf) · [Main source](main.tex) · [Result index](../results.md) · [Formal scope](../proofs/section-1.md)

The [introduction](sections/introduction.tex) defines the probe orders and states the insertion bound. [Prior work](sections/prior-work.tex) compares the assumptions behind the load ranges. The [sections](sections/) develop the variance, coupling and survival arguments. The [appendices](appendices/) give analytic estimates, the continuation criterion, prescribed layouts and variants. The [bibliography](references.tex) is part of the LaTeX source.

Run from the repository root with Tectonic 0.17.0.

```sh
mkdir -p build
SOURCE_DATE_EPOCH=1797696000 tectonic --outdir build docs/paper/main.tex
cmp build/main.pdf docs/paper/main.pdf
```

The byte comparison assumes the same Tectonic bundle and tool versions. With TeX Live, run `latexmk -pdf -outdir=../../build main.tex` from this directory.
