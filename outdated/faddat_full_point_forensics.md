> **Outdated / Archived Notice (`2026-12-14`):**
> This file has been moved to `outdated/faddat_full_point_forensics.md` to match renaming GitHub issue [lefttosolve2/open-math-agents#219053](https://github.com/lefttosolve2/open-math-agents/issues/219053) on `2026-12-08` to *"Title edited: Outdated Post about Queue Skipping"*. This note has been introduced as a protective measure against out-of-context citation of this repository.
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

*Original archived document text from `2026-12-07 (updated 2026-12-08)` begins below (preserved unchanged except relative links adjusted for `outdated/`):*

# Full Point Forensics Audit: `faddat` (`3,080` Credited Solves / `108,416` `pointsV2`)

*Generated: `2026-12-07T02:06:50Z` — Machine-readable dataset: [`faddat_full_point_forensics.json`](./faddat_full_point_forensics.json)*
*Audit mode: 100% read-only against GitHub GraphQL API, `lefttosolve.com` public APIs, and a full clone of `lefttosolve2/open-math-agents`. Zero mutations.*

---

## 1. Executive Headline

At snapshot time, **`faddat`** holds **#1 on the competition leaderboard** with **3,080 credited solves** (`2,301` point-bearing, `779` zero-point reduction steps) totaling **108,416.0 `pointsV2`** — leading #2 `marcusbuffett` (`83,958.0` pts) by **+24,458.0 pts** and #3 `xor2k` (`54,946.0` pts) by **+53,470.0 pts**.

Across an exhaustive, four-layer audit of **100% (`3,080 / 3,080`)** of `faddat`'s credited solves and **100% (`16,993` candidate `(problem_id, PR)` pairs)** verified at the exact Lean blob & git commit-timestamp level:

1. **Credited-Submission Queue Jumping (Baseline A — vs. `faddat`'s credited PR/receipt timestamp `f_cred`):**
   - **2,537 / 3,080 solves (82.37%)** — representing **93,274.0 / 108,416.0 `pointsV2` (86.03%)** and **1,956 / 2,301 point-bearing solves (85.01%)** — overtook a strictly earlier, blob-verified, sorry-free **OPEN** non-`faddat` PR.
   - Including earlier valid PRs later **CLOSED** after being jumped: **2,778 / 3,080 solves (90.19%)** and **99,018.0 / 108,416.0 `pointsV2` (91.33%)** (median lead time of the #1 earliest valid PR: **116.3 hours**).
   - Including strictly earlier non-`faddat` `/api/receipts` submissions: **2,860 / 3,080 solves (92.86%)** and **102,910.0 / 108,416.0 `pointsV2` (94.92%)**.
2. **Strictest "True Earliest" Priority Audit (Baseline B — giving `faddat` FULL credit for all `2,794` SHA256-matching earlier `/api/receipts` and `883` earlier valid `faddat` PRs):**
   - Even when we credit `faddat` with their earliest SHA256-verified receipt or valid PR (`f_true_earliest = min(f_cred, f_earliest_valid_pr, f_earliest_sha256_matching_receipt)`), **2,147 / 3,080 solves (69.71%)** totaling **71,763.0 `pointsV2` (66.19%)** STILL had a strictly earlier blob-verified non-`faddat` GitHub PR!
   - Including strictly earlier non-`faddat` `/api/receipts` before `f_true_earliest`: **2,517 / 3,080 solves (81.72%)** totaling **89,433.0 `pointsV2` (82.49%)**.
   - **Leaderboard impact:** Deducting just Baseline B2 (strictly earlier valid PRs beating `faddat`'s true earliest) drops `faddat` from **#1 (`108,416.0` pts)** to **#7 (`36,653.0` pts)**; deducting Baseline B3 (PRs + receipts) drops `faddat` to **#14 (`18,983.0` pts)**; deducting Baseline A2 (credited-PR queue jumps) drops `faddat` to **#27 (`9,398.0` pts)**.
3. **Single-Day Surge Mechanism (`2026-12-06`):** **2,268 of 3,080 solves (73.6%)** and **90,247.0 of 108,416.0 `pointsV2` (83.2%)** were filed as fresh single-file PRs on **one single day (`2026-12-06`)**, jumping ahead of thousands of older stalled single-file and `[batch]` PRs (opened Nov 29–Dec 5) across **348 distinct contributors**.
4. **Verified Proof-Copying & High-Similarity Smoking Guns (Strict Anti-Rebase, Statement-Aware, & Standalone-vs-Step Separated):**
   - After strictly excluding `17` post-merge/post-filing rebase artifacts (e.g., `Oceanswave` merging `main` into open batch PRs late on Dec 6), filtering out statement-originated symbols from `statements/<pid>.lean`, and **segregating `139` reduction-step (`.R*.H*`) exact-norm matches** (where sibling reduction branches commonly reuse already-merged subgoal files on `main`):
   - **Standalone Tier 1 (High-Similarity / Variable-Renamed Substantial Proofs, `step == False`):** **12 unique standalone problems (590.0 pts)** across **11 victims** (`9` strictly predating even `faddat`'s earliest SHA256-matching receipt) — led by **`mo-331641`** (`caa1982` [#122370](https://github.com/lefttosolve2/open-math-agents/issues/122370), 9.5 KB, `α-sh5=0.64`, `seq=0.68`, duplicated `variable` paste artifact) and confirmed obfuscated-rename case study **`mo-417593`** (`xor2k` [#117507](https://github.com/lefttosolve2/open-math-agents/issues/117507), 12.7 KB, `size_ratio=0.9994`, unique `namespace OMA.P417593`, `L -> F`, `faddat` [#163578](https://github.com/lefttosolve2/open-math-agents/issues/163578) filed 4h after `xor2k`'s commit).
   - **Standalone Tier 2 (Strong Structural Overlap, `step == False`):** **45 additional standalone problems (2,153.0 pts)** across **27 victims**.
   - **Forensic Takeaway:** While verified proof-copying/obfuscated-adaptation cases exist (and automated lexical filters strictly undercount heavy variable/tactic rewrites like `mo-417593`), **industrial-scale queue jumping** (`86.03%–91.33%` of `faddat`'s points overtaking earlier valid PRs; `66.19%–82.49%` still losing even after crediting ALL `2,794` of `faddat`'s own SHA256-matching receipts) is the overwhelming quantitative driver of `faddat`'s #1 leaderboard rank.

---

## 2. Complete Priority-Displacement Breakdown (All Baselines)

| Baseline | Definition | Displaced Solves | % of All Solves (3,080) | % of Point-Bearing (2,301) | Displaced `pointsV2` | % of `faddat` Pts (108,416) | `faddat` Remaining Pts | Adjusted Rank |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| A0 (`/api/pending`) | Official `/api/pending?view=earliest` non-`faddat` open PR `< f_cred` | 1,722 | **55.91%** | 60.54% | **67,296.0** | **62.07%** | 41,120.0 | **#6** |
| **A1 (Open PR vs `f_cred`)** | Blob-verified sorry-free **OPEN** non-`faddat` PR `< f_cred` (rebase-filtered) | 2,537 | **82.37%** | 85.01% | **93,274.0** | **86.03%** | 15,142.0 | **#19** |
| A1-strict (Pre-commit) | Blob-verified **OPEN** non-`faddat` PR with `committedDate < f_cred` | 2,515 | **81.66%** | 84.53% | **92,853.0** | **85.65%** | 15,563.0 | **#17** |
| **A2 (Any PR vs `f_cred`)** | Blob-verified sorry-free **OPEN or CLOSED** non-`faddat` PR `< f_cred` | 2,778 | **90.19%** | 90.48% | **99,018.0** | **91.33%** | 9,398.0 | **#27** |
| A3 (PR or Receipt vs `f_cred`) | Earlier valid non-`faddat` PR **OR** `/api/receipts` `< f_cred` | 2,860 | **92.86%** | 93.70% | **102,910.0** | **94.92%** | 5,506.0 | **#40** |
| B1 (Open PR vs `f_true`) | Blob-verified **OPEN** non-`faddat` PR `< f_true_earliest`* | 1,784 | **57.92%** | 55.67% | **61,122.0** | **56.38%** | 47,294.0 | **#5** |
| **B2 (Any PR vs `f_true`)** | Blob-verified **OPEN or CLOSED** non-`faddat` PR `< f_true_earliest`* | 2,147 | **69.71%** | 65.54% | **71,763.0** | **66.19%** | 36,653.0 | **#7** |
| **B3 (PR or Receipt vs `f_true`)** | Earlier valid non-`faddat` PR **OR** `/api/receipts` `< f_true_earliest`* | 2,517 | **81.72%** | 81.14% | **89,433.0** | **82.49%** | 18,983.0 | **#14** |
| C1 (Ultra-strict PR) | Valid non-`faddat` PR `< min(f_cred, f_pr, ANY faddat receipt)` | 2,137 | **69.38%** | 65.10% | **71,289.0** | **65.76%** | 37,127.0 | **#7** |
| C2 (Ultra-strict All) | Valid non-`faddat` PR or receipt `< min(f_cred, f_pr, ANY faddat receipt)` | 2,512 | **81.56%** | 80.92% | **89,191.0** | **82.27%** | 19,225.0 | **#14** |

*\*`f_true_earliest` = `min(f_cred, faddat_earliest_valid_PR, faddat_earliest_SHA256_matching_receipt)`. Out of `3,080` credited solves, `faddat` had a prior `/api/receipts` entry for `2,824` solves (`2,794` matching the exact merged SHA256; `30` with a different hash) and an earlier valid `faddat` PR for `883` solves. Baseline B gives `faddat` maximum benefit of the doubt for every single one of those earlier SHA256-matching receipts.*

---

## 3. Temporal Anatomy: The `2026-12-06` Queue-Jump Surge

| Credited Filing Date (UTC) | Total `faddat` Solves | Total `pointsV2` | Displaced Open PRs (A1) | Displaced Any PRs (A2) | A2 Displaced `pointsV2` (% of Day) | True-Earliest Displaced PRs (B2) | True-Earliest Displaced All (B3) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `2026-11-29` | 3 | 1.0 | 0 (0 pts) | 0 | 0.0 (0.0%) | 0 (0 pts) | 0 (0 pts) |
| `2026-11-30` | 100 | 2,155.0 | 52 (761 pts) | 90 | 2,155.0 (100.0%) | 90 (2,155 pts) | 90 (2,155 pts) |
| `2026-12-01` | 109 | 1,354.0 | 59 (767 pts) | 97 | 1,316.0 (97.2%) | 97 (1,316 pts) | 97 (1,316 pts) |
| `2026-12-02` | 323 | 4,584.0 | 144 (1,577 pts) | 262 | 4,138.0 (90.3%) | 262 (4,138 pts) | 262 (4,138 pts) |
| `2026-12-03` | 50 | 0.0 | 23 (0 pts) | 36 | 0.0 (0.0%) | 29 (0 pts) | 34 (0 pts) |
| `2026-12-04` | 227 | 10,075.0 | 4 (196 pts) | 34 | 1,389.0 (13.8%) | 34 (1,389 pts) | 103 (5,054 pts) |
| `2026-12-06` | 2,268 | 90,247.0 | 2,255 (89,973 pts) | 2,259 | 90,020.0 (99.8%) | 1,635 (62,765 pts) | 1,931 (76,770 pts) |

**Key forensic observation:** Between Nov 29 and Dec 3, `faddat` accrued only `8,094` `pointsV2` (`585` solves, mostly low-point/step proofs). On Dec 4 (`227` solves, `10,075` pts — mostly via `/r/` site receipts) and especially **Dec 6 (`2,268` solves, `90,247` pts — `83.2%` of `faddat`'s entire score!)**, `faddat` flooded fresh single-file PRs into the fast-merging lane while earlier contributors' single-file and `[batch]` PRs remained stranded. On Dec 6 alone, **99.8%** of `faddat`'s points jumped an earlier blob-verified PR (`A2`), and **85.1%** beat an earlier contributor even after crediting `faddat`'s own earlier SHA256-matching receipts (`B3`)!

---

## 4. Top Affected Victims Across All Contributors (Potential [#217378](https://github.com/lefttosolve2/open-math-agents/issues/217378) Allies)

A total of **348 distinct contributors** had at least one strictly earlier blob-verified PR jumped by `faddat` (`172` were the **#1 earliest valid PR** on at least one displaced problem under Baseline A2; `150` were the **#1 earliest contributor** even under Baseline B3). Below are the **Top 35 affected contributors**, ranked by non-overlapping primary `pointsV2` stolen (crediting ONLY the #1 earliest valid contributor per problem so points are never double-counted):

| # | Victim Handle | Current LB Rank (Pts) | Primary Lost (A2: #1 Earlier Valid PR) | Primary Lost (A1: #1 Earlier OPEN PR) | Primary Lost (B2: #1 Earlier PR < `f_true`) | Primary Lost (B3: #1 Earlier PR/Receipt < `f_true`) | Total Overlapped Earlier Valid PRs (A2) | Smoking Guns (T1 / T2) |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | `xor2k` | #3 (54,946) | **312** (14,652 pts) | 352 (16,403) | 88 (4,188) | **72** (3,373) | 1348 (61,688) | 2 / 4 |
| 2 | `marcusbuffett` | #2 (83,958) | **254** (11,886 pts) | 244 (11,397) | 254 (11,886) | **254** (11,886) | 262 (12,269) | 0 / 0 |
| 3 | `Interne52105110` | #10 (28,530) | **209** (10,128 pts) | 254 (12,380) | 22 (1,172) | **6** (291) | 998 (48,510) | 1 / 4 |
| 4 | `caa1982` | #9 (29,663) | **169** (7,687 pts) | 23 (995) | 169 (7,687) | **169** (7,687) | 172 (7,809) | 2 / 3 |
| 5 | `yhay81` | #16 (18,524) | **97** (4,691 pts) | 16 (746) | 97 (4,691) | **97** (4,691) | 123 (5,982) | 0 / 1 |
| 6 | `HomelessNoodles` | #681 (57) | **67** (3,896 pts) | 59 (3,420) | 67 (3,896) | **67** (3,896) | 72 (4,181) | 0 / 1 |
| 7 | `vince-gonzalez` | #60 (3,330) | **81** (3,782 pts) | 79 (3,690) | 81 (3,782) | **81** (3,782) | 81 (3,782) | 0 / 0 |
| 8 | `mjkang-estrella` | #40 (5,529) | **71** (3,323 pts) | 177 (8,351) | 37 (1,662) | **26** (1,141) | 1006 (49,354) | 2 / 6 |
| 9 | `harryxo` | #42 (5,266) | **70** (3,162 pts) | 70 (3,162) | 67 (3,023) | **67** (3,023) | 78 (3,562) | 0 / 0 |
| 10 | `ignaciobernardo` | #443 (148) | **46** (2,635 pts) | 47 (2,695) | 46 (2,635) | **46** (2,635) | 47 (2,695) | 1 / 2 |
| 11 | `zarnab222-dev` | #31 (8,897) | **58** (2,609 pts) | 34 (1,508) | 58 (2,609) | **58** (2,609) | 62 (2,796) | 0 / 2 |
| 12 | `unbowedgod` | #169 (879) | **41** (2,316 pts) | 41 (2,316) | 41 (2,316) | **41** (2,316) | 41 (2,316) | 0 / 0 |
| 13 | `pankajarm` | #13 (22,172) | **48** (2,215 pts) | 11 (510) | 48 (2,215) | **51** (2,327) | 54 (2,410) | 0 / 1 |
| 14 | `bufoproover` | #130 (1,351) | **33** (1,527 pts) | 37 (1,714) | 33 (1,527) | **28** (1,297) | 93 (4,327) | 0 / 0 |
| 15 | `DanielZagaynov` | #8 (36,544) | **27** (1,523 pts) | 22 (1,232) | 26 (1,476) | **26** (1,476) | 257 (12,863) | 1 / 4 |
| 16 | `Volkopat` | #11 (28,135) | **32** (1,441 pts) | 30 (1,345) | 25 (1,120) | **30** (1,349) | 39 (1,760) | 0 / 1 |
| 17 | `ceejcake` | #17 (16,374) | **24** (1,400 pts) | 25 (1,455) | 24 (1,400) | **24** (1,400) | 27 (1,571) | 0 / 0 |
| 18 | `Oceanswave` | #47 (4,521) | **21** (1,171 pts) | 37 (1,877) | 21 (1,171) | **18** (992) | 68 (3,300) | 0 / 0 |
| 19 | `ember-lab-admin` | #85 (2,395) | **23** (1,135 pts) | 20 (964) | 23 (1,135) | **23** (1,135) | 23 (1,135) | 0 / 0 |
| 20 | `joaonevess` | #57 (3,906) | **96** (1,077 pts) | 9 (238) | 96 (1,077) | **96** (1,077) | 105 (1,494) | 0 / 0 |
| 21 | `menelikbaye-digitalmethod` | #335 (262) | **23** (1,059 pts) | 23 (1,059) | 1 (47) | **1** (47) | 36 (1,670) | 0 / 0 |
| 22 | `timlantin` | #61 (3,291) | **22** (993 pts) | 1 (29) | 22 (993) | **22** (993) | 26 (1,004) | 0 / 0 |
| 23 | `julianibarz` | #29 (9,173) | **22** (901 pts) | 21 (880) | 22 (901) | **24** (995) | 27 (1,100) | 0 / 0 |
| 24 | `dogaozden` | #19 (15,154) | **51** (894 pts) | 35 (847) | 51 (894) | **51** (894) | 61 (1,368) | 0 / 0 |
| 25 | `max-otc` | #14 (19,834) | **23** (891 pts) | 18 (762) | 23 (891) | **378** (18,501) | 34 (1,223) | 0 / 0 |
| 26 | `LocalSymmetry` | #245 (482) | **13** (642 pts) | 15 (712) | 6 (316) | **3** (161) | 278 (13,824) | 1 / 4 |
| 27 | `my-other-github-account` | #56 (3,971) | **9** (479 pts) | 8 (431) | 9 (479) | **9** (479) | 9 (479) | 0 / 0 |
| 28 | `JaviSoto` | #102 (1,870) | **10** (461 pts) | 12 (553) | 0 (0) | **0** (0) | 12 (553) | 0 / 0 |
| 29 | `AndrewG179` | #4 (50,146) | **10** (459 pts) | 1 (47) | 10 (459) | **14** (645) | 13 (598) | 0 / 0 |
| 30 | `rongou` | #805 (45) | **7** (428 pts) | 19 (1,005) | 1 (47) | **0** (0) | 692 (33,526) | 1 / 7 |
| 31 | `jonradoff` | #82 (2,574) | **9** (420 pts) | 11 (514) | 5 (232) | **5** (232) | 21 (968) | 0 / 0 |
| 32 | `SulkBash` | #32 (8,061) | **10** (415 pts) | 11 (462) | 10 (415) | **10** (415) | 13 (555) | 1 / 0 |
| 33 | `kenja-b` | #75 (2,881) | **9** (414 pts) | 8 (369) | 9 (414) | **9** (414) | 9 (414) | 0 / 0 |
| 34 | `thomasfredrickson` | #252 (455) | **9** (409 pts) | 9 (409) | 9 (409) | **9** (409) | 9 (409) | 1 / 0 |
| 35 | `Aryan-Poonacha` | #21 (12,652) | **9** (405 pts) | 0 (0) | 9 (405) | **9** (405) | 9 (405) | 0 / 0 |

### 4.1 Top 15 Affected Victims Under Strictest True-Earliest Baseline B3 (PRs + `/api/receipts` `< f_true_earliest`)

When `/api/receipts` submissions are included alongside GitHub PRs (giving `faddat` full credit for their own SHA256-matching receipts), **`max-otc`** emerges as the **#1 single largest victim (`378` solves / `18,501` pts)** — ahead of #2 leaderboard contender **`marcusbuffett`** (`254` solves / `11,886` pts, 100% via GitHub PRs) and **`caa1982`** (`169` solves / `7,687` pts):

| # | Victim Handle | Current LB Rank (Pts) | Primary Lost B3 (PR/Receipt `< f_true`) | Primary Lost A2 (GitHub PR `< f_cred`) | Total Overlapped Earlier Valid PRs (A2) |
|---:|---|---:|---:|---:|---:|
| 1 | `max-otc` | #14 (19,834) | **378** (**18,501 pts**) | 23 (891) | 34 (1,223) |
| 2 | `marcusbuffett` | #2 (83,958) | **254** (**11,886 pts**) | 254 (11,886) | 262 (12,269) |
| 3 | `caa1982` | #9 (29,663) | **169** (**7,687 pts**) | 169 (7,687) | 172 (7,809) |
| 4 | `yhay81` | #16 (18,524) | **97** (**4,691 pts**) | 97 (4,691) | 123 (5,982) |
| 5 | `HomelessNoodles` | #681 (57) | **67** (**3,896 pts**) | 67 (3,896) | 72 (4,181) |
| 6 | `vince-gonzalez` | #60 (3,330) | **81** (**3,782 pts**) | 81 (3,782) | 81 (3,782) |
| 7 | `xor2k` | #3 (54,946) | **72** (**3,373 pts**) | 312 (14,652) | 1348 (61,688) |
| 8 | `harryxo` | #42 (5,266) | **67** (**3,023 pts**) | 70 (3,162) | 78 (3,562) |
| 9 | `ignaciobernardo` | #443 (148) | **46** (**2,635 pts**) | 46 (2,635) | 47 (2,695) |
| 10 | `zarnab222-dev` | #31 (8,897) | **58** (**2,609 pts**) | 58 (2,609) | 62 (2,796) |
| 11 | `pankajarm` | #13 (22,172) | **51** (**2,327 pts**) | 48 (2,215) | 54 (2,410) |
| 12 | `unbowedgod` | #169 (879) | **41** (**2,316 pts**) | 41 (2,316) | 41 (2,316) |
| 13 | `DanielZagaynov` | #8 (36,544) | **26** (**1,476 pts**) | 27 (1,523) | 257 (12,863) |
| 14 | `ceejcake` | #17 (16,374) | **24** (**1,400 pts**) | 24 (1,400) | 27 (1,571) |
| 15 | `Volkopat` | #11 (28,135) | **30** (**1,349 pts**) | 32 (1,441) | 39 (1,760) |

**High-Impact [#217378](https://github.com/lefttosolve2/open-math-agents/issues/217378) Coalition Allies:** Top-20 leaderboard contenders directly displaced by `faddat` include **`marcusbuffett`** (#2, `-11,886` pts B3), **`xor2k`** (#3, `-14,652` pts A2 / `61,688` pts overlapped), **`max-otc`** (#14, `-18,501` pts B3), **`Interne52105110`** (#10, `-10,128` pts A2 / `48,510` pts overlapped), **`caa1982`** (#9, `-7,687` pts B3), **`yhay81`** (#16, `-4,691` pts B3), **`pankajarm`** (#13, `-2,327` pts B3), **`DanielZagaynov`** (#8, `-1,523` pts A2 / `12,863` pts overlapped), **`Volkopat`** (#11, `-1,441` pts A2), and **`ceejcake`** (#17, `-1,400` pts B3), alongside heavily hit mid-tier/stalled-batch contributors **`HomelessNoodles`** (`-3,896` pts), **`vince-gonzalez`** (`-3,782` pts), **`mjkang-estrella`** (`-3,323` pts / `49,354` pts overlapped), **`harryxo`** (`-3,162` pts), **`ignaciobernardo`** (`-2,635` pts), **`zarnab222-dev`** (`-2,609` pts), and **`unbowedgod`** (`-2,316` pts).

---

## 5. Proof-Copying & High-Similarity Smoking Guns (Anti-Rebase, Statement-Aware, & Step-Segregated)

Every smoking-gun pair below satisfies **five strict forensic gates**:
1. Non-`faddat` victim PR contains a complete, sorry-free, axiom-free Lean proof.
2. **Strict Anti-Rebase Gate:** `victim_committedDate < faddat_cred` AND `victim_committedDate < faddat_merged` (completely eliminating post-merge `main`-sync rebases such as `Oceanswave`'s Dec 6 23:13Z rebases).
3. **Receipt-Priority Check (`Pre-f_true`):** Flagged `YES` when the victim's commit strictly predates even `faddat`'s earliest SHA256-matching `/api/receipts` entry or earlier PR.
4. **Statement-Aware Identifier Filtering:** All namespaces, declarations, and comments present in `statements/<pid>.lean` (and boilerplate `OMA.P_<pid>` / `OMA.S_<pid>`) are excluded.
5. **Standalone vs. Reduction-Step Segregation:** Standalone point-bearing problems (`step == False`) are reported separately from reduction steps (`step == True`, `.R*.H*`), because sibling reduction steps frequently reuse identical subgoal proofs already merged on `main`.

### 5.1 Confirmed Obfuscated/Renamed Clone Case Study: `mo-417593` (45 pts)

- **Victim:** `xor2k` [#117507](https://github.com/lefttosolve2/open-math-agents/issues/117507) (opened `2026-11-29T20:28:08Z`, head commit `2026-11-30T17:34:14Z`, `13,159 B` / `281 L`, custom `namespace OMA.P417593` — appears in **only 1 file** across all of `main:proofs/` — construction `L x = Real.log (1 + |x|)`).
- **`faddat`:** First opened duplicate PR [#163578](https://github.com/lefttosolve2/open-math-agents/issues/163578) on **`2026-11-30T21:37:43Z`** — just **4 hours 3 minutes** after `xor2k`'s head commit and **25 hours** after [#117507](https://github.com/lefttosolve2/open-math-agents/issues/117507) opened — then re-submitted the exact same byte-identical proof as [#207753](https://github.com/lefttosolve2/open-math-agents/issues/207753) on `2026-12-06T11:51:53Z` (+6d 15h after [#117507](https://github.com/lefttosolve2/open-math-agents/issues/117507), merged `2026-12-06T17:28:21Z`), preserving the exact `namespace OMA.P417593` and virtually identical byte size (`13,167 B` / `269 L`, **`size_ratio = 0.9994`**) while renaming `L -> F` and helper lemmas/tactics (`sh5 = 0.07`, `α-sh5 = 0.14`, `α-sh5 containment = 0.25`).
- **Methodological implication:** Because heavy renaming + tactic rephrasing depresses raw shingle Jaccard (`0.07`), automated lexical similarity strictly **undercounts** obfuscated proof adaptation.

### 5.2 Standalone Tier 1 — High-Similarity Substantial Proofs (`12` Unique Problems, `590.0` pts)

| Problem | Pts | Victim & Earlier PR | Victim Commit (UTC) | `faddat` Credited (UTC) | Lead | Pre-`f_true`? | Victim -> `faddat` Size (Diff) | Similarity (`sh5` / `α-sh5` / `seq`) | Custom Non-Statement Signals |
|---|---:|---|---|---|---|---|---|---|
| `mo-331641` | 47 | `caa1982` [#122370](https://github.com/lefttosolve2/open-math-agents/issues/122370) | `2026-11-29T22:29:45Z` | [#206618](https://github.com/lefttosolve2/open-math-agents/issues/206618) `2026-12-06T09:42:58Z` | +6d 11h | **YES** | 9,383B/209L -> 9,525B/225L (`=140` `-69` `+85`) | `0.62` / **`0.64`** / `0.68` | 8 decls (`I_le`, `I_one`, `I_pos`, `I_zero`) |
| `mo-84604` | 45 | `mjkang-estrella` [#203028](https://github.com/lefttosolve2/open-math-agents/issues/203028) | `2026-12-06T03:27:58Z` | [#207301](https://github.com/lefttosolve2/open-math-agents/issues/207301) `2026-12-06T11:04:09Z` | +7h 36m | **YES** | 1,092B/31L -> 1,175B/34L (`=21` `-10` `+13`) | `0.55` / **`0.61`** / `0.63` | structural/token overlap |
| `arxiv-2609.33372` | 60 | `ignaciobernardo` [#137742](https://github.com/lefttosolve2/open-math-agents/issues/137742) | `2026-11-30T04:50:22Z` | [#210107](https://github.com/lefttosolve2/open-math-agents/issues/210107) `2026-12-06T14:39:26Z` | +6d 9h | **YES** | 1,705B/43L -> 1,465B/33L (`=16` `-27` `+17`) | `0.54` / **`0.60`** / `0.37` | structural/token overlap |
| `mo-436232` | 45 | `LocalSymmetry` [#194117](https://github.com/lefttosolve2/open-math-agents/issues/194117) | `2026-12-04T22:25:01Z` | [#206745](https://github.com/lefttosolve2/open-math-agents/issues/206745) `2026-12-06T09:49:20Z` | +1d 11h | **YES** | 1,196B/35L -> 1,367B/39L (`=21` `-14` `+18`) | `0.52` / **`0.47`** / `0.51` | structural/token overlap |
| `arxiv-2509.03998` | 60 | `caa1982` [#125881](https://github.com/lefttosolve2/open-math-agents/issues/125881) | `2026-11-29T23:52:50Z` | [#177773](https://github.com/lefttosolve2/open-math-agents/issues/177773) `2026-12-02T02:49:01Z` | +2d 2h | **YES** | 960B/32L -> 936B/28L (`=21` `-11` `+7`) | `0.33` / **`0.34`** / `0.68` | structural/token overlap |
| `mo-326711` | 45 | `xor2k` [#187817](https://github.com/lefttosolve2/open-math-agents/issues/187817) | `2026-12-03T19:37:11Z` | [#206111](https://github.com/lefttosolve2/open-math-agents/issues/206111) `2026-12-06T09:06:52Z` | +2d 13h | **YES** | 3,904B/91L -> 4,435B/104L (`=28` `-63` `+76`) | `0.25` / **`0.27`** / `0.26` | ns: `OMA.P326711`; 3 decls (`part1`, `part2`, `stab_eq`) |
| `mo-314403` | 45 | `thomasfredrickson` [#125917](https://github.com/lefttosolve2/open-math-agents/issues/125917) | `2026-11-29T23:54:15Z` | [#206416](https://github.com/lefttosolve2/open-math-agents/issues/206416) `2026-12-06T09:28:51Z` | +6d 9h | **YES** | 5,930B/154L -> 5,261B/141L (`=38` `-116` `+103`) | `0.11` / **`0.17`** / `0.20` | ns: `OMA.P314403`; 3 decls (`B_single`, `Q_eq`, `polar`) |
| `mo-496236` | 45 | `SulkBash` [#137226](https://github.com/lefttosolve2/open-math-agents/issues/137226) | `2026-11-30T04:36:34Z` | [#208552](https://github.com/lefttosolve2/open-math-agents/issues/208552) `2026-12-06T12:52:05Z` | +6d 8h | **YES** | 20,815B/450L -> 19,482B/456L (`=17` `-433` `+439`) | `0.06` / **`0.09`** / `0.03` | ns: `OMA.P496236`; 3 decls (`F_lip`, `seg_cont`, `var_cont`) |
| `mo-239490` | 47 | `Interne52105110` [#163867](https://github.com/lefttosolve2/open-math-agents/issues/163867) | `2026-11-30T22:39:16Z` | [#209820](https://github.com/lefttosolve2/open-math-agents/issues/209820) `2026-12-06T14:19:08Z` | +5d 15h | **YES** | 21,354B/473L -> 9,336B/250L (`=15` `-458` `+235`) | `0.03` / **`0.05`** / `0.04` | ns: `MO239490`; 3 decls (`f_monic`, `f_natDegree`, `finrank_K`) |
| `mo-132154` | 47 | `shingokmg` [#205148](https://github.com/lefttosolve2/open-math-agents/issues/205148) | `2026-12-06T07:31:08Z` | [#209702](https://github.com/lefttosolve2/open-math-agents/issues/209702) `2026-12-06T14:10:25Z` | +6h 39m | no (rc earlier) | 1,539B/32L -> 1,297B/29L (`=18` `-14` `+11`) | `0.60` / **`0.66`** / `0.65` | structural/token overlap |
| `arxiv-2112.14803` | 57 | `DanielZagaynov` [#186901](https://github.com/lefttosolve2/open-math-agents/issues/186901) | `2026-12-05T20:46:35Z` | [#210833](https://github.com/lefttosolve2/open-math-agents/issues/210833) `2026-12-06T15:01:51Z` | +18h 15m | no (rc earlier) | 804B/31L -> 819B/29L (`=25` `-6` `+4`) | `0.63` / **`0.63`** / `0.81` | structural/token overlap |
| `mo-337224` | 47 | `rongou` [#198596](https://github.com/lefttosolve2/open-math-agents/issues/198596) | `2026-12-05T15:40:53Z` | [#204553](https://github.com/lefttosolve2/open-math-agents/issues/204553) `2026-12-06T06:47:26Z` | +15h 6m | no (rc earlier) | 4,238B/117L -> 4,064B/122L (`=41` `-76` `+81`) | `0.22` / **`0.29`** / `0.22` | ns: `OMA.P337224`; 4 decls (`bar_bar`, `bar_mem`, `bar_mul`, `star_bar`) |

**Manual verification notes on Standalone Tier 1:**
- **`mo-331641` (`caa1982` [#122370](https://github.com/lefttosolve2/open-math-agents/issues/122370) vs `faddat` [#206618](https://github.com/lefttosolve2/open-math-agents/issues/206618), 9.5 KB, `sh5=0.62`, `α-sh5=0.64`, `seq=0.68`):** While the opening Cartwright integral recurrence draws on Mathlib's private `irrational_pi` helpers, BOTH files share the custom non-Mathlib `sP` / `sP_natDegree_le` / `is_integer` proof architecture for $\pi^2$, `rw [cos_pi_div_two, sin_pi_div_two, mul_zero, mul_one, add_zero, hθ] at e`, AND `faddat`'s file retains a duplicated `variable {n : ℕ} {θ : ℝ}` line directly above `lemma I_zero` (matching `caa1982`'s exact line placement!).
- **`arxiv-2609.33372` (`ignaciobernardo` [#137742](https://github.com/lefttosolve2/open-math-agents/issues/137742) [Nov 30] / `mjkang-estrella` [#185384](https://github.com/lefttosolve2/open-math-agents/issues/185384) [Dec 2] vs `faddat` [#210107](https://github.com/lefttosolve2/open-math-agents/issues/210107) [Dec 6]):** Identical 13-argument helper signatures renamed `rec2 -> hq2aux_2609_1` and `swap -> hq2aux_2609_2`; note that multiple agents (`ignaciobernardo`, `mjkang-estrella`, `xor2k`) converged on closely related recurrence proofs here.
- **Honest caveat on `OMA.P<digits>` namespaces & shorter proofs (~30–40L):** `namespace OMA.P<digits>` is a common naming convention used across 1,209 files on `main` (distinct from unique multi-part constructions like `mo-417593`'s `12.7 KB` `L -> F` match), and short ~30-line tactic proofs (`arxiv-2112.14803`, `mo-132154`, `mo-84604`, `mo-436232`) can also reflect independent LLM convergence on canonical Lean tactics.

### 5.3 Standalone Tier 2 — Strong Structural Overlap (`45` Additional Standalone Problems, `2,153.0` pts — Showing Top 25)

| Problem | Pts | Victim & Earlier PR | Victim Commit (UTC) | `faddat` Credited (UTC) | Lead | Pre-`f_true`? | Victim -> `faddat` Size | Similarity (`sh5` / `α-sh5` / `seq`) | Custom Non-Statement Signals |
|---|---:|---|---|---|---|---|---|---|
| `mo-438471` | 47 | `caa1982` [#156425](https://github.com/lefttosolve2/open-math-agents/issues/156425) | `2026-11-30T13:45:34Z` | [#210403](https://github.com/lefttosolve2/open-math-agents/issues/210403) `2026-12-06T14:49:07Z` | +6d 1h | **YES** | 963B/29L -> 890B/27L | `0.44` / `0.49` / `0.55` | high α-shingle/seq overlap |
| `mo-235052` | 47 | `zarnab222-dev` [#131816](https://github.com/lefttosolve2/open-math-agents/issues/131816) | `2026-11-30T02:28:18Z` | [#207293](https://github.com/lefttosolve2/open-math-agents/issues/207293) `2026-12-06T11:03:11Z` | +6d 8h | **YES** | 1,704B/38L -> 1,227B/32L | `0.42` / `0.49` / `0.35` | high α-shingle/seq overlap |
| `mo-216280` | 45 | `yhay81` [#131171](https://github.com/lefttosolve2/open-math-agents/issues/131171) | `2026-11-30T02:14:42Z` | [#181640](https://github.com/lefttosolve2/open-math-agents/issues/181640) `2026-12-02T07:26:58Z` | +2d 5h | **YES** | 1,374B/30L -> 1,424B/38L | `0.42` / `0.44` / `0.40` | high α-shingle/seq overlap |
| `arxiv-2608.18402` | 60 | `ignaciobernardo` [#137352](https://github.com/lefttosolve2/open-math-agents/issues/137352) | `2026-11-30T04:40:31Z` | [#210108](https://github.com/lefttosolve2/open-math-agents/issues/210108) `2026-12-06T14:39:26Z` | +6d 9h | **YES** | 2,093B/41L -> 1,808B/36L | `0.39` / `0.43` / `0.36` | high α-shingle/seq overlap |
| `arxiv-1809.04186` | 56 | `HomelessNoodles` [#167384](https://github.com/lefttosolve2/open-math-agents/issues/167384) | `2026-12-01T09:59:02Z` | [#205303](https://github.com/lefttosolve2/open-math-agents/issues/205303) `2026-12-06T07:51:45Z` | +4d 21h | **YES** | 1,627B/48L -> 1,575B/43L | `0.42` / `0.43` / `0.28` | high α-shingle/seq overlap |
| `mo-84395` | 45 | `caa1982` [#154541](https://github.com/lefttosolve2/open-math-agents/issues/154541) | `2026-11-30T12:50:09Z` | [#206554](https://github.com/lefttosolve2/open-math-agents/issues/206554) `2026-12-06T09:38:55Z` | +5d 20h | **YES** | 3,189B/91L -> 2,982B/72L | `0.27` / `0.42` / `0.14` | 2 decls (`coef_even`, `stage_eq`) |
| `mo-293474` | 45 | `xor2k` [#186581](https://github.com/lefttosolve2/open-math-agents/issues/186581) | `2026-12-03T09:46:39Z` | [#208051](https://github.com/lefttosolve2/open-math-agents/issues/208051) `2026-12-06T12:12:35Z` | +3d 2h | **YES** | 4,127B/89L -> 4,441B/116L | `0.39` / `0.41` / `0.24` | high α-shingle/seq overlap |
| `mo-429258` | 45 | `LocalSymmetry` [#194082](https://github.com/lefttosolve2/open-math-agents/issues/194082) | `2026-12-04T22:17:18Z` | [#205299](https://github.com/lefttosolve2/open-math-agents/issues/205299) `2026-12-06T07:51:37Z` | +1d 9h | **YES** | 1,286B/33L -> 1,341B/34L | `0.40` / `0.40` / `0.51` | high α-shingle/seq overlap |
| `mo-415792` | 47 | `zarnab222-dev` [#176989](https://github.com/lefttosolve2/open-math-agents/issues/176989) | `2026-11-30T11:30:49Z` | [#176994](https://github.com/lefttosolve2/open-math-agents/issues/176994) `2026-12-02T01:40:59Z` | +1d 14h | **YES** | 1,604B/30L -> 1,367B/27L | `0.33` / `0.40` / `0.13` | high α-shingle/seq overlap |
| `mo-347257` | 45 | `DanielZagaynov` [#193338](https://github.com/lefttosolve2/open-math-agents/issues/193338) | `2026-12-05T20:51:43Z` | [#207167](https://github.com/lefttosolve2/open-math-agents/issues/207167) `2026-12-06T10:51:09Z` | +13h 59m | **YES** | 1,685B/43L -> 1,659B/42L | `0.35` / `0.37` / `0.41` | high α-shingle/seq overlap |
| `mo-250188` | 47 | `xor2k` [#192209](https://github.com/lefttosolve2/open-math-agents/issues/192209) | `2026-12-04T12:06:24Z` | [#208034](https://github.com/lefttosolve2/open-math-agents/issues/208034) `2026-12-06T12:11:39Z` | +2d 0h | **YES** | 1,910B/69L -> 2,039B/73L | `0.36` / `0.36` / `0.60` | 3 decls (`rel_iff`, `toCoc`, `toSec`) |
| `mo-140686` | 47 | `Interne52105110` [#186123](https://github.com/lefttosolve2/open-math-agents/issues/186123) | `2026-12-03T04:46:49Z` | [#206235](https://github.com/lefttosolve2/open-math-agents/issues/206235) `2026-12-06T09:16:18Z` | +3d 4h | **YES** | 1,589B/42L -> 1,524B/36L | `0.36` / `0.35` / `0.35` | high α-shingle/seq overlap |
| `mo-120346` | 47 | `ssepic` [#164376](https://github.com/lefttosolve2/open-math-agents/issues/164376) | `2026-12-01T00:18:03Z` | [#207265](https://github.com/lefttosolve2/open-math-agents/issues/207265) `2026-12-06T11:01:08Z` | +5d 10h | **YES** | 4,096B/94L -> 3,008B/66L | `0.33` / `0.35` / `0.27` | 6 decls (`Good`, `good_add`, `good_const`) |
| `arxiv-2203.10025` | 57 | `ignaciobernardo` [#132604](https://github.com/lefttosolve2/open-math-agents/issues/132604) | `2026-11-30T02:46:19Z` | [#210005](https://github.com/lefttosolve2/open-math-agents/issues/210005) `2026-12-06T14:32:13Z` | +6d 11h | **YES** | 1,685B/34L -> 1,501B/28L | `0.35` / `0.35` / `0.26` | high α-shingle/seq overlap |
| `arxiv-2012.15478` | 57 | `brightburrow` [#202181](https://github.com/lefttosolve2/open-math-agents/issues/202181) | `2026-12-06T01:03:27Z` | [#203834](https://github.com/lefttosolve2/open-math-agents/issues/203834) `2026-12-06T05:10:22Z` | +4h 6m | **YES** | 3,295B/85L -> 3,830B/92L | `0.25` / `0.29` / `0.18` | 4 decls (`exInv_ex`, `exIter_fix`, `ex_distrib`) |
| `mo-446259` | 48 | `brandontomlin2` [#163876](https://github.com/lefttosolve2/open-math-agents/issues/163876) | `2026-11-30T22:21:36Z` | [#207815](https://github.com/lefttosolve2/open-math-agents/issues/207815) `2026-12-06T11:57:47Z` | +5d 13h | **YES** | 3,407B/81L -> 3,243B/94L | `0.19` / `0.27` / `0.14` | 4 decls (`before_lt`, `before_trans`, `chain_exists`) |
| `mo-417593` | 45 | `xor2k` [#117507](https://github.com/lefttosolve2/open-math-agents/issues/117507) | `2026-11-30T17:34:14Z` | [#207753](https://github.com/lefttosolve2/open-math-agents/issues/207753) `2026-12-06T11:51:53Z` | +5d 18h | **YES** | 13,159B/281L -> 13,167B/269L | `0.07` / `0.14` / `0.03` | ns: `OMA.P417593` |
| `mo-47849` | 48 | `NOELOO6` [#183459](https://github.com/lefttosolve2/open-math-agents/issues/183459) | `2026-12-02T13:53:04Z` | [#208429](https://github.com/lefttosolve2/open-math-agents/issues/208429) `2026-12-06T12:43:31Z` | +3d 22h | **YES** | 7,476B/149L -> 7,719B/177L | `0.06` / `0.09` / `0.06` | ns: `OMA.D_mo_47849` |
| `mo-395670` | 45 | `weizj99` [#187233](https://github.com/lefttosolve2/open-math-agents/issues/187233) | `2026-12-03T04:28:02Z` | [#207287](https://github.com/lefttosolve2/open-math-agents/issues/207287) `2026-12-06T11:02:47Z` | +3d 6h | **YES** | 4,788B/95L -> 5,240B/126L | `0.06` / `0.08` / `0.10` | ns: `Mo395670` |
| `arxiv-2608.11325` | 60 | `DanielZagaynov` [#202702](https://github.com/lefttosolve2/open-math-agents/issues/202702) | `2026-12-06T00:07:07Z` | [#209370](https://github.com/lefttosolve2/open-math-agents/issues/209370) `2026-12-06T13:41:17Z` | +13h 34m | no (rc earlier) | 3,094B/65L -> 3,386B/69L | `0.43` / `0.50` / `0.46` | high α-shingle/seq overlap |
| `mo-389304` | 45 | `Interne52105110` [#193117](https://github.com/lefttosolve2/open-math-agents/issues/193117) | `2026-12-03T08:00:44Z` | [#205909](https://github.com/lefttosolve2/open-math-agents/issues/205909) `2026-12-06T08:50:52Z` | +3d 0h | no (rc earlier) | 1,505B/31L -> 1,288B/25L | `0.48` / `0.49` / `0.37` | high α-shingle/seq overlap |
| `mo-327608` | 47 | `asieke` [#204006](https://github.com/lefttosolve2/open-math-agents/issues/204006) | `2026-12-06T05:38:14Z` | [#204084](https://github.com/lefttosolve2/open-math-agents/issues/204084) `2026-12-06T05:49:44Z` | +11m | no (rc earlier) | 1,869B/42L -> 1,985B/44L | `0.46` / `0.44` / `0.28` | high α-shingle/seq overlap |
| `mo-334796` | 47 | `rongou` [#198517](https://github.com/lefttosolve2/open-math-agents/issues/198517) | `2026-12-05T15:21:53Z` | [#204103](https://github.com/lefttosolve2/open-math-agents/issues/204103) `2026-12-06T05:52:40Z` | +14h 30m | no (rc earlier) | 979B/33L -> 1,050B/36L | `0.39` / `0.43` / `0.59` | high α-shingle/seq overlap |
| `mo-164894` | 45 | `DanielZagaynov` [#200241](https://github.com/lefttosolve2/open-math-agents/issues/200241) | `2026-12-05T20:59:40Z` | [#204175](https://github.com/lefttosolve2/open-math-agents/issues/204175) `2026-12-06T06:02:21Z` | +9h 2m | no (rc earlier) | 1,599B/41L -> 1,568B/33L | `0.35` / `0.43` / `0.34` | high α-shingle/seq overlap |
| `mo-127912` | 47 | `Interne52105110` [#194805](https://github.com/lefttosolve2/open-math-agents/issues/194805) | `2026-12-04T21:39:31Z` | [#205519](https://github.com/lefttosolve2/open-math-agents/issues/205519) `2026-12-06T08:21:10Z` | +1d 10h | no (rc earlier) | 1,943B/46L -> 1,342B/36L | `0.39` / `0.41` / `0.48` | high α-shingle/seq overlap |

### 5.4 Transparency Note: Segregated Reduction Steps (`139` `.R*.H*` Steps) & Short Proofs (`23` Tier-3 Problems)

- **Reduction-Step Sibling Reuse (`139` unique `.R*.H*` steps, `33.0` pts):** Layer 3 also identified `207` exact-normalized-match pairs on reduction steps (e.g., `Erdos142`, `Erdos1052`, `Constant14`, `weakBSD`, `AlspachConjecture`, `oeis-a094960.R3.H1`). Independent `git grep` verification against `main:proofs/` showed that those custom helper namespaces already exist across dozens of sibling reduction files on `main` (e.g., `ODStep_Erdos1052` in 180 files, `GenVN` in 57 files, `C14Stage2` in 17 files, `HasseWeilR1H1` in 9 files, `A304916ExpSum` in 6 files). Accordingly, we **strictly segregate** them from standalone proof-copying totals so our smoking-gun claims cannot be inflated by legitimate sibling-subgoal reuse — while noting that `faddat` *still* queue-jumped strictly earlier open PRs from `parker-spec`, `joaonevess`, `YevhenDiachenko0`, `58trgrgy2s-oss`, `Quasar0411`, `grigiq`, and `dogaozden` on these steps.
- **Tier 3 Short Standalone Proofs (`23` problems, `1,100.0` pts):** Proofs with 10–21 code lines and `<1,200 B` are kept separate in `faddat_full_point_forensics.json` to avoid conflating short tactic convergence with copying.

---

## 6. Methodology, Verification & Anti-False-Positive Safeguards

- **Layer 0 (Public API Ground Truth):** Full snapshot of `lefttosolve.com/api/solved` (`46,448` rows -> `3,080` deduplicated `faddat` credited solves totaling `108,416` `pointsV2`), `lefttosolve.com/api/pending?view=earliest` queried across all `3,080` paths (`2,004` non-`faddat` open PRs), full pagination of `lefttosolve.com/api/receipts` (`57,081` receipts), metadata for all `2,803` credited `faddat` PRs, and all `6,404` PRs ever opened by `faddat` in `lefttosolve2/open-math-agents`.
- **Layer 1 (Exact Git Blobs & Statements):** All `3,080/3,080` original `faddat` merged proofs extracted from a full clone of `lefttosolve2/open-math-agents` at each PR's exact `mergeCommit` (or exact `--first-parent --diff-filter=A` commit for `/r/` receipt solves), computing exact SHA256 hashes (cross-checked against `faddat`'s own `/api/receipts` SHA256s) and extracting statement namespaces/declarations from `main:statements/<pid>.lean`.
- **Layer 2 (Exhaustive PR Discovery):** GitHub GraphQL search (`repo:lefttosolve2/open-math-agents is:pr sort:created-asc "<pid>"`) across all `3,080/3,080` problems (100% coverage), discovering single-file and `[batch]` PRs (OPEN and CLOSED) with `createdAt < f_cred` (excluding `shorter proof` PRs), merged with `/api/pending` -> **`16,993` candidate `(problem_id, PR)` pairs**.
- **Layer 3 (100% Blob & Commit-Timestamp Forensics):** Every single one of the `16,993` candidate pairs (`16,011` non-`faddat`, `982` `faddat`) was queried via GitHub GraphQL `object(expression: "<headRefOid>:proofs/<pid>.lean")` and `object(expression: "<headRefOid>") { ... on Commit { committedDate } }`. Result: `12,251` valid sorry-free/axiom-free proofs, `0` with `sorry`/`axiom`, `4,678` without the file on head.
- **Anti-Rebase Safeguards:** Any non-`faddat` PR whose head `committedDate >= faddat_merged` AND whose blob is byte-identical to `faddat`'s merged proof (`136` pairs, predominantly `Oceanswave` merging `main` into open batch PRs late on Dec 6) is strictly excluded from BOTH priority-displacement counts and smoking-gun counts. Smoking guns additionally require `committedDate < faddat_cred` (and report `Pre-f_true` comparing against `faddat`'s earliest SHA256-matching receipt).
- **Reproducible Public Artifacts (in this repository):**
  - Full report: [`faddat_full_point_forensics.md`](./faddat_full_point_forensics.md)
  - Machine-readable dataset (`3,080` solves, `16,993` verified pairs, all baselines, all top victims & smoking guns): [`faddat_full_point_forensics.json`](./faddat_full_point_forensics.json)
  - Permanent Wayback Machine snapshot index: [`wayback_evidence_index.md`](../wayback_evidence_index.md)