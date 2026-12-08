<!-- Suggested Standalone Issue Title:
     100%-of-Competition Symmetric Fair FIFO Standings & Forensics (All 3,284 Accounts · 3,244 Live Forks · 688,366 /activity Events · 34,262 Lean v4.33.1 Verdicts)
     (Or can be posted as a follow-up update on [#219053](https://github.com/lefttosolve2/open-math-agents/issues/219053)!)
-->

# 100%-of-Competition Symmetric Fair FIFO Leaderboard & Forensics (All `3,284` Accounts · `3,244` Live Forks · `688,366` `/activity` Events · `34,262` Lean `v4.33.1` Verdicts)

Following up on [#164720](https://github.com/lefttosolve2/open-math-agents/issues/164720) (including our published Stage 1 [#7495941294](https://github.com/lefttosolve2/open-math-agents/issues/164720#issuecomment-7495941294)–[#7495946390](https://github.com/lefttosolve2/open-math-agents/issues/164720#issuecomment-7495946390), Stage 2 [#7496026559](https://github.com/lefttosolve2/open-math-agents/issues/164720#issuecomment-7496026559), and `faddat` [#7489454038](https://github.com/lefttosolve2/open-math-agents/issues/164720#issuecomment-7489454038)), [#216129](https://github.com/lefttosolve2/open-math-agents/issues/216129), [#217378](https://github.com/lefttosolve2/open-math-agents/issues/217378), and [#219053](https://github.com/lefttosolve2/open-math-agents/issues/219053), we have completed a **100%-of-competition, symmetric, Lean `v4.33.1` kernel-verified** forensic audit led by **All Insights (`100% Symmetric 3,284-Account /activity + Lean v4.33.1`)** across **every audited solve in our static census (`46,599` solves / `1,316,129` `pointsV2`)**, **every GitHub PR (`203,617`)**, **every signed site receipt (`57,221`)**, **every handed-in statement (`40,528` merged + `8,818` open unformalized)**, AND — symmetrically across the entire field — **every live public fork `/activity` log across all `3,284` competition accounts** (`3,268` unique PR authors ∪ `1,427` credited solvers, including `16` site-only solvers; **`3,244 / 3,284` (`98.78%`)** live public forks including `18` renamed forks, **`688,366` `/activity` events**, and **`21,162` unique `(pid, blob_sha)` Lean `v4.33.1` fork verdicts**, of which **`19,151` are `LEAN_ACCEPTED`**).

Every actionable public-fork proof push (`21,162` fork Lean checks) AND every contested earlier competing PR (`13,100` upstream Lean checks) — **`34,262` Lean `v4.33.1` verdicts combined** — was compiled end-to-end through the official **`tools/lint.py` + `tools/check.sh` + Lean `leanprover/lean4:v4.33.1` kernel & axiom audit** (`propext`, `Classical.choice`, `Quot.sound` only; zero `sorry`, zero custom axioms, statement guard enforced).

> **Constructive framing — systemic FIFO credit, zero blame, zero plagiarism claims:** Large, pioneering competitions like this are always messy, and the GitHub backlog outage was genuinely unpredictable — we do not blame the organizers, who have been working around the clock to keep the pipeline running. Non-FIFO merge ordering during the multi-day backlog wasted substantial compute and API resources on **all** sides (both early solvers whose proofs stalled and later solvers who unknowingly re-proved already-solved problems). Furthermore, a confounder-controlled full-scale LLM & watermark audit across `3,726` strictly-earlier pairs found **zero (`0 / 2,583`) non-trivial (`>350 B`) verbatim standalone copies** and line similarity (`0.0625`) virtually identical to an impossible-to-copy contemporaneous control (`0.0602`), confirming no reliable evidence of systematic proof copying. Accordingly, we step back from any punitive or disqualification consideration: the right fix is purely a **symmetric, competition-wide retrospective FIFO credit recomputation**.
>
> **Repository hygiene & noise minimization:** To respect maintainers' explicit requests to minimize repository, notification, and CI/runner overhead (see [#202397](https://github.com/lefttosolve2/open-math-agents/pull/202397), [#221725](https://github.com/lefttosolve2/open-math-agents/issues/221725), and `lefttosolve-merger[bot]`'s guidance), we are consolidating this entire competition-wide audit into a single centralized report with clickable profile links (zero `@`-mentions and zero mass comments across individual merged PR threads).

**Full reproducible reports, raw gzipped inputs (`2.3 MB` primary / `3.4 MB` total), searchable item-by-item CSVs, and zero-dependency reproduction script (`0.0` exact delta on BOTH tracks in `<1s`):**
- **Independent Reproduction Script (`reproduce_analysis.py`):** [`xor2k/lefttosolve-forensics/reproduce_analysis.py`](https://github.com/xor2k/lefttosolve-forensics/blob/main/reproduce_analysis.py) *(stdlib-only Python 3; recomputes BOTH `100% Symmetric 3,284-Account (All Insights)` Sym-M1–Sym-M4 AND `PRs Only` M1–M4 from scratch in `<1s` with `0.0` exact delta)*
- **Full 100%-of-Competition (`3,284`-Account) Symmetric `/activity` + Lean Audit (`.md` / `.json`):** [`full3268_symmetric_fork_activity_audit.md`](https://github.com/xor2k/lefttosolve-forensics/blob/main/full3268_symmetric_fork_activity_audit.md) · [`full3268_symmetric_fork_activity_audit.json`](https://github.com/xor2k/lefttosolve-forensics/blob/main/full3268_symmetric_fork_activity_audit.json)
- **Confounder-Controlled LLM & Watermark Convergence Summary (`.md`):** [`faddat_llm_convergence_audit_summary.md`](https://github.com/xor2k/lefttosolve-forensics/blob/main/faddat_llm_convergence_audit_summary.md)
- **Full `PRs Only` Competition Forensics (`.md` / `.json`):** [`lean_verified_competition_forensics_full.md`](https://github.com/xor2k/lefttosolve-forensics/blob/main/lean_verified_competition_forensics_full.md) · [`lean_verified_competition_forensics_full.json`](https://github.com/xor2k/lefttosolve-forensics/blob/main/lean_verified_competition_forensics_full.json)
- **Searchable Item-by-Item `faddat` CSVs:** [`faddat_earlier_proofs_item_by_item.csv`](https://github.com/xor2k/lefttosolve-forensics/blob/main/faddat_earlier_proofs_item_by_item.csv) (`2,174` jumped-in rows; `1,772` Date B) · [`faddat_jumped_out_item_by_item.csv`](https://github.com/xor2k/lefttosolve-forensics/blob/main/faddat_jumped_out_item_by_item.csv) (`512` jumped-out rows; `506` Date B)
- **Permanent `archive.org` Wayback Index:** [`wayback_evidence_index.md`](https://github.com/xor2k/lefttosolve-forensics/blob/main/wayback_evidence_index.md)

---

### 1. Executive Headline: `All Insights (100% Symmetric 3,284-Account)` Across All 4 Lean-Verified Models (`46,599` Census Solves)

Because GitHub HTTP-502 storms and PR creation rate limits caused **`1,018` players** across the competition to experience `>1h` push-to-PR delays and **`189` players** to experience **multi-day (`>1d`)** push-to-PR delays, evaluating only upstream PR timestamps misses thousands of completed, Lean-verified proofs already pushed publicly to competitors' forks. We therefore evaluate **100% of all `3,284` competition accounts symmetrically** under GitHub's immutable server-side `/activity` push timestamps + Lean `v4.33.1` kernel verification across four deterministic attribution models:

- **Sym-M1 (Official-Statement Lean First):** Earliest Lean `v4.33.1`-verified public-fork `/activity` push or upstream PR against `main`'s official merged statement.
- **Sym-M2 (+Valid Bundled Own-Statement):** Also credits bundled `(statements/<id>.lean + proofs/<id>.lean)` PRs that pass Lean `v4.33.1` against their own PR's statement (`OWN_STATEMENT_MISMATCH_VALID`, **`811/815 = 99.5%` valid**).
- **Sym-M3 (Strict Post-Statement-Merge Queue Race — Exact Date B):** Only Lean-verified official-statement pushes/PRs timestamped *after* the official `statements/<id>.lean` PR actually merged onto `main` (`mergedAt`, verified across `37,567 / 40,528` merged statement PRs — eliminating pre-statement-merge stockpiling).
- **Sym-M4 (Official Lean + Signed Site Receipts):** Combines Sym-M1 with cryptographically signed `/api/receipts` timestamps symmetrically for both winners and challengers.

| Track / Category | Audited Solves | Audited Pts (Share) | **M1: Official Lean** | **M2: +Bundled OwnStmt** | **M3: Post-Stmt (Date B)** | **M4: Lean + Receipts** |
|---|---:|---:|---:|---:|---:|---:|
| **Primary — `All Insights` (`100% Symmetric 3,284 Accounts`)** | **46,599** | **1,316,129** (100.0%) | **11,121 / 391,567** (**29.8%**) | **11,217 / 395,995** (**30.1%**) | **7,518 / 226,887** (**17.2%**) | **11,178 / 394,138** (**29.9%**) |
| *Baseline — `PRs Only` (Upstream Main Repo Only)* | *46,599* | *1,316,129 (100.0%)* | *6,054 / 217,044 (16.5%)* | *6,347 / 230,534 (17.5%)* | *5,086 / 171,723 (13.0%)* | *6,019 / 215,338 (16.4%)* |
| *— `PRs Only` Cat 1: WITH Statements Handed In* | *29,907* | *1,206,657 (91.7%)* | *5,047 / 214,468 (17.8%)* | *5,340 / 227,958 (18.9%)* | *4,079 / 169,147 (14.0%)* | *4,990 / 212,571 (17.6%)* |
| *— `PRs Only` Cat 2: WITHOUT Statements Handed In* | *16,688* | *109,408 (8.3%)* | *1,007 / 2,576 (2.4%)* | *1,007 / 2,576 (2.4%)* | *1,007 / 2,576 (2.4%)* | *1,029 / 2,767 (2.5%)* |

*(Relative to `PRs Only`, overlaying `19,550` Lean `v4.33.1`-accepted earliest public-fork `/activity` pushes across all `3,284` accounts symmetrically flips `8,431` solves / `331,182` pts under Sym-M1, `8,483` / `333,551` under Sym-M2, `3,496` / `101,545` under Sym-M3 Date B, and `8,565` / `337,650` under Sym-M4. Expanding from the prior `236`-fork baseline to all `3,284` accounts — adding all `3,048` tail accounts — changed just `351` solves / `9,935` pts under Sym-M1 and `260` solves / `5,565` pts under Sym-M3 Date B, leaving the entire top of the leaderboard rock-solid.)*

- **Stark Two-Category Contrast:** **98.8%** of all `PRs Only` Model 1 Lean-verified jumped points occurred in **Category 1 (`WITH Statements Handed In`, 91.7% of contest points)**; pre-formalized **Category 2 (`WITHOUT Statements Handed In`, 8.3% of points)** was overwhelmingly clean (**2.4%** jumped).
- **Daily Explosion (Dec 5–6):** Lean-verified Model 1 jump share was `0.4%–3.2%` on Nov 26–29, rose to `15.2%` on Dec 2, then exploded to **`75.5%` on Dec 5** (`12,793` pts) and **`89.0%` on Dec 6** (**`4,317` solves / `165,813` pts** jumped in a single day; **`81.9%`** / `152,495` pts even under Model 4 with receipts).
- **Conservative Lower Bound Confirmed:** Random Lean `v4.33.1` verification of metadata-excluded earlier PRs found **`176/200` (88.0%)** valid in `upstream/merger-state:rejected.txt` and **`88/100` (88.0%)** valid in closed-before-merge PRs — meaning our strict-clean Lean-verified totals are a **strict conservative lower bound**.

---

### 2A. Primary Fair Leaderboard — `All Insights` (`100% Symmetric 3,284-Account /activity + Lean v4.33.1`, Top 15 Combined)

Every competitor across **100% of all `3,284` competition accounts** is treated identically under the **exact same GitHub server-side `/activity` + Lean `v4.33.1` verification rule**:
- **Coverage (`98.78%` live across all `3,284` accounts · `98.99%` across all `3,268` PR authors):** `3,244 / 3,284` live public forks (`3,226` default-named + `18` GraphQL-discovered renamed public forks; only `40` accounts had no live public fork: `33` no public fork + `7` user not found/renamed).
- **Verification Scale:** **`688,366` GitHub `/activity` events** across all `3,244` live forks, **`21,162` unique `(pid, blob_sha)` Lean `v4.33.1` fork verdicts** (`19,151 LEAN_ACCEPTED`, `1,877 LEAN_COMPILE_ERROR`, `15 LEAN_AXIOM_OR_SORRY`, `56 LEAN_TIMEOUT`, `63 INFRA_FAULT`), plus `13,100` upstream PR Lean verdicts = **`34,262` combined Lean `v4.33.1` verdicts**.

**Rock-solid 100%-field symmetric result:** Across all `3,284` accounts, **[marcusbuffett](https://github.com/marcusbuffett) is `#1` across ALL FOUR models** (`Sym-M1`: `136,859`, `Sym-M2`: `136,859`, `Sym-M3 Date B`: `84,998`, `Sym-M4`: `136,859`), and **[xor2k](https://github.com/xor2k) is `#2` across ALL FOUR models** (`Sym-M1`: `111,277`, `Sym-M2`: `109,222`, `Sym-M3 Date B`: `82,276`, `Sym-M4`: `102,425`). Meanwhile, Raw `#1` [faddat](https://github.com/faddat) places **`#3` under strict post-statement-merge Sym-M3 Date B (`61,713`, `-48,818` vs Raw Actual)** — confirming substantial genuine mathematical output — and **`#40` under unconstrained Sym-M1 (`5,624`, `-104,907` vs Raw Actual)**, while `PRs Only` M1 `#1` [pankajarm](https://github.com/pankajarm) lands at **`#14` Sym-M1 (`19,993`, `-67,698` vs Base M1) / `#9` Sym-M3 (`37,782`)**.

| Sym-M1 Rk | Raw Rk | Handle | Raw Actual | **Sym-M1 (Δ vs Actual)** | **Sym-M2 (Rk)** | **Sym-M3 Date B (Rk)** | **Sym-M4 (Rk)** |
|---:|---:|---|---:|---:|---:|---:|---:|
| **#1** | #2 | [marcusbuffett](https://github.com/marcusbuffett) | 83,937 | **136,859** (**+52,922**) | **136,859** (#1) | **84,998** (#1) | **136,859** (#1) |
| **#2** | #3 | [xor2k](https://github.com/xor2k) | 55,036 | **111,277** (**+56,241**) | **109,222** (#2) | **82,276** (#2) | **102,425** (#2) |
| **#3** | #9 | [caa1982](https://github.com/caa1982) | 29,663 | **52,745** (+23,082) | 52,745 (#3) | 29,009 (#11) | 52,745 (#3) |
| **#4** | #5 | [Genbox](https://github.com/Genbox) | 49,935 | **50,189** (+254) | 50,189 (#5) | 50,905 (#5) | 50,189 (#4) |
| **#5** | #4 | [AndrewG179](https://github.com/AndrewG179) | 50,146 | **49,029** (-1,117) | 52,465 (#4) | **59,897** (#4) | 49,261 (#5) |
| **#6** | #7 | [ivillar](https://github.com/ivillar) | 38,372 | **48,788** (+10,416) | 48,788 (#6) | 40,632 (#8) | 48,788 (#6) |
| **#7** | #6 | [jleguina](https://github.com/jleguina) | 44,574 | **41,741** (-2,833) | 41,741 (#7) | 44,138 (#6) | 41,741 (#7) |
| **#8** | #11 | [Volkopat](https://github.com/Volkopat) | 28,135 | **28,834** (+699) | 28,834 (#8) | 30,305 (#10) | 28,834 (#9) |
| **#9** | #16 | [yhay81](https://github.com/yhay81) | 18,524 | **27,113** (+8,589) | 26,929 (#9) | 16,598 (#15) | 27,160 (#10) |
| **#10** | #12 | [CydeWeys](https://github.com/CydeWeys) | 27,672 | **25,669** (-2,003) | 25,763 (#10) | 27,633 (#12) | 25,763 (#11) |
| **#11** | #15 | [max-otc](https://github.com/max-otc) | 19,834 | **23,764** (+3,930) | 23,672 (#11) | 19,173 (#14) | 34,141 (#8) |
| **#12** | #21 | [Aryan-Poonacha](https://github.com/Aryan-Poonacha) | 12,652 | **21,232** (+8,580) | 21,140 (#12) | 13,360 (#19) | 21,232 (#12) |
| **#13** | #25 | [connoranderson](https://github.com/connoranderson) | 10,219 | **20,771** (+10,552) | 20,771 (#13) | 10,076 (#25) | 20,771 (#13) |
| **#14** | #13 | [pankajarm](https://github.com/pankajarm) | 22,172 | **19,993** (-2,179) | 19,240 (#14) | 37,782 (#9) | 20,094 (#14) |
| **#15** | #17 | [ceejcake](https://github.com/ceejcake) | 16,374 | **17,924** (+1,550) | 17,924 (#15) | 16,374 (#16) | 17,924 (#15) |
| *#40* | *#1* | *[faddat](https://github.com/faddat) (Raw `#1` ref)* | *110,531* | ***5,624*** *(**-104,907**)* | *5,106 (#43)* | ***61,713*** *(#3, -48,818)* | *7,810 (#32)* |

*(Matches `full3268_symmetric_fork_activity_audit.json` and `reproduce_analysis.py` to `0.0` exact delta across all `46,599` static census solves and all `128` published handles with exact zero-sum conservation. Static-vs-live census note: subsequent post-cutoff merges after `2026-12-07T16:55:00Z` add minor uncontested live deltas without changing any qualitative conclusions.)*

---

### 2B. Systemic `fork_push → upstream PR` Delays Across All `3,244` Live Forks (`1,018` Players `>1h`, `189` Players `>1d`)

Across all **`3,244`** live public forks analyzed (excluding default `main`/`master` branches), delayed PR creation after a completed public-fork push was a **contest-wide infrastructure phenomenon**, not unique to any single competitor: **`1,018` players** experienced `>1h` push-to-PR gaps and **`189` players** experienced **multi-day (`>1d`)** gaps:

| Handle | Matched PRs | **`>1d` PRs** | `>1h` PRs | `% >1h` | Median Gap | p90 Gap | Max Gap |
|---|---:|---:|---:|---:|---:|---:|---:|
| [zarnab222-dev](https://github.com/zarnab222-dev) | 1,134 | **177** | 234 | 20.63% | 4.0s | 36.7h | 50.60h |
| [Volkopat](https://github.com/Volkopat) | 1,949 | **147** | 230 | 11.80% | 3.0s | 2.7h | 144.42h |
| [Interne52105110](https://github.com/Interne52105110) | 2,148 | **131** | 1,205 | 56.10% | 2.5h | 10.9h | 44.11h |
| [xor2k](https://github.com/xor2k) | 4,006 | **111** | 417 | 10.41% | 4.0s | 1.1h | 101.06h |
| [bry789123-star](https://github.com/bry789123-star) | 260 | **87** | 110 | 42.31% | 61.5s | 96.1h | 131.87h |
| [Alewawa](https://github.com/Alewawa) | 199 | **59** | 79 | 39.70% | 94.0s | 38.9h | 135.66h |
| [joaonevess](https://github.com/joaonevess) | 1,251 | **57** | 150 | 11.99% | 4.0s | 12.7h | 25.43h |
| [DanielZagaynov](https://github.com/DanielZagaynov) | 1,343 | **49** | 487 | 36.26% | 11.0s | 5.5h | 127.95h |
| [rgoldman73-dev](https://github.com/rgoldman73-dev) | 525 | **49** | 57 | 10.86% | 2.0s | 15.9h | 58.70h |
| [shakayami](https://github.com/shakayami) | 369 | **46** | 52 | 14.09% | 5.0s | 29.3h | 55.80h |
| [marcusbuffett](https://github.com/marcusbuffett) | 7,599 | **1** | **1,628** | 21.42% | 336.0s | 3.4h | 44.94h |
| [DPS0340](https://github.com/DPS0340) | 3,618 | **0** | **1,042** | 28.80% | 43.0s | 6.5h | 9.68h |

---

### 2C. Transparent Self-Audit of Our [#164720](https://github.com/lefttosolve2/open-math-agents/issues/164720) Appeals Under the 100%-of-Competition (`3,284`-Account) Standard

To uphold complete transparency on our own published [#164720](https://github.com/lefttosolve2/open-math-agents/issues/164720) appeals (`2,377` total rows / `111,995` pts across `faddat_264`, Stage 1 `639`, Stage 2 `123`, and prior [#164720](https://github.com/lefttosolve2/open-math-agents/issues/164720) / [#216129](https://github.com/lefttosolve2/open-math-agents/issues/216129) claims; audited symmetrically against **100% of all `3,284` accounts**):

| Appeal Slice | Total Rows (Pts) | Raw Sym-M1 Earlier Rival Push (Pts) | **Strict Post-Stmt Date B Rival Beat (Pts)** | **Post-Stmt Survival Rate** |
|---|---:|---:|---:|---:|
| `faddat` 264 ([#7489454038](https://github.com/lefttosolve2/open-math-agents/issues/164720#issuecomment-7489454038)) | 264 (12,377) | 142 (6,603) *(0 by `faddat`!)* | **0 (0)** | **100.00%** (**264 / 264**) |
| Stage 1 639 ([#7495941294](https://github.com/lefttosolve2/open-math-agents/issues/164720#issuecomment-7495941294)) | 639 (30,179) | 269 (12,778) | **30 (1,424)** | **95.31%** (609 / 639) |
| Stage 2 123 ([#7496026559](https://github.com/lefttosolve2/open-math-agents/issues/164720#issuecomment-7496026559)) | 123 (5,660) | 70 (3,231) | **6 (283)** | **95.12%** (117 / 123) |
| Prior [#164720](https://github.com/lefttosolve2/open-math-agents/issues/164720) / [#216129](https://github.com/lefttosolve2/open-math-agents/issues/216129) (1,351) | 1,351 (63,779) | 360 (16,746) | **44 (2,015)** | **96.74%** (1,307 / 1,351) |
| **TOTAL (`2,377` Appeals)** | **2,377 (111,995)** | **841 (39,358)** *(only +11 from 3,048 tail)* | **80 (3,722)** *(+0 from tail)* | **96.63%** (**2,297 / 2,377**) |

- **Strict Post-Statement-Merge Hygiene (`96.63%` clean across all `3,284` accounts):** Under the contest's official post-statement-merge rule (Date B), **`2,297 / 2,377` (`96.63%` · `108,273` pts)** of our [#164720](https://github.com/lefttosolve2/open-math-agents/issues/164720) appeal rows survive completely uncontested across all `3,284` accounts — only **`80` rows (`3,722` pts)** had an earlier post-statement-merge Lean-valid rival push, and **zero (`+0`)** additional post-statement-merge beats appeared across the entire `3,048`-account tail.
- **`264 / 264` Clean on `faddat_264`:** On our `faddat_264` addendum ([#7489454038](https://github.com/lefttosolve2/open-math-agents/issues/164720#issuecomment-7489454038)), **`0 / 264`** had an earlier `faddat` fork push AND **`0 / 264`** (`264 / 264` clean) were beaten post-statement-merge by *any* of the `3,284` accounts.
- **Why Raw Sym-M1 Shows `841` Earlier Pushes:** **`761 / 841` (`90.5%`)** of all earlier Lean-valid rival fork pushes occurred **before the official statement PR merged onto `main`** (pre-statement-merge solving). Even under unconstrained raw Sym-M1 across all `3,284` accounts, `1,536 / 2,377` (`72,637` pts) remain strictly clean — and in full symmetric standings, `xor2k` remains `#2` under ALL 4 models behind `#1` `marcusbuffett`.

---

### 3. Biggest Artificial Climbers Under Queue Skipping (`All Insights` — 100% `3,284`-Account Audit)

| Handle | Raw Rank → Sym-M1 / Sym-M3 / Sym-M4 | Raw Credited → Sym-M1 / Sym-M3 / Sym-M4 | **Sym-M1 Δ vs Raw** | **Sym-M3 Date B Δ vs Raw** | **Sym-M4 Δ vs Raw** |
|---|---:|---:|---:|---:|---:|
| [faddat](https://github.com/faddat) | `#1 → #40` / `#3` / `#32` | `110,531 → 5,624` / `61,713` / `7,810` | **-104,907** | **-48,818** | **-102,721** |
| [Interne52105110](https://github.com/Interne52105110) | `#10 → #39` / `#7` / `#71` | `28,530 → 5,963` / `41,799` / `2,978` | **-22,567** | +13,269 *(waited for stmt merge!)* | -25,552 |
| [DanielZagaynov](https://github.com/DanielZagaynov) | `#8 → #18` / `#20` / `#18` | `36,544 → 14,933` / `12,488` / `14,933` | **-21,611** | **-24,056** | -21,611 |
| [kent234535](https://github.com/kent234535) | `#14 → #41` / `#38` / `#42` | `20,990 → 5,609` / `6,094` / `5,148` | **-15,381** | **-14,896** | -15,842 |
| [cdev9](https://github.com/cdev9) | `#27 → #378` / `#32` / `#377` | `9,927 → 173` / `7,277` / `173` | **-9,754** | -2,650 | -9,754 |
| [IvanWest33](https://github.com/IvanWest33) | `#34 → #109` / `#34` / `#109` | `6,580 → 1,581` / `6,367` / `1,581` | **-4,999** | -213 | -4,999 |
| [jleguina](https://github.com/jleguina) | `#6 → #7` / `#6` / `#7` | `44,574 → 41,741` / `44,138` / `41,741` | -2,833 | -436 | -2,833 |
| [PrimordialAA](https://github.com/PrimordialAA) | `#50 → #103` / `#62` / `#102` | `4,328 → 1,688` / `3,373` / `1,688` | -2,640 | -955 | -2,640 |

---

### 4. Baseline Comparison — `PRs Only` (Upstream Main-Repo PRs Only, Top 15 Combined)

For readers wishing to compare **strictly upstream main-repo PR timestamps** (zero fork `/activity` overlay for any player; exact `0.0` delta via `reproduce_analysis.py`):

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

---

### 5. Two Additional Engineering Findings From Lean Verification

1. **Bundled Statement-Race Collisions ≠ Broken-Proof Spam (`OWN_STATEMENT_MISMATCH_VALID`):** Against `main`'s official statements, **`5,784 / 6,768` (85.5%)** of earliest competing PRs compiled cleanly. Crucially, **92.8%** of all proof compile errors were **bundled `(own_statement + proof)` PRs** whose bundled statement lost a race to a differently-worded `main` statement: when re-verified against their own PR's `statements/<id>.lean`, **`811 / 815` (99.5%)** compiled cleanly in Lean `v4.33.1` ([AndrewG179](https://github.com/AndrewG179): `22.4%` official vs **`99.5%`** combined; [bufoproover](https://github.com/bufoproover): `5.9%` official vs **`96.3%`** combined).
2. **Bimodal Open Statement Backlog (`8,067` Unformalized PIDs / `8,818` PR Pairs — 100.0% Exhaustively Verified in Lean `v4.33.1`):** Across **100% (`8,818 / 8,818`)** of open unformalized statement PRs (`0` infra faults, `0` timeouts), the queue splits cleanly into two completely distinct buckets:
   - **Uncataloged Ghost IDs (`3,950` unique PIDs / `3,952` PRs):** **`0 / 3,952` (0.00%)** pass `tools/lint.py:280` (`"<pid> is not a problem waiting for a statement"`), with **`3,935` (`99.6%`)** coming from [vince-gonzalez](https://github.com/vince-gonzalez) (`mse-*` IDs outside `data/extra2.json`; `200/200` compile as raw Lean if lint is bypassed, and `lib/submitstore.ts`'s `LINT_PREREQUISITE` currently exempts them from `isWaste`).
   - **Real Cataloged Contest Problems (`4,059` still-unformalized PIDs / `4,799` PRs):** **`4,785 / 4,799` (99.71%)** pass official `tools/lint.py` + `tools/check.sh` Lean `v4.33.1` (`4,049` problems have a valid compiling open statement PR; only `10` have broken-only PRs — even [vince-gonzalez](https://github.com/vince-gonzalez)'s `53` *in-catalog* `mo-*` PRs pass `100.0%`).

---

### 6. Why This Matters for the Maintainers

1. **100%-of-competition symmetric Lean verification removes every possible objection:** Treating **all `3,284` accounts** identically under public-fork `/activity` + Lean `v4.33.1` (`All Insights`), [marcusbuffett](https://github.com/marcusbuffett) finishes `#1` across ALL FOUR models (`136,859` Sym-M1 / `84,998` Sym-M3 Date B), [xor2k](https://github.com/xor2k) finishes `#2` across ALL FOUR models (`111,277` Sym-M1 / `82,276` Sym-M3 Date B), and Raw `#1` [faddat](https://github.com/faddat) places `#3` under strict post-statement-merge Sym-M3 Date B (`61,713`, `-48,818`) / `#40` under unconstrained Sym-M1 (`5,624`, `-104,907`) — purely from symmetric retrospective FIFO ordering, with zero punitive action required against any participant.
2. **Deterministic Fair FIFO scoring is 100% reproducible from public artifacts:** Any third party can clone [`xor2k/lefttosolve-forensics`](https://github.com/xor2k/lefttosolve-forensics) and run `python3 reproduce_analysis.py` (`<1s`, zero external dependencies) to independently verify **`0.0` exact delta** on BOTH `100% Symmetric 3,284-Account (All Insights)` Sym-M1–Sym-M4 AND `PRs Only` M1–M4.

*(Related issues: [#219053](https://github.com/lefttosolve2/open-math-agents/issues/219053), [#217378](https://github.com/lefttosolve2/open-math-agents/issues/217378), [#216129](https://github.com/lefttosolve2/open-math-agents/issues/216129), [#164720](https://github.com/lefttosolve2/open-math-agents/issues/164720), [#202397](https://github.com/lefttosolve2/open-math-agents/pull/202397), [#221725](https://github.com/lefttosolve2/open-math-agents/issues/221725).)*
