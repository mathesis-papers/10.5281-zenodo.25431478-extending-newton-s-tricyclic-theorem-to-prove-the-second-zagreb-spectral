# Extending Newton's tricyclic theorem to prove the second Zagreb spectral radius conjecture of Wang, Newton and Wang

**Authors:** Haobo Ma, Wenlin Zhang

Extending Newton’s tricyclic theorem (17 November 2026, Theorem 1.1, doi:10.5281/zenodo.24326205), we prove Conjecture 6.1 of Wang, Newton and Wang (arXiv:2611.05057v2, §6, p. 15) by forcing every edge of a maximizer to meet one of two adjacent vertices. Among connected simple graphs of order n and cyclomatic number q ≥ 0, the balanced book uniquely maximizes the second Zagreb spectral radius when n ≥ 10,000 + 1000q. The same bound works for edge weights (dᵢdⱼ)^α for every real α ≥ 1. A quadratic weight shows why the broader condition of Shen and Shan does not suffice.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25431479](https://doi.org/10.5281/zenodo.25431479)
- Concept DOI: [https://doi.org/10.5281/zenodo.25431478](https://doi.org/10.5281/zenodo.25431478)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [wang-newton-wang-2026-second-zagreb](https://mathesis-omega-research.apps.chrono-ai.fun/papers/wang-newton-wang-2026-second-zagreb?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Extending Newton's tricyclic theorem to prove the second Zagreb spectral radius conjecture of Wang, Newton and Wang. Mathesis, version 2. https://doi.org/10.5281/zenodo.25431479

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/806bbaa02ba8a926d25aee810c677646f47e5e3d/D5/S3/Combinatorics/Graph/SecondZagreb/WangNewtonWang.lean) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/806bbaa02ba8a926d25aee810c677646f47e5e3d/D5/S3/Combinatorics/Graph/SecondZagreb/WangNewtonWang.lean) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/806bbaa02ba8a926d25aee810c677646f47e5e3d/D5/S3/Combinatorics/Graph/SecondZagreb/WangNewtonWang.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
