# Exactly two rational parity mixtures in quadratic Schwarzschild scattering

**Paul Wishall · Aptifold Research · Revised preprint v2 · 30 December 2026**

[Read the v2 PDF](https://aptifold.ai/blog/schwarzschild-scattering/preprint-2026-12-30-v2.pdf) · [Abstract and citation](https://aptifold.ai/blog/schwarzschild-scattering/#manuscript) · [Read the revised preprint on alphaXiv](https://www.alphaxiv.org/abs/2611.rational-parity-mixtures-schwarzschild-scattering) · [v1 archive PDF](paper.pdf) · [v1 archive TeX](paper/schwarzschild.tex)

The PDF and TeX here are the 26 November 2026 v1 archive. Theorem 1 and the five printed bounds in Table 1 match v2.

Two incoming gravitational waves at the same frequency generate a daughter wave at twice that frequency. In the highest-angular-momentum channel on Schwarzschild, exactly two incident parity mixtures allow a rational local quadratic particular field. This holds for every integer parent multipole ℓ ≥ 2 and every positive common frequency. Each admitted field gives a unique retarded completion and an exact outgoing complex strain in terms of linear reflection amplitudes.

Aptifold formulated the classification question, derived the result, developed the follow-on analysis, and wrote the Lean formalization. Paul Wishall led the research project and coordinates publication.

## Start a review

- [Run the short Python certificate check](reproducibility/README.md#referee-quickstart) to reproduce the finite exclusion from the saved source coefficients.
- [Reconstruct the source independently](https://aptifold.ai/research-lab/replicate#source-review) to check the projection and normalization against the published odd–odd kernel.
- [Report a reproducible disagreement on GitHub](https://github.com/paulwishall/aptifold-lean-proofs/issues/new?template=schwarzschild-review.md). Include the first differing result and enough context to reproduce it.

## Check the published strain benchmark

Aptifold ran the public nonlinear Schwarzschild solver by Jiaqi Chen and Yu-Cun Xie at its documented revision. All five Table 1 entries agree at the printed precision for both contours. [Results, conventions, and full solver runbook](https://aptifold.ai/research-lab/replicate#chen-xie-table1) · [Solver authors and companion citation](https://github.com/YucunXie/Nonlinear_Response_RWZ/blob/edf894d29d1ed07166e1b043c22b490fa3eaad85/README.md#citation)

Download the [sector evidence](https://aptifold.ai/assets/research/schwarzschild-scattering/chen-xie-table1-620993ce11da.json) and the [original referee ZIP](reproducibility/referee-supplement.zip). Save both in this directory, then run the check with Python 3.10 or later:

```sh
python -B reproducibility/review-chen-xie-table1.py chen-xie-table1-620993ce11da.json referee-supplement.zip
```

The check recombines the saved sectors with exact rational arithmetic and verifies the printed strain and radial error limit for both contours. The original referee ZIP supplies the radial intervals at their archived precision. The JSON also provides rounded summaries for reading. The classification proof and rebuilding the radial solutions have separate review paths.

## Choose a Lean replay

| Toolchain | Scope |
| --- | --- |
| Lean 4.33.1 | [Full paper replay](reproducibility/#replay-the-lean-proof). This is the original v1 proof bundle with pinned Mathlib. It checks 570 modules and compares 592 named axiom reports. |
| Lean 4.36.0 | [Focused Theorem 1 replay](review-4.36.0/). Check the two-mixture classification and its supporting rational uniqueness and future-horizon results. |
| Lean 4.34.1 | [Standalone matrix witness](reproducibility/#rebuild-the-matrix-witness). Check the finite certificate and the associated no-solution theorem. Regenerating and comparing the witness data uses Python alone. |

## Start with the claim you want to inspect

| Question | Where to start |
| --- | --- |
| Why can there be no third rational mixture? | [Matrix certificate](reproducibility/lean/MatrixCertificate.lean) and [Laurent reduction](reproducibility/lean/LaurentReduction.lean) |
| Does the certificate apply to the metric-derived source and one physical parent? | [Metric and fixed-parent classification](reproducibility/lean/MetricMeromorphicClassification.lean) |
| Why is there only one retarded solution? | [Conserved-flux proof](reproducibility/lean/LinearRetardedUniqueness.lean) and [construction and strain](reproducibility/lean/RetardedScattering.lean) |
| What if the incoming azimuthal modes have different parities? | [Complete top-daughter retarded response](reproducibility/lean/AngularRetardedScattering.lean) |
| Which checks start from the recorded data and which rebuild it? | [Referee quickstart](reproducibility/README.md#referee-quickstart) and [benchmark records](reproducibility/benchmarks/) |

The paper gives the low-frequency sign change for the second mixture, the finite fourth-multipole cancellation benchmark, two certified spin-minus zeros outside the rational class, and the light-ring limit with a winding relative phase. The quadratic strain formulas are Lean-checked. The high-angular-momentum matching is analytic. Lean checks its transfer to the interference envelopes. The radial and finite-frequency calculations use outward-rounded arithmetic.

## Figures and citations

The paper's [vector figures](paper/figures/) and the [data-driven figure source](paper/draw_figures.py) are included. Start with the [original visual explainer](https://aptifold.ai/gw-physics) for the physical setup. The full bibliography is in the paper.

The source, radiation convention, and prior quadrupolar polarization zeros are from [Bucciotti et al.](https://arxiv.org/abs/2609.20934v2). The pinned upstream numerical source inside the replay supplement retains its MIT notice. The material in this folder is the paper and its scientific evidence.

Suggested preprint citation · Paul Wishall, *Exactly two rational parity mixtures in quadratic Schwarzschild scattering*, [v2, 30 December 2026](https://www.alphaxiv.org/abs/2611.rational-parity-mixtures-schwarzschild-scattering).

This work is available for technical scrutiny. A concrete starting point is the first equation, coefficient, or normalization where an independent calculation differs.

## Release notes

**27 November 2026.** The reviewer guide now starts with the certificate and strain checks and labels each Lean route. The [Lean 4.36.0 review](review-4.36.0/) replays Theorem 1 as stated in the [v1 archive PDF](https://github.com/paulwishall/aptifold-lean-proofs/blob/f31879f7d05e1333eebacbc69e668d83b48c1244/research/schwarzschild-quadratic-scattering/paper.pdf). The theorem statements, constants, strain formulas, and benchmark values match the [26 November release](https://github.com/agentsidequests/aptifold-lean-proofs/tree/f31879f7d05e1333eebacbc69e668d83b48c1244/research/schwarzschild-quadratic-scattering).

**27 November 2026.** Added a [pass/fail polarization comparison](reproducibility/#check-the-polarization-zero-enclosures) and [GitHub replay checks](reproducibility/#github-replay-checks) for the v1 evidence.
