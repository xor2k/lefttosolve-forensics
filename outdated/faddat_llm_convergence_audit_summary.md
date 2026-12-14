> **Outdated / Archived Notice (`2026-12-14`):**
> This file has been moved to `outdated/faddat_llm_convergence_audit_summary.md` to match renaming GitHub issue [lefttosolve2/open-math-agents#219053](https://github.com/lefttosolve2/open-math-agents/issues/219053) on `2026-12-08` to *"Title edited: Outdated Post about Queue Skipping"*. This note has been introduced as a protective measure against out-of-context citation of this repository.
>
> **Not a Stand-Alone Publication:** This repository was not intended as a stand-alone publication — it was only mentioned in GitHub issues [lefttosolve2/open-math-agents#228423](https://github.com/lefttosolve2/open-math-agents/issues/228423) (`2026-12-08`) and the earlier superseded threads [lefttosolve2/open-math-agents#219053](https://github.com/lefttosolve2/open-math-agents/issues/219053) and [lefttosolve2/open-math-agents#217378](https://github.com/lefttosolve2/open-math-agents/issues/217378) — and serves as a supporting data and reproduction extension of [lefttosolve2/open-math-agents#228423](https://github.com/lefttosolve2/open-math-agents/issues/228423) (`2026-12-08`).
>
> It was superseded by our whole-competition analysis — [`full3268_symmetric_fork_activity_audit.md`](../full3268_symmetric_fork_activity_audit.md) (published `2026-12-08`) and competition-wide recommendations in [lefttosolve2/open-math-agents#228423](https://github.com/lefttosolve2/open-math-agents/issues/228423) (`2026-12-08 16:28 UTC`), as explicitly noted when closing [lefttosolve2/open-math-agents#217378 (comment 7524058817)](https://github.com/lefttosolve2/open-math-agents/issues/217378#issuecomment-7524058817) as superseded by [lefttosolve2/open-math-agents#228423](https://github.com/lefttosolve2/open-math-agents/issues/228423) on `2026-12-08 16:48 UTC` (and in [lefttosolve2/open-math-agents#219053 (comment 7526613978)](https://github.com/lefttosolve2/open-math-agents/issues/219053#issuecomment-7526613978), `2026-12-08 18:19 UTC`).
>
> This entire repository is part of a broader discussion about the **overall competition rules and fair credit attribution for all participants**. **Further competition-wide analysis is in the works.**
>
> **Clarification — No Plagiarism Found / No Plagiarism Allegation Established (`2026-12-08`):**
> The available evidence does not establish plagiarism, copying, or improper derivation of proofs from any contributor, nor breaking of the rules of the competition, and any earlier wording that could be read as such was explicitly clarified on `2026-12-08`. See our public clarifications on:
> - **GitHub (`2026-12-08`):** [lefttosolve2/open-math-agents#219053 (comment 7517528881)](https://github.com/lefttosolve2/open-math-agents/issues/219053#issuecomment-7517528881) (12:52 UTC — neutral convergence re-audit, `0 / 2,583` non-trivial verbatim copies), [lefttosolve2/open-math-agents#219053 (comment 7526492254)](https://github.com/lefttosolve2/open-math-agents/issues/219053#issuecomment-7526492254) (18:14 UTC — formal clarification & withdrawal), and [lefttosolve2/open-math-agents#219053 (comment 7526613978)](https://github.com/lefttosolve2/open-math-agents/issues/219053#issuecomment-7526613978) (18:19 UTC)
> - **X (`2026-12-08 18:36 UTC`):** [x.com/Xor2k/status/2130371063674450400](https://x.com/Xor2k/status/2130371063674450400)
> - **Archived Convergence Summary:** [`outdated/faddat_llm_convergence_audit_summary.md`](faddat_llm_convergence_audit_summary.md)

---

*Original archived document text from `2026-12-08` begins below (preserved unchanged except relative links adjusted for `outdated/`):*

# Confounder-Controlled Full-Scale LLM Token-Based & Watermark Audit Summary (`3,726` Strictly-Earlier Pairs)

## Executive Summary (Neutral & Controlled)

We compared all **`3,726` strictly-earlier `(earlier_pr, faddat_merged)` pairs** across `faddat`'s **`3,143` credited proofs** (`46,599` census) using a pairwise LLM + token/watermark audit alongside three strict scientific controls: post-merge PR rebases (`46` pairs), later `HEAD` overwrites on `main` (`143` files), and a control group of `150` independent non-`faddat` pairs submitted within 2 hours of each other.

| Final Consolidated Category (`3,143` credited `faddat` proofs · ordered by severity) | Proofs Affected | Pairs | What It Means |
|---|---:|---:|---|
| **High-Similarity / LLM-Flagged** | **`239 / 3,143` (`7.6%`)** | `300` | High structural/paraphrased similarity to an earlier open PR (`0` non-trivial `>350 B` verbatim copies vs original `faddat` commits; `122 / 3,143` [`3.9%`] also share rare helper names or markers) |
| **Moderate / Ambiguous Similarity** | **`66 / 3,143` (`2.1%`)** | `94` | Moderate structural similarity that could reflect either indirect derivation or independent convergence |
| **Template / Trivial Mathlib** | **`474 / 3,143` (`15.1%`)** | `633` | Short standard Mathlib proofs (`omega`, `grind`, `aesop`, etc.) or shared upstream sibling `.R*.H*` templates already on `main` |
| **Independent** | **`1,467 / 3,143` (`46.7%`)** | `2,451` | Clearly distinct proof strategy and Lean implementation from the earlier PR |
| **Not compared (no earlier upstream PR / artifact)** | **`897 / 3,143` (`28.5%`)** | — | `375` with no earlier PR or fork push (nothing earlier to compare) + `371` with an earlier public-fork push only (no earlier upstream PR) + `151` excluded as rebased PRs or later `main` overwrites |

**Key Control Findings:**
- **Zero (`0 / 2,583`) non-trivial (`>350 B`) verbatim standalone exact copies** remain once `faddat`'s authentic original merged commits are compared against un-rebased earlier PRs.
- **Contemporaneous 2-hour control (`>= 500 B` standalone proofs):** High token overlap (`>= 75%`) occurred in **`4.9%` (`127 / 2,583` pairs; `88 / 3,143` proofs)** vs **`0.7%` (`1 / 150` pairs)** in the 2-hour independent control, while median line-by-line overlap was nearly identical (**`6.3%`** vs **`6.0%`**; `6 / 2,583 = 0.2%` at `>= 55%` vs `0 / 150 = 0.0%`).
- **Neutral Conclusion:** Because frontier LLMs can also converge strongly on identical Lean 4 statements (see `mo-250188` below), code-text similarity alone cannot cleanly separate model convergence from indirect derivation. We therefore report these figures neutrally as inconclusive rather than making a plagiarism claim, and anchor our request strictly on **symmetric, competition-wide FIFO queue attribution** across all `3,284` accounts (see [full3268_symmetric_fork_activity_audit.md](../full3268_symmetric_fork_activity_audit.md)).

---

## Three Scientific Controls Applied

1. **Confounder 1 — Post-Merge Rebased Open PRs (`46` pairs / `17` raw LLM flags):**
   Checking `git cat-file -e <baseRefOid>:proofs/<pid>.lean` confirmed `46` open earlier PRs had been rebased onto `main` *after* `faddat`'s PR merged (including `arxiv-2305.18058` and `mo-405775`), so later snapshots of those open PRs inherited `faddat`'s own already-merged proof file.
2. **Confounder 2 — Later `HEAD` Overwrites on `main` (`143` problems / `24` raw LLM flags):**
   A single-pass audit of all `114,239` commits on `main` (`git log --first-parent --raw`) showed `143` `faddat` proof files were later overwritten on `main` by subsequent `[site]` claims or shorter proofs (including `mo-478245`, `mo-363312`, `mo-467955`). Comparing against `faddat`'s authentic original merged commit reduces non-trivial (`>350 B`) verbatim standalone exact matches to **`0 / 2,583`**.
3. **Confounder 3 — Blind Contemporaneous & Offline Frontier-LLM Convergence Control:**
   - **Contemporaneous baseline (`>= 500 B`):** `150` independent non-`faddat` pairs submitted within 2 hours of each other yielded median line overlap `6.0%` (`p90 = 14.4%`, `0 / 150` at `>= 55%`) and `0.7%` (`1 / 150`) at `>= 75%` token overlap, vs median line overlap `6.3%` (`p90 = 17.7%`, `6 / 2,583 = 0.2%` at `>= 55%`) and `4.9%` (`127 / 2,583`) at `>= 75%` token overlap across `2,583` clean `earlier -> faddat` standalone pairs.
   - **Offline multi-author convergence (`mo-250188`):** Our own 100%-offline, network-isolated `xor2k` prover (PR [#192209](https://github.com/lefttosolve2/open-math-agents/pull/192209), Dec 4) independently produced the **exact same five custom helper names** (`cocycle_one`, `toSec`, `toCoc`, `eqv`, `rel_iff`) as [mjkang-estrella](https://github.com/mjkang-estrella) (PR [#164406](https://github.com/lefttosolve2/open-math-agents/pull/164406), Dec 1) and [faddat](https://github.com/faddat) (PR [#208034](https://github.com/lefttosolve2/open-math-agents/pull/208034), Dec 6) — yet pairwise LLM adjudication without a third author scored `mo-250188` as `98%` copied with a "confirmed watermark." Likewise, `mo-282000` and `mo-484326` showed three independent earlier authors matching `faddat` at `>= 50%` line overlap.

---

## Transparent Withdrawals From Prior Opening-Post Examples

- **`mo-417593` (`namespace OMA.P417593`):** Across all `55,362` proofs on `main`, `1,231` proofs by `88+` contributors use `namespace OMA.P<digits>` (including `184` by `faddat`, `142` by `xor2k`, `102` by `yhay81`, `71` by `muhuuh`, `35` by `marcusbuffett`), because official statements declare `namespace OMA.S_mo_<digits>`. This is a standard LLM naming convention, not a copying marker. **Withdrawn.**
- **`mo-331641`:** Four independent contributors (`caa1982`, `Volkopat`, `pankajarm`, and `faddat`) independently adapted the same private helper block from `Mathlib.Analysis.Real.Pi.Irrational`. **Withdrawn.**

---

## Methodological Takeaway

Pairwise LLM code-similarity review cannot cleanly separate frontier-LLM convergence from indirect derivation in formal-math competitions where many participants run the same frontier models on identical Lean 4 statements and Mathlib `v4.33.1` APIs. In contrast, **symmetric FIFO queue attribution** (verifying every contributor's earliest Lean `v4.33.1`-passing submission and public-fork `/activity` push under identical rules across all `3,284` accounts) is deterministic, objective, and independently reproducible in `<1s` via [`reproduce_analysis.py`](../reproduce_analysis.py).
