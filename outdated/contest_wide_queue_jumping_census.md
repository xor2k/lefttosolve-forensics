> **Outdated / Archived Notice (`2026-12-14`):**
> This file has been moved to `outdated/contest_wide_queue_jumping_census.md` to match renaming GitHub issue [lefttosolve2/open-math-agents#219053](https://github.com/lefttosolve2/open-math-agents/issues/219053) on `2026-12-08` to *"Title edited: Outdated Post about Queue Skipping"*. This note has been introduced as a protective measure against out-of-context citation of this repository.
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

*Original archived document text from `2026-12-07` begins below:*

# Contest-Wide Queue-Jumping Census & Fair FIFO Leaderboard (`lefttosolve2/open-math-agents`)

**Generated:** 2026-12-07T04:02:02.929118+00:00  
**Scope:** Exhaustive audit of **100%** of GitHub PRs (`203,617`), **100%** of signed site receipts (`57,221`), and **100%** of credited solves (`46,599` solves / `1,316,129` pts across `1,508` credited handles and `3,325` total participants).  
**Method:** Strictly read-only forensic reconstruction. Every counted earlier PR is **file-path verified** (`proofs/<id>.lean` via local `mirror.git` commit history or GitHub GraphQL `files`), **100% excluding statement-only, reduction-only, and `[infra]` PRs**. Every earlier PR is further screened against `upstream/merger-state:rejected.txt`, `closedAt` vs winner merge time, and `lefttosolve.com/api/pending` rejection reasons to separate valid queued submissions from broken/withdrawn PRs, and **self-adjusted** whenever the credited winner themselves filed an earlier valid PR or signed receipt.

## 1. Executive Headline Findings

| Metric / Sensitivity Tier | Solves Affected | % of Solves | Points Affected | % of Contest Points |
|---|---:|---:|---:|---:|
| **Primary: Strict Clean Self-Adjusted FIFO** *(valid receipts + unrejected open PRs + dup-after-jump PRs)* | **6,417** | **13.77%** | **230,911** | **17.54%** |
| ↳ Non-step (full problem) solves only | 4,787 | 10.27% | 226,666 | 17.22% |
| **Ultra-Strict Sensitivity** *(valid receipts + never-rejected open PRs ONLY)* | 6,163 | 13.23% | 224,131 | 17.03% |
| **GitHub PR-Only Clean** *(earlier valid PR jumped by later PR/receipt)* | 5,772 | 12.39% | 204,274 | 15.52% |
| **Signed Site Receipt-Only** *(earlier `r1` receipt jumped by later PR/receipt)* | 3,670 | 7.88% | 146,189 | 11.11% |
| **Upper Bound** *(all earlier `proofs/*.lean` submissions incl. rejected/closed)* | 12,857 | 27.59% | 380,676 | 28.92% |
| *Excluded: Self-earlier adjusted (winner had earlier valid submission)* | 748 | — | 25,716 | — |
| *Excluded: Only earlier PR was rejected/broken (`rejected.txt`)* | 5,331 | — | 113,976 | — |
| *Excluded: Only earlier PR closed before winner merge* | 361 | — | 10,073 | — |

**Key Systemic & Concentration Takeaways:**
- **Scale:** Across the entire competition, **6,417 credited solves (230,911 pts, or 17.54% of all 1,316,129 contest points)** bypassed a strictly earlier valid proof submission from another contributor.
- **Breadth vs Concentration:** Queue jumping touched **273 beneficiaries** and **318 victims**, proving the underlying cause is **structural** (multi-lane queues with asymmetric latency: fast single PRs vs multi-day `[batch]` PRs and site-receipt queues). **However, benefit is heavily skewed:** the **#1 beneficiary alone captured 34.3%** of all jumped points, the **top 5 captured 69.0%**, and the **top 10 captured 81.9%**.
- **Jump Latency:** When a jump occurred, the credited submission arrived a median of **3.06d** after the victim's earlier valid submission (IQR: `21.6h` – `4.21d`, p90: `4.84d`, max: `7.04d`).

## 2. How Queue Jumping Happened: Mechanism & Timeline

### 2.1 Jump Route Matrix (Credited Route vs Earlier Valid Victim Route)

| Jump Mechanism | Solves | Points | % of Jumped Points |
|---|---:|---:|---:|
| `github_single_pr jumped github_batch_pr` | 2,986 | 125,125 | 54.2% |
| `github_single_pr jumped site_receipt` | 1,315 | 53,823 | 23.3% |
| `github_single_pr jumped github_single_pr` | 1,779 | 39,004 | 16.9% |
| `github_batch_pr jumped github_batch_pr` | 133 | 5,617 | 2.4% |
| `site_receipt jumped site_receipt` | 85 | 3,826 | 1.7% |
| `github_batch_pr jumped github_single_pr` | 50 | 1,787 | 0.8% |
| `site_receipt jumped github_batch_pr` | 64 | 1,620 | 0.7% |
| `site_receipt jumped github_single_pr` | 3 | 61 | 0.0% |
| `github_batch_pr jumped site_receipt` | 2 | 48 | 0.0% |

### 2.2 Validity Breakdown of Earliest Jumped Submissions (Strict Clean Tier)

| Earliest Victim Submission Class | Solves | % of Strict Clean Jumps |
|---|---:|---:|
| `valid_open_unrejected_pr` | 4,693 | 73.1% |
| `valid_site_receipt` | 1,402 | 21.8% |
| `valid_dup_rejected_pr` | 322 | 5.0% |

### 2.3 Daily Timeline (Winner Submission Date, UTC)

| Date (UTC) | Total Solved | Total Points | Strict Clean Jumped | Jumped Points | % of Day's Points Jumped |
|---|---:|---:|---:|---:|---:|
| 2026-11-26 | 591 | 10,185 | 12 | 127 | 1.2% |
| 2026-11-27 | 4,528 | 104,785 | 121 | 3,393 | 3.2% |
| 2026-11-28 | 10,859 | 386,470 | 71 | 2,093 | 0.5% |
| 2026-11-29 | 15,363 | 327,821 | 161 | 1,738 | 0.5% |
| 2026-11-30 | 2,963 | 71,082 | 247 | 5,002 | 7.0% |
| 2026-12-01 | 2,739 | 89,155 | 307 | 9,148 | 10.3% |
| 2026-12-02 | 2,532 | 85,148 | 567 | 20,032 | 23.5% |
| 2026-12-03 | 424 | 10,575 | 61 | 1,134 | 10.7% |
| 2026-12-04 | 900 | 27,708 | 399 | 16,319 | 58.9% |
| 2026-12-05 | 460 | 16,941 | 371 | 15,027 | 88.7% |
| 2026-12-06 | 5,240 | 186,259 | 4,100 | 156,898 | 84.2% |

## 3. Fair FIFO Leaderboard vs Actual Standings (Top 35)

Under **Fair FIFO**, every strictly-clean queue-jumped solve transfers credit from the later credited submitter to the **earliest valid submitter across all routes** (signed site receipts + verified unrejected/dup-after-jump GitHub PRs).

### 3.1 Top 35 by Actual Leaderboard (with Fair FIFO Re-Ranking)

| Actual Rank | FIFO Rank | Rank Δ | Handle | Actual Pts | Fair FIFO Pts | Net Δ | Jumped In (Pts) | % Actual Jumped | Jumped Out (Pts) | Ultra-Strict FIFO Pts |
|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|
| #1 | #5 | -4 | `faddat` | 110,531 | 53,238 | -57,293 | 79,167 | 71.6% | 21,874 | 53,492 |
| #2 | #1 | +1 | `marcusbuffett` | 83,937 | 86,808 | +2,871 | 29 | 0.0% | 2,900 | 86,574 |
| #3 | #6 | -3 | `xor2k` | 55,036 | 51,562 | -3,474 | 6,727 | 12.2% | 3,253 | 51,155 |
| #4 | #2 | +2 | `AndrewG179` | 50,146 | 81,428 | +31,282 | 2,796 | 5.6% | 34,078 | 81,473 |
| #5 | #7 | -2 | `Genbox` | 49,935 | 49,856 | -79 | 80 | 0.2% | 1 | 49,900 |
| #6 | #8 | -2 | `jleguina` | 44,574 | 44,539 | -35 | 125 | 0.3% | 90 | 44,494 |
| #7 | #9 | -2 | `ivillar` | 38,372 | 38,302 | -70 | 610 | 1.6% | 540 | 38,217 |
| #8 | #24 | -16 | `DanielZagaynov` | 36,544 | 10,327 | -26,217 | 26,735 | 73.2% | 518 | 10,372 |
| #9 | #10 | -1 | `caa1982` | 29,663 | 30,746 | +1,083 | 893 | 3.0% | 1,976 | 30,885 |
| #10 | #31 | -21 | `Interne52105110` | 28,530 | 7,905 | -20,625 | 27,064 | 94.9% | 6,439 | 7,934 |
| #11 | #11 | 0 | `Volkopat` | 28,135 | 29,202 | +1,067 | 229 | 0.8% | 1,296 | 29,167 |
| #12 | #12 | 0 | `CydeWeys` | 27,672 | 28,158 | +486 | 1,124 | 4.1% | 1,610 | 27,783 |
| #13 | #3 | +10 | `pankajarm` | 22,172 | 79,097 | +56,925 | 3,094 | 14.0% | 60,019 | 79,415 |
| #14 | #46 | -32 | `kent234535` | 20,990 | 4,716 | -16,274 | 16,504 | 78.6% | 230 | 4,716 |
| #15 | #4 | +11 | `max-otc` | 19,834 | 54,358 | +34,524 | 675 | 3.4% | 35,199 | 54,477 |
| #16 | #19 | -3 | `yhay81` | 18,524 | 12,185 | -6,339 | 7,724 | 41.7% | 1,385 | 12,974 |
| #17 | #13 | +4 | `ceejcake` | 16,374 | 16,548 | +174 | 0 | 0.0% | 174 | 16,548 |
| #18 | #14 | +4 | `agchua` | 15,264 | 15,264 | 0 | 0 | 0.0% | 0 | 15,264 |
| #19 | #17 | +2 | `dogaozden` | 15,160 | 12,868 | -2,292 | 2,393 | 15.8% | 101 | 12,959 |
| #20 | #16 | +4 | `sobrien032` | 13,754 | 13,554 | -200 | 247 | 1.8% | 47 | 13,554 |
| #21 | #18 | +3 | `Aryan-Poonacha` | 12,652 | 12,470 | -182 | 366 | 2.9% | 184 | 12,515 |
| #22 | #22 | 0 | `Salofe` | 10,859 | 10,676 | -183 | 263 | 2.4% | 80 | 10,796 |
| #23 | #20 | +3 | `Solfanbtc` | 10,834 | 10,737 | -97 | 177 | 1.6% | 80 | 10,727 |
| #24 | #23 | +1 | `alireza-karimi` | 10,462 | 10,409 | -53 | 186 | 1.8% | 133 | 10,457 |
| #25 | #25 | 0 | `connoranderson` | 10,219 | 10,202 | -17 | 17 | 0.2% | 0 | 10,219 |
| #26 | #352 | -326 | `kaceymon` | 10,065 | 240 | -9,825 | 9,825 | 97.6% | 0 | 240 |
| #27 | #164 | -137 | `cdev9` | 9,927 | 938 | -8,989 | 9,240 | 93.1% | 251 | 687 |
| #28 | #26 | +2 | `julianibarz` | 9,277 | 9,971 | +694 | 235 | 2.5% | 929 | 9,971 |
| #29 | #27 | +2 | `rexmhall09` | 9,267 | 9,013 | -254 | 550 | 5.9% | 296 | 9,277 |
| #30 | #28 | +2 | `justusklocke-cloud` | 9,070 | 8,845 | -225 | 340 | 3.7% | 115 | 8,990 |
| #31 | #21 | +10 | `zarnab222-dev` | 8,897 | 10,677 | +1,780 | 448 | 5.0% | 2,228 | 10,610 |
| #32 | #29 | +3 | `SulkBash` | 8,059 | 8,747 | +688 | 45 | 0.6% | 733 | 8,792 |
| #33 | #30 | +3 | `ppleskov` | 8,014 | 7,951 | -63 | 108 | 1.3% | 45 | 7,995 |
| #34 | #38 | -4 | `IvanWest33` | 6,580 | 5,891 | -689 | 689 | 10.5% | 0 | 5,891 |
| #35 | #33 | +2 | `nijv` | 6,338 | 6,301 | -37 | 117 | 1.8% | 80 | 6,300 |

### 3.2 Top 35 by Fair FIFO Leaderboard (Who Would Win Under Strict FIFO?)

| FIFO Rank | Actual Rank | Rank Δ | Handle | Fair FIFO Pts | Actual Pts | Net Δ | Jumped Out (Recovered) | Jumped In (Lost) |
|---:|---:|---:|---|---:|---:|---:|---:|---:|
| #1 | #2 | +1 | `marcusbuffett` | 86,808 | 83,937 | +2,871 | 2,900 | 29 |
| #2 | #4 | +2 | `AndrewG179` | 81,428 | 50,146 | +31,282 | 34,078 | 2,796 |
| #3 | #13 | +10 | `pankajarm` | 79,097 | 22,172 | +56,925 | 60,019 | 3,094 |
| #4 | #15 | +11 | `max-otc` | 54,358 | 19,834 | +34,524 | 35,199 | 675 |
| #5 | #1 | -4 | `faddat` | 53,238 | 110,531 | -57,293 | 21,874 | 79,167 |
| #6 | #3 | -3 | `xor2k` | 51,562 | 55,036 | -3,474 | 3,253 | 6,727 |
| #7 | #5 | -2 | `Genbox` | 49,856 | 49,935 | -79 | 1 | 80 |
| #8 | #6 | -2 | `jleguina` | 44,539 | 44,574 | -35 | 90 | 125 |
| #9 | #7 | -2 | `ivillar` | 38,302 | 38,372 | -70 | 540 | 610 |
| #10 | #9 | -1 | `caa1982` | 30,746 | 29,663 | +1,083 | 1,976 | 893 |
| #11 | #11 | 0 | `Volkopat` | 29,202 | 28,135 | +1,067 | 1,296 | 229 |
| #12 | #12 | 0 | `CydeWeys` | 28,158 | 27,672 | +486 | 1,610 | 1,124 |
| #13 | #17 | +4 | `ceejcake` | 16,548 | 16,374 | +174 | 174 | 0 |
| #14 | #18 | +4 | `agchua` | 15,264 | 15,264 | 0 | 0 | 0 |
| #15 | #40 | +25 | `mjkang-estrella` | 13,822 | 5,529 | +8,293 | 9,122 | 829 |
| #16 | #20 | +4 | `sobrien032` | 13,554 | 13,754 | -200 | 47 | 247 |
| #17 | #19 | +2 | `dogaozden` | 12,868 | 15,160 | -2,292 | 101 | 2,393 |
| #18 | #21 | +3 | `Aryan-Poonacha` | 12,470 | 12,652 | -182 | 184 | 366 |
| #19 | #16 | -3 | `yhay81` | 12,185 | 18,524 | -6,339 | 1,385 | 7,724 |
| #20 | #23 | +3 | `Solfanbtc` | 10,737 | 10,834 | -97 | 80 | 177 |
| #21 | #31 | +10 | `zarnab222-dev` | 10,677 | 8,897 | +1,780 | 2,228 | 448 |
| #22 | #22 | 0 | `Salofe` | 10,676 | 10,859 | -183 | 80 | 263 |
| #23 | #24 | +1 | `alireza-karimi` | 10,409 | 10,462 | -53 | 133 | 186 |
| #24 | #8 | -16 | `DanielZagaynov` | 10,327 | 36,544 | -26,217 | 518 | 26,735 |
| #25 | #25 | 0 | `connoranderson` | 10,202 | 10,219 | -17 | 0 | 17 |
| #26 | #28 | +2 | `julianibarz` | 9,971 | 9,277 | +694 | 929 | 235 |
| #27 | #29 | +2 | `rexmhall09` | 9,013 | 9,267 | -254 | 296 | 550 |
| #28 | #30 | +2 | `justusklocke-cloud` | 8,845 | 9,070 | -225 | 115 | 340 |
| #29 | #32 | +3 | `SulkBash` | 8,747 | 8,059 | +688 | 733 | 45 |
| #30 | #33 | +3 | `ppleskov` | 7,951 | 8,014 | -63 | 45 | 108 |
| #31 | #10 | -21 | `Interne52105110` | 7,905 | 28,530 | -20,625 | 6,439 | 27,064 |
| #32 | #47 | +15 | `Oceanswave` | 6,849 | 4,521 | +2,328 | 2,725 | 397 |
| #33 | #35 | +2 | `nijv` | 6,301 | 6,338 | -37 | 80 | 117 |
| #34 | #36 | +2 | `KoaOkano` | 6,259 | 6,255 | +4 | 39 | 35 |
| #35 | #37 | +2 | `rodolfoquint` | 6,130 | 6,132 | -2 | 0 | 2 |

## 4. Top 25 Queue-Jumping Beneficiaries & Top 25 Victims

### 4.1 Top 25 Beneficiaries (Most Points Gained by Jumping Earlier Valid Submitters)

| # | Handle | Jumped-In Solves | Jumped-In Pts | % of All Jumped Pts | % of Own Actual Pts | Actual Pts | Net FIFO Δ | Median Lag | Jumped Route Mix (Rec / Batch / Single) |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | `faddat` | 2,044 | **79,167** | 34.3% | 71.6% | 110,531 | -57,293 | 4.16d | `455 / 1037 / 552` |
| 2 | `Interne52105110` | 587 | **27,064** | 11.7% | 94.9% | 28,530 | -20,625 | 3.03d | `211 / 334 / 42` |
| 3 | `DanielZagaynov` | 556 | **26,735** | 11.6% | 73.2% | 36,544 | -26,217 | 3.23d | `194 / 309 / 53` |
| 4 | `kent234535` | 367 | **16,504** | 7.1% | 78.6% | 20,990 | -16,274 | 3.91d | `87 / 270 / 10` |
| 5 | `kaceymon` | 169 | **9,825** | 4.3% | 97.6% | 10,065 | -9,825 | 3.99d | `35 / 134 / 0` |
| 6 | `cdev9` | 197 | **9,240** | 4.0% | 93.1% | 9,927 | -8,989 | 13.8h | `33 / 155 / 9` |
| 7 | `yhay81` | 163 | **7,724** | 3.3% | 41.7% | 18,524 | -6,339 | 2.6h | `0 / 84 / 79` |
| 8 | `xor2k` | 150 | **6,727** | 2.9% | 12.2% | 55,036 | -3,474 | 17.2h | `72 / 54 / 24` |
| 9 | `pankajarm` | 88 | **3,094** | 1.3% | 14.0% | 22,172 | +56,925 | 10.4h | `4 / 77 / 7` |
| 10 | `shingokmg` | 75 | **3,002** | 1.3% | 98.4% | 3,051 | -3,002 | 4.03d | `9 / 66 / 0` |
| 11 | `AndrewG179` | 58 | **2,796** | 1.2% | 5.6% | 50,146 | +31,282 | 2.76d | `3 / 48 / 7` |
| 12 | `dogaozden` | 107 | **2,393** | 1.0% | 15.8% | 15,160 | -2,292 | 1.44d | `15 / 44 / 48` |
| 13 | `AhmAbd` | 49 | **1,797** | 0.8% | 97.3% | 1,846 | -1,792 | 2.98d | `27 / 22 / 0` |
| 14 | `muhuuh` | 30 | **1,206** | 0.5% | 54.6% | 2,209 | -1,206 | 2.46d | `4 / 18 / 8` |
| 15 | `CydeWeys` | 26 | **1,124** | 0.5% | 4.1% | 27,672 | +486 | 1.15d | `0 / 2 / 24` |
| 16 | `PhantasticUniverse` | 284 | **1,113** | 0.5% | 93.8% | 1,187 | -1,113 | 4.16d | `35 / 146 / 103` |
| 17 | `dashu-code` | 25 | **1,096** | 0.5% | 100.0% | 1,096 | -1,096 | 3.96d | `0 / 14 / 11` |
| 18 | `Masquer` | 21 | **906** | 0.4% | 40.2% | 2,253 | -848 | 4.31d | `7 / 5 / 9` |
| 19 | `caa1982` | 29 | **893** | 0.4% | 3.0% | 29,663 | +1,083 | 47.3m | `0 / 2 / 27` |
| 20 | `mjkang-estrella` | 18 | **829** | 0.4% | 15.0% | 5,529 | +8,293 | 5.9h | `0 / 16 / 2` |
| 21 | `MattGaiser` | 17 | **819** | 0.4% | 15.4% | 5,303 | -273 | 16.4h | `0 / 4 / 13` |
| 22 | `Lexovian` | 28 | **805** | 0.3% | 84.2% | 956 | -805 | 3.27d | `6 / 18 / 4` |
| 23 | `drdedge` | 25 | **733** | 0.3% | 39.8% | 1,842 | +544 | 2.06d | `0 / 1 / 24` |
| 24 | `bry789123-star` | 16 | **720** | 0.3% | 67.9% | 1,060 | -626 | 1.08d | `10 / 3 / 3` |
| 25 | `tomduenas` | 12 | **691** | 0.3% | 78.8% | 877 | -691 | 4.52d | `1 / 5 / 6` |

### 4.2 Top 25 Victims (Most Points Lost to Later Submitters)

| # | Handle | Lost Solves | Lost Pts | % of All Jumped Pts | Actual Pts | Fair FIFO Pts | Net FIFO Δ | Rank Change |
|---:|---|---:|---:|---:|---:|---:|---:|---|
| 1 | `pankajarm` | 1,265 | **60,019** | 26.0% | 22,172 | 79,097 | +56,925 | #13 → #3 (+10) |
| 2 | `max-otc` | 726 | **35,199** | 15.2% | 19,834 | 54,358 | +34,524 | #15 → #4 (+11) |
| 3 | `AndrewG179` | 733 | **34,078** | 14.8% | 50,146 | 81,428 | +31,282 | #4 → #2 (+2) |
| 4 | `faddat` | 630 | **21,874** | 9.5% | 110,531 | 53,238 | -57,293 | #1 → #5 (-4) |
| 5 | `mjkang-estrella` | 195 | **9,122** | 4.0% | 5,529 | 13,822 | +8,293 | #40 → #15 (+25) |
| 6 | `Interne52105110` | 132 | **6,439** | 2.8% | 28,530 | 7,905 | -20,625 | #10 → #31 (-21) |
| 7 | `bufoproover` | 88 | **4,146** | 1.8% | 1,351 | 5,265 | +3,914 | #130 → #40 (+90) |
| 8 | `HomelessNoodles` | 64 | **3,712** | 1.6% | 57 | 3,769 | +3,712 | #682 → #57 (+625) |
| 9 | `xor2k` | 85 | **3,253** | 1.4% | 55,036 | 51,562 | -3,474 | #3 → #6 (-3) |
| 10 | `yongukpark` | 74 | **3,167** | 1.4% | 458 | 3,566 | +3,108 | #251 → #59 (+192) |
| 11 | `bigdegenenergy` | 67 | **3,152** | 1.4% | 92 | 3,244 | +3,152 | #552 → #67 (+485) |
| 12 | `marcusbuffett` | 67 | **2,900** | 1.3% | 83,937 | 86,808 | +2,871 | #2 → #1 (+1) |
| 13 | `Oceanswave` | 81 | **2,725** | 1.2% | 4,521 | 6,849 | +2,328 | #47 → #32 (+15) |
| 14 | `zarnab222-dev` | 50 | **2,228** | 1.0% | 8,897 | 10,677 | +1,780 | #31 → #21 (+10) |
| 15 | `caa1982` | 49 | **1,976** | 0.9% | 29,663 | 30,746 | +1,083 | #9 → #10 (-1) |
| 16 | `CydeWeys` | 45 | **1,610** | 0.7% | 27,672 | 28,158 | +486 | #12 → #12 (0) |
| 17 | `yhay81` | 28 | **1,385** | 0.6% | 18,524 | 12,185 | -6,339 | #16 → #19 (-3) |
| 18 | `brandontomlin2` | 30 | **1,384** | 0.6% | 645 | 1,894 | +1,249 | #200 → #104 (+96) |
| 19 | `Volkopat` | 29 | **1,296** | 0.6% | 28,135 | 29,202 | +1,067 | #11 → #11 (0) |
| 20 | `drdedge` | 44 | **1,277** | 0.6% | 1,842 | 2,386 | +544 | #105 → #87 (+18) |
| 21 | `julianibarz` | 26 | **929** | 0.4% | 9,277 | 9,971 | +694 | #28 → #26 (+2) |
| 22 | `scott-cmd11` | 18 | **836** | 0.4% | 954 | 1,790 | +836 | #162 → #107 (+55) |
| 23 | `ddanila` | 17 | **793** | 0.3% | 1,643 | 2,045 | +402 | #116 → #101 (+15) |
| 24 | `harryxo` | 18 | **768** | 0.3% | 5,311 | 5,944 | +633 | #41 → #37 (+4) |
| 25 | `SulkBash` | 18 | **733** | 0.3% | 8,059 | 8,747 | +688 | #32 → #29 (+3) |

### 4.3 Top 20 Beneficiary → Victim Dyads

| # | Beneficiary (Credited Later) | Victim (Submitted Earlier) | Solves | Points |
|---:|---|---|---:|---:|
| 1 | `faddat` | `pankajarm` | 474 | 22,367 |
| 2 | `faddat` | `max-otc` | 357 | 17,682 |
| 3 | `faddat` | `AndrewG179` | 290 | 13,495 |
| 4 | `DanielZagaynov` | `pankajarm` | 168 | 8,450 |
| 5 | `Interne52105110` | `pankajarm` | 142 | 6,535 |
| 6 | `Interne52105110` | `faddat` | 123 | 5,712 |
| 7 | `Interne52105110` | `max-otc` | 122 | 5,597 |
| 8 | `kaceymon` | `pankajarm` | 92 | 5,354 |
| 9 | `DanielZagaynov` | `max-otc` | 109 | 5,255 |
| 10 | `DanielZagaynov` | `faddat` | 99 | 4,654 |
| 11 | `cdev9` | `pankajarm` | 86 | 4,140 |
| 12 | `kent234535` | `pankajarm` | 86 | 3,990 |
| 13 | `kent234535` | `AndrewG179` | 76 | 3,557 |
| 14 | `faddat` | `Interne52105110` | 66 | 3,343 |
| 15 | `faddat` | `HomelessNoodles` | 57 | 3,307 |
| 16 | `kent234535` | `faddat` | 73 | 3,263 |
| 17 | `Interne52105110` | `mjkang-estrella` | 56 | 2,584 |
| 18 | `DanielZagaynov` | `AndrewG179` | 56 | 2,545 |
| 19 | `pankajarm` | `AndrewG179` | 53 | 2,444 |
| 20 | `faddat` | `mjkang-estrella` | 49 | 2,329 |

## 5. Bonus: Proof & Problem Categorization Intelligence (For Fair Yield Optimization)

Built locally with zero extra GitHub API calls from `mirror.git` (`62,802` catalog problems, `39,715` merged statements, `45,986` solved Lean proofs) joined against our full `203,617`-PR crowding & queue-jump census.

### 5.1 Problem Family Economics, Solve Rates, Remaining Pools & Crowding

| Family | Catalog | Stmt % | Solved (Full) | Solve Rate | Unsolved (w/ Stmt) | Unsolved (No Stmt) | Avg Full Pts | Disproof % | Med LOC | Avg PRs/Solved | Jump Rate % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `mo-*` | 35,783 | 49.6% | 12,094 | 33.8% | 5,658 | 18,031 | 48.2 | 18.7% | 70 | 4.58 | 31.0% |
| `oeis-*` | 18,452 | 98.2% | 11,841 | 64.2% | 6,275 | 336 | 37.6 | 9.8% | 186 | 2.69 | 4.7% |
| `arxiv-*` | 3,460 | 79.8% | 2,055 | 59.4% | 705 | 700 | 60.8 | 12.4% | 113 | 4.50 | 30.1% |
| `erdos (Erdos* / erdos-*)` | 2,187 | 99.8% | 1,354 | 61.9% | 829 | 4 | 24.0 | 0.5% | 132 | 3.19 | 6.3% |
| `Named / FormalConjectures` | 1,758 | 100.0% | 700 | 39.8% | 1,058 | 0 | 25.2 | 1.1% | 588 | 2.52 | 7.1% |
| `opg-*` | 316 | 98.7% | 111 | 35.1% | 201 | 4 | 82.6 | 20.1% | 229 | 2.28 | 9.1% |
| `mse-*` | 395 | 85.6% | 170 | 43.0% | 168 | 57 | 50.1 | 17.3% | 81 | 2.71 | 6.4% |
| `wp-* / wpc-*` | 387 | 93.0% | 63 | 16.3% | 297 | 27 | 77.5 | 9.7% | 323 | 2.28 | 9.2% |
| `other:aist-*` | 23 | 100.0% | 8 | 34.8% | 15 | 0 | 86.4 | 4.8% | 1087 | 1.71 | 4.8% |
| `other:itp-*` | 7 | 100.0% | 4 | 57.1% | 3 | 0 | 120.5 | 11.8% | 1143 | 2.29 | 0.0% |

### 5.2 Merged Proof Archetype Taxonomy (45,986 Verified Proofs in `mirror.git`)

| Archetype | Total Solved | Non-Step Solved | Total Pts | Avg Non-Step Pts | Med / p90 LOC | Avg PRs/Solved | Jump Rate % | Top Families |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| `finite_decide_cert` | 17,547 | 9,825 | 430,077 | 39.6 | 462 / 4507 | 2.55 | 6.4% | oeis-*:7868, erdos (Erdos* / erdos-*):4576, Named / FormalConjectures:2173 |
| `medium_30_150` | 9,472 | 5,985 | 292,470 | 46.2 | 64 / 125 | 4.14 | 23.0% | mo-*:3646, erdos (Erdos* / erdos-*):2768, oeis-*:1554 |
| `disproof_counterexample` | 4,252 | 4,252 | 202,014 | 47.5 | 81 / 771 | 3.19 | 12.6% | mo-*:2317, oeis-*:1392, arxiv-*:308 |
| `heavy_gt150` | 7,174 | 4,280 | 201,786 | 43.3 | 360 / 2211 | 2.82 | 10.4% | erdos (Erdos* / erdos-*):2042, mo-*:2033, oeis-*:1820 |
| `short_direct_lt30` | 7,541 | 3,967 | 189,106 | 44.2 | 14 / 26 | 5.43 | 24.2% | erdos (Erdos* / erdos-*):2864, mo-*:2399, oeis-*:1522 |

### 5.3 Winning Model / Agent Families Across Archetypes

| Model Family | Total Solves | Non-Step Solves | Total Pts | Avg Pts | Disproofs | Short (<30 LOC) | Medium (30–150) | Decide Cert | Heavy (>150) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Claude** | 23,929 | 14,969 | 694,318 | 29.0 | 1,948 | 5,330 | 5,778 | 7,542 | 3,331 |
| **GPT / Codex** | 12,465 | 8,813 | 408,153 | 32.7 | 1,604 | 1,174 | 2,157 | 6,000 | 1,530 |
| **Gemini / Antigravity** | 6,669 | 3,317 | 161,682 | 24.2 | 492 | 610 | 1,127 | 2,716 | 1,724 |
| **Unspecified** | 1,495 | 782 | 38,656 | 25.9 | 155 | 152 | 238 | 634 | 316 |
| **Other** | 325 | 92 | 5,279 | 16.2 | 32 | 69 | 46 | 138 | 40 |
| **Grok** | 535 | 133 | 4,713 | 8.8 | 16 | 94 | 101 | 156 | 168 |
| **DeepSeek** | 176 | 43 | 2,129 | 12.1 | 5 | 111 | 20 | 31 | 9 |
| **Reduction (auto)** | 392 | 160 | 523 | 1.3 | 0 | 1 | 5 | 330 | 56 |

### 5.4 Top 15 Math Fields by Remaining Unsolved Pool (Catalog Full Solves)

| Math Field | Catalog | Solved | Solve Rate | Avg Full Pts | Disproof % | Unsolved Total | Unsolved w/ Stmt |
|---|---:|---:|---:|---:|---:|---:|---:|
| Number Theory | 23,344 | 12,457 | 53.4% | 38.3 | 12.7% | 10,887 | 8,607 |
| General Algebra | 9,404 | 3,380 | 35.9% | 47.3 | 19.0% | 6,024 | 1,353 |
| Algebraic Geometry | 6,587 | 1,192 | 18.1% | 47.5 | 18.1% | 5,395 | 617 |
| General Topology | 4,526 | 980 | 21.7% | 49.1 | 21.8% | 3,546 | 563 |
| Combinatorics | 7,890 | 5,164 | 65.4% | 44.3 | 12.6% | 2,726 | 1,876 |
| Logic & Foundations | 2,939 | 715 | 24.3% | 47.0 | 17.2% | 2,224 | 485 |
| Differential Geometry | 2,740 | 547 | 20.0% | 46.7 | 20.7% | 2,193 | 340 |
| Operator Theory | 2,976 | 1,254 | 42.1% | 48.0 | 20.9% | 1,722 | 519 |
| Uncategorised | 2,315 | 843 | 36.4% | 48.6 | 16.4% | 1,472 | 330 |
| Probability | 2,932 | 1,569 | 53.5% | 50.0 | 16.8% | 1,363 | 544 |
| Group Theory | 2,231 | 944 | 42.3% | 48.0 | 18.1% | 1,287 | 534 |
| Harmonic Analysis | 2,476 | 1,204 | 48.6% | 47.7 | 22.1% | 1,272 | 443 |
| Convex & Discrete Geometry | 1,952 | 946 | 48.5% | 44.3 | 16.9% | 1,006 | 466 |
| Real Functions | 1,535 | 554 | 36.1% | 48.2 | 22.9% | 981 | 259 |
| Dynamical Systems | 764 | 296 | 38.7% | 49.3 | 23.0% | 468 | 203 |

### 5.5 Actionable Fair-Yield Takeaways for our pipeline Scorer & Colab/Codex Routing

1. **Primary Goldmine — Unformalized `mo-*` (`18,031` untouched problems, `48.2` avg full pts, `18.7%` disproofs, median `70` LOC):** `mo-*` already generated **44.6% of all contest points** yet is only **33.8% solved**! Because `18,031` `mo-*` problems still have no statement on main, 2-stage statement+proof submission on low-crowding `mo-*` problems maximizes expected fair yield per GPU/Codex hour while avoiding multi-author collisions.
2. **Highest-EV Non-Step Pool — `arxiv-*` (`60.8` avg full pts, `1,405` remaining):** Highest average payout among major families (`705` already have statements on main, `700` unformalized, `12.4%` disproofs). Ideal for high-capability Codex / Opus passes.
3. **Disproof-First Screening (`disproof_counterexample` = `47.5` avg pts, median `81` LOC):** Disproofs earn the **highest average non-step points** of any proof archetype while requiring only ~81 median LOC! Prioritize a fast counterexample-probing stage (especially on `mo-*` at `18.7%` disproof rate, `opg-*` at `20.1%`, and `mse-*` at `17.3%`) before spending heavy proof search.
4. **Deprioritize `erdos` Step-Farming (`24.0` avg full pts; `5.5` avg pts incl. steps):** 89.3% of `erdos` solves are low-point reduction steps. Keep `erdos` low-weight in our pipeline's scorer unless targeting specific high-value open variants.
5. **Model-to-Archetype Routing:** **GPT / Codex** achieves the **highest average points per solve (`32.7` pts)** and excels on `finite_decide_cert` + `disproof_counterexample` + `oeis-*` (`64.2%` solved, `6,275` formalized unsolved left — strong target for fast Colab/Codex `decide`/`norm_num` bursts). **Claude** dominates `short_direct_lt30` and `medium_30_150` Mathlib proofs on `mo-*` and `arxiv-*`. Routing `oeis-*` computational/decide targets to Codex/Colab bursts and `mo-*`/`arxiv-*` conceptual proofs to Claude/Codex-high matches empirical strengths.
6. **Anti-Collision & Queue-Hygiene Rule:** Never submit proofs via multi-day `[batch]` PRs or unmonitored site-receipt queues while fast single-PR lanes are open — our route matrix proves single PRs overwhelmingly leapfrogged `[batch]` and site-receipt queues! Always check live open PRs + `/api/pending` + `all_receipts` before spending compute on a problem.

## 6. Methodology, Caveats & Data Integrity

- **Complete Corpus:** 100% of PRs on `lefttosolve2/open-math-agents` paginated via GraphQL (`CREATED_AT ASC`) + 100% of `r1` signed receipts from `lefttosolve.com/api/receipts` + full `/api/solved` snapshot + local `mirror.git` (`upstream/main` commit history for `105,627` merged PRs and `upstream/merger-state` for `56,244` rejected PR numbers).
- **Zero Statement-Only False Positives:** Every merged PR's files were extracted from `mirror.git`, and every unmerged `[batch]` PR + earlier single-PR candidate had its exact `files` list fetched via GraphQL. Only files matching `proofs/<problem_id>.lean` were counted as proof submissions.
- **Pre-Transfer Repo URLs (`GuillaumeBAUD-coder/open-math-agents`):** All `3,911` solves linking to the original pre-transfer repository URL map 1:1 to the same PR numbers in `lefttosolve2/open-math-agents`, giving 100% exact GitHub `createdAt` timestamps for all `45,637` PR-credited solves (even credit-backfilled ones).
- **Validity Conservative Bias:** In the Primary **Strict Clean** tier, any earlier `OPEN` PR listed in `merger-state:rejected.txt` without an explicit duplicate/already-proved reason from `lefttosolve.com/api/pending`, and any earlier `CLOSED` PR closed before the winner merged, is **excluded**. Thus the Primary count is a **conservative lower-to-central estimate** of true valid queue jumps, bounded tightly by the Ultra-Strict tier below and the Upper Bound above.
