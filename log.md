# Research record · 19 December 2026 UTC

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal proposers. OpenAI Codex (gpt-6.3-astra xhigh) assisted the research, derivations, code, checks and writing. [29 selected research tool events](trace.jsonl), redacted, UTC. Excerpts may be truncated or affected by PDF layout. See [Section 16](proof.md) for references.

## Scope and literature

- Checked [Michelin and Lauga](https://arxiv.org/abs/1007.2101v1), especially (17)–(22), the shock construction (54)–(59) and Figures 13–14. We define the modal sign by the material integral (22), with increasing angle as positive. The large strides and displacements discussed with that particular recovery profile are not constraints of the envelope equations. We do not identify numerical envelopes for an angular-amplitude restriction with the optimum under our two different bounds.
- Checked [Guo et al.](https://arxiv.org/abs/2103.15642v2) on finite parametrization and variance penalties; [San Martín et al.](https://hal.science/hal-01062663v1) on admissible controls after (1.19); [Ruban](https://arxiv.org/abs/1905.11002v1) on modal dynamics. Compared the distinction from unit-speed slip optimization in [Bonnet et al.](https://arxiv.org/abs/2604.07310v1), and from the filament model in [Su et al.](https://arxiv.org/abs/2607.12436v1). For the mathematical mechanism compared [Bauer, Harms and Preston](https://arxiv.org/abs/1805.04401v3), especially Lemma 1.
- Searched arXiv for squirming, optimal swimming, ciliary locomotion, excursion and stretching, and critical Sobolev distance. Compared Crossref, OpenAlex and Semantic Scholar records and citing titles for the 2010 paper. Some API searches returned 429. No earlier formulation or resolution of the stated coefficient equality was located. This was not exhaustive.
- Screened overlapping Commons lists of 5548, 416 and 85 entries, community records and 3360 issues through #3561 plus updates through #3575. Related keywords occur in collective motion and phase separation, not this single-swimmer optimization.

## Checks and limits

- Derived the power with the first-mode correction, and cross-checked the stride by integrating the material map. A concrete stroke uses repeated subcycles. Independent truncations at 8, 16 and 32 modes are for checking normalization, not admissibility of a low-cost trial.
- The lower path bound uses area ratio between arbitrary phases, without a uniform distribution of labels at every time. In an early exploration of alternative path weights, quadrature on a discretized minimum warned of roundoff. Only interval boxes substantiate the numerical lower claim. The unboxed quadrature is diagnostic.
- For the leading construction checked unit mass of each return, exact periodicity, slack for the stride correction, the pole cutoff, and the central bump separately. Small support alone does not control critical energy. A slow variation of central mass can change the phase derivative estimate, so the central mass is fixed.
- Checked the inverse-speed trial and dual by a separate real-space summation and direct multiplier solve. The small gain over constant speed concerns only a scalar benchmark and does not certify an optimum for all motions. [Reproduction guide](README.md).

Original text and data CC BY 4.0; original code Apache-2.0.
