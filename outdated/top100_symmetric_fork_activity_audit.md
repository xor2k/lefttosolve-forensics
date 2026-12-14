> **Outdated / Archived Notice (`2026-12-14`):**
> This file has been moved to `outdated/top100_symmetric_fork_activity_audit.md` to match renaming GitHub issue [lefttosolve2/open-math-agents#219053](https://github.com/lefttosolve2/open-math-agents/issues/219053) on `2026-12-08` to *"Title edited: Outdated Post about Queue Skipping"*. This note has been introduced as a protective measure against out-of-context citation of this repository.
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

*Original archived document text from `2026-12-08` begins below:*

# Symmetric Public-Fork `/activity` + Lean `v4.33.1` Audit (Top-100 + 100% of [#164720](https://github.com/lefttosolve2/open-math-agents/issues/164720) Appeal Rivals)

- **Generated:** `2026-12-08T03:31:24Z`
- **Top-20 Lean Results Merged:** `True`
- **Scope:** COMPLETE combined Top-100 union (152 competitors: Raw ∪ M1 ∪ PRs) + 100% of [#164720](https://github.com/lefttosolve2/open-math-agents/issues/164720) appeal rivals (144 competitors) = 235 unique competitors + xor2k (236 total), fully merged with Top-20 Lean v4.33.1 results.
- **Verification Engine:** Official `tools/lint.py` + `tools/check.sh` on Lean `v4.33.1` (`0%` LLM quota; `20,466` combined unique `(pid, blob_sha)` verdicts: `{'LEAN_COMPILE_ERROR': 1827, 'LEAN_ACCEPTED': 18558, 'LEAN_AXIOM_OR_SORRY': 9, 'INFRA_FAULT': 45, 'LEAN_TIMEOUT': 27}`).

## 1. Coverage Summary

| Cohort | Handles | Live Public Forks | Renamed Forks | Unavailable / 404 | Live % | Total `/activity` Events |
|---|---:|---:|---:|---:|---:|---:|
| Top-20 (prior Top-20 phase) | 20 | 20 | 0 | 0 | 100.00% | 82,718 |
| Tier 1: Top-100 Union minus Top-20 | 132 | 130 | 1 | 2 | 98.48% | 147,204 |
| **All Top-100 Union (Raw ∪ M1 ∪ PRs)** | 152 | 150 | 1 | 2 | 98.68% | 229,922 |
| Tier 2: Remaining [#164720](https://github.com/lefttosolve2/open-math-agents/issues/164720) Appeal Rivals | 83 | 82 | 1 | 1 | 98.80% | 13,384 |
| **All 144 [#164720](https://github.com/lefttosolve2/open-math-agents/issues/164720) Appeal Rivals** | 144 | 143 | 1 | 1 | 99.31% | 143,960 |
| **Full Union (235 Competitors)** | 235 | 232 | 2 | 3 | 98.72% | 243,306 |

- **Renamed public forks discovered via GraphQL (2):** `IgorReszczynski/IgorReszczynski-open-math-agents`, `anmolspace/math`.
- **Unavailable / 404 handles (3 of 235):** `['joce', 'Louis454545', 'PrimordialAA']`.
- **[#164720](https://github.com/lefttosolve2/open-math-agents/issues/164720) Appeal Row Coverage:** **2,375 / 2,377 rows (99.92%)** and **111,898 / 111,995 pts (99.91%)** have a live, audited rival public fork.
- **`xor2k` `/activity` events:** `12,715` (total events across all 236 handles: **`256,021`**).

## 2. Per-Player `fork_push -> upstream PR` Gap Anomalies (All 236 Handles)

Across **233** live public forks analyzed (excluding default `main`/`master` branches): **181** players had at least one PR with `>1h` gap, and **47** players had at least one PR with `>1d` gap.

### Top 25 Handles by `>1h` Push-to-PR Delay Count

| Handle | Cohort | Matched PRs | Median | p90 | p99 | Max (h) | `>1h` PRs | `% >1h` | `>1d` PRs |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `marcusbuffett` | `top20_existing` | 7,599 | 336.0s | 12331.6s | 31968.2s | 44.94h | 1,628 | 21.42% | 1 |
| `Interne52105110` | `top20_existing` | 2,148 | 8969.0s | 39290.8s | 123389.9s | 44.11h | 1,205 | 56.10% | 131 |
| `DPS0340` | `top100_new` | 3,618 | 43.0s | 23305.4s | 30629.0s | 9.68h | 1,042 | 28.80% | 0 |
| `ivillar` | `top20_existing` | 2,441 | 9.0s | 20920.0s | 75937.4s | 24.48h | 724 | 29.66% | 1 |
| `caa1982` | `top20_existing` | 2,525 | 10.0s | 9415.0s | 57404.9s | 90.72h | 638 | 25.27% | 2 |
| `DanielZagaynov` | `top20_existing` | 1,343 | 11.0s | 19658.4s | 455937.9s | 127.95h | 487 | 36.26% | 49 |
| `mijuny` | `top100_new` | 708 | 4721.5s | 9029.0s | 15858.6s | 5.93h | 448 | 63.28% | 0 |
| `xor2k` | `xor2k` | 4,006 | 4.0s | 3981.0s | 304072.5s | 101.06h | 417 | 10.41% | 111 |
| `Genbox` | `top20_existing` | 5,064 | 17.0s | 2065.7s | 56005.6s | 51.11h | 266 | 5.25% | 10 |
| `SudharsanAnimations` | `top100_new` | 2,712 | 581.0s | 3578.9s | 4432.9s | 16.55h | 263 | 9.70% | 0 |
| `zarnab222-dev` | `top100_new` | 1,134 | 4.0s | 132039.7s | 175959.2s | 50.60h | 234 | 20.63% | 177 |
| `Volkopat` | `top20_existing` | 1,949 | 3.0s | 9639.2s | 344710.3s | 144.42h | 230 | 11.80% | 147 |
| `rexmhall09` | `top100_new` | 378 | 4422.5s | 39343.0s | 42213.2s | 11.73h | 204 | 53.97% | 0 |
| `asieke` | `top100_new` | 454 | 340.5s | 24103.0s | 32394.9s | 10.89h | 178 | 39.21% | 0 |
| `justusklocke-cloud` | `top100_new` | 547 | 2.0s | 12165.8s | 26035.1s | 8.00h | 158 | 28.88% | 0 |
| `faddat` | `top20_existing` | 6,151 | 33.0s | 332.0s | 23219.5s | 21.48h | 153 | 2.49% | 0 |
| `loopstudioapp` | `top100_new` | 311 | 3449.0s | 23311.0s | 28489.0s | 8.12h | 153 | 49.20% | 0 |
| `joaonevess` | `top100_new` | 1,251 | 4.0s | 45768.0s | 87832.0s | 25.43h | 150 | 11.99% | 57 |
| `connoranderson` | `top100_new` | 584 | 11.0s | 19158.6s | 28999.8s | 9.65h | 144 | 24.66% | 0 |
| `filandra` | `top100_new` | 1,312 | 4.0s | 3718.6s | 15628.1s | 14.35h | 142 | 10.82% | 0 |
| `yhay81` | `top20_existing` | 2,197 | 4.0s | 127.8s | 39626.2s | 13.86h | 123 | 5.60% | 0 |
| `schulzee` | `top100_new` | 284 | 3.0s | 16447.1s | 27049.7s | 29.02h | 118 | 41.55% | 2 |
| `Kay0k1` | `top100_new` | 317 | 18.0s | 49805.0s | 88458.2s | 24.71h | 117 | 36.91% | 15 |
| `bry789123-star` | `top100_new` | 260 | 61.5s | 346127.4s | 437835.9s | 131.87h | 110 | 42.31% | 87 |
| `b-ionut-r` | `top100_new` | 1,318 | 18.0s | 188.4s | 30742.4s | 10.17h | 107 | 8.12% | 0 |

### All 47 Players with Multi-Day (`>1d`) Push-to-PR Gaps (Sorted by `>1d` Count)

| Handle | Cohort | Matched PRs | `>1d` PRs | `>1h` PRs | Median | p90 | Max (h) |
|---|---|---:|---:|---:|---:|---:|---:|
| `zarnab222-dev` | `top100_new` | 1,134 | **177** | 234 | 4.0s | 132039.7s | 50.60h |
| `Volkopat` | `top20_existing` | 1,949 | **147** | 230 | 3.0s | 9639.2s | 144.42h |
| `Interne52105110` | `top20_existing` | 2,148 | **131** | 1,205 | 8969.0s | 39290.8s | 44.11h |
| `xor2k` | `xor2k` | 4,006 | **111** | 417 | 4.0s | 3981.0s | 101.06h |
| `bry789123-star` | `top100_new` | 260 | **87** | 110 | 61.5s | 346127.4s | 131.87h |
| `joaonevess` | `top100_new` | 1,251 | **57** | 150 | 4.0s | 45768.0s | 25.43h |
| `DanielZagaynov` | `top20_existing` | 1,343 | **49** | 487 | 11.0s | 19658.4s | 127.95h |
| `rgoldman73-dev` | `top100_new` | 525 | **49** | 57 | 2.0s | 57117.8s | 58.70h |
| `Dugongue` | `top100_new` | 1,363 | **34** | 72 | 2.0s | 200.8s | 30.96h |
| `julianibarz` | `top100_new` | 870 | **30** | 53 | 3.0s | 40.0s | 142.76h |
| `cdev9` | `top100_new` | 405 | **28** | 82 | 36.0s | 11494.2s | 96.52h |
| `Aryan-Poonacha` | `top100_new` | 1,490 | **16** | 39 | 5.0s | 38.6s | 49.71h |
| `Kay0k1` | `top100_new` | 317 | **15** | 117 | 18.0s | 49805.0s | 24.71h |
| `Aijy0264561` | `top100_new` | 139 | **14** | 21 | 3.0s | 97451.2s | 54.59h |
| `Genbox` | `top20_existing` | 5,064 | **10** | 266 | 17.0s | 2065.7s | 51.11h |
| `idontlikefruit` | `top100_new` | 133 | **10** | 72 | 7163.0s | 42488.4s | 45.50h |
| `sobrien032` | `top20_existing` | 778 | **7** | 94 | 6.0s | 7571.5s | 35.53h |
| `dogaozden` | `top100_new` | 4,584 | **6** | 104 | 4.0s | 13.0s | 105.48h |
| `DataCraftsmanAU` | `top100_new` | 858 | **6** | 15 | 4.0s | 37.3s | 36.45h |
| `apullin` | `top100_new` | 240 | **6** | 54 | 21.0s | 23472.9s | 31.41h |
| `harryxo` | `top100_new` | 930 | **5** | 49 | 12.0s | 432.9s | 56.33h |
| `jarrettbranch` | `top100_new` | 437 | **4** | 8 | 2.0s | 4.4s | 35.32h |
| `Air-crypto` | `top100_new` | 436 | **4** | 43 | 18.0s | 3205.5s | 27.51h |
| `zaileron` | `top100_new` | 128 | **3** | 18 | 61.0s | 29493.6s | 77.27h |
| `rpinho` | `top100_new` | 420 | **3** | 102 | 23.0s | 26291.0s | 36.33h |

## 3. Exact Impact on `xor2k`'s Published [#164720](https://github.com/lefttosolve2/open-math-agents/issues/164720) Appeals (`2,377` Rows)

| Appeal Slice | Total (Pts) | Top-20 Earlier Valid (Pts) | **NEW from Top-21..100 + Rivals (Pts)** | **Combined Earlier Valid (Pts)** | Post-Stmt-Merge Only (Pts) | **Clean Surviving Claims (Pts)** |
|---|---:|---:|---:|---:|---:|---:|
| faddat 264 ([#7489454038](https://github.com/lefttosolve2/open-math-agents/issues/164720#issuecomment-7489454038)) | 264 (12,377) | 111 (5,131) | **+30** (+1,425) | **141** (6,556) | 0 (0) | **123** (5,821) |
| Stage 1 639 ([#7495941294](https://github.com/lefttosolve2/open-math-agents/issues/164720#issuecomment-7495941294)) | 639 (30,179) | 199 (9,413) | **+63** (+3,062) | **262** (12,475) | 13 (627) | **377** (17,704) |
| Stage 2 123 ([#7496026559](https://github.com/lefttosolve2/open-math-agents/issues/164720#issuecomment-7496026559)) | 123 (5,660) | 60 (2,769) | **+10** (+462) | **70** (3,231) | 2 (96) | **53** (2,429) |
| Prior [#164720](https://github.com/lefttosolve2/open-math-agents/issues/164720) / [#216129](https://github.com/lefttosolve2/open-math-agents/issues/216129) Already Appealed (1,351) | 1,351 (63,779) | 284 (13,316) | **+73** (+3,295) | **357** (16,611) | 22 (1,003) | **994** (47,168) |
| **TOTAL (`m5` 2,377)** | **2,377** (111,995) | **654** (30,629) | **+176** (+8,244) | **830** (38,873) | **37** (1,726) | **1,547** (73,122) |

### Incremental New Displacements From Expanding Beyond Top-20 (`+176` Rows / `+8,244` Pts)

- **Top new challengers (earliest valid rival where NO Top-20 rival beat `xor2k`):** `bry789123-star`: 36 (1,683 pts), `Aryan-Poonacha`: 36 (1,648 pts), `harryxo`: 9 (410 pts), `zaileron`: 8 (375 pts), `Andyi955`: 8 (373 pts), `rexmhall09`: 7 (301 pts), `julianibarz`: 7 (348 pts), `vince-gonzalez`: 6 (276 pts), `NOELOO6`: 6 (274 pts), `unbowedgod`: 5 (286 pts), `ember-lab-admin`: 5 (294 pts), `timlantin`: 4 (187 pts), `dogaozden`: 3 (167 pts), `Kay0k1`: 3 (141 pts), `RGerhardt-Pressmind`: 3 (139 pts)
- **Root-cause split of incremental hits:** `{'unfiled_fork_branch_no_pr': 59, 'earlier_pr_existed (CLOSED)': 44, 'delayed_pr_after_xor2k (OPEN)': 37, 'earlier_pr_existed (OPEN)': 25, 'delayed_pr_after_xor2k (CLOSED)': 8, 'delayed_pr_after_xor2k (MERGED)': 3}`

| Problem ID | Pts | Slice | Credited Winner | Earliest New Rival | Tier | Rival Fork Push | `xor2k` Best | Lead | Post-Stmt? | Root Cause |
|---|---:|---|---|---|---|---|---|---:|:---:|---|
| `arxiv-2609.27799` | 60 | `faddat_264` | `faddat` | `HomelessNoodles` | `top100_tier1` | `2026-12-01T12:40:43Z` | `2026-12-01T19:44:19Z` | -7.1h | pre-stmt | `delayed_pr_after_xor2k (CLOSED)` |
| `arxiv-2509.06610` | 60 | `stage1_639` | `kaceymon` | `rexmhall09` | `top100_tier1` | `2026-11-30T09:39:39Z` | `2026-12-01T19:23:00Z` | -1.41d | pre-stmt | `earlier_pr_existed (CLOSED)` |
| `arxiv-2509.08190` | 60 | `stage1_639` | `max-otc` | `dogaozden` | `top100_tier1` | `2026-11-30T03:59:16Z` | `2026-12-02T17:22:22Z` | -2.56d | pre-stmt | `earlier_pr_existed (OPEN)` |
| `arxiv-2604.15189` | 60 | `stage1_639` | `kaceymon` | `unbowedgod` | `top100_tier1` | `2026-11-30T04:56:13Z` | `2026-12-02T20:39:15Z` | -2.65d | pre-stmt | `earlier_pr_existed (OPEN)` |
| `arxiv-2606.02921` | 60 | `stage1_639` | `Briggs599` | `ember-lab-admin` | `top100_tier1` | `2026-11-30T09:38:57Z` | `2026-12-01T19:26:51Z` | -1.41d | pre-stmt | `earlier_pr_existed (CLOSED)` |
| `arxiv-2606.26802` | 60 | `stage1_639` | `kaceymon` | `ember-lab-admin` | `top100_tier1` | `2026-11-30T09:40:48Z` | `2026-12-01T19:27:07Z` | -1.41d | pre-stmt | `earlier_pr_existed (CLOSED)` |
| `arxiv-2608.30571` | 60 | `stage1_639` | `muhuuh` | `dogaozden` | `top100_tier1` | `2026-11-30T04:22:06Z` | `2026-12-02T16:50:50Z` | -2.52d | pre-stmt | `earlier_pr_existed (OPEN)` |
| `arxiv-2610.12169` | 60 | `stage1_639` | `Interne52105110` | `rexmhall09` | `top100_tier1` | `2026-11-30T09:42:47Z` | `2026-12-01T19:27:56Z` | -1.41d | pre-stmt | `earlier_pr_existed (CLOSED)` |
| `arxiv-2402.10657` | 59 | `faddat_264` | `faddat` | `ember-lab-admin` | `top100_tier1` | `2026-11-30T09:40:22Z` | `2026-12-01T19:16:27Z` | -1.40d | pre-stmt | `earlier_pr_existed (CLOSED)` |
| `arxiv-2302.14588` | 59 | `stage1_639` | `kaceymon` | `ember-lab-admin` | `top100_tier1` | `2026-11-30T09:40:06Z` | `2026-12-01T19:13:08Z` | -1.40d | pre-stmt | `earlier_pr_existed (CLOSED)` |
| `arxiv-2101.00482` | 57 | `faddat_264` | `faddat` | `julianibarz` | `top100_tier1` | `2026-11-30T09:24:52Z` | `2026-12-01T19:06:15Z` | -1.40d | pre-stmt | `earlier_pr_existed (CLOSED)` |
| `arxiv-2112.01268` | 57 | `stage1_639` | `kaceymon` | `unbowedgod` | `top100_tier1` | `2026-11-30T04:56:41Z` | `2026-12-02T20:47:41Z` | -2.66d | pre-stmt | `earlier_pr_existed (OPEN)` |
| `arxiv-2112.11170` | 57 | `stage1_639` | `kaceymon` | `julianibarz` | `top100_tier1` | `2026-11-30T10:19:56Z` | `2026-12-01T19:07:38Z` | -1.37d | pre-stmt | `earlier_pr_existed (CLOSED)` |
| `arxiv-2201.06543` | 57 | `stage1_639` | `faddat` | `unbowedgod` | `top100_tier1` | `2026-11-30T04:49:35Z` | `2026-12-02T20:20:25Z` | -2.65d | pre-stmt | `earlier_pr_existed (OPEN)` |
| `arxiv-1904.01188` | 56 | `faddat_264` | `faddat` | `ember-lab-admin` | `top100_tier1` | `2026-11-30T09:36:54Z` | `2026-12-01T19:05:24Z` | -1.39d | pre-stmt | `earlier_pr_existed (CLOSED)` |
| `arxiv-1803.08918` | 56 | `stage1_639` | `faddat` | `unbowedgod` | `top100_tier1` | `2026-11-30T04:59:35Z` | `2026-12-02T20:53:47Z` | -2.66d | pre-stmt | `earlier_pr_existed (OPEN)` |
| `arxiv-1902.07301` | 56 | `stage1_639` | `DanielZagaynov` | `unbowedgod` | `top100_tier1` | `2026-11-30T04:56:32Z` | `2026-12-02T20:44:21Z` | -2.66d | pre-stmt | `earlier_pr_existed (OPEN)` |
| `arxiv-1804.05047` | 56 | `stage2_123` | `faddat` | `HomelessNoodles` | `top100_tier1` | `2026-12-01T12:28:31Z` | `2026-12-04T09:10:03Z` | -2.86d | pre-stmt | `earlier_pr_existed (OPEN)` |
| `mo-392589` | 50 | `prior_1351` | `faddat` | `bry789123-star` | `tier2_appeal_only` | `2026-12-01T16:01:15Z` | `2026-12-04T23:01:27Z` | -3.29d | pre-stmt | `delayed_pr_after_xor2k (OPEN)` |
| `mo-41837` | 50 | `prior_1351` | `DanielZagaynov` | `my-other-github-account` | `top100_tier1` | `2026-11-30T13:11:18Z` | `2026-12-04T13:28:42Z` | -4.01d | pre-stmt | `earlier_pr_existed (CLOSED)` |
| `mo-311050` | 48 | `faddat_264` | `faddat` | `bry789123-star` | `tier2_appeal_only` | `2026-12-01T15:46:30Z` | `2026-12-04T22:57:09Z` | -3.30d | pre-stmt | `delayed_pr_after_xor2k (OPEN)` |
| `mo-412327` | 48 | `faddat_264` | `faddat` | `bry789123-star` | `tier2_appeal_only` | `2026-12-01T16:07:46Z` | `2026-12-04T22:20:13Z` | -3.26d | pre-stmt | `delayed_pr_after_xor2k (OPEN)` |
| `mo-426750` | 48 | `faddat_264` | `faddat` | `my-other-github-account` | `top100_tier1` | `2026-11-30T12:16:40Z` | `2026-12-01T17:37:20Z` | -1.22d | pre-stmt | `earlier_pr_existed (CLOSED)` |
| `mo-66279` | 48 | `faddat_264` | `faddat` | `bry789123-star` | `tier2_appeal_only` | `2026-12-01T16:17:36Z` | `2026-12-04T22:20:24Z` | -3.25d | pre-stmt | `delayed_pr_after_xor2k (OPEN)` |
| `mo-207384` | 48 | `prior_1351` | `Kay0k1` | `julianibarz` | `top100_tier1` | `2026-11-30T22:19:18Z` | `2026-12-01T00:52:26Z` | -2.6h | YES | `unfiled_fork_branch_no_pr` |
| `mo-211323` | 48 | `prior_1351` | `Kay0k1` | `Kay0k1` | `top100_tier1` | `2026-12-01T03:13:51Z` | `2026-12-01T05:52:46Z` | -2.6h | YES | `delayed_pr_after_xor2k (CLOSED)` |
| `mo-279575` | 48 | `prior_1351` | `faddat` | `bry789123-star` | `tier2_appeal_only` | `2026-12-01T15:34:18Z` | `2026-12-04T22:57:27Z` | -3.31d | pre-stmt | `delayed_pr_after_xor2k (OPEN)` |
| `mo-291783` | 48 | `prior_1351` | `CydeWeys` | `Aryan-Poonacha` | `top100_tier1` | `2026-11-29T17:37:05Z` | `2026-12-01T01:44:55Z` | -1.34d | pre-stmt | `unfiled_fork_branch_no_pr` |
| `mo-309667` | 48 | `prior_1351` | `Aryan-Poonacha` | `Aryan-Poonacha` | `top100_tier1` | `2026-11-29T14:43:02Z` | `2026-11-30T14:24:42Z` | -23.7h | pre-stmt | `unfiled_fork_branch_no_pr` |
| `mo-332554` | 48 | `prior_1351` | `zzzfu411` | `zzzfu411` | `tier2_appeal_only` | `2026-12-01T04:14:05Z` | `2026-12-01T05:52:46Z` | -1.6h | YES | `delayed_pr_after_xor2k (CLOSED)` |
| `mo-36184` | 48 | `prior_1351` | `Aryan-Poonacha` | `Aryan-Poonacha` | `top100_tier1` | `2026-11-29T16:17:05Z` | `2026-11-30T17:47:09Z` | -1.06d | pre-stmt | `unfiled_fork_branch_no_pr` |
| `mo-72189` | 48 | `prior_1351` | `Kay0k1` | `Kay0k1` | `top100_tier1` | `2026-11-30T23:27:03Z` | `2026-12-01T05:52:46Z` | -6.4h | YES | `delayed_pr_after_xor2k (CLOSED)` |
| `mo-136499` | 48 | `stage1_639` | `archittyagi06` | `timlantin` | `top100_tier1` | `2026-11-30T08:52:51Z` | `2026-12-01T06:44:09Z` | -21.9h | pre-stmt | `earlier_pr_existed (CLOSED)` |
| `mo-234405` | 48 | `stage1_639` | `PhantasticUniverse` | `zaileron` | `tier2_appeal_only` | `2026-11-30T06:49:52Z` | `2026-12-01T01:40:43Z` | -18.8h | pre-stmt | `earlier_pr_existed (CLOSED)` |
| `mo-312158` | 48 | `stage1_639` | `Andyi955` | `Andyi955` | `top100_tier1` | `2026-11-30T04:12:24Z` | `2026-12-02T18:37:32Z` | -2.60d | pre-stmt | `earlier_pr_existed (OPEN)` |
| `mo-50572` | 48 | `stage1_639` | `kent234535` | `harryxo` | `top100_tier1` | `2026-11-30T09:30:52Z` | `2026-12-04T13:37:07Z` | -4.17d | pre-stmt | `earlier_pr_existed (CLOSED)` |
| `mo-78157` | 48 | `stage1_639` | `BillyBlaz` | `Aryan-Poonacha` | `top100_tier1` | `2026-11-30T15:47:10Z` | `2026-11-30T15:47:12Z` | -2s | YES | `unfiled_fork_branch_no_pr` |
| `mo-101602` | 48 | `stage2_123` | `JJYYY-JJY` | `JJYYY-JJY` | `tier2_appeal_only` | `2026-12-05T13:47:51Z` | `2026-12-05T19:36:27Z` | -5.8h | YES | `delayed_pr_after_xor2k (MERGED)` |
| `mo-351421` | 48 | `stage2_123` | `DanielZagaynov` | `bry789123-star` | `tier2_appeal_only` | `2026-12-01T15:57:20Z` | `2026-12-04T22:59:55Z` | -3.29d | pre-stmt | `delayed_pr_after_xor2k (OPEN)` |
| `mo-451884` | 48 | `stage2_123` | `DanielZagaynov` | `bry789123-star` | `tier2_appeal_only` | `2026-12-01T16:11:32Z` | `2026-12-04T22:18:28Z` | -3.25d | pre-stmt | `delayed_pr_after_xor2k (OPEN)` |

## 4. Competition-Wide Symmetric M1–M4 Standings (46,599 Census Solves, All 236 Audited Handles)

| Model | Flipped Problems | Flipped Pts | By Winner Tier (Rows) | By Winner Tier (Pts) |
|---|---:|---:|---|---|
| **Sym-M1** | 8,139 | 323,463 | `{'xor2k': 1067, 'top100_tier1': 3624, 'top20': 3286, 'tier2_appeal_only': 162}` | `{'xor2k': 49269.0, 'top100_tier1': 118572.0, 'top20': 149218.0, 'tier2_appeal_only': 6404.0}` |
| **Sym-M2** | 8,190 | 325,787 | `{'xor2k': 1066, 'top100_tier1': 3630, 'top20': 3331, 'tier2_appeal_only': 163}` | `{'xor2k': 49214.0, 'top100_tier1': 118851.0, 'top20': 151274.0, 'tier2_appeal_only': 6448.0}` |
| **Sym-M3** | 3,279 | 97,385 | `{'xor2k': 313, 'top20': 1236, 'top100_tier1': 1570, 'tier2_appeal_only': 160}` | `{'xor2k': 12684.0, 'top20': 54131.0, 'top100_tier1': 23925.0, 'tier2_appeal_only': 6645.0}` |
| **Sym-M4** | 8,279 | 330,127 | `{'top20': 3267, 'xor2k': 1241, 'top100_tier1': 3613, 'tier2_appeal_only': 158}` | `{'top20': 148144.0, 'xor2k': 57435.0, 'top100_tier1': 118293.0, 'tier2_appeal_only': 6255.0}` |

### Top 30 Combined Leaderboard (Ranked by Symmetric M1)

| Sym-M1 Rk | Handle | Tier | Raw (Rk) | Base M1 (Rk) | **Sym-M1 (Δ vs M1)** | Sym-M2 (Rk) | Sym-M3 Date B (Rk) | Sym-M4 (Rk) |
|---:|---|---|---:|---:|---:|---:|---:|---:|
| **#1** | `marcusbuffett` | `top20` | 83,937 (#2) | 86,588 (#2) | **136,966** (+50,378) | 136,966 (#1) | 85,060 (#1) | 136,966 (#1) |
| **#2** | `xor2k` | `xor2k` | 55,036 (#3) | 72,051 (#3) | **112,176** (+40,125) | 110,076 (#2) | 82,595 (#2) | 103,232 (#2) |
| **#3** | `caa1982` | `top20` | 29,663 (#9) | 30,663 (#10) | **53,140** (+22,477) | 53,140 (#3) | 29,054 (#11) | 53,140 (#3) |
| **#4** | `Genbox` | `top20` | 49,935 (#5) | 49,938 (#5) | **50,662** (+724) | 50,662 (#5) | 50,950 (#5) | 50,662 (#4) |
| **#5** | `AndrewG179` | `top20` | 50,146 (#4) | 53,862 (#4) | **49,136** (-4,726) | 52,617 (#4) | 59,944 (#4) | 49,368 (#5) |
| **#6** | `ivillar` | `top20` | 38,372 (#7) | 38,238 (#7) | **48,977** (+10,739) | 48,977 (#6) | 40,767 (#8) | 48,977 (#6) |
| **#7** | `jleguina` | `top20` | 44,574 (#6) | 44,539 (#6) | **41,866** (-2,673) | 41,866 (#7) | 44,263 (#6) | 41,866 (#7) |
| **#8** | `Volkopat` | `top20` | 28,135 (#11) | 29,980 (#11) | **28,924** (-1,056) | 28,924 (#8) | 30,350 (#10) | 28,924 (#9) |
| **#9** | `yhay81` | `top20` | 18,524 (#16) | 13,989 (#17) | **27,286** (+13,297) | 27,102 (#9) | 16,643 (#15) | 27,333 (#10) |
| **#10** | `CydeWeys` | `top20` | 27,672 (#12) | 28,283 (#12) | **25,981** (-2,302) | 26,123 (#10) | 27,979 (#12) | 26,075 (#11) |
| **#11** | `max-otc` | `top20` | 19,834 (#15) | 20,648 (#14) | **23,855** (+3,207) | 23,763 (#11) | 19,202 (#14) | 34,280 (#8) |
| **#12** | `Aryan-Poonacha` | `top100_tier1` | 12,652 (#21) | 12,791 (#20) | **21,232** (+8,441) | 21,140 (#12) | 13,360 (#19) | 21,232 (#12) |
| **#13** | `connoranderson` | `top100_tier1` | 10,219 (#25) | 10,202 (#26) | **20,771** (+10,569) | 20,771 (#13) | 10,076 (#25) | 20,771 (#13) |
| **#14** | `pankajarm` | `top20` | 22,172 (#13) | 87,691 (#1) | **20,641** (-67,050) | 19,888 (#14) | 37,917 (#9) | 20,742 (#14) |
| **#15** | `ceejcake` | `top20` | 16,374 (#17) | 16,548 (#15) | **17,950** (+1,402) | 17,950 (#15) | 16,374 (#16) | 17,950 (#15) |
| **#16** | `zarnab222-dev` | `top100_tier1` | 8,897 (#31) | 11,141 (#21) | **15,767** (+4,626) | 15,767 (#16) | 10,848 (#23) | 15,767 (#16) |
| **#17** | `agchua` | `top20` | 15,264 (#18) | 15,264 (#16) | **15,079** (-185) | 15,079 (#17) | 15,264 (#17) | 15,079 (#17) |
| **#18** | `DanielZagaynov` | `top20` | 36,544 (#8) | 10,697 (#23) | **15,048** (+4,351) | 15,048 (#18) | 12,488 (#21) | 15,048 (#18) |
| **#19** | `Salofe` | `top100_tier1` | 10,859 (#22) | 10,676 (#24) | **14,067** (+3,391) | 14,067 (#19) | 9,985 (#26) | 14,067 (#19) |
| **#20** | `vince-gonzalez` | `top100_tier1` | 3,330 (#60) | 3,501 (#61) | **14,065** (+10,564) | 14,065 (#20) | 3,301 (#64) | 14,065 (#20) |
| **#21** | `sobrien032` | `top20` | 13,754 (#20) | 13,552 (#18) | **13,753** (+201) | 13,753 (#21) | 13,658 (#18) | 13,843 (#21) |
| **#22** | `dogaozden` | `top100_tier1` | 15,160 (#19) | 12,870 (#19) | **13,617** (+747) | 13,617 (#22) | 12,502 (#20) | 13,617 (#22) |
| **#23** | `harryxo` | `top100_tier1` | 5,311 (#41) | 6,345 (#35) | **12,498** (+6,153) | 12,453 (#23) | 5,849 (#42) | 12,498 (#23) |
| **#24** | `Solfanbtc` | `top100_tier1` | 10,834 (#23) | 10,737 (#22) | **11,390** (+653) | 11,390 (#24) | 10,900 (#22) | 11,390 (#24) |
| **#25** | `julianibarz` | `top100_tier1` | 9,277 (#28) | 9,922 (#27) | **10,626** (+704) | 10,626 (#25) | 9,913 (#27) | 10,850 (#25) |
| **#26** | `alireza-karimi` | `top100_tier1` | 10,462 (#24) | 10,324 (#25) | **10,015** (-309) | 10,062 (#26) | 10,195 (#24) | 10,015 (#26) |
| **#27** | `justusklocke-cloud` | `top100_tier1` | 9,070 (#30) | 8,845 (#29) | **9,414** (+569) | 9,414 (#27) | 9,599 (#28) | 9,414 (#27) |
| **#28** | `rexmhall09` | `top100_tier1` | 9,267 (#29) | 9,058 (#28) | **9,381** (+323) | 9,381 (#28) | 8,852 (#29) | 9,381 (#28) |
| **#29** | `SulkBash` | `top100_tier1` | 8,059 (#32) | 8,657 (#30) | **8,948** (+291) | 8,948 (#29) | 7,860 (#30) | 8,948 (#29) |
| **#30** | `joaonevess` | `top100_tier1` | 3,906 (#57) | 3,710 (#59) | **8,673** (+4,963) | 8,578 (#30) | 4,007 (#57) | 8,437 (#30) |

### Top 15 Biggest Gainers From Top-21..100 + Tier-2 Expansion (Under Sym-M1)

| Handle | Tier | Base M1 (Rk) | Sym-M1 (Rk) | Δ Sym-M1 | Sym-M3 Date B (Δ vs M3) |
|---|---|---:|---:|---:|---:|
| `connoranderson` | `top100_tier1` | 10,202 (#26) | **20,771** (#13) | **+10,569** | 10,076 (-126) |
| `vince-gonzalez` | `top100_tier1` | 3,501 (#61) | **14,065** (#20) | **+10,564** | 3,301 (-10) |
| `Aryan-Poonacha` | `top100_tier1` | 12,791 (#20) | **21,232** (#12) | **+8,441** | 13,360 (+524) |
| `unbowedgod` | `top100_tier1` | 736 (#193) | **7,415** (#32) | **+6,679** | 688 (-48) |
| `harryxo` | `top100_tier1` | 6,345 (#35) | **12,498** (#23) | **+6,153** | 5,849 (-133) |
| `vivanpoddar` | `top100_tier1` | 1,393 (#131) | **6,766** (#35) | **+5,373** | 2,301 (+908) |
| `joaonevess` | `top100_tier1` | 3,710 (#59) | **8,673** (#30) | **+4,963** | 4,007 (+63) |
| `zarnab222-dev` | `top100_tier1` | 11,141 (#21) | **15,767** (#16) | **+4,626** | 10,848 (-275) |
| `timlantin` | `top100_tier1` | 3,338 (#63) | **6,918** (#34) | **+3,580** | 3,525 (+216) |
| `Salofe` | `top100_tier1` | 10,676 (#24) | **14,067** (#19) | **+3,391** | 9,985 (-611) |
| `bry789123-star` | `tier2_appeal_only` | 481 (#250) | **3,369** (#67) | **+2,888** | 244 (-353) |
| `ember-lab-admin` | `top100_tier1` | 2,426 (#86) | **4,598** (#47) | **+2,172** | 2,395 (0) |
| `KoaOkano` | `top100_tier1` | 6,248 (#36) | **7,954** (#31) | **+1,706** | 6,356 (+108) |
| `cole-dexter` | `top100_tier1` | 2,288 (#90) | **3,650** (#60) | **+1,362** | 2,126 (+168) |
| `Dugongue` | `top100_tier1` | 1,397 (#130) | **2,743** (#80) | **+1,346** | 1,336 (+76) |
