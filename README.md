# Algebraic degrees and an alternative to the Open Math Agents proof of Mathar's binomial-sum recurrence

**Authors:** Haobo Ma, Wenlin Zhang

For Mathar's two D-finiteness conjectures in OEIS A386844, revision 16 (2 November 2026), Formula, lines 12–13 of the export, we give a generating-function proof alternative to Open Math Agents' lag-three proof (28 November 2026) and Mathar's lag-two sketch (10 December 2026). The recurrences are equivalent given the first three values. For the family obtained by replacing 3n by mn, we prove that the ordinary generating function has degree exactly m over Q(x) for every integer m ≥ 2 and derive the asymptotic, including Kotesovec's case.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25570241](https://doi.org/10.5281/zenodo.25570241)
- Concept DOI: [https://doi.org/10.5281/zenodo.25570240](https://doi.org/10.5281/zenodo.25570240)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [mathar-a386844-twin-recurrences-dfinite](https://mathesis-omega-research.apps.chrono-ai.fun/papers/mathar-a386844-twin-recurrences-dfinite?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Algebraic degrees and an alternative to the Open Math Agents proof of Mathar's binomial-sum recurrence. Mathesis, version 2. https://doi.org/10.5281/zenodo.25570241

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/742ce086eb9c8e6e36cde0fcdf712f63260c045c/D5/S3/ArithSums/MatharA386844.lean#L454) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/742ce086eb9c8e6e36cde0fcdf712f63260c045c/D5/S3/ArithSums/MatharA386844.lean#L454) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/742ce086eb9c8e6e36cde0fcdf712f63260c045c/D5/S3/ArithSums/MatharA386844.lean#L454) | No public receipt |
| Corollary (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/742ce086eb9c8e6e36cde0fcdf712f63260c045c/D5/S3/ArithSums/MatharA386844.lean#L454) | No public receipt |
| Corollary (s5) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/742ce086eb9c8e6e36cde0fcdf712f63260c045c/D5/S3/ArithSums/MatharA386844.lean#L454) | No public receipt |
| Corollary (s6) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/742ce086eb9c8e6e36cde0fcdf712f63260c045c/D5/S3/ArithSums/MatharA386844.lean#L454) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
