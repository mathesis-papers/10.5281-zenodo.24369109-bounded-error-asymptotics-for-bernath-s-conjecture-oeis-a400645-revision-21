# Rounding preserves the exponential rate of divergent power-norm recurrences

**Authors:** Haobo Ma, Wenlin Zhang

For every positive integer power k, we prove that floor, ceiling and nearest-integer rounding preserve the exponential rate of every divergent orbit of two families of power-norm recurrences, starting from nondecreasing nonnegative integer data. The positive family has memory m ≥ 2, and the family with its oldest summand subtracted has memory m ≥ 4. In either case x_n = C R^(n/k) + O(1) with C > 0, where R is the dominant root of the corresponding linear recurrence for the powers. We give a complete height criterion for bounded positive-family orbits and a finite decision procedure for bounded signed-family orbits. The proof isolates a sublinear error after taking powers and proves positivity of the dominant coefficient by an infinite-product estimate. Small memories explain why the restrictions cannot be omitted.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25127169](https://doi.org/10.5281/zenodo.25127169)
- Concept DOI: [https://doi.org/10.5281/zenodo.24369109](https://doi.org/10.5281/zenodo.24369109)
- License: CC-BY-4.0
- Version: 8
- Mathesis record: [bernath-a400645-consecutive-ratio](https://mathesis-omega-research.apps.chrono-ai.fun/papers/bernath-a400645-consecutive-ratio?version=8)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Rounding preserves the exponential rate of divergent power-norm recurrences. Mathesis, version 8. https://doi.org/10.5281/zenodo.25127169

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/6974dba01daa1a25cc74b87a86c191e95fe2c681/D5/S1/Recurrence/OEISA400645.lean) | No public receipt |
| Lemma (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/6974dba01daa1a25cc74b87a86c191e95fe2c681/D5/S1/Recurrence/OEISA400645.lean) | No public receipt |
| Lemma (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/6974dba01daa1a25cc74b87a86c191e95fe2c681/D5/S1/Recurrence/OEISA400645.lean) | No public receipt |
| Lemma (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/6974dba01daa1a25cc74b87a86c191e95fe2c681/D5/S1/Recurrence/OEISA400645.lean) | No public receipt |
| Proposition (s5) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/6974dba01daa1a25cc74b87a86c191e95fe2c681/D5/S1/Recurrence/OEISA400645.lean) | No public receipt |
| Proposition (s6) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/6974dba01daa1a25cc74b87a86c191e95fe2c681/D5/S1/Recurrence/OEISA400645.lean) | No public receipt |
| Proposition (s7) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/6974dba01daa1a25cc74b87a86c191e95fe2c681/D5/S1/Recurrence/OEISA400645.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
