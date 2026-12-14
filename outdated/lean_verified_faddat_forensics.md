> **Outdated / Archived Notice (`2026-12-14`):**
> This file has been moved to `outdated/lean_verified_faddat_forensics.md` to match renaming GitHub issue [lefttosolve2/open-math-agents#219053](https://github.com/lefttosolve2/open-math-agents/issues/219053) on `2026-12-08` to *"Title edited: Outdated Post about Queue Skipping"*. This note has been introduced as a protective measure against out-of-context citation of this repository.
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

*Original archived document text from `2026-12-07 (updated 2026-12-08)` begins below (preserved unchanged):*

# Lean-Verified Point Forensics Audit: [faddat](https://github.com/faddat) (`3,143` Solves / `110,531` Pts)

**Generated:** `2026-12-07T20:09:03.861331+00:00`  
**Verification Engine:** Official `tools/lint.py` + `tools/check.sh` + Lean `leanprover/lean4:v4.33.1` kernel & axiom audit (`propext`, `Classical.choice`, `Quot.sound`; zero `sorry`, zero custom axioms, statement guard enforced) across **13,100** unique Lean verifications (**12,285** official-statement checks + **815** bundled own-statement checks).  
**Snapshot Alignment:** Covers 100% of [faddat](https://github.com/faddat)'s **`3,143` credited solves** (`2,273` full problems + `870` reduction steps; **`110,531` pts**) in the complete `46,599`-solve / `1,316,129`-pt contest snapshot (updating our earlier `3,080`-solve / `108,416`-pt blob-only snapshot in [#219053](https://github.com/lefttosolve2/open-math-agents/issues/219053) with full Lean `v4.33.1` kernel verification).

---

## 1. Executive Headline: Zero Metadata Guesswork — Pure Lean `v4.33.1` Kernel Proofs

When every earlier competing PR against [faddat](https://github.com/faddat)'s credited solves is compiled end-to-end through Lean `v4.33.1` + `tools/lint.py` + `tools/check.sh` — and [faddat](https://github.com/faddat) is given **full symmetric credit** for their own earlier Lean-verified PRs (`852/856` = **`99.5%`** pass rate!) and earlier signed site receipts — [faddat](https://github.com/faddat)'s `#1` rank collapses under **every single Lean-verified model**:

| Attribution Model | Displaced `faddat` Solves | Displaced `faddat` Pts (% of `110,531`) | Remaining Own Credited Pts | `faddat` Recovered Earlier Pts | **Net Fair Score** | **Net Δ** | **Fair Rank (Overall / Cat 1)** | Distinct Victims | Median / p90 Lag |
|---|---:|---:|---:|---:|---:|---:|---|---:|---|
| **Model 1: Official-Stmt Lean First (PR-Only)** | **2,174** (69.2%) | **84,879** (76.8%) | 25,652 | +11,788 (396) | **37,440** | -73,091 | **#8** / **#7** | 178 | 3.25d / 5.91d |
| **Model 2: +Valid Bundled Own-Statement** | **2,242** (71.3%) | **88,001** (79.6%) | 22,530 | +10,609 (370) | **33,139** | -77,392 | **#8** / **#8** | 181 | 3.88d / 5.86d |
| **Model 3: Strict Post-Stmt Queue Race** | **1,772** (56.4%) | **65,411** (59.2%) | 45,120 | +17,106 (506) | **62,226** | -48,305 | **#3** / **#3** | 164 | 2.53d / 5.81d |
| **Model 4: Official Lean PRs + Signed Receipts** | **1,910** (60.8%) | **73,232** (66.2%) | 37,299 | +26,015 (720) | **63,314** | -47,217 | **#3** / **#3** | 174 | 4.01d / 6.00d |
| *Baseline: Pre-Lean Metadata FIFO* | **2,045** (65.1%) | **79,167** (71.6%) | 31,364 | +21,874 (630) | **53,238** | -57,293 | **#5** / **#5** | 180 | 4.16d / 5.99d |

### Key Lean-Verified Findings
1. **Over three-quarters of [faddat](https://github.com/faddat)'s credited points beat a Lean `v4.33.1` kernel-verified earlier PR:** Under **Model 1** (official `main` statements only, PR-only), **`2,174` / `3,143` solves (69.2%)** totaling **`84,879` pts (76.8%)** had a strictly earlier competing PR that compiled cleanly under Lean `v4.33.1` with zero `sorry` and standard axioms only. Even after restoring **`+11,788` pts** (`396` solves) where [faddat](https://github.com/faddat) was the earliest Lean-verified solver, [faddat](https://github.com/faddat) drops from **`#1` (`110,531` pts)** to **`#8` (`37,440` pts, `-73,091` net)**.
2. **Including valid bundled `(own_statement + proof)` PRs (Model 2) widens the loss:** Adding earlier PRs verified clean against their own bundled `statements/<id>.lean` (`OWN_STATEMENT_MISMATCH_VALID`) brings displaced solves to **`2,242` (71.3%)** / **`88,001` pts (79.6%)**, dropping [faddat](https://github.com/faddat) to **`#8` (`33,139` pts, `-77,392` net)**.
3. **Even under the strict Post-Statement Queue Race (Model 3):** Excluding every pre-statement-merge PR (`659` solves / `32,671` pts), **`1,772` solves (56.4%)** totaling **`65,411` pts (59.2%)** STILL overtook a strictly earlier Lean-verified official-statement PR filed *after* `main`'s statement had already merged — dropping [faddat](https://github.com/faddat) to **`#3` (`62,226` pts)**.
4. **Even crediting all of [faddat](https://github.com/faddat)'s own signed site receipts (Model 4):** Giving [faddat](https://github.com/faddat) full timestamp credit for all earlier `/api/receipts` (`558` contested solves saved by earlier self-receipts/PRs), **`1,910` solves (60.8%)** / **`73,232` pts (66.2%)** STILL lost to an earlier Lean-verified PR or signed site receipt from another contributor — dropping [faddat](https://github.com/faddat) to **`#3` (`63,314` pts, `-47,217` net)**.
5. **Conservative lower bound confirmed:** Our Lean control audit of metadata-excluded PRs found **`176/200` (88.0%)** valid in `rejected.txt` and **`88/100` (88.0%)** valid in closed-before-merge PRs. Thus the Lean-verified displacement numbers above are a **strict conservative lower bound**.

---

## 2. Lean `v4.33.1` Verdict Proof Quality on Earlier PRs Competing Against `faddat`

Out of [faddat](https://github.com/faddat)'s `3,143` credited solves, **`2,469` solves (`95,013` pts)** had at least one strictly earlier metadata-clean GitHub PR (plus `83` solves / `3,973` pts with an earlier receipt only). Every single contested PR was verified in Lean `v4.33.1`:

| Lean `v4.33.1` Forensic Verdict | Earliest Candidate PRs | % of Earliest | All Tested Earlier PRs | % of All Tested |
|---|---:|---:|---:|---:|
| `LEAN_ACCEPTED` | 2,138 | 86.6% | 2,924 | 89.3% |
| `OWN_STATEMENT_MISMATCH_VALID` | 283 | 11.5% | 295 | 9.0% |
| `OWN_STATEMENT_MISMATCH_BROKEN` | 1 | 0.0% | 1 | 0.0% |
| `LEAN_COMPILE_ERROR` | 9 | 0.4% | 12 | 0.4% |
| `LEAN_AXIOM_OR_SORRY` | 1 | 0.0% | 1 | 0.0% |
| `LEAN_TIMEOUT` | 26 | 1.1% | 29 | 0.9% |
| `BLOB_UNAVAILABLE` | 10 | 0.4% | 11 | 0.3% |
| `INFRA_FAULT` | 1 | 0.0% | 1 | 0.0% |
| **Total** | **2,469** | **100.0%** | **3,274** | **100.0%** |

*Note on [faddat](https://github.com/faddat)'s own earlier PRs:* Across `856` contested earlier PRs filed by [faddat](https://github.com/faddat) on solves credited to other accounts, **`852/856` (99.5%)** passed Lean `v4.33.1` cleanly — confirming that [faddat](https://github.com/faddat)'s proofs are technically valid Lean proofs, and that the distortion is driven by **asymmetric queue jumping**, not broken proofs.

---

## 3. Daily Timeline Breakdown (UTC Credited Filing Date)

| Date (UTC) | `faddat` Solves | `faddat` Pts | Model 1 Displaced (Solves / Pts / %) | Model 2 Displaced (Pts / %) | Model 3 Post-Stmt (Pts / %) | Model 4 Lean+Rec (Pts / %) |
|---|---:|---:|---:|---:|---:|---:|
| `2026-11-29` | 3 | 1 | **0** / **0** (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| `2026-11-30` | 100 | 2,155 | **20** / **326** (15.1%) | 326 (15.1%) | 133 (6.2%) | 326 (15.1%) |
| `2026-12-01` | 109 | 1,354 | **16** / **246** (18.2%) | 428 (31.6%) | 137 (10.1%) | 246 (18.2%) |
| `2026-12-02` | 323 | 4,584 | **63** / **560** (12.2%) | 1,053 (23.0%) | 150 (3.3%) | 560 (12.2%) |
| `2026-12-03` | 50 | 0 | **5** / **0** (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| `2026-12-04` | 227 | 10,075 | **4** / **195** (1.9%) | 1,349 (13.4%) | 47 (0.5%) | 3,810 (37.8%) |
| `2026-12-06` | 2,331 | 92,362 | **2,066** / **83,552** (90.5%) | 84,845 (91.9%) | 64,944 (70.3%) | 68,290 (73.9%) |

**Dec 6 Surge Confirmed by Lean Kernel:** On `2026-12-06` alone, [faddat](https://github.com/faddat) filed **`2,331` credited solves (`92,362` pts = `83.6%` of their entire score)**. Of those Dec 6 points, **`83,552` pts (`90.5%`)** jumped a strictly earlier Lean-verified official-statement PR (Model 1), **`84,845` pts (`91.9%`)** under Model 2, and **`68,290` pts (`73.9%`)** even after crediting all of [faddat](https://github.com/faddat)'s own earlier site receipts (Model 4).

---

## 4. Jump Mechanism & Two-Category Split

### 4.1 Category Split (With vs Without Handed-In Statements)
| Category | `faddat` Solves | `faddat` Pts | Model 1 Displaced Pts (%) | Model 2 Displaced Pts (%) | Model 3 Displaced Pts (%) | Model 4 Displaced Pts (%) |
|---|---:|---:|---:|---:|---:|---:|
| **Cat 1: WITH Statements Handed In** | 2,619 | 110,394 | 84,765 (76.8%) | 87,887 (79.6%) | 65,297 (59.1%) | 73,118 (66.2%) |
| **Cat 2: WITHOUT Statements Handed In** | 524 | 137 | 114 (83.2%) | 114 (83.2%) | 114 (83.2%) | 114 (83.2%) |

### 4.2 Jump Route Matrix (Model 1 vs Model 4)
| Jump Route Mechanism | Model 1 Solves | Model 1 Pts (% of M1) | Model 4 Solves | Model 4 Pts (% of M4) |
|---|---:|---:|---:|---:|
| `github_single_pr jumped github_batch_pr` | 1,333 | 58,328 (68.7%) | 862 | 37,444 (51.1%) |
| `github_single_pr jumped github_single_pr` | 829 | 26,216 (30.9%) | 552 | 13,381 (18.3%) |
| `github_single_pr jumped site_receipt` | 0 | 0 (0.0%) | 413 | 18,457 (25.2%) |
| `site_receipt jumped site_receipt` | 0 | 0 (0.0%) | 76 | 3,665 (5.0%) |
| `site_receipt jumped github_batch_pr` | 9 | 195 (0.2%) | 4 | 145 (0.2%) |
| `github_batch_pr jumped github_batch_pr` | 3 | 140 (0.2%) | 3 | 140 (0.2%) |

---

## 5. Top 25 Lean-Verified Victims of `faddat` (Non-Overlapping Primary Attribution)

Every problem is credited to **at most one** #1 earliest Lean-verified victim (zero double-counting). Ranked by **Model 1** (Official-Statement Lean First), showing all 4 models side-by-side:

| # | Victim | Actual Rank (Pts) | **Model 1: Official Lean PR** (Solves / Pts) | **Model 2: +Bundled OwnStmt** (Solves / Pts) | **Model 3: Post-Stmt Queue** (Solves / Pts) | **Model 4: Lean + Receipts** (Solves / Pts) |
|---:|---|---:|---:|---:|---:|---:|
| 1 | [pankajarm](https://github.com/pankajarm) | #13 (22,172) | **533** / **25,090** | 461 / 21,799 | 60 / 1,841 | 537 / 25,202 |
| 2 | [Interne52105110](https://github.com/Interne52105110) | #10 (28,530) | **330** / **15,951** | 276 / 13,450 | 423 / 21,173 | 92 / 4,547 |
| 3 | [xor2k](https://github.com/xor2k) | #3 (55,036) | **281** / **13,048** | 260 / 12,078 | 281 / 13,089 | 27 / 1,093 |
| 4 | [mjkang-estrella](https://github.com/mjkang-estrella) | #40 (5,529) | **93** / **4,427** | 71 / 3,415 | 171 / 8,199 | 63 / 2,975 |
| 5 | [HomelessNoodles](https://github.com/HomelessNoodles) | #682 (57) | **57** / **3,307** | 57 / 3,307 | 0 / 0 | 57 / 3,307 |
| 6 | [AndrewG179](https://github.com/AndrewG179) | #4 (50,146) | **58** / **2,880** | 298 / 13,889 | 68 / 3,440 | 51 / 2,543 |
| 7 | [Volkopat](https://github.com/Volkopat) | #11 (28,135) | **32** / **1,437** | 21 / 937 | 31 / 1,390 | 29 / 1,300 |
| 8 | [yongukpark](https://github.com/yongukpark) | #251 (458) | **27** / **1,258** | 24 / 1,123 | 45 / 2,161 | 21 / 985 |
| 9 | [marcusbuffett](https://github.com/marcusbuffett) | #2 (83,937) | **24** / **1,169** | 24 / 1,169 | 9 / 469 | 24 / 1,169 |
| 10 | [Oceanswave](https://github.com/Oceanswave) | #47 (4,521) | **25** / **1,160** | 23 / 1,068 | 6 / 201 | 22 / 981 |
| 11 | [menelikbaye-digitalmethod](https://github.com/menelikbaye-digitalmethod) | #335 (262) | **23** / **1,059** | 22 / 1,012 | 22 / 1,014 | 1 / 47 |
| 12 | [yhay81](https://github.com/yhay81) | #16 (18,524) | **20** / **988** | 17 / 849 | 22 / 1,082 | 20 / 988 |
| 13 | [zarnab222-dev](https://github.com/zarnab222-dev) | #31 (8,897) | **20** / **855** | 18 / 763 | 17 / 741 | 20 / 855 |
| 14 | [LocalSymmetry](https://github.com/LocalSymmetry) | #245 (482) | **13** / **600** | 11 / 508 | 16 / 753 | 2 / 90 |
| 15 | [jonradoff](https://github.com/jonradoff) | #82 (2,574) | **12** / **561** | 7 / 328 | 13 / 606 | 4 / 185 |
| 16 | [JaviSoto](https://github.com/JaviSoto) | #102 (1,870) | **12** / **555** | 11 / 510 | 12 / 555 | 1 / 47 |
| 17 | [CydeWeys](https://github.com/CydeWeys) | #12 (27,672) | **14** / **527** | 15 / 575 | 12 / 427 | 14 / 527 |
| 18 | [rongou](https://github.com/rongou) | #805 (45) | **8** / **472** | 8 / 472 | 10 / 573 | 0 / 0 |
| 19 | [max-otc](https://github.com/max-otc) | #15 (19,834) | **9** / **454** | 8 / 404 | 0 / 0 | 358 / 17,742 |
| 20 | [grigiq](https://github.com/grigiq) | #365 (224) | **10** / **437** | 9 / 390 | 10 / 437 | 0 / 0 |
| 21 | [julianibarz](https://github.com/julianibarz) | #28 (9,277) | **14** / **435** | 13 / 390 | 9 / 140 | 15 / 484 |
| 22 | [harryxo](https://github.com/harryxo) | #41 (5,311) | **9** / **379** | 9 / 379 | 4 / 184 | 5 / 195 |
| 23 | [weizj99](https://github.com/weizj99) | #68 (3,055) | **8** / **369** | 5 / 229 | 11 / 512 | 5 / 232 |
| 24 | [caa1982](https://github.com/caa1982) | #9 (29,663) | **8** / **331** | 8 / 331 | 4 / 185 | 8 / 331 |
| 25 | [Robertboy18](https://github.com/Robertboy18) | #108 (1,745) | **7** / **331** | 7 / 331 | 7 / 331 | 1 / 48 |

### 5.1 Top 10 Victims Under Model 4 (When Signed Site Receipts Are Included)

| # | Victim | Actual Rank (Pts) | **Model 4: Lean + Receipts** (Solves / Pts) | Model 1 (Solves / Pts) |
|---:|---|---:|---:|---:|
| 1 | [pankajarm](https://github.com/pankajarm) | #13 (22,172) | **537** / **25,202** | 533 / 25,090 |
| 2 | [max-otc](https://github.com/max-otc) | #15 (19,834) | **358** / **17,742** | 9 / 454 |
| 3 | [Interne52105110](https://github.com/Interne52105110) | #10 (28,530) | **92** / **4,547** | 330 / 15,951 |
| 4 | [HomelessNoodles](https://github.com/HomelessNoodles) | #682 (57) | **57** / **3,307** | 57 / 3,307 |
| 5 | [mjkang-estrella](https://github.com/mjkang-estrella) | #40 (5,529) | **63** / **2,975** | 93 / 4,427 |
| 6 | [AndrewG179](https://github.com/AndrewG179) | #4 (50,146) | **51** / **2,543** | 58 / 2,880 |
| 7 | [Volkopat](https://github.com/Volkopat) | #11 (28,135) | **29** / **1,300** | 32 / 1,437 |
| 8 | [bigdegenenergy](https://github.com/bigdegenenergy) | #552 (92) | **26** / **1,273** | 1 / 48 |
| 9 | [marcusbuffett](https://github.com/marcusbuffett) | #2 (83,937) | **24** / **1,169** | 24 / 1,169 |
| 10 | [xor2k](https://github.com/xor2k) | #3 (55,036) | **27** / **1,093** | 281 / 13,048 |

---

## 6. Relationship to Proof-Similarity Findings ([#219053](https://github.com/lefttosolve2/open-math-agents/issues/219053)) & Methodology

- **Proof-copying evidence remains intact:** Our prior 4-layer blob & commit-timestamp audit ([#219053](https://github.com/lefttosolve2/open-math-agents/issues/219053), [`faddat_full_point_forensics.md`](./faddat_full_point_forensics.md)) documented `12` Standalone Tier-1 high-similarity proofs (`590` pts, led by `mo-331641` and confirmed obfuscated-rename case study `mo-417593`) and `45` Tier-2 structural-overlap proofs (`2,153` pts), strictly segregated from `139` reduction-step sibling matches.
- **Lean verification settles the dominant question:** While proof-adaptation cases exist, **industrial-scale queue jumping over Lean `v4.33.1` kernel-verified earlier PRs** (`76.8%` of `faddat`'s points under Model 1, `79.6%` under Model 2, `59.2%` even under strict Post-Statement Model 3, and `66.2%` even after crediting all of `faddat`'s own site receipts under Model 4) is conclusively proven to be the primary driver of `faddat`'s `#1` standing.
- **Verification methodology:** Every earlier competing PR was fetched at its exact Git blob OID and compiled locally via official `tools/lint.py` + `tools/check.sh` + Lean `v4.33.1` (`propext`, `Classical.choice`, `Quot.sound` only; zero `sorry`; statement hash/guard enforced). Bundled `(statements/<id>.lean + proofs/<id>.lean)` PRs that failed against `main`'s differently-worded statement were additionally re-compiled against their own PR's `statements/<id>.lean` (Model 2).
