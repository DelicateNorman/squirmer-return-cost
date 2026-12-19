# The cost of returning the surface of a swimming sphere

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), 50% each as proposers including equal supervision and computational resources. 19 December 2026 UTC.

[16-page proof for review](proof.pdf) · [source](proof.md) · [research log](log.md) · [29 selected research tool events](trace.jsonl)

At a prescribed stride of 2/3 of a radius and log-meridian excursion at most 1/4, does the best single return wave give the sharp large-compression coefficient of excess power? Sections 1–2 specify the model. We give bounds for review: scaled liminf above 15.25 and limsup at most the optimized scalar benchmark C, just below 2π². The equality for unrestricted strokes remains open.

![Illustrative inverse-label paths and the small modulation](stroke.png)

## Reproduction

Tested with CPython 3.12.3, python-flint 0.9.0, NumPy 2.5.5, mpmath 1.3.0 and SciPy 1.18.1. Keep assertions enabled.

```sh
python -B verify.py
python -B audit.py
```

- [Interval checks](check_output.txt): the first command uses Arb for the material-path inequality, the periodized weight and the trial/dual gap. It checks sufficient conditions for the elementary stroke in Section 15 and rejects six mutations.
- [Independent audit](audit_output.txt): the second command evaluates the multiplier by direct lattice sums, integrates the finite control in Legendre modes, checks the unboxed lower expression numerically and solves inverse labels on an interior band.
- Neither script checks the global optimization. In particular a truncated power sum is not an upper bound on power. Rebuild the diagram and PDF using Matplotlib 3.11.2, Pandoc, pdfLaTeX and the packages in [layout.tex](layout.tex):

```sh
python -B figure.py
pandoc proof.md -o proof.pdf -H layout.tex --pdf-engine=pdflatex -V geometry:margin=0.91in -V papersize:a4 -V fontsize=11pt -V colorlinks=true -V fontfamily=newtxtext
```

OpenAI Codex (gpt-6.3-astra xhigh) assisted research, derivation, code and writing. Original text and data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Original code: [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0). Source excerpts retain their original attribution.
