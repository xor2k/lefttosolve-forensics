# Confounder-Controlled Full-Scale LLM & Watermark Audit Summary (`3,726` Strictly-Earlier Pairs)

## Executive Verdict

Across all **`3,726` strictly-earlier `(earlier_pr, faddat_merged)` pairs** spanning **`2,397` unique `faddat` problems**, after removing post-merge PR rebases, later `HEAD` overwrites on `main`, and controlling for frontier-LLM convergence on identical Lean 4 statements, we find **no reliable evidence of systematic proof copying or watermark theft**:

- **Zero (`0 / 2,583`) non-trivial (`>350 B`) verbatim standalone exact copies** once `faddat`'s authentic original merged commits are compared against un-rebased earlier PRs.
- **Line-level similarity matches the impossible-to-copy control:** median `line_jac = 0.0625` (`p90 = 0.1770`) across `2,583` clean `earlier -> faddat` standalone pairs (`>= 500 B`), virtually identical to `0.0602` (`p90 = 0.1443`) across `150` contemporaneous non-`faddat` pairs (`|Δt| <= 2h`) where copying was chronologically impossible.
- **Conclusion:** Any apparent high-similarity pairs are overwhelmingly explained by Git history confounders and independent frontier-LLM convergence on identical Lean 4 statements. Accordingly, we withdraw all plagiarism claims and focus exclusively on **symmetric, competition-wide FIFO queue ordering** across all `3,284` accounts (see [full3268_symmetric_fork_activity_audit.md](./full3268_symmetric_fork_activity_audit.md)).

---

## Three Scientific Controls Applied

1. **Confounder 1 — Post-Merge Rebased Open PRs (`46` pairs / `17` raw Stage-3 flags):**
   Checking `git cat-file -e <baseRefOid>:proofs/<pid>.lean` confirmed `46` open earlier PRs had been rebased onto `main` *after* `faddat`'s PR merged (including `arxiv-2305.18058` and `mo-405775`), so later snapshots of those open PRs inherited `faddat`'s own already-merged proof file.
2. **Confounder 2 — Later `HEAD` Overwrites on `main` (`143` problems / `24` raw Stage-3 flags):**
   A single-pass audit of all `114,239` commits on `main` (`git log --first-parent --raw`) showed `143` `faddat` proof files were later overwritten on `main` by subsequent `[site]` claims or shorter proofs (including `mo-478245`, `mo-363312`, `mo-467955`). Comparing against `faddat`'s authentic original merged commit reduces non-trivial (`>350 B`) verbatim standalone exact matches to **`0 / 2,583`**.
3. **Confounder 3 — Blind Contemporaneous & Offline Frontier-LLM Convergence Control:**
   - **Contemporaneous baseline (`>= 500 B`):** `150` impossible-to-copy non-`faddat` pairs (`|Δt| <= 2h`) yielded median `line_jac = 0.0602` (`p90 = 0.1443`) vs `0.0625` (`p90 = 0.1770`) across `2,583` clean `earlier -> faddat` standalone pairs (only `6 / 2,583 = 0.2%` at `line_jac >= 0.55`).
   - **Offline multi-author convergence (`mo-250188`):** Our own 100%-offline, network-isolated `xor2k` prover (PR [#192209](https://github.com/lefttosolve2/open-math-agents/pull/192209), Dec 4) independently produced the **exact same five custom helper names** (`cocycle_one`, `toSec`, `toCoc`, `eqv`, `rel_iff`) as [mjkang-estrella](https://github.com/mjkang-estrella) (PR [#164406](https://github.com/lefttosolve2/open-math-agents/pull/164406), Dec 1) and [faddat](https://github.com/faddat) (PR [#208034](https://github.com/lefttosolve2/open-math-agents/pull/208034), Dec 6) — yet pairwise LLM adjudication without a third author falsely scored `mo-250188` as `98%` copied with a "confirmed watermark." Likewise, `mo-282000` and `mo-484326` showed three independent earlier authors matching `faddat` at `line_jac >= 0.50`.

---

## Transparent Withdrawals From Prior Opening-Post Examples

- **`mo-417593` (`namespace OMA.P417593`):** Across all `55,362` proofs on `main`, `1,231` proofs by 100+ contributors use `namespace OMA.P<digits>` (including `184` by `faddat`, `142` by `xor2k`, `102` by `yhay81`, `71` by `muhuuh`, `35` by `marcusbuffett`), because official statements declare `namespace OMA.S_mo_<digits>`. This is a standard LLM naming convention, not a copying marker. **Withdrawn.**
- **`mo-331641`:** Four independent contributors (`caa1982`, `Volkopat`, `pankajarm`, and `faddat`) independently adapted the same private helper block from `Mathlib.Analysis.Real.Pi.Irrational`. **Withdrawn.**

---

## Methodological Takeaway

Pairwise LLM similarity detectors over-call paraphrased copying in formal-math competitions where many participants run the same frontier models on identical Lean 4 statements and Mathlib `v4.33.1` APIs. In contrast, **symmetric FIFO queue attribution** (verifying every contributor's earliest Lean `v4.33.1`-passing submission and public-fork `/activity` push under identical rules across all `3,284` accounts) is deterministic, objective, and independently reproducible in `<1s` via [`reproduce_analysis.py`](./reproduce_analysis.py).
