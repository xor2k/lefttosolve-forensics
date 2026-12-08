# Lean-Verified Competition Forensics & Symmetric 236-Fork Fair FIFO Leaderboard (`46,599` Audited Solves · `203,617` PRs · `236` Public Forks)

Following up on [#164720](https://github.com/lefttosolve2/open-math-agents/issues/164720) (including our published Stage 1 [#7495941294](https://github.com/lefttosolve2/open-math-agents/issues/164720#issuecomment-7495941294)–[#7495946390](https://github.com/lefttosolve2/open-math-agents/issues/164720#issuecomment-7495946390), Stage 2 [#7496026559](https://github.com/lefttosolve2/open-math-agents/issues/164720#issuecomment-7496026559), and `faddat` [#7489454038](https://github.com/lefttosolve2/open-math-agents/issues/164720#issuecomment-7489454038)), [#216129](https://github.com/lefttosolve2/open-math-agents/issues/216129), [#217378](https://github.com/lefttosolve2/open-math-agents/issues/217378), and [#219053](https://github.com/lefttosolve2/open-math-agents/issues/219053), we have completed a **dual-track, Lean `v4.33.1` kernel-verified** competition-wide forensic audit across **every audited solve in our static census (`46,599` solves / `1,316,129` `pointsV2`)**, **every GitHub PR (`203,617`)**, **every signed site receipt (`57,221`)**, **every handed-in statement (`40,528` merged + `8,818` open unformalized)**, AND — symmetrically across the entire field — **every live public fork `/activity` log across `236` handles** (the complete Top-100 union of `152` Raw ∪ M1 ∪ PRs competitors + `100%` of all `144` [#164720](https://github.com/lefttosolve2/open-math-agents/issues/164720) appeal rivals = `235` competitors + `xor2k`; **`256,021` `/activity` events** and **`20,466` unique `(pid, blob_sha)` Lean `v4.33.1` fork verdicts**, of which **`18,558` are `LEAN_ACCEPTED`**).

Every contested earlier competing PR (`13,100` upstream Lean checks) AND every actionable rival/own public-fork proof push (`20,466` fork Lean checks) was compiled end-to-end through the official **`tools/lint.py` + `tools/check.sh` + Lean `leanprover/lean4:v4.33.1` kernel & axiom audit** (`propext`, `Classical.choice`, `Quot.sound` only; zero `sorry`, zero custom axioms, statement guard enforced).

> **Repository hygiene & noise minimization:** To respect maintainers' explicit requests to minimize repository, notification, and CI/runner overhead (see [#202397](https://github.com/lefttosolve2/open-math-agents/pull/202397), [#221725](https://github.com/lefttosolve2/open-math-agents/issues/221725), and `lefttosolve-merger[bot]`'s guidance), we are consolidating this entire competition-wide audit into a single centralized report with clickable profile links (zero `@`-mentions and zero mass comments across individual merged PR threads).

**Full reproducible reports, raw gzipped inputs (`2.3 MB`), and zero-dependency reproduction script (`0.0` exact delta on BOTH tracks):**
- **Independent Reproduction Script (`reproduce_analysis.py`):** [`xor2k/lefttosolve-forensics/reproduce_analysis.py`](https://github.com/xor2k/lefttosolve-forensics/blob/main/reproduce_analysis.py) *(stdlib-only Python 3; recomputes BOTH `PRs Only` M1–M4 AND `Symmetric 236-Fork` Sym-M1–Sym-M4 from scratch in `<1s` with `0.0` delta)*
- **Full `PRs Only` Competition Forensics (`.md` / `.json`):** [`lean_verified_competition_forensics_full.md`](https://github.com/xor2k/lefttosolve-forensics/blob/main/lean_verified_competition_forensics_full.md) · [`lean_verified_competition_forensics_full.json`](https://github.com/xor2k/lefttosolve-forensics/blob/main/lean_verified_competition_forensics_full.json)
- **Full Symmetric 236-Fork `/activity` + Lean Audit (`.md` / `.json`):** [`top100_symmetric_fork_activity_audit.md`](https://github.com/xor2k/lefttosolve-forensics/blob/main/top100_symmetric_fork_activity_audit.md) · [`top100_symmetric_fork_activity_audit.json`](https://github.com/xor2k/lefttosolve-forensics/blob/main/top100_symmetric_fork_activity_audit.json)
- **Lean-Verified `#1` `faddat` Point Forensics (`.md`):** [`lean_verified_faddat_forensics.md`](https://github.com/xor2k/lefttosolve-forensics/blob/main/lean_verified_faddat_forensics.md)
- **Permanent `archive.org` Wayback Index:** [`wayback_evidence_index.md`](https://github.com/xor2k/lefttosolve-forensics/blob/main/wayback_evidence_index.md)

---

### 1. Executive Headline: Two-Category Split Across All 4 Lean-Verified Models (`46,599` Census Solves)

We evaluate every contested solve under four deterministic Lean `v4.33.1` kernel-verified attribution models:
- **Model 1 (Official-Statement Lean First):** Earliest competing GitHub PR passing Lean `v4.33.1` against `main`'s official merged statement.
- **Model 2 (+Valid Bundled Own-Statement):** Also credits bundled `(statements/<id>.lean + proofs/<id>.lean)` PRs that pass Lean `v4.33.1` against their own PR's statement (`OWN_STATEMENT_MISMATCH_VALID`, **`811/815 = 99.5%` valid**).
- **Model 3 (Strict Post-Statement-Merge Queue Race — Exact Date B):** Only Lean-verified official-statement submissions timestamped *after* the official `statements/<id>.lean` PR actually merged onto `main` (`mergedAt`, verified across `37,567 / 40,528` merged statement PRs — catching `1,710` pre-statement-merge PRs worth `82,842` pts).
- **Model 4 (Official Lean PRs + Signed Site Receipts):** Combines Model 1 Lean-verified PRs with cryptographically signed `/api/receipts` timestamps (giving both credited winners and competing submitters full credit for earlier site receipts).

| Category / Track | Audited Solves | Audited Pts (Share) | **Model 1: Official Lean** | **Model 2: +Bundled OwnStmt** | **Model 3: Post-Stmt (Date B)** | **Model 4: Lean + Receipts** |
|---|---:|---:|---:|---:|---:|---:|
| **Cat 1: WITH Statements Handed In** (`PRs Only`) | 29,907 | 1,206,657 (91.7%) | **5,047 / 214,468** (17.8%) | **5,340 / 227,958** (18.9%) | **4,079 / 169,147** (14.0%) | **4,990 / 212,571** (17.6%) |
| **Cat 2: WITHOUT Statements Handed In** (`PRs Only`) | 16,688 | 109,408 (8.3%) | **1,007 / 2,576** (2.4%) | **1,007 / 2,576** (2.4%) | **1,007 / 2,576** (2.4%) | **1,029 / 2,767** (2.5%) |
| **Combined Contest Total (`PRs Only`, Track A)** | **46,599** | **1,316,129** (100.0%) | **6,054 / 217,044** (**16.5%**) | **6,347 / 230,534** (**17.5%**) | **5,086 / 171,723** (**13.0%**) | **6,019 / 215,338** (**16.4%**) |
| **Combined Total (`Symmetric 236-Fork`, Track B)** | **46,599** | **1,316,129** (100.0%) | **10,868 / 384,475** (**29.2%**) | **10,965 / 388,948** (**29.6%**) | **7,333 / 222,973** (**16.9%**) | **10,933 / 387,161** (**29.4%**) |

*(Track B overlays `18,949` Lean `v4.33.1`-accepted earliest public-fork `/activity` pushes across all `236` audited handles on top of Track A's baseline — flipping `8,139` solves / `323,463` pts under Sym-M1, `8,190` / `325,787` under Sym-M2, `3,279` / `97,385` under Sym-M3 Date B, and `8,279` / `330,127` under Sym-M4 relative to `PRs Only`.)*

- **Stark Two-Category Contrast:** **98.8%** of all `PRs Only` Model 1 Lean-verified jumped points occurred in **Category 1 (`WITH Statements Handed In`, 91.7% of contest points)**; pre-formalized **Category 2 (`WITHOUT Statements Handed In`, 8.3% of points)** was overwhelmingly clean (**2.4%** jumped).
- **Exact Date-B Statement-Merge Finding (Model 3):** Enforcing true statement PR `mergedAt` (rather than PR creation date) identifies **`1,710` solves (`82,842` pts)** where the earliest Lean-accepted competing PR was opened *before* the official statement PR merged onto `main` — moving [pankajarm](https://github.com/pankajarm) from `#1` under M1 (`87,691`) to `#13` under M3 (`26,258`), while [marcusbuffett](https://github.com/marcusbuffett) (`85,296`, `#1`) and [xor2k](https://github.com/xor2k) (`72,101`, `#2`) — who waited for statement merges — lead strict Model 3!
- **Daily Explosion (Dec 5–6):** Lean-verified Model 1 jump share was `0.4%–3.2%` on Nov 26–29, rose to `15.2%` on Dec 2, then exploded to **`75.5%` on Dec 5** (`12,793` pts) and **`89.0%` on Dec 6** (**`4,317` solves / `165,813` pts** jumped in a single day; **`81.9%`** / `152,495` pts even under Model 4 with receipts).
- **Conservative Lower Bound Confirmed:** Random Lean `v4.33.1` verification of metadata-excluded earlier PRs found **`176/200` (88.0%)** valid in `upstream/merger-state:rejected.txt` and **`88/100` (88.0%)** valid in closed-before-merge PRs — meaning our strict-clean Lean-verified totals are a **strict conservative lower bound**.

---

### 2A. Track A — Symmetric Contest-Wide Fair Leaderboard: `PRs Only` (Top 15 Combined)

*(100% upstream main-repo GitHub PRs + signed `/api/receipts` across all `46,599` census solves / `1,316,129` `pointsV2`, zero fork overlay. Matches `lean_verified_competition_forensics_full.json` and `reproduce_analysis.py` to `0.0` exact delta with exact zero-sum conservation.)*

| M1 Rank | Raw Rank | Handle | Census Credited | **M1: Official Lean PR** | **M2: +Bundled OwnStmt** | **M3: Post-Stmt (Date B)** | **M4: Lean + Receipts** | M1 Net Δ |
|---:|---:|---|---:|---:|---:|---:|---:|---:|
| **#1** | #13 | [pankajarm](https://github.com/pankajarm) | 22,172 | **87,691** (#1) | 77,912 (#3) | 26,258 (#13) | 87,850 (#1) | **+65,519** |
| **#2** | #2 | [marcusbuffett](https://github.com/marcusbuffett) | 83,937 | **86,588** (#2) | 86,588 (#1) | **85,296** (#1) | 86,588 (#2) | +2,651 |
| **#3** | #3 | [xor2k](https://github.com/xor2k) | 55,036 | **72,051** (#3) | 69,222 (#4) | **72,101** (#2) | 52,208 (#6) | **+17,015** |
| **#4** | #4 | [AndrewG179](https://github.com/AndrewG179) | 50,146 | **53,862** (#4) | 82,462 (#2) | 55,435 (#4) | 52,955 (#5) | +3,716 |
| **#5** | #5 | [Genbox](https://github.com/Genbox) | 49,935 | **49,938** (#5) | 49,891 (#5) | 49,938 (#5) | 49,891 (#7) | +3 |
| **#6** | #6 | [jleguina](https://github.com/jleguina) | 44,574 | **44,539** (#6) | 44,539 (#6) | 44,619 (#7) | 44,539 (#8) | -35 |
| **#7** | #7 | [ivillar](https://github.com/ivillar) | 38,372 | **38,238** (#7) | 38,238 (#7) | 38,476 (#8) | 38,238 (#9) | -134 |
| **#8** | #1 | [faddat](https://github.com/faddat) | 110,531 | **37,440** (#8) | 33,139 (#8) | **62,226** (#3) | 63,314 (#3) | **-73,091** |
| **#9** | #10 | [Interne52105110](https://github.com/Interne52105110) | 28,530 | **33,922** (#9) | 29,434 (#10) | 48,984 (#6) | 9,659 (#27) | +5,392 |
| **#10** | #9 | [caa1982](https://github.com/caa1982) | 29,663 | **30,663** (#10) | 30,663 (#9) | 29,873 (#11) | 30,663 (#10) | +1,000 |
| **#11** | #11 | [Volkopat](https://github.com/Volkopat) | 28,135 | **29,980** (#11) | 29,202 (#11) | 30,027 (#10) | 30,025 (#11) | +1,845 |
| **#12** | #12 | [CydeWeys](https://github.com/CydeWeys) | 27,672 | **28,283** (#12) | 28,426 (#12) | 27,944 (#12) | 28,377 (#12) | +611 |
| **#13** | #40 | [mjkang-estrella](https://github.com/mjkang-estrella) | 5,529 | **21,686** (#13) | 18,491 (#14) | 32,339 (#9) | 16,370 (#14) | **+16,157** |
| **#14** | #15 | [max-otc](https://github.com/max-otc) | 19,834 | **20,648** (#14) | 20,461 (#13) | 19,296 (#14) | 54,717 (#4) | +814 |
| **#15** | #17 | [ceejcake](https://github.com/ceejcake) | 16,374 | **16,548** (#15) | 16,548 (#15) | 16,374 (#16) | 16,548 (#13) | +174 |

*(Static-vs-live census transparency note: Tables 2A and 2B use the exact static `46,599`-solve census cut at `2026-12-07T16:55:00Z` so every number reproduces to `0.0` delta. Subsequent live post-cutoff merges — `48,916` credited solves by late Dec 7 — add minor uncontested post-cutoff deltas such as `+4,118` pts for `faddat`, `+1,336` pts for `xor2k`, `+70` pts for `pankajarm`, and `+7,532` pts for `AndrewG179`, without changing any qualitative conclusions.)*

---

### 2B. Track B — TRUE Symmetric 236-Fork `/activity` + Lean `v4.33.1` Standings (Top 15 Combined)

Rather than applying fork-push timestamps asymmetrically to `xor2k` alone, we audited **every live public fork across `236` handles** under the **exact same GitHub server-side `/activity` + Lean `v4.33.1` verification rule**:
- **Scope (`98.72%` live coverage):** Complete Top-100 union (`152` handles: Raw ∪ M1 ∪ PRs, `150/152` live) + `100%` of all `144` [#164720](https://github.com/lefttosolve2/open-math-agents/issues/164720) appeal rivals (`143/144` live) = **`235` unique competitors + `xor2k` (`236` total)** (`232` live competitor forks including `2` GraphQL-discovered renamed forks; only `3` handles unavailable/404: `joce`, `Louis454545`, `PrimordialAA`).
- **Volume & Verification:** **`256,021` GitHub `/activity` events** (`243,306` across `235` rivals + `12,715` for `xor2k`), **`20,466` unique `(pid, blob_sha)` Lean `v4.33.1` verdicts** (`18,558 LEAN_ACCEPTED`, `1,827 LEAN_COMPILE_ERROR`, `9 LEAN_AXIOM_OR_SORRY`, `27 LEAN_TIMEOUT`, `45 INFRA_FAULT`).

**Rock-solid symmetric honesty:** When every competitor receives symmetric credit for Lean-verified public-fork `/activity` proof pushes, **[marcusbuffett](https://github.com/marcusbuffett) is `#1` across ALL FOUR models** (`Sym-M1`: `136,966`, `Sym-M2`: `136,966`, `Sym-M3 Date B`: `85,060`, `Sym-M4`: `136,966`), and **[xor2k](https://github.com/xor2k) is `#2` across ALL FOUR models** (`Sym-M1`: `112,176`, `Sym-M2`: `110,076`, `Sym-M3 Date B`: `82,595`, `Sym-M4`: `103,232`). Meanwhile, [pankajarm](https://github.com/pankajarm) drops from `#1` (`PRs Only` M1) to **`#14` Sym-M1 (`20,641`, `-67,050`) / `#9` Sym-M3 (`37,917`)**, and Raw `#1` [faddat](https://github.com/faddat) drops to **`#41` Sym-M1 (`5,686`, `-31,754` vs Base M1) / `#3` Sym-M3 Date B (`61,917`)**.

| Sym-M1 Rk | Raw Rk | Handle | Base M1 (Rk) | **Sym-M1 (Δ vs Base M1)** | **Sym-M2 (Rk)** | **Sym-M3 Date B (Rk)** | **Sym-M4 (Rk)** |
|---:|---:|---|---:|---:|---:|---:|---:|
| **#1** | #2 | [marcusbuffett](https://github.com/marcusbuffett) | 86,588 (#2) | **136,966** (**+50,378**) | **136,966** (#1) | **85,060** (#1) | **136,966** (#1) |
| **#2** | #3 | [xor2k](https://github.com/xor2k) | 72,051 (#3) | **112,176** (**+40,125**) | **110,076** (#2) | **82,595** (#2) | **103,232** (#2) |
| **#3** | #9 | [caa1982](https://github.com/caa1982) | 30,663 (#10) | **53,140** (+22,477) | 53,140 (#3) | 29,054 (#11) | 53,140 (#3) |
| **#4** | #5 | [Genbox](https://github.com/Genbox) | 49,938 (#5) | **50,662** (+724) | 50,662 (#5) | 50,950 (#5) | 50,662 (#4) |
| **#5** | #4 | [AndrewG179](https://github.com/AndrewG179) | 53,862 (#4) | **49,136** (-4,726) | 52,617 (#4) | 59,944 (#4) | 49,368 (#5) |
| **#6** | #7 | [ivillar](https://github.com/ivillar) | 38,238 (#7) | **48,977** (+10,739) | 48,977 (#6) | 40,767 (#8) | 48,977 (#6) |
| **#7** | #6 | [jleguina](https://github.com/jleguina) | 44,539 (#6) | **41,866** (-2,673) | 41,866 (#7) | 44,263 (#6) | 41,866 (#7) |
| **#8** | #11 | [Volkopat](https://github.com/Volkopat) | 29,980 (#11) | **28,924** (-1,056) | 28,924 (#8) | 30,350 (#10) | 28,924 (#9) |
| **#9** | #16 | [yhay81](https://github.com/yhay81) | 13,989 (#17) | **27,286** (+13,297) | 27,102 (#9) | 16,643 (#15) | 27,333 (#10) |
| **#10** | #12 | [CydeWeys](https://github.com/CydeWeys) | 28,283 (#12) | **25,981** (-2,302) | 26,123 (#10) | 27,979 (#12) | 26,075 (#11) |
| **#11** | #15 | [max-otc](https://github.com/max-otc) | 20,648 (#14) | **23,855** (+3,207) | 23,763 (#11) | 19,202 (#14) | 34,280 (#8) |
| **#12** | #21 | [Aryan-Poonacha](https://github.com/Aryan-Poonacha) | 12,791 (#20) | **21,232** (+8,441) | 21,140 (#12) | 13,360 (#19) | 21,232 (#12) |
| **#13** | #25 | [connoranderson](https://github.com/connoranderson) | 10,202 (#26) | **20,771** (+10,569) | 20,771 (#13) | 10,076 (#25) | 20,771 (#13) |
| **#14** | #13 | [pankajarm](https://github.com/pankajarm) | 87,691 (#1) | **20,641** (**-67,050**) | 19,888 (#14) | 37,917 (#9) | 20,742 (#14) |
| **#15** | #17 | [ceejcake](https://github.com/ceejcake) | 16,548 (#15) | **17,950** (+1,402) | 17,950 (#15) | 16,374 (#16) | 17,950 (#15) |
| *#41* | *#1* | *[faddat](https://github.com/faddat) (Raw `#1` ref)* | *37,440 (#8)* | ***5,686*** *(-31,754)* | *5,120 (#43)* | ***61,917*** *(#3)* | *7,872 (#32)* |

*(Matches `top100_symmetric_fork_activity_audit.json` and `reproduce_analysis.py` to `0.0` exact delta across all `46,599` solves and all `114` published handles with exact zero-sum conservation.)*

---

### 2C. Systemic `fork_push → upstream PR` Delays Across the Field (`181` Players `>1h`, `47` Players `>1d`)

Across all **`233`** live public forks analyzed (excluding default `main`/`master` branches), delayed PR creation after a completed public-fork push was a **contest-wide infrastructure phenomenon**, not unique to any single competitor: **`181` players** experienced `>1h` push-to-PR gaps and **`47` players** experienced **multi-day (`>1d`)** gaps:

| Handle | Matched PRs | **`>1d` PRs** | `>1h` PRs | `% >1h` | Median Gap | p90 Gap | Max Gap |
|---|---:|---:|---:|---:|---:|---:|---:|
| [zarnab222-dev](https://github.com/zarnab222-dev) | 1,134 | **177** | 234 | 20.63% | 4.0s | 36.7h | 50.60h |
| [Volkopat](https://github.com/Volkopat) | 1,949 | **147** | 230 | 11.80% | 3.0s | 2.7h | 144.42h |
| [Interne52105110](https://github.com/Interne52105110) | 2,148 | **131** | 1,205 | 56.10% | 2.5h | 10.9h | 44.11h |
| [xor2k](https://github.com/xor2k) | 4,006 | **111** | 417 | 10.41% | 4.0s | 1.1h | 101.06h |
| [bry789123-star](https://github.com/bry789123-star) | 260 | **87** | 110 | 42.31% | 61.5s | 96.1h | 131.87h |
| [joaonevess](https://github.com/joaonevess) | 1,251 | **57** | 150 | 11.99% | 4.0s | 12.7h | 25.43h |
| [DanielZagaynov](https://github.com/DanielZagaynov) | 1,343 | **49** | 487 | 36.26% | 11.0s | 5.5h | 127.95h |
| [rgoldman73-dev](https://github.com/rgoldman73-dev) | 525 | **49** | 57 | 10.86% | 2.0s | 15.9h | 58.70h |
| [marcusbuffett](https://github.com/marcusbuffett) | 7,599 | **1** | **1,628** | 21.42% | 336.0s | 3.4h | 44.94h |
| [DPS0340](https://github.com/DPS0340) | 3,618 | **0** | **1,042** | 28.80% | 43.0s | 6.5h | 9.68h |

---

### 2D. Transparent Self-Audit of Our [#164720](https://github.com/lefttosolve2/open-math-agents/issues/164720) Appeals Under the Symmetric 236-Fork Standard

To uphold complete transparency on our own published [#164720](https://github.com/lefttosolve2/open-math-agents/issues/164720) appeals (`2,377` total rows / `111,995` pts across `faddat_264`, Stage 1 `639`, Stage 2 `123`, and prior [#164720](https://github.com/lefttosolve2/open-math-agents/issues/164720) / [#216129](https://github.com/lefttosolve2/open-math-agents/issues/216129) claims; **`99.92%` (`2,375/2,377`)** live rival fork coverage):

| Appeal Slice | Total Rows (Pts) | Raw M1 Earlier Rival Push (Pts) | **Strict Post-Stmt Date B Rival Beat (Pts)** | **Post-Stmt Survival Rate** |
|---|---:|---:|---:|---:|
| `faddat` 264 ([#7489454038](https://github.com/lefttosolve2/open-math-agents/issues/164720#issuecomment-7489454038)) | 264 (12,377) | 141 (6,556) *(0 by `faddat`!)* | **0 (0)** | **100.00%** (264 / 264) |
| Stage 1 639 ([#7495941294](https://github.com/lefttosolve2/open-math-agents/issues/164720#issuecomment-7495941294)) | 639 (30,179) | 262 (12,475) | **13 (627)** | **97.97%** (626 / 639) |
| Stage 2 123 ([#7496026559](https://github.com/lefttosolve2/open-math-agents/issues/164720#issuecomment-7496026559)) | 123 (5,660) | 70 (3,231) | **2 (96)** | **98.37%** (121 / 123) |
| Prior [#164720](https://github.com/lefttosolve2/open-math-agents/issues/164720) / [#216129](https://github.com/lefttosolve2/open-math-agents/issues/216129) (1,351) | 1,351 (63,779) | 357 (16,611) | **22 (1,003)** | **98.37%** (1,329 / 1,351) |
| **TOTAL (`2,377` Appeals)** | **2,377 (111,995)** | **830 (38,873)** | **37 (1,726)** | **98.44%** (**2,340 / 2,377**) |

- **Strict Post-Statement-Merge Hygiene (`98.44%` clean):** Under the contest's official post-statement-merge rule (Date B), **`2,340 / 2,377` (`98.44%`)** of our [#164720](https://github.com/lefttosolve2/open-math-agents/issues/164720) appeal rows survive completely uncontested across all 235 audited rival forks — only **`37` rows (`1,726` pts)** had an earlier post-statement-merge Lean-valid rival push.
- **`0 / 264` on `faddat`:** On our `faddat_264` addendum ([#7489454038](https://github.com/lefttosolve2/open-math-agents/issues/164720#issuecomment-7489454038)), **`0 / 264`** were beaten by `faddat` himself AND **`0 / 264`** were beaten post-statement-merge by *anyone*.
- **Why Raw M1 Shows `830` Earlier Pushes:** **`793 / 830` (`95.5%`)** of all earlier Lean-valid rival fork pushes occurred **before the official statement PR merged onto `main`** (pre-statement-merge solving). Even under unconstrained raw M1 (counting pre-statement pushes), `1,547 / 2,377` (`73,122` pts) remain strictly clean — and in full symmetric standings, `xor2k` remains `#2` under ALL 4 models behind `#1` `marcusbuffett`.

---

### 3. Biggest Artificial Climbers Under Queue Skipping (`PRs Only` Static Census, Exact Date B)

| Handle | Raw Rank → M1 / M3 / M4 | Census Credited → M1 / M3 / M4 (`PRs Only`) | M1 Net Δ | M3 Net Δ | M4 Net Δ |
|---|---:|---:|---:|---:|---:|
| [faddat](https://github.com/faddat) | `#1 → #8` / `#3` / `#3` | `110,531 → 37,440` / `62,226` / `63,314` | **-73,091** | -48,305 | -47,217 |
| [DanielZagaynov](https://github.com/DanielZagaynov) | `#8 → #23` / `#18` / `#23` | `36,544 → 10,697` / `14,295` / `10,650` | **-25,847** | -22,249 | -25,894 |
| [kent234535](https://github.com/kent234535) | `#14 → #37` / `#30` / `#47` | `20,990 → 6,148` / `8,734` / `4,490` | **-14,842** | -12,256 | -16,500 |
| [kaceymon](https://github.com/kaceymon) | `#26 → #353` / `#173` / `#347` | `10,065 → 240` / `873` / `240` | **-9,825** | -9,192 | -9,825 |
| [cdev9](https://github.com/cdev9) | `#27 → #134` / `#41` / `#137` | `9,927 → 1,313` / `5,799` / `1,265` | **-8,614** | -4,128 | -8,662 |
| [yhay81](https://github.com/yhay81) | `#16 → #17` / `#15` / `#16` | `18,524 → 13,989` / `16,527` / `14,036` | **-4,535** | -1,997 | -4,488 |
| [shingokmg](https://github.com/shingokmg) | `#69 → #633` / `#150` / `#727` | `3,051 → 70` / `1,061` / `49` | **-2,981** | -1,990 | -3,002 |
| [dogaozden](https://github.com/dogaozden) | `#19 → #19` / `#21` / `#18` | `15,160 → 12,870` / `12,821` / `12,870` | **-2,290** | -2,339 | -2,290 |

---

### 4. Two Additional Engineering Findings From Lean Verification

1. **Bundled Statement-Race Collisions ≠ Broken-Proof Spam (`OWN_STATEMENT_MISMATCH_VALID`):** Against `main`'s official statements, **`5,784 / 6,768` (85.5%)** of earliest competing PRs compiled cleanly. Crucially, **92.8%** of all proof compile errors were **bundled `(own_statement + proof)` PRs** whose bundled statement lost a race to a differently-worded `main` statement: when re-verified against their own PR's `statements/<id>.lean`, **`811 / 815` (99.5%)** compiled cleanly in Lean `v4.33.1` ([AndrewG179](https://github.com/AndrewG179): `22.4%` official vs **`99.5%`** combined; [bufoproover](https://github.com/bufoproover): `5.9%` official vs **`96.3%`** combined).
2. **Bimodal Open Statement Backlog (`8,067` Unformalized PIDs / `8,818` PR Pairs — 100.0% Exhaustively Verified in Lean `v4.33.1`):** Across **100% (`8,818 / 8,818`)** of open unformalized statement PRs (`0` infra faults, `0` timeouts), the queue splits cleanly into two completely distinct buckets:
   - **Uncataloged Ghost IDs (`3,950` unique PIDs / `3,952` PRs):** **`0 / 3,952` (0.00%)** pass `tools/lint.py:280` (`"<pid> is not a problem waiting for a statement"`), with **`3,935` (`99.6%`)** coming from [vince-gonzalez](https://github.com/vince-gonzalez) (`mse-*` IDs outside `data/extra2.json`; `200/200` compile as raw Lean if lint is bypassed, and `lib/submitstore.ts`'s `LINT_PREREQUISITE` currently exempts them from `isWaste`).
   - **Real Cataloged Contest Problems (`4,059` still-unformalized PIDs / `4,799` PRs):** **`4,785 / 4,799` (99.71%)** pass official `tools/lint.py` + `tools/check.sh` Lean `v4.33.1` (`4,049` problems have a valid compiling open statement PR; only `10` have broken-only PRs — even [vince-gonzalez](https://github.com/vince-gonzalez)'s `53` *in-catalog* `mo-*` PRs pass `100.0%`).

---

### 5. Why This Matters for the Maintainers

1. **Lean verification removes all "maybe the earlier PRs/pushes didn't compile" ambiguity:** Under `PRs Only`, `#1` [faddat](https://github.com/faddat) drops by **`-73,091`** net pts under M1 (to `#8`), **`-48,305`** under exact Date-B M3 (to `#3`), and **`-47,217`** under M4 (to `#3`); under the **Symmetric 236-Fork** audit, [marcusbuffett](https://github.com/marcusbuffett) leads `#1` across ALL 4 models, [xor2k](https://github.com/xor2k) is `#2` across ALL 4 models, and `faddat` drops to `#41` Sym-M1 / `#3` Sym-M3 Date B.
2. **Deterministic Fair FIFO scoring is 100% reproducible from public artifacts:** Any third party can clone [`xor2k/lefttosolve-forensics`](https://github.com/xor2k/lefttosolve-forensics) and run `python3 reproduce_analysis.py` (`<1s`, zero external dependencies) to independently verify **`0.0` exact delta** on BOTH `PRs Only` M1–M4 AND `Symmetric 236-Fork` Sym-M1–Sym-M4.

*(Related issues: [#219053](https://github.com/lefttosolve2/open-math-agents/issues/219053), [#217378](https://github.com/lefttosolve2/open-math-agents/issues/217378), [#216129](https://github.com/lefttosolve2/open-math-agents/issues/216129), [#164720](https://github.com/lefttosolve2/open-math-agents/issues/164720), [#202397](https://github.com/lefttosolve2/open-math-agents/pull/202397), [#221725](https://github.com/lefttosolve2/open-math-agents/issues/221725).)*
