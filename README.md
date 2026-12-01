# Proof of Hardin's recurrence for two-defect strips

**Authors:** Haobo Ma, Wenlin Zhang

We prove Hardin's empirical recurrence in OEIS A229697, revision 10 (8 April 2021), Formula, for canonical three-colourings of a 4-by-n horizontal–antidiagonal strip with exactly two monochromatic bonds, for every n ≥ 18. Its rational generating function has reduced denominator (1−9x+15x²−6x³)³: order nine is minimal and the onset 18 is sharp. For A229694 the same argument gives proofs of four further generating functions (R₂, R₃, C₃, C₄) and rederives two known path formulas (R₁, C₂). It also corrects the column-two cross-reference shift.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.24577686](https://doi.org/10.5281/zenodo.24577686)
- Concept DOI: [https://doi.org/10.5281/zenodo.24577685](https://doi.org/10.5281/zenodo.24577685)
- License: CC-BY-4.0
- Version: 4
- Mathesis record: [hardin229697](https://mathesis-omega-research.apps.chrono-ai.fun/papers/hardin229697?version=4)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Proof of Hardin's recurrence for two-defect strips. Mathesis, version 4. https://doi.org/10.5281/zenodo.24577686

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/ce43a5c56872828d361b7cc33f39baf7fb3c38e7/D5/S3/StatisticalMechanics/Potts/StripDefectsTwo/HardinA229697Strip.lean) | No public receipt |
| Lemma (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/ce43a5c56872828d361b7cc33f39baf7fb3c38e7/D5/S3/StatisticalMechanics/Potts/StripDefectsTwo/HardinA229697Strip.lean) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/ce43a5c56872828d361b7cc33f39baf7fb3c38e7/D5/S3/StatisticalMechanics/Potts/StripDefectsTwo/HardinA229697Strip.lean) | No public receipt |
| Corollary (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/ce43a5c56872828d361b7cc33f39baf7fb3c38e7/D5/S3/StatisticalMechanics/Potts/StripDefectsTwo/HardinA229697Strip.lean) | No public receipt |
| Corollary (s5) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/ce43a5c56872828d361b7cc33f39baf7fb3c38e7/D5/S3/StatisticalMechanics/Potts/StripDefectsTwo/HardinA229697Strip.lean) | No public receipt |
| Corollary (s6) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/ce43a5c56872828d361b7cc33f39baf7fb3c38e7/D5/S3/StatisticalMechanics/Potts/StripDefectsTwo/HardinA229697Strip.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
