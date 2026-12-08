# Left to Solve — Public Competition Fairness, Lean-Verified Forensics & Symmetric 236-Fork Audits

This repository hosts reproducible, read-only forensic datasets auditing submission priority, Lean `v4.33.1` kernel proof validity, queue jumping, Fair FIFO standings, symmetric public-fork `/activity` timelines, open-statement queue waste, and proof provenance in [`lefttosolve2/open-math-agents`](https://github.com/lefttosolve2/open-math-agents), built exclusively from public GitHub GraphQL/REST API records, public `lefttosolve.com` APIs (`/api/solved`, `/api/pending`, `/api/receipts`), public fork `/activity` logs, the public `lefttosolve2/open-math-agents` Git history, and official `tools/lint.py` + `tools/check.sh` + Lean `v4.33.1` verification.

## Published Datasets

| Dataset | Summary | Files |
|---|---|---|
| **Symmetric 236-Fork `/activity` + Lean `v4.33.1` Audit (`256,021` Events · `20,466` Lean Verdicts · `18,558` Accepted)** | Complete symmetric public-fork audit across **236 handles** (complete Top-100 union of `152` Raw ∪ M1 ∪ PRs competitors + `100%` of all `144` [#164720](https://github.com/lefttosolve2/open-math-agents/issues/164720) appeal rivals = `235` competitors + `xor2k`; `98.72%` live public-fork coverage, `99.92%` appeal-row coverage). Establishes **`#1` [marcusbuffett](https://github.com/marcusbuffett)** (`136,966` Sym-M1 / `85,060` Sym-M3 Date B) and **`#2` [xor2k](https://github.com/xor2k)** (`112,176` Sym-M1 / `82,595` Sym-M3 Date B) across all 4 models, documents systemic `fork_push -> PR` delays (`181` players `>1h`, `47` players `>1d`), and verifies `98.44%` (`2,340/2,377`) strict post-statement-merge survival on [#164720](https://github.com/lefttosolve2/open-math-agents/issues/164720) appeals. | [Report (`.md`)](./top100_symmetric_fork_activity_audit.md) · [Dataset (`.json`)](./top100_symmetric_fork_activity_audit.json) |
| **Consolidated Fair FIFO Leaderboard Summary (`PRs Only` Track A + `Symmetric 236-Fork` Track B)** | Executive side-by-side summary combining Track A (`PRs Only` M1–M4 with Exact Date B) and Track B (`Symmetric 236-Fork` Sym-M1–Sym-M4), `fork_push -> PR` delay table, [#164720](https://github.com/lefttosolve2/open-math-agents/issues/164720) appeal hygiene disclosure, biggest artificial climbers, and bimodal open-statement audit. | [Summary (`.md`)](./draft_contest_wide_fair_fifo_leaderboard.md) |
| **Full Lean-Verified Competition Forensics & Queue-Waste Audit (`13,100` Upstream Lean Checks · `46,599` Solves · `203,617` PRs · `57,221` Receipts)** | Complete `PRs Only` Lean `v4.33.1` kernel-verified redo across all `46,599` census solves (`1,316,129` pts) under 4 attribution models (M1 Official Lean PR, M2 +Valid Bundled Own-Statement, M3 Strict Post-Statement-Merge Date B, M4 Lean + Signed Site Receipts), explicit Two-Category split (`With Statements Handed In` 91.7% vs `Without` 8.3%), `OWN_STATEMENT_MISMATCH_VALID` deep dive (`811/815 = 99.5%` valid), and 100% exhaustive bimodal open-statement verification (`8,818` PR pairs). | [Report (`.md`)](./lean_verified_competition_forensics_full.md) · [Dataset (`.json`)](./lean_verified_competition_forensics_full.json) |
| **Lean-Verified Point Forensics: [faddat](https://github.com/faddat) (`3,143` Solves / `110,531` Pts)** | Full Lean `v4.33.1` kernel-verified redo of `#1` [faddat](https://github.com/faddat)'s credited solves across all 4 models. Shows **`76.8%`** (`84,879` pts, M1) to **`79.6%`** (`88,001` pts, M2) of `faddat`'s credited points beat a strictly earlier Lean-verified PR, dropping `faddat` from `#1` to **`#8` / `#8` / `#3` / `#3`** under `PRs Only` (and **`#41` Sym-M1 / `#3` Sym-M3 Date B** under the Symmetric 236-Fork audit). | [Report (`.md`)](./lean_verified_faddat_forensics.md) · [Dataset (`.json`)](./lean_verified_faddat_forensics.json) |
| **Prior Metadata-Baseline Census (`203,617` PRs · `57,221` receipts · `46,599` solves)** | Initial pre-Lean metadata & `rejected.txt` Fair FIFO census (`6,417` solves / `230,911` pts = `17.54%`) plus 45,986-proof taxonomy & catalog solve-rate analysis. Retained for full methodological comparison against the Lean-verified redo. | [Report (`.md`)](./contest_wide_queue_jumping_census.md) · [Dataset (`.json`)](./contest_wide_queue_jumping_census.json) |
| **Prior 4-Layer Blob & Proof-Similarity Audit: [faddat](https://github.com/faddat) (`3,080` solves / `108,416` `pointsV2`)** | Original 4-layer blob & commit-timestamp audit (`16,993` candidate pairs), including verified proof-similarity case studies (`mo-417593`, `mo-331641`, `12` Standalone Tier-1 / `45` Tier-2 proofs, segregated from `139` reduction-step matches). | [Report (`.md`)](./faddat_full_point_forensics.md) · [Dataset (`.json`)](./faddat_full_point_forensics.json) |
| **Permanent `archive.org` Wayback Evidence Index** | Permanent `archive.org` Wayback snapshots of key issues ([#164720](https://github.com/lefttosolve2/open-math-agents/issues/164720), [#216129](https://github.com/lefttosolve2/open-math-agents/issues/216129), [#217378](https://github.com/lefttosolve2/open-math-agents/issues/217378), [#219053](https://github.com/lefttosolve2/open-math-agents/issues/219053)), PRs, fork `/activity` logs, and proof blobs. | [Index (`.md`)](./wayback_evidence_index.md) |

## Related Upstream Issues & PRs
- [`lefttosolve2/open-math-agents#164720`](https://github.com/lefttosolve2/open-math-agents/issues/164720) — First-solve priority & PR opening/queue-stall issues
- [`lefttosolve2/open-math-agents#202397`](https://github.com/lefttosolve2/open-math-agents/pull/202397) — Site queue fair share between handles & 72h waste-rate penalty
- [`lefttosolve2/open-math-agents#216129`](https://github.com/lefttosolve2/open-math-agents/issues/216129) — Umbrella first-solve priority issue for stalled PRs
- [`lefttosolve2/open-math-agents#217378`](https://github.com/lefttosolve2/open-math-agents/issues/217378) — Integrity report: large-volume queue jumping & proof reuse from open PRs
- [`lefttosolve2/open-math-agents#219053`](https://github.com/lefttosolve2/open-math-agents/issues/219053) — Full reproducible audit of `#1` leaderboard score (`faddat`)
- [`lefttosolve2/open-math-agents#221725`](https://github.com/lefttosolve2/open-math-agents/issues/221725) — Avoid redundant `[batch]` PR checks in `batch-check`

## Independent Reproduction (Dual-Track From Raw Per-Solve Data)

[`reproduce_analysis.py`](./reproduce_analysis.py) is a minimal, zero-dependency Python 3 (stdlib-only) script that **recomputes BOTH forensic tracks directly from scratch** using the five compact gzipped input files in `./data/` (`2.3 MB` total) and asserts **`0.0` exact delta** against both published JSON datasets:

- **Track A (`PRs Only` M1–M4 vs [`lean_verified_competition_forensics_full.json`](./lean_verified_competition_forensics_full.json)):**
  - `data/solved_census_46599.json.gz` — all `46,599` credited solves & `pointsV2`
  - `data/contested_manifest.json.gz` — all `6,768` strict-clean contested PR solves + `381` receipt-only solves & signed `/api/receipts`
  - `data/lean_verdicts.json.gz` — all `13,100` upstream Lean `v4.33.1` official + bundled own-statement verdicts
  - `data/statement_merge_ts_dateb.json.gz` — exact statement PR `mergedAt` timestamps (Date B)
- **Track B (`Symmetric 236-Fork` Sym-M1–Sym-M4 vs [`top100_symmetric_fork_activity_audit.json`](./top100_symmetric_fork_activity_audit.json)):**
  - `data/symmetric_236fork_verified_pushes.json.gz` — all `18,949` Lean `v4.33.1`-accepted earliest public-fork `/activity` proof pushes (with commit SHAs & blob SHAs) across `236` audited handles on the `46,599` census solves

```bash
python3 reproduce_analysis.py            # Recomputes BOTH tracks in <1s & verifies 0.0 exact delta
python3 reproduce_analysis.py --top 25   # Print Top 25 standings for both tracks
```
