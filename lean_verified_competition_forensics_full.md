> **Context & Clarification Notice (Updated `2026-12-14`):**
> **Repository Scope — Overall Competition Rules Discussion:** This document and repository are part of a broader discussion about the **overall competition rules and fair credit attribution for all participants** (especially how credit should be handled during queue outages and merge backlogs, rather than a purely technical "FIFO" detail). **Further competition-wide analysis is in the works.**
>
> **Not a Stand-Alone Publication:** This repository was not intended as a stand-alone publication — it was only mentioned in GitHub issues [lefttosolve2/open-math-agents#228423](https://github.com/lefttosolve2/open-math-agents/issues/228423) (`2026-12-08`), [lefttosolve2/open-math-agents#219053](https://github.com/lefttosolve2/open-math-agents/issues/219053), and [lefttosolve2/open-math-agents#217378](https://github.com/lefttosolve2/open-math-agents/issues/217378) — and serves as a supporting data and reproduction extension of [lefttosolve2/open-math-agents#228423](https://github.com/lefttosolve2/open-math-agents/issues/228423) (*"Recommendations for Handling the GitHub PR Outage Period"*, `2026-12-08`). We introduced this note as a protection against out-of-context citation of this repository.
>
> **Clarification — No Plagiarism Found / No Plagiarism Allegation Established (`2026-12-08`):**
> The available evidence does not establish plagiarism, copying, or improper derivation of proofs from any contributor, nor breaking of the rules of the competition, and any earlier wording that could be read as such was explicitly clarified on `2026-12-08`. See our public clarifications on:
> - **GitHub (`2026-12-08`):** [lefttosolve2/open-math-agents#219053 (comment 7517528881)](https://github.com/lefttosolve2/open-math-agents/issues/219053#issuecomment-7517528881) (12:52 UTC — neutral convergence re-audit, `0 / 2,583` non-trivial verbatim copies), [lefttosolve2/open-math-agents#219053 (comment 7526492254)](https://github.com/lefttosolve2/open-math-agents/issues/219053#issuecomment-7526492254) (18:14 UTC — formal clarification & withdrawal), and [lefttosolve2/open-math-agents#219053 (comment 7526613978)](https://github.com/lefttosolve2/open-math-agents/issues/219053#issuecomment-7526613978) (18:19 UTC)
> - **X (`2026-12-08 18:36 UTC`):** [x.com/Xor2k/status/2130371063674450400](https://x.com/Xor2k/status/2130371063674450400)
> - **Archived Convergence Summary:** [`outdated/faddat_llm_convergence_audit_summary.md`](outdated/faddat_llm_convergence_audit_summary.md)

---

*Original report text (`2026-12-07 / updated 2026-12-08` snapshot) begins below:*

# Full Lean-Verified Competition Forensics & Queue-Waste Audit (`lefttosolve2/open-math-agents`)

**Generated:** `2026-12-07T20:09:03.861331+00:00`  
**Scope:** Exhaustive audit of **100% of credited solves (`46,599` solves / `1,316,129` pts)**, **100% of GitHub PRs (`203,617`)**, **100% of signed site receipts (`57,221`)**, and **100% of handed-in statements (`40,083` merged + `7,299` open unformalized)**.  
**Verification Engine:** Official `tools/lint.py` + `tools/check.sh` + Lean `leanprover/lean4:v4.33.1` kernel & axiom audit (`propext`, `Classical.choice`, `Quot.sound`; zero `sorry`, zero custom axioms, statement guard enforced) across **`13,100` unique `(file, statement)` verifications** (`12,285` official-statement checks + `815` bundled own-statement checks; `14,060` total kernel invocations; 0% LLM usage).

---

## 1. Executive Headline: Actual vs Metadata FIFO vs All 4 Lean-Verified Models

Every contested solve is evaluated under four deterministic Lean `v4.33.1` kernel-verified attribution models alongside our earlier pre-Lean Metadata FIFO baseline:
- **Model 1 (Official-Statement Lean First, PR-Only):** Transfers credit to the earliest competing GitHub PR whose proof compiles cleanly in Lean `v4.33.1` against `main`'s official merged statement.
- **Model 2 (+Valid Bundled Own-Statement):** Also credits earlier bundled `(statements/<id>.lean + proofs/<id>.lean)` PRs that compile cleanly in Lean `v4.33.1` against their own PR's statement (`OWN_STATEMENT_MISMATCH_VALID`, `811/815 = 99.5%` valid!).
- **Model 3 (Strict Post-Statement-Merge Queue Race):** Counts ONLY Lean-verified official-statement PRs filed *after* `main`'s `statements/<id>.lean` had already merged.
- **Model 4 (Official Lean PRs + Signed Site Receipts):** Combines Model 1 Lean-verified PRs with cryptographically signed `/api/receipts` timestamps (giving both credited winners and competing submitters full credit for earlier site receipts).

### 1.1 Two-Category Split & Combined Totals (`46,599` Solves / `1,316,129` Pts)

| Scope / Category | Total Solves | Total Pts (Share) | Pre-Lean Meta FIFO | **Model 1: Official Lean PR** | **Model 2: +Bundled OwnStmt** | **Model 3: Post-Stmt Queue** | **Model 4: Lean + Receipts** |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Cat 1: WITH Statements Handed In** (`statements/<id>.lean`) | 29,907 | 1,206,657 (91.7%) | 5,372 / 229,224 (19.0%) | **5,047 / 214,468** (17.8%) | **5,340 / 227,958** (18.9%) | **4,079 / 169,147** (14.0%) | **4,990 / 212,571** (17.6%) |
| **Cat 2: WITHOUT Statements Handed In** (Pre-formalized) | 16,688 | 109,408 (8.3%) | 1,079 / 2,904 (2.7%) | **1,007 / 2,576** (2.4%) | **1,007 / 2,576** (2.4%) | **1,007 / 2,576** (2.4%) | **1,029 / 2,767** (2.5%) |
| **Combined Contest Total** *(incl. 4 other / 64 pts)* | 46,599 | 1,316,129 (100.0%) | 6,451 / 232,128 (17.6%) | **6,054 / 217,044** (16.5%) | **6,347 / 230,534** (17.5%) | **5,086 / 171,723** (13.0%) | **6,019 / 215,338** (16.4%) |

- **Category 1 vs Category 2 Structural Contrast:** **Category 1 (WITH Statements Handed In)** represents **`91.7%`** of all contest points (`1,206,657` / `1,316,129`) and accounts for **`98.8%`** of all Model 1 Lean-verified jumped points (`17.8%` jumped under Model 1, `18.9%` under Model 2). By contrast, **Category 2 (WITHOUT Statements Handed In — Pre-formalized `FormalConjectures`, `8.3%` of contest points)** is overwhelmingly clean at **`2.4%`** (`2,576` pts).
- **Statement-Author = First-Solver Alignment (Cat 1):** Actual credited = `10,262/26,587` (`38.6%`); Model 1 Lean First = `10,432/26,587` (`39.2%`, **`+170`** solves restored to the statement author); Model 2 = `10,365` (`39.0%`).
- **Breadth & Jump Latency:** Model 1 Lean-verified jumps touched **`315` beneficiaries** and **`427` victims** with a median lag of **`2.52d`** (IQR `1.10d – 4.08d`, p90 `4.72d`, max `7.04d`). Model 4 (with receipts) touched **`339` beneficiaries** and **`422` victims** with median lag **`3.04d`** (p90 `4.73d`).
- **Conservative Lower Bound Validation:** Random Lean `v4.33.1` verification of metadata-excluded PRs confirmed **`176/200` (88.0%)** valid in `upstream/merger-state:rejected.txt` and **`88/100` (88.0%)** valid in closed-before-merge PRs — proving that our strict-clean Lean-verified totals represent a **conservative lower bound**.

---

## 2. Daily Lean-Verified Jump Timeline (Nov 26 – Dec 7, UTC)

| Date (UTC) | Total Solves | Total Pts | **Model 1: Official Lean** (Solves / Pts / %) | **Model 2: +Bundled** (Pts / %) | **Model 3: Post-Stmt** (Pts / %) | **Model 4: Lean+Rec** (Pts / %) |
|---|---:|---:|---:|---:|---:|---:|
| `2026-11-26` | 591 | 10,185 | **9** / **124** (1.2%) | 124 (1.2%) | 124 (1.2%) | 124 (1.2%) |
| `2026-11-27` | 4,528 | 104,785 | **109** / **3,313** (3.2%) | 3,313 (3.2%) | 3,248 (3.1%) | 3,313 (3.2%) |
| `2026-11-28` | 10,859 | 386,470 | **60** / **1,998** (0.5%) | 1,998 (0.5%) | 1,243 (0.3%) | 1,998 (0.5%) |
| `2026-11-29` | 15,363 | 327,821 | **138** / **1,410** (0.4%) | 1,410 (0.4%) | 925 (0.3%) | 1,410 (0.4%) |
| `2026-11-30` | 2,963 | 71,082 | **233** / **4,819** (6.8%) | 4,819 (6.8%) | 3,652 (5.1%) | 4,819 (6.8%) |
| `2026-12-01` | 2,739 | 89,155 | **272** / **7,772** (8.7%) | 8,732 (9.8%) | 6,092 (6.8%) | 7,772 (8.7%) |
| `2026-12-02` | 2,532 | 85,148 | **410** / **12,906** (15.2%) | 19,756 (23.2%) | 6,008 (7.1%) | 12,906 (15.2%) |
| `2026-12-03` | 424 | 10,575 | **45** / **757** (7.2%) | 897 (8.5%) | 698 (6.6%) | 905 (8.6%) |
| `2026-12-04` | 900 | 27,708 | **155** / **5,339** (19.3%) | 7,786 (28.1%) | 4,371 (15.8%) | 14,752 (53.2%) |
| `2026-12-05` | 460 | 16,941 | **306** / **12,793** (75.5%) | 12,934 (76.3%) | 11,269 (66.5%) | 14,844 (87.6%) |
| `2026-12-06` | 5,240 | 186,259 | **4,317** / **165,813** (89.0%) | 168,765 (90.6%) | 134,093 (72.0%) | 152,495 (81.9%) |

### 2.1 Jump Route Matrix (Model 1 Official Lean PRs vs Model 4 Lean + Receipts)

| Jump Route Mechanism | Model 1 Solves | Model 1 Pts (% of M1) | Model 4 Solves | Model 4 Pts (% of M4) |
|---|---:|---:|---:|---:|
| `github_single_pr jumped github_batch_pr` | 3,771 | 154,729 (71.3%) | 2,599 | 107,866 (50.1%) |
| `github_single_pr jumped github_single_pr` | 2,153 | 59,080 (27.2%) | 1,714 | 39,457 (18.3%) |
| `github_single_pr jumped site_receipt` | 0 | 0 (0.0%) | 1,497 | 60,920 (28.3%) |
| `site_receipt jumped site_receipt` | 0 | 0 (0.0%) | 88 | 3,921 (1.8%) |
| `github_batch_pr jumped github_single_pr` | 45 | 1,564 (0.7%) | 45 | 1,564 (0.7%) |
| `github_batch_pr jumped github_batch_pr` | 40 | 1,302 (0.6%) | 38 | 1,254 (0.6%) |
| `site_receipt jumped github_batch_pr` | 42 | 340 (0.2%) | 34 | 279 (0.1%) |
| `site_receipt jumped github_single_pr` | 3 | 29 (0.0%) | 2 | 29 (0.0%) |
| `github_batch_pr jumped site_receipt` | 0 | 0 (0.0%) | 2 | 48 (0.0%) |

---

## 3. Combined Overall Standings (Top 30 Side-by-Side Across All Models)

### 3.1 Top 30 — Ranked by Model 1 (Official-Statement Lean-Verified First Proof)

| M1 Rank | Actual Rank | Handle | Actual Pts | Pre-Lean Meta FIFO | **Model 1: Official Lean PR** | **Model 2: +Bundled OwnStmt** | **Model 3: Post-Stmt Queue** | **Model 4: Lean + Receipts** | M1 Net Δ |
|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|
| **#1** | #13 | [pankajarm](https://github.com/pankajarm) | 22,172 | 79,097 (#3) | **87,691** (#1) | **77,912** (#3) | **26,258** (#13) | **87,850** (#1) | +65,519 |
| **#2** | #2 | [marcusbuffett](https://github.com/marcusbuffett) | 83,937 | 86,808 (#1) | **86,588** (#2) | **86,588** (#1) | **85,296** (#1) | **86,588** (#2) | +2,651 |
| **#3** | #3 | [xor2k](https://github.com/xor2k) | 55,036 | 51,562 (#6) | **72,051** (#3) | **69,222** (#4) | **72,101** (#2) | **52,208** (#6) | +17,015 |
| **#4** | #4 | [AndrewG179](https://github.com/AndrewG179) | 50,146 | 81,383 (#2) | **53,862** (#4) | **82,462** (#2) | **55,435** (#4) | **52,955** (#5) | +3,716 |
| **#5** | #5 | [Genbox](https://github.com/Genbox) | 49,935 | 49,856 (#7) | **49,938** (#5) | **49,891** (#5) | **49,938** (#5) | **49,891** (#7) | +3 |
| **#6** | #6 | [jleguina](https://github.com/jleguina) | 44,574 | 44,539 (#8) | **44,539** (#6) | **44,539** (#6) | **44,619** (#7) | **44,539** (#8) | -35 |
| **#7** | #7 | [ivillar](https://github.com/ivillar) | 38,372 | 38,302 (#9) | **38,238** (#7) | **38,238** (#7) | **38,476** (#8) | **38,238** (#9) | -134 |
| **#8** | #1 | [faddat](https://github.com/faddat) | 110,531 | 53,238 (#5) | **37,440** (#8) | **33,139** (#8) | **62,226** (#3) | **63,314** (#3) | -73,091 |
| **#9** | #10 | [Interne52105110](https://github.com/Interne52105110) | 28,530 | 7,905 (#31) | **33,922** (#9) | **29,434** (#10) | **48,984** (#6) | **9,659** (#27) | +5,392 |
| **#10** | #9 | [caa1982](https://github.com/caa1982) | 29,663 | 30,746 (#10) | **30,663** (#10) | **30,663** (#9) | **29,873** (#11) | **30,663** (#10) | +1,000 |
| **#11** | #11 | [Volkopat](https://github.com/Volkopat) | 28,135 | 29,202 (#11) | **29,980** (#11) | **29,202** (#11) | **30,027** (#10) | **30,025** (#11) | +1,845 |
| **#12** | #12 | [CydeWeys](https://github.com/CydeWeys) | 27,672 | 28,158 (#12) | **28,283** (#12) | **28,426** (#12) | **27,944** (#12) | **28,377** (#12) | +611 |
| **#13** | #40 | [mjkang-estrella](https://github.com/mjkang-estrella) | 5,529 | 13,822 (#15) | **21,686** (#13) | **18,491** (#14) | **32,339** (#9) | **16,370** (#14) | +16,157 |
| **#14** | #15 | [max-otc](https://github.com/max-otc) | 19,834 | 54,358 (#4) | **20,648** (#14) | **20,461** (#13) | **19,296** (#14) | **54,717** (#4) | +814 |
| **#15** | #17 | [ceejcake](https://github.com/ceejcake) | 16,374 | 16,548 (#13) | **16,548** (#15) | **16,548** (#15) | **16,374** (#16) | **16,548** (#13) | +174 |
| **#16** | #18 | [agchua](https://github.com/agchua) | 15,264 | 15,264 (#14) | **15,264** (#16) | **15,264** (#16) | **15,264** (#17) | **15,264** (#15) | 0 |
| **#17** | #16 | [yhay81](https://github.com/yhay81) | 18,524 | 12,185 (#19) | **13,989** (#17) | **12,232** (#20) | **16,527** (#15) | **14,036** (#16) | -4,535 |
| **#18** | #20 | [sobrien032](https://github.com/sobrien032) | 13,754 | 13,554 (#16) | **13,552** (#18) | **13,507** (#17) | **13,599** (#19) | **13,689** (#17) | -202 |
| **#19** | #19 | [dogaozden](https://github.com/dogaozden) | 15,160 | 12,868 (#17) | **12,870** (#19) | **12,870** (#18) | **12,821** (#21) | **12,870** (#18) | -2,290 |
| **#20** | #21 | [Aryan-Poonacha](https://github.com/Aryan-Poonacha) | 12,652 | 12,470 (#18) | **12,791** (#20) | **12,562** (#19) | **12,836** (#20) | **12,791** (#19) | +139 |
| **#21** | #31 | [zarnab222-dev](https://github.com/zarnab222-dev) | 8,897 | 10,677 (#21) | **11,141** (#21) | **10,814** (#21) | **11,123** (#22) | **11,141** (#20) | +2,244 |
| **#22** | #23 | [Solfanbtc](https://github.com/Solfanbtc) | 10,834 | 10,737 (#20) | **10,737** (#22) | **10,737** (#22) | **10,799** (#23) | **10,737** (#21) | -97 |
| **#23** | #8 | [DanielZagaynov](https://github.com/DanielZagaynov) | 36,544 | 10,327 (#25) | **10,697** (#23) | **10,329** (#25) | **14,295** (#18) | **10,650** (#23) | -25,847 |
| **#24** | #22 | [Salofe](https://github.com/Salofe) | 10,859 | 10,676 (#22) | **10,676** (#24) | **10,676** (#23) | **10,596** (#24) | **10,676** (#22) | -183 |
| **#25** | #24 | [alireza-karimi](https://github.com/alireza-karimi) | 10,462 | 10,409 (#24) | **10,324** (#25) | **10,371** (#24) | **10,324** (#25) | **10,324** (#25) | -138 |
| **#26** | #25 | [connoranderson](https://github.com/connoranderson) | 10,219 | 10,202 (#26) | **10,202** (#26) | **10,202** (#26) | **10,202** (#26) | **10,202** (#26) | -17 |
| **#27** | #28 | [julianibarz](https://github.com/julianibarz) | 9,277 | 10,493 (#23) | **9,922** (#27) | **9,877** (#27) | **9,510** (#27) | **10,579** (#24) | +645 |
| **#28** | #29 | [rexmhall09](https://github.com/rexmhall09) | 9,267 | 9,013 (#27) | **9,058** (#28) | **9,058** (#28) | **9,037** (#28) | **9,058** (#28) | -209 |
| **#29** | #30 | [justusklocke-cloud](https://github.com/justusklocke-cloud) | 9,070 | 8,845 (#28) | **8,845** (#29) | **8,845** (#29) | **8,990** (#29) | **8,845** (#29) | -225 |
| **#30** | #32 | [SulkBash](https://github.com/SulkBash) | 8,059 | 8,747 (#29) | **8,657** (#30) | **8,657** (#30) | **8,059** (#32) | **8,657** (#30) | +598 |

### 3.2 Top 30 — Ranked by Actual Credited Standings (Showing All 4 Lean Models)

| Actual Rank | M1 Rank | Handle | Actual Pts | Pre-Lean Meta FIFO | **Model 1: Official Lean PR** | **Model 2: +Bundled OwnStmt** | **Model 3: Post-Stmt Queue** | **Model 4: Lean + Receipts** | M1 Net Δ |
|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|
| #1 | **#8** | [faddat](https://github.com/faddat) | 110,531 | 53,238 (#5) | **37,440** (#8) | **33,139** (#8) | **62,226** (#3) | **63,314** (#3) | -73,091 |
| #2 | **#2** | [marcusbuffett](https://github.com/marcusbuffett) | 83,937 | 86,808 (#1) | **86,588** (#2) | **86,588** (#1) | **85,296** (#1) | **86,588** (#2) | +2,651 |
| #3 | **#3** | [xor2k](https://github.com/xor2k) | 55,036 | 51,562 (#6) | **72,051** (#3) | **69,222** (#4) | **72,101** (#2) | **52,208** (#6) | +17,015 |
| #4 | **#4** | [AndrewG179](https://github.com/AndrewG179) | 50,146 | 81,383 (#2) | **53,862** (#4) | **82,462** (#2) | **55,435** (#4) | **52,955** (#5) | +3,716 |
| #5 | **#5** | [Genbox](https://github.com/Genbox) | 49,935 | 49,856 (#7) | **49,938** (#5) | **49,891** (#5) | **49,938** (#5) | **49,891** (#7) | +3 |
| #6 | **#6** | [jleguina](https://github.com/jleguina) | 44,574 | 44,539 (#8) | **44,539** (#6) | **44,539** (#6) | **44,619** (#7) | **44,539** (#8) | -35 |
| #7 | **#7** | [ivillar](https://github.com/ivillar) | 38,372 | 38,302 (#9) | **38,238** (#7) | **38,238** (#7) | **38,476** (#8) | **38,238** (#9) | -134 |
| #8 | **#23** | [DanielZagaynov](https://github.com/DanielZagaynov) | 36,544 | 10,327 (#25) | **10,697** (#23) | **10,329** (#25) | **14,295** (#18) | **10,650** (#23) | -25,847 |
| #9 | **#10** | [caa1982](https://github.com/caa1982) | 29,663 | 30,746 (#10) | **30,663** (#10) | **30,663** (#9) | **29,873** (#11) | **30,663** (#10) | +1,000 |
| #10 | **#9** | [Interne52105110](https://github.com/Interne52105110) | 28,530 | 7,905 (#31) | **33,922** (#9) | **29,434** (#10) | **48,984** (#6) | **9,659** (#27) | +5,392 |
| #11 | **#11** | [Volkopat](https://github.com/Volkopat) | 28,135 | 29,202 (#11) | **29,980** (#11) | **29,202** (#11) | **30,027** (#10) | **30,025** (#11) | +1,845 |
| #12 | **#12** | [CydeWeys](https://github.com/CydeWeys) | 27,672 | 28,158 (#12) | **28,283** (#12) | **28,426** (#12) | **27,944** (#12) | **28,377** (#12) | +611 |
| #13 | **#1** | [pankajarm](https://github.com/pankajarm) | 22,172 | 79,097 (#3) | **87,691** (#1) | **77,912** (#3) | **26,258** (#13) | **87,850** (#1) | +65,519 |
| #14 | **#37** | [kent234535](https://github.com/kent234535) | 20,990 | 3,561 (#60) | **6,148** (#37) | **4,902** (#47) | **8,734** (#30) | **4,490** (#47) | -14,842 |
| #15 | **#14** | [max-otc](https://github.com/max-otc) | 19,834 | 54,358 (#4) | **20,648** (#14) | **20,461** (#13) | **19,296** (#14) | **54,717** (#4) | +814 |
| #16 | **#17** | [yhay81](https://github.com/yhay81) | 18,524 | 12,185 (#19) | **13,989** (#17) | **12,232** (#20) | **16,527** (#15) | **14,036** (#16) | -4,535 |
| #17 | **#15** | [ceejcake](https://github.com/ceejcake) | 16,374 | 16,548 (#13) | **16,548** (#15) | **16,548** (#15) | **16,374** (#16) | **16,548** (#13) | +174 |
| #18 | **#16** | [agchua](https://github.com/agchua) | 15,264 | 15,264 (#14) | **15,264** (#16) | **15,264** (#16) | **15,264** (#17) | **15,264** (#15) | 0 |
| #19 | **#19** | [dogaozden](https://github.com/dogaozden) | 15,160 | 12,868 (#17) | **12,870** (#19) | **12,870** (#18) | **12,821** (#21) | **12,870** (#18) | -2,290 |
| #20 | **#18** | [sobrien032](https://github.com/sobrien032) | 13,754 | 13,554 (#16) | **13,552** (#18) | **13,507** (#17) | **13,599** (#19) | **13,689** (#17) | -202 |
| #21 | **#20** | [Aryan-Poonacha](https://github.com/Aryan-Poonacha) | 12,652 | 12,470 (#18) | **12,791** (#20) | **12,562** (#19) | **12,836** (#20) | **12,791** (#19) | +139 |
| #22 | **#24** | [Salofe](https://github.com/Salofe) | 10,859 | 10,676 (#22) | **10,676** (#24) | **10,676** (#23) | **10,596** (#24) | **10,676** (#22) | -183 |
| #23 | **#22** | [Solfanbtc](https://github.com/Solfanbtc) | 10,834 | 10,737 (#20) | **10,737** (#22) | **10,737** (#22) | **10,799** (#23) | **10,737** (#21) | -97 |
| #24 | **#25** | [alireza-karimi](https://github.com/alireza-karimi) | 10,462 | 10,409 (#24) | **10,324** (#25) | **10,371** (#24) | **10,324** (#25) | **10,324** (#25) | -138 |
| #25 | **#26** | [connoranderson](https://github.com/connoranderson) | 10,219 | 10,202 (#26) | **10,202** (#26) | **10,202** (#26) | **10,202** (#26) | **10,202** (#26) | -17 |
| #26 | **#353** | [kaceymon](https://github.com/kaceymon) | 10,065 | 240 (#351) | **240** (#353) | **240** (#355) | **873** (#173) | **240** (#347) | -9,825 |
| #27 | **#134** | [cdev9](https://github.com/cdev9) | 9,927 | 938 (#164) | **1,313** (#134) | **1,033** (#155) | **5,799** (#41) | **1,265** (#137) | -8,614 |
| #28 | **#27** | [julianibarz](https://github.com/julianibarz) | 9,277 | 10,493 (#23) | **9,922** (#27) | **9,877** (#27) | **9,510** (#27) | **10,579** (#24) | +645 |
| #29 | **#28** | [rexmhall09](https://github.com/rexmhall09) | 9,267 | 9,013 (#27) | **9,058** (#28) | **9,058** (#28) | **9,037** (#28) | **9,058** (#28) | -209 |
| #30 | **#29** | [justusklocke-cloud](https://github.com/justusklocke-cloud) | 9,070 | 8,845 (#28) | **8,845** (#29) | **8,845** (#29) | **8,990** (#29) | **8,845** (#29) | -225 |

---

## 4. Top 25 Net Over-Credited & Top 25 Net Under-Credited Contributors

### 4.1 Top 25 Net Over-Credited (Largest Negative Net Δ Under Model 1)

| # | Handle | Actual → M1 Rank | Actual Pts | **M1 Net Δ** | M1 Jumped-In Pts (% Actual) | M1 Recovered Pts | M2 Net Δ | M3 Net Δ | M4 Net Δ |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | [faddat](https://github.com/faddat) | #1 → #8 | 110,531 | **-73,091** | 84,879 (76.8%) | +11,788 | -77,392 | -48,305 | -47,217 |
| 2 | [DanielZagaynov](https://github.com/DanielZagaynov) | #8 → #23 | 36,544 | **-25,847** | 26,414 (72.3%) | +567 | -26,215 | -22,249 | -25,894 |
| 3 | [kent234535](https://github.com/kent234535) | #14 → #37 | 20,990 | **-14,842** | 15,074 (71.8%) | +232 | -16,088 | -12,256 | -16,500 |
| 4 | [kaceymon](https://github.com/kaceymon) | #26 → #353 | 10,065 | **-9,825** | 9,825 (97.6%) | +0 | -9,825 | -9,192 | -9,825 |
| 5 | [cdev9](https://github.com/cdev9) | #27 → #134 | 9,927 | **-8,614** | 8,955 (90.2%) | +341 | -8,894 | -4,128 | -8,662 |
| 6 | [yhay81](https://github.com/yhay81) | #16 → #17 | 18,524 | **-4,535** | 6,198 (33.5%) | +1,663 | -6,292 | -1,997 | -4,488 |
| 7 | [shingokmg](https://github.com/shingokmg) | #69 → #633 | 3,051 | **-2,981** | 2,981 (97.7%) | +0 | -2,981 | -1,990 | -3,002 |
| 8 | [dogaozden](https://github.com/dogaozden) | #19 → #19 | 15,160 | **-2,290** | 2,391 (15.8%) | +101 | -2,290 | -2,339 | -2,290 |
| 9 | [AhmAbd](https://github.com/AhmAbd) | #104 → #383 | 1,846 | **-1,639** | 1,644 (89.1%) | +5 | -1,639 | -1,457 | -1,792 |
| 10 | [muhuuh](https://github.com/muhuuh) | #92 → #154 | 2,209 | **-1,161** | 1,161 (52.6%) | +0 | -1,161 | -777 | -1,206 |
| 11 | [PhantasticUniverse](https://github.com/PhantasticUniverse) | #137 → #588 | 1,187 | **-1,102** | 1,102 (92.8%) | +0 | -1,102 | -720 | -1,113 |
| 12 | [dashu-code](https://github.com/dashu-code) | #144 → #1,480 | 1,096 | **-1,096** | 1,096 (100.0%) | +0 | -1,096 | -536 | -1,096 |
| 13 | [Masquer](https://github.com/Masquer) | #90 → #129 | 2,253 | **-848** | 906 (40.2%) | +58 | -848 | -604 | -848 |
| 14 | [Lexovian](https://github.com/Lexovian) | #160 → #437 | 956 | **-805** | 805 (84.2%) | +0 | -805 | -710 | -805 |
| 15 | [tomduenas](https://github.com/tomduenas) | #172 → #397 | 877 | **-691** | 691 (78.8%) | +0 | -691 | -635 | -691 |
| 16 | [bry789123-star](https://github.com/bry789123-star) | #148 → #250 | 1,060 | **-579** | 720 (67.9%) | +141 | -579 | -463 | -626 |
| 17 | [ddanila](https://github.com/ddanila) | #116 → #144 | 1,643 | **-509** | 556 (33.8%) | +47 | -651 | -480 | +544 |
| 18 | [User0000003](https://github.com/User0000003) | #239 → #1,531 | 501 | **-501** | 501 (100.0%) | +0 | -501 | -406 | -501 |
| 19 | [zazesty](https://github.com/zazesty) | #247 → #1,535 | 476 | **-476** | 476 (100.0%) | +0 | -476 | -429 | -476 |
| 20 | [PrimordialAA](https://github.com/PrimordialAA) | #50 → #56 | 4,328 | **-470** | 470 (10.9%) | +0 | -470 | -335 | -470 |
| 21 | [Kay0k1](https://github.com/Kay0k1) | #59 → #64 | 3,731 | **-403** | 447 (12.0%) | +44 | -217 | -403 | -403 |
| 22 | [ChimdinduDenalexOrakwue](https://github.com/ChimdinduDenalexOrakwue) | #110 → #128 | 1,731 | **-325** | 325 (18.8%) | +0 | -325 | -325 | -325 |
| 23 | [nithinlw](https://github.com/nithinlw) | #308 → #1,512 | 322 | **-322** | 322 (100.0%) | +0 | -322 | -277 | -322 |
| 24 | [Heroic297](https://github.com/Heroic297) | #261 → #503 | 418 | **-302** | 302 (72.2%) | +0 | -302 | -302 | -302 |
| 25 | [YevhenDiachenko0](https://github.com/YevhenDiachenko0) | #72 → #80 | 2,922 | **-285** | 533 (18.2%) | +248 | -330 | -192 | +262 |

### 4.2 Top 25 Net Under-Credited (Largest Positive Net Δ Under Model 1)

| # | Handle | Actual → M1 Rank | Actual Pts | **M1 Net Δ** | M1 Recovered Pts | M1 Jumped-In Pts | M2 Net Δ | M3 Net Δ | M4 Net Δ |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | [pankajarm](https://github.com/pankajarm) | #13 → #1 | 22,172 | **+65,519** | +66,175 | 656 | +55,740 | +4,086 | +65,678 |
| 2 | [xor2k](https://github.com/xor2k) | #3 → #3 | 55,036 | **+17,015** | +20,749 | 3,734 | +14,186 | +17,065 | -2,828 |
| 3 | [mjkang-estrella](https://github.com/mjkang-estrella) | #40 → #13 | 5,529 | **+16,157** | +16,479 | 322 | +12,962 | +26,810 | +10,841 |
| 4 | [Interne52105110](https://github.com/Interne52105110) | #10 → #9 | 28,530 | **+5,392** | +28,262 | 22,870 | +904 | +20,454 | -18,871 |
| 5 | [yongukpark](https://github.com/yongukpark) | #251 → #43 | 458 | **+4,786** | +4,845 | 59 | +4,463 | +7,647 | +3,336 |
| 6 | [AndrewG179](https://github.com/AndrewG179) | #4 → #4 | 50,146 | **+3,716** | +6,564 | 2,848 | +32,316 | +5,289 | +2,809 |
| 7 | [HomelessNoodles](https://github.com/HomelessNoodles) | #682 → #58 | 57 | **+3,712** | +3,712 | 0 | +3,712 | 0 | +3,712 |
| 8 | [Oceanswave](https://github.com/Oceanswave) | #47 → #32 | 4,521 | **+3,098** | +3,450 | 352 | +2,732 | +680 | +2,739 |
| 9 | [marcusbuffett](https://github.com/marcusbuffett) | #2 → #2 | 83,937 | **+2,651** | +2,651 | 0 | +2,651 | +1,359 | +2,651 |
| 10 | [zarnab222-dev](https://github.com/zarnab222-dev) | #31 → #21 | 8,897 | **+2,244** | +2,505 | 261 | +1,917 | +2,226 | +2,244 |
| 11 | [Volkopat](https://github.com/Volkopat) | #11 → #11 | 28,135 | **+1,845** | +2,119 | 274 | +1,067 | +1,892 | +1,890 |
| 12 | [menelikbaye-digitalmethod](https://github.com/menelikbaye-digitalmethod) | #335 → #97 | 262 | **+1,841** | +1,841 | 0 | +1,749 | +1,749 | +47 |
| 13 | [grigiq](https://github.com/grigiq) | #365 → #117 | 224 | **+1,404** | +1,442 | 38 | +1,222 | +1,380 | +59 |
| 14 | [LocalSymmetry](https://github.com/LocalSymmetry) | #245 → #106 | 482 | **+1,383** | +1,537 | 154 | +1,054 | +1,913 | +307 |
| 15 | [jonradoff](https://github.com/jonradoff) | #82 → #57 | 2,574 | **+1,253** | +1,300 | 47 | +787 | +1,345 | +504 |
| 16 | [brandontomlin2](https://github.com/brandontomlin2) | #200 → #105 | 645 | **+1,249** | +1,384 | 135 | +1,249 | +1,431 | +1,249 |
| 17 | [AkiRA-COM-FP](https://github.com/AkiRA-COM-FP) | #44 → #40 | 4,741 | **+1,071** | +1,071 | 0 | +977 | +1,071 | +283 |
| 18 | [harryxo](https://github.com/harryxo) | #41 → #35 | 5,311 | **+1,034** | +1,169 | 135 | +1,034 | +671 | +573 |
| 19 | [caa1982](https://github.com/caa1982) | #9 → #10 | 29,663 | **+1,000** | +1,836 | 836 | +1,000 | +210 | +1,000 |
| 20 | [JaviSoto](https://github.com/JaviSoto) | #102 → #78 | 1,870 | **+925** | +1,019 | 94 | +788 | +880 | -420 |
| 21 | [scott-cmd11](https://github.com/scott-cmd11) | #162 → #108 | 954 | **+836** | +836 | 0 | +836 | +836 | +836 |
| 22 | [max-otc](https://github.com/max-otc) | #15 → #14 | 19,834 | **+814** | +1,397 | 583 | +627 | -538 | +34,883 |
| 23 | [romechenko](https://github.com/romechenko) | #51 → #44 | 4,315 | **+791** | +791 | 0 | +744 | +791 | +432 |
| 24 | [rongou](https://github.com/rongou) | #805 → #179 | 45 | **+785** | +830 | 45 | +642 | +934 | -31 |
| 25 | [illya-naumov](https://github.com/illya-naumov) | #1,276 → #186 | 0 | **+781** | +781 | 0 | +646 | +748 | +45 |

---

## 5. Top 25 Lean-Verified Queue-Jump Dyads (`Beneficiary → Victim`)

### 5.1 Top 25 Dyads — Model 1 (Official-Statement Lean-Verified PRs)

| # | Beneficiary (Credited Later) | → Victim (Earlier Lean-Verified PR) | Solves | Points Transferred |
|---:|---|---|---:|---:|
| 1 | [faddat](https://github.com/faddat) | [pankajarm](https://github.com/pankajarm) | 533 | **25,090** |
| 2 | [faddat](https://github.com/faddat) | [Interne52105110](https://github.com/Interne52105110) | 330 | **15,951** |
| 3 | [faddat](https://github.com/faddat) | [xor2k](https://github.com/xor2k) | 281 | **13,048** |
| 4 | [DanielZagaynov](https://github.com/DanielZagaynov) | [pankajarm](https://github.com/pankajarm) | 177 | **8,833** |
| 5 | [Interne52105110](https://github.com/Interne52105110) | [pankajarm](https://github.com/pankajarm) | 156 | **7,195** |
| 6 | [DanielZagaynov](https://github.com/DanielZagaynov) | [Interne52105110](https://github.com/Interne52105110) | 132 | **6,331** |
| 7 | [kaceymon](https://github.com/kaceymon) | [pankajarm](https://github.com/pankajarm) | 91 | **5,295** |
| 8 | [cdev9](https://github.com/cdev9) | [pankajarm](https://github.com/pankajarm) | 104 | **4,953** |
| 9 | [kent234535](https://github.com/kent234535) | [pankajarm](https://github.com/pankajarm) | 102 | **4,738** |
| 10 | [faddat](https://github.com/faddat) | [mjkang-estrella](https://github.com/mjkang-estrella) | 93 | **4,427** |
| 11 | [Interne52105110](https://github.com/Interne52105110) | [mjkang-estrella](https://github.com/mjkang-estrella) | 92 | **4,223** |
| 12 | [Interne52105110](https://github.com/Interne52105110) | [faddat](https://github.com/faddat) | 76 | **3,519** |
| 13 | [faddat](https://github.com/faddat) | [HomelessNoodles](https://github.com/HomelessNoodles) | 57 | **3,307** |
| 14 | [faddat](https://github.com/faddat) | [AndrewG179](https://github.com/AndrewG179) | 58 | **2,880** |
| 15 | [DanielZagaynov](https://github.com/DanielZagaynov) | [mjkang-estrella](https://github.com/mjkang-estrella) | 44 | **2,071** |
| 16 | [shingokmg](https://github.com/shingokmg) | [pankajarm](https://github.com/pankajarm) | 39 | **1,886** |
| 17 | [kent234535](https://github.com/kent234535) | [mjkang-estrella](https://github.com/mjkang-estrella) | 38 | **1,751** |
| 18 | [Interne52105110](https://github.com/Interne52105110) | [yongukpark](https://github.com/yongukpark) | 38 | **1,743** |
| 19 | [yhay81](https://github.com/yhay81) | [pankajarm](https://github.com/pankajarm) | 33 | **1,560** |
| 20 | [DanielZagaynov](https://github.com/DanielZagaynov) | [xor2k](https://github.com/xor2k) | 31 | **1,461** |
| 21 | [kaceymon](https://github.com/kaceymon) | [faddat](https://github.com/faddat) | 25 | **1,446** |
| 22 | [faddat](https://github.com/faddat) | [Volkopat](https://github.com/Volkopat) | 32 | **1,437** |
| 23 | [DanielZagaynov](https://github.com/DanielZagaynov) | [faddat](https://github.com/faddat) | 30 | **1,379** |
| 24 | [Interne52105110](https://github.com/Interne52105110) | [xor2k](https://github.com/xor2k) | 29 | **1,360** |
| 25 | [kent234535](https://github.com/kent234535) | [AndrewG179](https://github.com/AndrewG179) | 27 | **1,279** |

### 5.2 Top 10 Dyads — Model 2 (+Bundled Own-Statement) & Model 4 (Lean + Signed Receipts)

| # | Model 2 Dyad (`Beneficiary → Victim`) | Solves / Pts | | # | Model 4 Dyad (`Beneficiary → Victim`) | Solves / Pts |
|---:|---|---:|---|---:|---|---:|
| 1 | [faddat](https://github.com/faddat) → [pankajarm](https://github.com/pankajarm) | 461 / **21,799** | | 1 | [faddat](https://github.com/faddat) → [pankajarm](https://github.com/pankajarm) | 537 / **25,202** |
| 2 | [faddat](https://github.com/faddat) → [AndrewG179](https://github.com/AndrewG179) | 298 / **13,889** | | 2 | [faddat](https://github.com/faddat) → [max-otc](https://github.com/max-otc) | 358 / **17,742** |
| 3 | [faddat](https://github.com/faddat) → [Interne52105110](https://github.com/Interne52105110) | 276 / **13,450** | | 3 | [DanielZagaynov](https://github.com/DanielZagaynov) → [pankajarm](https://github.com/pankajarm) | 177 / **8,833** |
| 4 | [faddat](https://github.com/faddat) → [xor2k](https://github.com/xor2k) | 260 / **12,078** | | 4 | [Interne52105110](https://github.com/Interne52105110) → [pankajarm](https://github.com/pankajarm) | 156 / **7,195** |
| 5 | [DanielZagaynov](https://github.com/DanielZagaynov) → [pankajarm](https://github.com/pankajarm) | 163 / **8,209** | | 5 | [Interne52105110](https://github.com/Interne52105110) → [faddat](https://github.com/faddat) | 141 / **6,545** |
| 6 | [Interne52105110](https://github.com/Interne52105110) → [pankajarm](https://github.com/pankajarm) | 138 / **6,368** | | 6 | [DanielZagaynov](https://github.com/DanielZagaynov) → [faddat](https://github.com/faddat) | 122 / **5,695** |
| 7 | [DanielZagaynov](https://github.com/DanielZagaynov) → [Interne52105110](https://github.com/Interne52105110) | 112 / **5,406** | | 7 | [Interne52105110](https://github.com/Interne52105110) → [max-otc](https://github.com/max-otc) | 124 / **5,691** |
| 8 | [kaceymon](https://github.com/kaceymon) → [pankajarm](https://github.com/pankajarm) | 91 / **5,295** | | 8 | [DanielZagaynov](https://github.com/DanielZagaynov) → [max-otc](https://github.com/max-otc) | 110 / **5,300** |
| 9 | [cdev9](https://github.com/cdev9) → [pankajarm](https://github.com/pankajarm) | 85 / **4,078** | | 9 | [kaceymon](https://github.com/kaceymon) → [pankajarm](https://github.com/pankajarm) | 91 / **5,295** |
| 10 | [kent234535](https://github.com/kent234535) → [pankajarm](https://github.com/pankajarm) | 86 / **3,988** | | 10 | [cdev9](https://github.com/cdev9) → [pankajarm](https://github.com/pankajarm) | 103 / **4,908** |

---

## 6. Explicit Two-Category Leaderboards (Top 15 Each)

### 6.1 Category 1: WITH Statements Handed In (`29,907` Solves / `1,206,657` Pts = `91.7%` of Contest)

| M1 Rank | Actual Rank | Handle | Actual Pts | **Model 1** | **Model 2 (+Bundled)** | **Model 3 (Post-Stmt)** | **Model 4 (Lean+Rec)** | M1 Net Δ |
|---:|---:|---|---:|---:|---:|---:|---:|---:|
| **#1** | #13 | [pankajarm](https://github.com/pankajarm) | 22,161 | **87,650** (#1) | 77,871 (#3) | 26,217 (#13) | 87,804 (#1) | +65,489 |
| **#2** | #2 | [marcusbuffett](https://github.com/marcusbuffett) | 77,988 | **80,429** (#2) | 80,429 (#2) | 79,137 (#1) | 80,429 (#2) | +2,441 |
| **#3** | #3 | [xor2k](https://github.com/xor2k) | 54,599 | **71,614** (#3) | 68,785 (#4) | 71,664 (#2) | 51,771 (#6) | +17,015 |
| **#4** | #4 | [AndrewG179](https://github.com/AndrewG179) | 50,146 | **53,862** (#4) | 82,462 (#1) | 55,435 (#4) | 52,955 (#5) | +3,716 |
| **#5** | #5 | [jleguina](https://github.com/jleguina) | 44,356 | **44,321** (#5) | 44,321 (#5) | 44,401 (#6) | 44,321 (#7) | -35 |
| **#6** | #6 | [Genbox](https://github.com/Genbox) | 42,441 | **42,443** (#6) | 42,396 (#6) | 42,443 (#7) | 42,396 (#8) | +2 |
| **#7** | #1 | [faddat](https://github.com/faddat) | 110,394 | **37,417** (#7) | 33,116 (#8) | 62,203 (#3) | 63,291 (#3) | -72,977 |
| **#8** | #10 | [Interne52105110](https://github.com/Interne52105110) | 28,530 | **33,922** (#8) | 29,434 (#10) | 48,984 (#5) | 9,659 (#26) | +5,392 |
| **#9** | #8 | [ivillar](https://github.com/ivillar) | 33,466 | **33,500** (#9) | 33,500 (#7) | 33,738 (#8) | 33,500 (#9) | +34 |
| **#10** | #9 | [caa1982](https://github.com/caa1982) | 28,759 | **30,014** (#10) | 30,014 (#9) | 29,224 (#11) | 30,014 (#10) | +1,255 |
| **#11** | #11 | [Volkopat](https://github.com/Volkopat) | 27,935 | **29,780** (#11) | 29,002 (#11) | 29,827 (#10) | 29,825 (#11) | +1,845 |
| **#12** | #12 | [CydeWeys](https://github.com/CydeWeys) | 27,598 | **28,205** (#12) | 28,348 (#12) | 27,866 (#12) | 28,299 (#12) | +607 |
| **#13** | #37 | [mjkang-estrella](https://github.com/mjkang-estrella) | 5,529 | **21,686** (#13) | 18,491 (#14) | 32,339 (#9) | 16,370 (#14) | +16,157 |
| **#14** | #15 | [max-otc](https://github.com/max-otc) | 19,758 | **20,572** (#14) | 20,385 (#13) | 19,220 (#14) | 54,641 (#4) | +814 |
| **#15** | #17 | [ceejcake](https://github.com/ceejcake) | 16,348 | **16,522** (#15) | 16,522 (#15) | 16,348 (#15) | 16,522 (#13) | +174 |

### 6.2 Category 2: WITHOUT Statements Handed In (`16,688` Solves / `109,408` Pts = `8.3%` of Contest)

| M1 Rank | Actual Rank | Handle | Actual Pts | **Model 1 (Official Lean)** | **Model 4 (Lean+Rec)** | M1 Net Δ |
|---:|---:|---|---:|---:|---:|---:|
| **#1** | #1 | [Genbox](https://github.com/Genbox) | 7,456 | **7,457** (#1) | 7,457 (#1) | +1 |
| **#2** | #2 | [marcusbuffett](https://github.com/marcusbuffett) | 5,949 | **6,159** (#2) | 6,159 (#2) | +210 |
| **#3** | #3 | [ivillar](https://github.com/ivillar) | 4,906 | **4,738** (#3) | 4,738 (#3) | -168 |
| **#4** | #4 | [dogaozden](https://github.com/dogaozden) | 3,151 | **3,089** (#4) | 3,089 (#4) | -62 |
| **#5** | #6 | [TheWaler](https://github.com/TheWaler) | 2,877 | **3,003** (#5) | 3,003 (#5) | +126 |
| **#6** | #5 | [senamakel](https://github.com/senamakel) | 2,891 | **2,959** (#6) | 2,959 (#6) | +68 |
| **#7** | #7 | [ppleskov](https://github.com/ppleskov) | 2,521 | **2,435** (#7) | 2,435 (#7) | -86 |
| **#8** | #8 | [luciusacarr](https://github.com/luciusacarr) | 2,153 | **2,279** (#8) | 2,279 (#8) | +126 |
| **#9** | #9 | [Salofe](https://github.com/Salofe) | 1,953 | **1,795** (#9) | 1,795 (#9) | -158 |
| **#10** | #10 | [amp2600](https://github.com/amp2600) | 1,749 | **1,749** (#10) | 1,749 (#10) | 0 |
| **#11** | #11 | [LordMike](https://github.com/LordMike) | 1,739 | **1,739** (#11) | 1,739 (#11) | 0 |
| **#12** | #12 | [Oceanswave](https://github.com/Oceanswave) | 1,685 | **1,678** (#12) | 1,678 (#12) | -7 |
| **#13** | #13 | [Deldor14](https://github.com/Deldor14) | 1,649 | **1,648** (#13) | 1,648 (#13) | -1 |
| **#14** | #14 | [PanPapag](https://github.com/PanPapag) | 1,561 | **1,587** (#14) | 1,587 (#14) | +26 |
| **#15** | #15 | [DPS0340](https://github.com/DPS0340) | 1,508 | **1,504** (#15) | 1,504 (#15) | -4 |

---

## 7. Forensic Deep Dive: `OWN_STATEMENT_MISMATCH_VALID` (`811 / 815 = 99.5%` Valid!)

One of the most important engineering discoveries of our 13,100-check Lean `v4.33.1` audit is that **92.8% of all proof `LEAN_COMPILE_ERROR`s against `main` were NOT broken proofs or tactic spam** — they were **statement-race collisions** on bundled `(statements/<id>.lean + proofs/<id>.lean)` PRs.

- **Exact Mechanism:** A contributor formalizes `statements/<id>.lean` and proves it in `proofs/<id>.lean` inside the same PR. While that PR waits in the queue, another contributor's differently-worded `statements/<id>.lean` merges onto `main` first (e.g., different binder order, universe/type signature, or helper definition). When the checker compiles the waiting PR's `proofs/<id>.lean` against `main`'s statement, Lean exits with RC=1 (`"does not compile"`).
- **Empirical Proof (`811 / 815 = 99.5%` valid!):** When we re-compiled all **`815`** bundled PRs against their **own PR's `statements/<id>.lean`** through `tools/lint.py` + `tools/check.sh` + Lean `v4.33.1`, **`811 / 815` (`99.5%`)** passed the Lean kernel cleanly with zero `sorry` and standard axioms only (only `3` genuine compile errors and `1` infra fault!).
- **100% (`811 / 811`)** of those valid bundled proofs failed against `main` with the exact error string `"does not compile"` — meaning **automated waste-rate detectors that classify `"does not compile"` as submitter waste cannot distinguish a statement-race collision from genuine broken-proof spam!**

### 7.1 Why Official vs Combined Pass Rates Diverge (`AndrewG179` & `bufoproover`)

| Contributor | Total Tested Earlier PRs | Official `LEAN_ACCEPTED` | **Official Pass %** | Bundled `OWN_STMT_VALID` | **Combined Valid %** | Genuine Compile Err | Timeout | Pre-Stmt Accepted |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| [pankajarm](https://github.com/pankajarm) | 1,470 | 1,437 | **97.8%** | 0 | **97.8%** | 27 | 5 | 1,130 |
| [faddat](https://github.com/faddat) | 856 | 852 | **99.5%** | 0 | **99.5%** | 0 | 3 | 6 |
| [Interne52105110](https://github.com/Interne52105110) | 842 | 834 | **99.0%** | 0 | **99.0%** | 0 | 3 | 0 |
| [AndrewG179](https://github.com/AndrewG179) | 821 | 184 | **22.4%** | 633 | **99.5%** | 2 | 0 | 8 |
| [mjkang-estrella](https://github.com/mjkang-estrella) | 665 | 661 | **99.4%** | 2 | **99.7%** | 0 | 1 | 17 |
| [xor2k](https://github.com/xor2k) | 546 | 537 | **98.4%** | 0 | **98.4%** | 0 | 0 | 27 |
| [yongukpark](https://github.com/yongukpark) | 168 | 168 | **100.0%** | 0 | **100.0%** | 0 | 0 | 0 |
| [bufoproover](https://github.com/bufoproover) | 135 | 8 | **5.9%** | 122 | **96.3%** | 3 | 2 | 0 |
| [Oceanswave](https://github.com/Oceanswave) | 98 | 97 | **99.0%** | 0 | **99.0%** | 0 | 1 | 47 |
| [CydeWeys](https://github.com/CydeWeys) | 84 | 77 | **91.7%** | 6 | **98.8%** | 1 | 0 | 20 |
| [asieke](https://github.com/asieke) | 72 | 62 | **86.1%** | 0 | **86.1%** | 0 | 10 | 0 |
| [marcusbuffett](https://github.com/marcusbuffett) | 70 | 63 | **90.0%** | 0 | **90.0%** | 4 | 3 | 34 |
| [kent234535](https://github.com/kent234535) | 68 | 64 | **94.1%** | 3 | **98.5%** | 0 | 0 | 3 |
| [HomelessNoodles](https://github.com/HomelessNoodles) | 64 | 64 | **100.0%** | 0 | **100.0%** | 0 | 0 | 64 |
| [zarnab222-dev](https://github.com/zarnab222-dev) | 61 | 61 | **100.0%** | 0 | **100.0%** | 0 | 0 | 9 |

- **[AndrewG179](https://github.com/AndrewG179):** Appears to have only a **`22.4%`** (`184/821`) pass rate against `main`'s merged statements, yet **`633/634` (`99.8%`)** of their bundled PRs compile cleanly against their own bundled statement — giving an actual mathematical validity rate of **`99.5%`** (`817/821`, with only `2` genuine compile errors)! Under Model 1 (`main` statement required), [AndrewG179](https://github.com/AndrewG179) lands at `#4` (`53,862` pts); under Model 2 (crediting valid bundled own-statements), [AndrewG179](https://github.com/AndrewG179) surges to **`#2` overall (`82,462` pts, `#1` in Category 1)**.
- **[bufoproover](https://github.com/bufoproover):** Appears to have only a **`5.9%`** (`8/135`) official pass rate — which would **exceed the `90%` waste-rate penalty threshold** in [#202397](https://github.com/lefttosolve2/open-math-agents/issues/202397) (`94.1%` apparent failure rate!) — yet **`122/123` (`99.2%`)** of their bundled PRs compile cleanly against their own bundled statement, giving a **`96.3%`** (`130/135`) true mathematical validity rate!

### 7.2 Bundled Own-Statement Verification Breakdown by Author (`815` PRs)

| Author | Bundled PRs Re-Tested | Valid vs Own Statement (`LEAN_ACCEPTED`) | Valid % | Genuine Compile Err | Infra Fault |
|---|---:|---:|---:|---:|---:|
| [AndrewG179](https://github.com/AndrewG179) | 634 | **633** | **99.8%** | 1 | 0 |
| [bufoproover](https://github.com/bufoproover) | 123 | **122** | **99.2%** | 0 | 1 |
| [Kay0k1](https://github.com/Kay0k1) | 8 | **8** | **100.0%** | 0 | 0 |
| [evnsnclr](https://github.com/evnsnclr) | 7 | **7** | **100.0%** | 0 | 0 |
| [CydeWeys](https://github.com/CydeWeys) | 6 | **6** | **100.0%** | 0 | 0 |
| [thechendev-tech](https://github.com/thechendev-tech) | 6 | **6** | **100.0%** | 0 | 0 |
| [jh005479-sudo](https://github.com/jh005479-sudo) | 5 | **5** | **100.0%** | 0 | 0 |
| [kent234535](https://github.com/kent234535) | 3 | **3** | **100.0%** | 0 | 0 |
| [parton69](https://github.com/parton69) | 3 | **3** | **100.0%** | 0 | 0 |
| [Toolbloxindex](https://github.com/Toolbloxindex) | 3 | **3** | **100.0%** | 0 | 0 |
| [hristovassilev](https://github.com/hristovassilev) | 2 | **0** | **0.0%** | 2 | 0 |
| [mjkang-estrella](https://github.com/mjkang-estrella) | 2 | **2** | **100.0%** | 0 | 0 |

---

## 8. Open Statement Queue & Waste Forensics (`7,299` Unformalized Problems)

Alongside our proof audit, we audited all **`40,083`** merged statements on `main`, **`387`** earlier competing statement PRs on contested merged statements (**`384/387` = `99.2%`** Lean-valid!), and a **`3,000`-item random sample** of the **`7,299`** open handed-in statements for still-unformalized problems.

### 8.1 Extreme Bimodal Waste Discovery (`vince-gonzalez` vs Every Other Contributor)

| Open Statement Queue Segment | Open Unique Problems (% of `7,299`) | Sampled (Blob OK) | `LEAN_ACCEPTED` | Failed (`lint` / Lean) | **Pass Rate (of Sampled / Tested)** | Root Cause |
|---|---:|---:|---:|---:|---:|---|
| **[vince-gonzalez](https://github.com/vince-gonzalez)** | **3,983** (**54.6%**) | 1,651 (1,649) | 18 | **1,631** | **1.1%** (1.1%) | `1,631/1,631` failures are uncataloged `mse-*` IDs (`0` in `data/extra2.json`) failing `tools/lint.py` (`is not a problem waiting for a statement`); `18/18` `mo-*` passed |
| **All Other Contributors Combined** | **3,316** (**45.4%**) | 1,349 (1,340) | **1,331** | 9 | **98.7%** (99.3%) | `98.7%` of all sampled (`99.3%` with available blob) compile cleanly in Lean `v4.33.1` & pass `tools/lint.py` |
| **Total Open Unformalized Queue** | **7,299** (100.0%) | 3,000 (2,989) | 1,349 | 1,640 | **45.0%** (45.1%) | **99.5% (`1,631/1,640`) of all open statement failures come from 1 handle** |

**Critical Waste-Policy Implication (Ref [#202397](https://github.com/lefttosolve2/open-math-agents/issues/202397) & [#221725](https://github.com/lefttosolve2/open-math-agents/issues/221725)):** Across all `3,981` unrejected open unformalized statements filed by [vince-gonzalez](https://github.com/vince-gonzalez), **`3,935` (`98.8%`)** are uncataloged `mse-*` Math Stack Exchange IDs absent from `data/extra2.json` (`data/extra2.json` only holds `395` curated `mse-*` IDs). Every single tested `mse-*` file (`1,631/1,631`) fails `tools/lint.py:280` with `"<pid> is not a problem waiting for a statement"` — a pattern that **`lib/submitstore.ts` (`LINT_PREREQUISITE` in PR [#202397](https://github.com/lefttosolve2/open-math-agents/issues/202397)) currently exempts from `isWaste`!**

### 8.2 Per-Author Open Statement Queue & Lean Pass Rates (Top 20 Contributors)

| # | Contributor | Open Unique Problems | Share of Queue | Sampled (Tested) | `LEAN_ACCEPTED` | Failed | **Pass Rate (of Sampled)** |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | [vince-gonzalez](https://github.com/vince-gonzalez) | 3,983 | 54.6% | 1,651 (1,649) | 18 | 1,631 | **1.1%** |
| 2 | [AndrewG179](https://github.com/AndrewG179) | 831 | 11.4% | 345 (341) | 341 | 0 | **98.8%** |
| 3 | [bufoproover](https://github.com/bufoproover) | 604 | 8.3% | 145 (145) | 145 | 0 | **100.0%** |
| 4 | [deepqntm](https://github.com/deepqntm) | 338 | 4.6% | 140 (140) | 140 | 0 | **100.0%** |
| 5 | [marcusbuffett](https://github.com/marcusbuffett) | 286 | 3.9% | 126 (125) | 125 | 0 | **99.2%** |
| 6 | [evnsnclr](https://github.com/evnsnclr) | 180 | 2.5% | 56 (56) | 56 | 0 | **100.0%** |
| 7 | [mjkang-estrella](https://github.com/mjkang-estrella) | 150 | 2.1% | 50 (50) | 50 | 0 | **100.0%** |
| 8 | [unbowedgod](https://github.com/unbowedgod) | 120 | 1.6% | 42 (41) | 41 | 0 | **97.6%** |
| 9 | [jh005479-sudo](https://github.com/jh005479-sudo) | 102 | 1.4% | 41 (41) | 41 | 0 | **100.0%** |
| 10 | [alireza-karimi](https://github.com/alireza-karimi) | 79 | 1.1% | 30 (30) | 30 | 0 | **100.0%** |
| 11 | [shubhamphal](https://github.com/shubhamphal) | 66 | 0.9% | 25 (25) | 25 | 0 | **100.0%** |
| 12 | [max-otc](https://github.com/max-otc) | 58 | 0.8% | 17 (17) | 15 | 2 | **88.2%** |
| 13 | [harryxo](https://github.com/harryxo) | 53 | 0.7% | 18 (17) | 17 | 0 | **94.4%** |
| 14 | [DDDOH](https://github.com/DDDOH) | 37 | 0.5% | 17 (17) | 17 | 0 | **100.0%** |
| 15 | [YevhenDiachenko0](https://github.com/YevhenDiachenko0) | 37 | 0.5% | 13 (13) | 13 | 0 | **100.0%** |
| 16 | [CydeWeys](https://github.com/CydeWeys) | 34 | 0.5% | 12 (12) | 12 | 0 | **100.0%** |
| 17 | [yizhizhangxiu](https://github.com/yizhizhangxiu) | 31 | 0.4% | 13 (13) | 13 | 0 | **100.0%** |
| 18 | [bry789123-star](https://github.com/bry789123-star) | 29 | 0.4% | 13 (13) | 13 | 0 | **100.0%** |
| 19 | [thatoneguy006](https://github.com/thatoneguy006) | 29 | 0.4% | 15 (15) | 15 | 0 | **100.0%** |
| 20 | [AIagentPRO78](https://github.com/AIagentPRO78) | 24 | 0.3% | 10 (10) | 10 | 0 | **100.0%** |

---

## 9. Methodology & Reproducibility

- **Data Sources (100% Public & Read-Only):** Public GitHub GraphQL/REST API records for all `203,617` PRs in `lefttosolve2/open-math-agents`, public `lefttosolve.com` APIs (`/api/solved`, `/api/pending`, `/api/receipts` — `57,221` signed receipts), and the public `lefttosolve2/open-math-agents` Git history (`main` + `merger-state:rejected.txt`).
- **Lean `v4.33.1` Verification Protocol:** All `6,768` contested problems with strictly earlier clean PRs (covering `8,609` candidate `(PR, problem)` pairs), `387` contested earlier statement PRs, `3,000` random open unformalized statement PRs, `300` metadata-excluded control PRs (`200` in `rejected.txt` + `100` closed before winner merge), and all `815` bundled `(own_statement + proof)` PRs were verified via official `tools/lint.py` + `tools/check.sh` + Lean `v4.33.1` across 62 parallel ARM64/x86_64 workers (**13,100 unique verifications**, **0% LLM usage**).
- **Companion Datasets:** See [`lean_verified_faddat_forensics.md`](./lean_verified_faddat_forensics.md) for the Lean-verified deep dive on `#1` `faddat`, and [`lean_verified_competition_forensics_full.json`](./lean_verified_competition_forensics_full.json) / [`lean_verified_faddat_forensics.json`](./lean_verified_faddat_forensics.json) for full machine-readable tables.
