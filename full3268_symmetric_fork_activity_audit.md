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

*Original report text (`2026-12-08` snapshot) begins below:*

# 100%-of-Competition Symmetric Public-Fork `/activity` + Lean `v4.33.1` Audit (All `3,268` PR Authors / `3,284` Accounts)

- **Generated:** `2026-12-08T10:56:58Z`
- **Scope:** 100.0% OF ALL COMPETITION ACCOUNTS: all 3,268 unique PR authors in all_prs.jsonl UNION all 1,427 credited solvers in solved_snapshot.json (46,599 solves, including 16 site-only solvers) = 3,284 unique accounts, fully merged across top20 (20) + top100_tier1 (132) + tier2_appeal_only (83) + xor2k (1) + tail3048 (3,048), symmetrically verified via public-fork /activity + official Lean v4.33.1 (0% LLM quota).
- **Verification Engine:** Official `tools/lint.py` + `tools/check.sh` on Lean `v4.33.1` (`0%` LLM quota; **`21,162`** combined unique `(pid, blob_sha)` verdicts across all 3 tiers: `{'LEAN_COMPILE_ERROR': 1877, 'LEAN_ACCEPTED': 19151, 'LEAN_AXIOM_OR_SORRY': 15, 'INFRA_FAULT': 63, 'LEAN_TIMEOUT': 56}`).
- **Zero-Sum Conservation:** Verified exact across all **`46,599`** census solves (**`1,316,129`** total points, max error `0.00` pts).

## 1. Coverage Summary Across 100.0% of Competition Accounts

| Cohort | Accounts | Live Public Forks | Renamed Forks | Unavailable / 404 | Live % | Total `/activity` Events |
|---|---:|---:|---:|---:|---:|---:|
| Top-20 (`top20_fork_audit`) | 20 | 20 | 0 | 0 | 100.00% | 82,718 |
| Tier 1: Top-100 minus Top-20 (`top100_fork_audit`) | 132 | 130 | 1 | 2 | 98.48% | 147,204 |
| Tier 2: Remaining [#164720](https://github.com/lefttosolve2/open-math-agents/issues/164720) Appeal Rivals (`top100_fork_audit`) | 83 | 82 | 1 | 1 | 98.80% | 13,384 |
| `xor2k` | 1 | 1 | 0 | 0 | 100.00% | 12,715 |
| **Prior 236-Fork Baseline** | 236 | 233 | 2 | 3 | 98.73% | 256,021 |
| **NEW Tail (`all3268_fork_audit`)** | 3,048 | 3,011 | 16 | 37 | 98.79% | 432,345 |
| **All `3,268` Unique PR Authors (100.0%)** | 3,268 | 3,235 | 18 | 33 | 98.99% | 688,343 |
| **ALL `3,284` Competition Accounts (PR Authors ∪ Site Solvers)** | 3,284 | 3,244 | 18 | 40 | 98.78% | 688,366 |

- **Status breakdown across all 3,284 accounts:** `{'public_default_name': 3226, 'no_public_fork': 33, 'public_renamed_fork': 18, 'user_not_found_or_renamed': 7}`
- **Renamed public forks discovered (18 total, sample):** `['anmolspace/math', 'bepolabs/lean-proofs', 'cks442-star/Jeffrey-Manley', 'erubboli/open-math-agents-sick', 'FelixGraeber/open-math-problems', 'Govindest/open-math-agents1', 'HyperRamzey/oma-work', 'IgorReszczynski/IgorReszczynski-open-math-agents', 'jeremymccartycollective-ai/open-math-agents-wedged', 'JoseBrox/open-math-agents_fork', 'King-ty/open-math-agents-old', 'lzhzju/open-math-agents-official', 'magnusbjorklof/lefttosolve-contributions', 'namgnal/left-to-solve-proposals', 'petrovortex/left-to-solve-submissions']`
- **Lean `v4.33.1` unique `(pid, blob_sha)` verdicts by tier:** `top20=13,775`, `top100=7,421`, `tail3048=1,203`, **combined unique = `21,162`**.

## 2. Exact Incremental Delta: `236`-Fork Audit → **100%-of-Competition (`3,284` Accounts)**

| Model | Total Flipped vs PRs-Only (Pts) | **Δ 236 → 3,284 Changed Solves (Pts)** | New Tail3048 Steals (Pts) | Tail3048 Incumbent Defenses (Pts) |
|---|---:|---:|---:|---:|
| **Sym-M1** | 8,431 (331,182) | **351** (9,935) | 343 (9,661) | 8 (274) |
| **Sym-M2** | 8,483 (333,551) | **351** (9,935) | 343 (9,661) | 8 (274) |
| **Sym-M3** | 3,496 (101,545) | **260** (5,565) | 254 (5,413) | 6 (152) |
| **Sym-M4** | 8,565 (337,650) | **347** (9,832) | 337 (9,464) | 10 (368) |

### Top 20 Combined Leaderboard (Ranked by Full-3,284 Symmetric M1, Showing Δ vs 236-Fork Audit)

| Rk | Handle | Raw | Base M1 | 236-Fork Sym-M1 | **Full Sym-M1 (Δ vs 236)** | **Sym-M2 (Δ vs 236)** | **Sym-M3 Date B (Δ vs 236)** | **Sym-M4 (Δ vs 236)** |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| **#1** | `marcusbuffett` | 83,937 | 86,588 | 136,966 | **136,859** (-107) | 136,859 (-107) | 84,998 (-62) | 136,859 (-107) |
| **#2** | `xor2k` | 55,036 | 72,051 | 112,176 | **111,277** (-899) | 109,222 (-854) | 82,276 (-319) | 102,425 (-807) |
| **#3** | `caa1982` | 29,663 | 30,663 | 53,140 | **52,745** (-395) | 52,745 (-395) | 29,009 (-45) | 52,745 (-395) |
| **#4** | `Genbox` | 49,935 | 49,938 | 50,662 | **50,189** (-473) | 50,189 (-473) | 50,905 (-45) | 50,189 (-473) |
| **#5** | `AndrewG179` | 50,146 | 53,862 | 49,136 | **49,029** (-107) | 52,465 (-152) | 59,897 (-47) | 49,261 (-107) |
| **#6** | `ivillar` | 38,372 | 38,238 | 48,977 | **48,788** (-189) | 48,788 (-189) | 40,632 (-135) | 48,788 (-189) |
| **#7** | `jleguina` | 44,574 | 44,539 | 41,866 | **41,741** (-125) | 41,741 (-125) | 44,138 (-125) | 41,741 (-125) |
| **#8** | `Volkopat` | 28,135 | 29,980 | 28,924 | **28,834** (-90) | 28,834 (-90) | 30,305 (-45) | 28,834 (-90) |
| **#9** | `yhay81` | 18,524 | 13,989 | 27,286 | **27,113** (-173) | 26,929 (-173) | 16,598 (-45) | 27,160 (-173) |
| **#10** | `CydeWeys` | 27,672 | 28,283 | 25,981 | **25,669** (-312) | 25,763 (-360) | 27,633 (-346) | 25,763 (-312) |
| **#11** | `max-otc` | 19,834 | 20,648 | 23,855 | **23,764** (-91) | 23,672 (-91) | 19,173 (-29) | 34,141 (-139) |
| **#12** | `Aryan-Poonacha` | 12,652 | 12,791 | 21,232 | **21,232** (0) | 21,140 (0) | 13,360 (0) | 21,232 (0) |
| **#13** | `connoranderson` | 10,219 | 10,202 | 20,771 | **20,771** (0) | 20,771 (0) | 10,076 (0) | 20,771 (0) |
| **#14** | `pankajarm` | 22,172 | 87,691 | 20,641 | **19,993** (-648) | 19,240 (-648) | 37,782 (-135) | 20,094 (-648) |
| **#15** | `ceejcake` | 16,374 | 16,548 | 17,950 | **17,924** (-26) | 17,924 (-26) | 16,374 (0) | 17,924 (-26) |
| **#16** | `zarnab222-dev` | 8,897 | 11,141 | 15,767 | **15,705** (-62) | 15,705 (-62) | 10,848 (0) | 15,705 (-62) |
| **#17** | `agchua` | 15,264 | 15,264 | 15,079 | **15,079** (0) | 15,079 (0) | 15,264 (0) | 15,079 (0) |
| **#18** | `DanielZagaynov` | 36,544 | 10,697 | 15,048 | **14,933** (-115) | 14,933 (-115) | 12,488 (0) | 14,933 (-115) |
| **#19** | `vince-gonzalez` | 3,330 | 3,501 | 14,065 | **14,065** (0) | 14,065 (0) | 3,301 (0) | 14,065 (0) |
| **#20** | `sobrien032` | 13,754 | 13,552 | 13,753 | **13,753** (0) | 13,753 (0) | 13,658 (0) | 13,843 (0) |

### Top 15 Combined Leaderboard Under Sym-M3 (Exact Date B — Post-Statement-Merge Only)

| Sym-M3 Rk | Handle | Raw | 236-Fork Sym-M3 | **Full Sym-M3 Date B (Δ vs 236)** | Full Sym-M1 (Rk) |
|---:|---|---:|---:|---:|---:|
| **#1** | `marcusbuffett` | 83,937 | 85,060 | **84,998** (-62) | 136,859 (#1) |
| **#2** | `xor2k` | 55,036 | 82,595 | **82,276** (-319) | 111,277 (#2) |
| **#3** | `faddat` | 110,531 | 61,917 | **61,713** (-204) | 5,624 (#40) |
| **#4** | `AndrewG179` | 50,146 | 59,944 | **59,897** (-47) | 49,029 (#5) |
| **#5** | `Genbox` | 49,935 | 50,950 | **50,905** (-45) | 50,189 (#4) |
| **#6** | `jleguina` | 44,574 | 44,263 | **44,138** (-125) | 41,741 (#7) |
| **#7** | `Interne52105110` | 28,530 | 42,026 | **41,799** (-227) | 5,963 (#39) |
| **#8** | `ivillar` | 38,372 | 40,767 | **40,632** (-135) | 48,788 (#6) |
| **#9** | `pankajarm` | 22,172 | 37,917 | **37,782** (-135) | 19,993 (#14) |
| **#10** | `Volkopat` | 28,135 | 30,350 | **30,305** (-45) | 28,834 (#8) |
| **#11** | `caa1982` | 29,663 | 29,054 | **29,009** (-45) | 52,745 (#3) |
| **#12** | `CydeWeys` | 27,672 | 27,979 | **27,633** (-346) | 25,669 (#10) |
| **#13** | `mjkang-estrella` | 5,529 | 27,657 | **27,560** (-97) | 6,325 (#36) |
| **#14** | `max-otc` | 19,834 | 19,202 | **19,173** (-29) | 23,764 (#11) |
| **#15** | `yhay81` | 18,524 | 16,643 | **16,598** (-45) | 27,113 (#9) |

### Top 15 New Climbers From the `3,048` Tail Accounts (Under Sym-M1)

| Handle | Raw (Rk) | 236-Fork Sym-M1 (Rk) | **Full Sym-M1 (Rk)** | **Δ vs 236** | Full Sym-M3 Date B (Δ vs 236) |
|---|---:|---:|---:|---:|---:|
| `zhoubobby` | 215 (#370) | 156 (#387) | **891** (#157) | **+735** | 389 (+140) |
| `sturdy4days` | 236 (#351) | 271 (#297) | **966** (#148) | **+695** | 966 (+695) |
| `lucasfreund2-cmd` | 955 (#161) | 840 (#155) | **1,503** (#113) | **+663** | 842 (+2) |
| `FarzanAhmedHossain` | 244 (#346) | 103 (#488) | **718** (#176) | **+615** | 199 (0) |
| `Sai-yr` | 1,013 (#156) | 1,013 (#141) | **1,573** (#110) | **+560** | 1,103 (+90) |
| `qdrs` | 614 (#209) | 370 (#247) | **879** (#158) | **+509** | 614 (0) |
| `blakestone-x` | 0 (#1287) | 0 (#1231) | **334** (#272) | **+334** | 0 (0) |
| `ignaciobernardo` | 148 (#443) | 635 (#181) | **958** (#149) | **+323** | 148 (0) |
| `parthag2211` | 770 (#183) | 725 (#167) | **1,029** (#141) | **+304** | 1,074 (+304) |
| `pmaster` | 1,023 (#153) | 1,070 (#133) | **1,331** (#123) | **+261** | 1,070 (0) |
| `luciuscarr` | 5 (#1087) | 5 (#1031) | **262** (#306) | **+257** | 5 (0) |
| `kofls` | 384 (#274) | 243 (#313) | **491** (#218) | **+248** | 588 (+345) |
| `parton69` | 566 (#221) | 568 (#199) | **781** (#169) | **+213** | 1,012 (+307) |
| `marcelopierry` | 1,060 (#148) | 970 (#144) | **1,150** (#131) | **+180** | 1,015 (+45) |
| `kristianstoyl` | 148 (#444) | 148 (#405) | **325** (#275) | **+177** | 148 (0) |

## 3. Exact Impact on `xor2k`'s [#164720](https://github.com/lefttosolve2/open-math-agents/issues/164720) Appeals (`2,377` Rows): `236`-Fork vs **All `3,284` Accounts**

| Appeal Slice | Total (Pts) | 236-Fork Raw M1 (Pts) | **NEW Tail3048 (Pts)** | **Full 3,284 Raw M1 (Pts)** | **Full 3,284 Date B (Pts)** | Clean Surviving Raw M1 (Pts) | Clean Surviving Date B (Pts) |
|---|---:|---:|---:|---:|---:|---:|---:|
| faddat 264 ([#7489454038](https://github.com/lefttosolve2/open-math-agents/issues/164720#issuecomment-7489454038)) | 264 (12,377) | 141 (6,556) | **+1** (+47) | **142** (6,603) | **0** (0) | 122 (5,774) | 264 (12,377) |
| Stage 1 639 ([#7495941294](https://github.com/lefttosolve2/open-math-agents/issues/164720#issuecomment-7495941294)) | 639 (30,179) | 262 (12,475) | **+7** (+303) | **269** (12,778) | **30** (1,424) | 370 (17,401) | 609 (28,755) |
| Stage 2 123 ([#7496026559](https://github.com/lefttosolve2/open-math-agents/issues/164720#issuecomment-7496026559)) | 123 (5,660) | 70 (3,231) | **+0** (+0) | **70** (3,231) | **6** (283) | 53 (2,429) | 117 (5,377) |
| Prior [#164720](https://github.com/lefttosolve2/open-math-agents/issues/164720) / [#216129](https://github.com/lefttosolve2/open-math-agents/issues/216129) Already Appealed (1,351) | 1,351 (63,779) | 357 (16,611) | **+3** (+135) | **360** (16,746) | **44** (2,015) | 991 (47,033) | 1,307 (61,764) |
| **TOTAL (`m5` 2,377)** | **2,377** (111,995) | **830** (38,873) | **+11** (+485) | **841** (39,358) | **80** (3,722) | **1,536** (72,637) | **2,297** (108,273) |

### New [#164720](https://github.com/lefttosolve2/open-math-agents/issues/164720) Displacements Found in Tail `3,048` Accounts (`+11` Rows / `+485` Pts)

| Problem ID | Pts | Slice | Credited Winner | New Tail Rival | Rival Push | `xor2k` Best | Lead | Post-Stmt? | Root Cause |
|---|---:|---|---|---|---|---|---:|:---:|---|
| `arxiv-2311.13071` | 59 | `stage1_639` | `kaceymon` | `ignaciobernardo` | `2026-11-30T04:51:45Z` | `2026-12-02T20:29:40Z` | -2.65d | pre-stmt | `earlier_pr_existed (OPEN)` |
| `arxiv-2007.08869` | 57 | `stage1_639` | `kaceymon` | `ignaciobernardo` | `2026-11-30T04:57:48Z` | `2026-12-02T20:26:00Z` | -2.64d | pre-stmt | `earlier_pr_existed (OPEN)` |
| `arxiv-1911.03687` | 56 | `stage1_639` | `kent234535` | `DavidZag` | `2026-11-30T02:36:22Z` | `2026-12-02T14:14:44Z` | -2.48d | pre-stmt | `earlier_pr_existed (OPEN)` |
| `mo-83168` | 48 | `stage1_639` | `faddat` | `FarzanAhmedHossain` | `2026-11-30T04:27:44Z` | `2026-12-01T05:52:46Z` | -1.06d | pre-stmt | `unfiled_fork_branch_no_pr` |
| `mo-114156` | 47 | `faddat_264` | `faddat` | `priit2000` | `2026-11-30T04:07:10Z` | `2026-11-30T12:29:53Z` | -8.4h | pre-stmt | `unfiled_fork_branch_no_pr` |
| `mo-249889` | 45 | `prior_1351` | `M00M00M00` | `astrobiopunk` | `2026-11-29T22:36:34Z` | `2026-12-01T05:52:46Z` | -1.30d | pre-stmt | `unfiled_fork_branch_no_pr` |
| `mo-398284` | 45 | `prior_1351` | `laurilehtinen` | `Venkat-RJ` | `2026-11-30T10:25:12Z` | `2026-12-01T18:52:46Z` | -1.35d | pre-stmt | `unfiled_fork_branch_no_pr` |
| `mo-450626` | 45 | `prior_1351` | `Oceanswave` | `Brean0` | `2026-11-30T06:41:09Z` | `2026-11-30T07:32:43Z` | -51.6m | pre-stmt | `unfiled_fork_branch_no_pr` |
| `mo-98269` | 45 | `stage1_639` | `pankajarm` | `FarzanAhmedHossain` | `2026-11-30T02:54:34Z` | `2026-11-30T22:41:19Z` | -19.8h | pre-stmt | `unfiled_fork_branch_no_pr` |
| `oeis-a367083` | 23 | `stage1_639` | `max-otc` | `DavidZag` | `2026-11-30T02:22:35Z` | `2026-12-02T16:58:42Z` | -2.61d | pre-stmt | `earlier_pr_existed (OPEN)` |
| `oeis-a381015` | 15 | `stage1_639` | `max-otc` | `DavidZag` | `2026-11-30T04:05:38Z` | `2026-12-02T21:05:20Z` | -2.71d | pre-stmt | `earlier_pr_existed (OPEN)` |

## 4. Contest-Wide `fork_push -> upstream PR` Gap Anomalies (All `3,284` Accounts)

Across **3,244** live public forks analyzed (excluding default `main`/`master` branches): **1,018** players had at least one PR with `>1h` gap, and **189** players had at least one PR with `>1d` gap.

| Handle | Cohort | Matched PRs | Median | p90 | Max (h) | `>1h` PRs | `% >1h` | `>1d` PRs |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `marcusbuffett` | `top20_existing` | 7,599 | 336.0s | 12331.6s | 44.94h | 1,628 | 21.42% | 1 |
| `Interne52105110` | `top20_existing` | 2,148 | 8969.0s | 39290.8s | 44.11h | 1,205 | 56.10% | 131 |
| `DPS0340` | `top100_new` | 3,618 | 43.0s | 23305.4s | 9.68h | 1,042 | 28.80% | 0 |
| `ivillar` | `top20_existing` | 2,441 | 9.0s | 20920.0s | 24.48h | 724 | 29.66% | 1 |
| `caa1982` | `top20_existing` | 2,525 | 10.0s | 9415.0s | 90.72h | 638 | 25.27% | 2 |
| `DanielZagaynov` | `top20_existing` | 1,343 | 11.0s | 19658.4s | 127.95h | 487 | 36.26% | 49 |
| `mijuny` | `top100_new` | 708 | 4721.5s | 9029.0s | 5.93h | 448 | 63.28% | 0 |
| `xor2k` | `xor2k` | 4,006 | 4.0s | 3981.0s | 101.06h | 417 | 10.41% | 111 |
| `Genbox` | `top20_existing` | 5,064 | 17.0s | 2065.7s | 51.11h | 266 | 5.25% | 10 |
| `SudharsanAnimations` | `top100_new` | 2,712 | 581.0s | 3578.9s | 16.55h | 263 | 9.70% | 0 |
| `zarnab222-dev` | `top100_new` | 1,134 | 4.0s | 132039.7s | 50.60h | 234 | 20.63% | 177 |
| `Volkopat` | `top20_existing` | 1,949 | 3.0s | 9639.2s | 144.42h | 230 | 11.80% | 147 |
| `rexmhall09` | `top100_new` | 378 | 4422.5s | 39343.0s | 11.73h | 204 | 53.97% | 0 |
| `ReSparkOS` | `tail3048_new` | 323 | 6012.0s | 23882.2s | 8.82h | 184 | 56.97% | 0 |
| `asieke` | `top100_new` | 454 | 340.5s | 24103.0s | 10.89h | 178 | 39.21% | 0 |
| `justusklocke-cloud` | `top100_new` | 547 | 2.0s | 12165.8s | 8.00h | 158 | 28.88% | 0 |
| `faddat` | `top20_existing` | 6,151 | 33.0s | 332.0s | 21.48h | 153 | 2.49% | 0 |
| `loopstudioapp` | `top100_new` | 311 | 3449.0s | 23311.0s | 8.12h | 153 | 49.20% | 0 |
| `joaonevess` | `top100_new` | 1,251 | 4.0s | 45768.0s | 25.43h | 150 | 11.99% | 57 |
| `connoranderson` | `top100_new` | 584 | 11.0s | 19158.6s | 9.65h | 144 | 24.66% | 0 |
