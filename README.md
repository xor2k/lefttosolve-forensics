# Left to Solve — Public Competition Fairness, Lean-Verified Forensics & Symmetric Audits

> **Status Notice (Updated `2026-12-14`):**
> **Repository Scope — Overall Competition Rules Discussion:** This entire repository is part of a broader discussion about the **overall competition rules and fair credit attribution for all participants** (especially how credit should be handled during queue outages and merge backlogs, rather than a purely technical "FIFO" detail).
>
> **Not a Stand-Alone Publication:** This repository was not intended as a stand-alone publication — it was only mentioned in GitHub issues [lefttosolve2/open-math-agents#228423](https://github.com/lefttosolve2/open-math-agents/issues/228423) (our latest whole-competition issue, `2026-12-08`) and the earlier superseded threads [lefttosolve2/open-math-agents#219053](https://github.com/lefttosolve2/open-math-agents/issues/219053) and [lefttosolve2/open-math-agents#217378](https://github.com/lefttosolve2/open-math-agents/issues/217378) — and serves as a supporting data and reproduction extension of [lefttosolve2/open-math-agents#228423](https://github.com/lefttosolve2/open-math-agents/issues/228423) (*"Recommendations for Handling the GitHub PR Outage Period"*, `2026-12-08`). We introduced this note as a protection against out-of-context citation of this repository.
>
> Earlier single-participant reports and intermediate baselines have been moved into [`outdated/`](outdated/) (with redirect notices left at their original paths so existing links do not break) to match renaming GitHub issue [lefttosolve2/open-math-agents#219053](https://github.com/lefttosolve2/open-math-agents/issues/219053) on `2026-12-08` to *"Title edited: Outdated Post about Queue Skipping"*. Those files were superseded by our whole-competition analysis ([`full3268_symmetric_fork_activity_audit.md`](full3268_symmetric_fork_activity_audit.md), published `2026-12-08`) and companion recommendations in [lefttosolve2/open-math-agents#228423](https://github.com/lefttosolve2/open-math-agents/issues/228423) (`2026-12-08 16:28 UTC`), as explicitly noted when closing [lefttosolve2/open-math-agents#217378 (comment 7524058817)](https://github.com/lefttosolve2/open-math-agents/issues/217378#issuecomment-7524058817) as superseded by [lefttosolve2/open-math-agents#228423](https://github.com/lefttosolve2/open-math-agents/issues/228423) on `2026-12-08 16:48 UTC` (and in [lefttosolve2/open-math-agents#219053 (comment 7526613978)](https://github.com/lefttosolve2/open-math-agents/issues/219053#issuecomment-7526613978), `2026-12-08 18:19 UTC`). **Further competition-wide analysis is in the works.**
>
> **Clarification — No Plagiarism Found (`2026-12-08`):**
> The available evidence does not establish plagiarism, copying, or improper derivation of proofs by any participant, and no plagiarism allegation is established nor breaking of the rules of the competition. Our focus is exclusively on the **overall competition rules** and fair, consistent credit attribution applied equally across all participants. See our public clarifications on:
> - **GitHub (`2026-12-08`):** [lefttosolve2/open-math-agents#219053 (comment 7517528881)](https://github.com/lefttosolve2/open-math-agents/issues/219053#issuecomment-7517528881) (12:52 UTC), [lefttosolve2/open-math-agents#219053 (comment 7526492254)](https://github.com/lefttosolve2/open-math-agents/issues/219053#issuecomment-7526492254) (18:14 UTC), and [lefttosolve2/open-math-agents#219053 (comment 7526613978)](https://github.com/lefttosolve2/open-math-agents/issues/219053#issuecomment-7526613978) (18:19 UTC)
> - **X (`2026-12-08 18:36 UTC`):** [x.com/Xor2k/status/2130371063674450400](https://x.com/Xor2k/status/2130371063674450400)
> - **Archived Confounder-Controlled Convergence Summary (`0 / 2,583` non-trivial verbatim copies):** [`outdated/faddat_llm_convergence_audit_summary.md`](outdated/faddat_llm_convergence_audit_summary.md)

---

*Original README text (originally published `2026-12-07`, last updated `2026-12-08`; file links and archive section updated `2026-12-14` for files moved to [`outdated/`](outdated/)) begins below:*

This repository hosts reproducible, read-only forensic datasets auditing submission priority, Lean `v4.33.1` kernel proof validity, queue jumping, Fair FIFO standings, and symmetric public-fork `/activity` timelines across **100% of all `3,284` competition accounts** in [lefttosolve2/open-math-agents](https://github.com/lefttosolve2/open-math-agents), built exclusively from public GitHub GraphQL/REST API records, public `lefttosolve.com` APIs (`/api/solved`, `/api/pending`, `/api/receipts`), public fork `/activity` logs, the public `lefttosolve2/open-math-agents` Git history, and official `tools/lint.py` + `tools/check.sh` + Lean `v4.33.1` verification.

## Current Whole-Competition Datasets (`2026-12-08` — Further Competition-Wide Analysis in the Works)

| Dataset | Summary | Files |
|---|---|---|
| **100%-of-Competition (`3,284`-Account) Symmetric `/activity` + Lean `v4.33.1` Audit (`688,366` Events · `21,162` Fork Lean Verdicts · `19,151` Accepted)** | Complete symmetric public-fork audit across **100.0% of all `3,284` competition accounts** (`3,268` unique PR authors ∪ `1,427` credited solvers, including `16` site-only solvers; `3,244 / 3,284 = 98.78%` live public forks including `18` renamed forks). Published `2026-12-08`. | [Report (`.md`)](full3268_symmetric_fork_activity_audit.md) · [Dataset (`.json`)](full3268_symmetric_fork_activity_audit.json) |
| **Full `PRs Only` Lean-Verified Competition Forensics (`13,100` Upstream Lean Checks · `46,599` Solves · `203,617` PRs · `57,221` Receipts)** | Complete `PRs Only` Lean `v4.33.1` kernel-verified audit across all `46,599` census solves (`1,316,129` pts) under 4 attribution models (M1–M4), Two-Category split, and `8,818`-pair open-statement verification. Updated `2026-12-08`. | [Report (`.md`)](lean_verified_competition_forensics_full.md) · [Dataset (`.json`)](lean_verified_competition_forensics_full.json) |

## Outdated / Superseded Archive ([`outdated/`](outdated/))

All earlier drafts and single-account files below were moved to [`outdated/`](outdated/) (with redirect notices at their original paths) to match renaming [lefttosolve2/open-math-agents#219053](https://github.com/lefttosolve2/open-math-agents/issues/219053) on `2026-12-08` to *"Title edited: Outdated Post about Queue Skipping"*, superseded by [`full3268_symmetric_fork_activity_audit.md`](full3268_symmetric_fork_activity_audit.md) (`2026-12-08`) and [lefttosolve2/open-math-agents#228423](https://github.com/lefttosolve2/open-math-agents/issues/228423) (`2026-12-08`; see [lefttosolve2/open-math-agents#217378 (comment 7524058817)](https://github.com/lefttosolve2/open-math-agents/issues/217378#issuecomment-7524058817), `2026-12-08 16:48 UTC`). **Further competition-wide analysis is in the works.**

| Archived File | Notes |
|---|---|
| [`outdated/faddat_llm_convergence_audit_summary.md`](outdated/faddat_llm_convergence_audit_summary.md) | Confounder-controlled `3,726`-pair convergence summary (`0 / 2,583` non-trivial verbatim copies; no plagiarism found — see [lefttosolve2/open-math-agents#219053 (comment 7526492254)](https://github.com/lefttosolve2/open-math-agents/issues/219053#issuecomment-7526492254) and [x.com/Xor2k/status/2130371063674450400](https://x.com/Xor2k/status/2130371063674450400), `2026-12-08`). |
| [`outdated/faddat_earlier_proofs_item_by_item.csv`](outdated/faddat_earlier_proofs_item_by_item.csv) · [`outdated/faddat_jumped_out_item_by_item.csv`](outdated/faddat_jumped_out_item_by_item.csv) | Earlier single-account item-by-item CSV tables, superseded by the whole-competition audit (`2026-12-08`). |
| [`outdated/lean_verified_faddat_forensics.md`](outdated/lean_verified_faddat_forensics.md) · [`.json`](outdated/lean_verified_faddat_forensics.json) | Earlier single-account Lean audit (note: references to earlier proof-similarity claims were explicitly clarified on `2026-12-08` — see GitHub & X clarifications above). |
| [`outdated/faddat_full_point_forensics.md`](outdated/faddat_full_point_forensics.md) · [`.json`](outdated/faddat_full_point_forensics.json) | Initial Dec 7 pre-control audit; Section 4/5 proof-similarity claims were explicitly clarified on `2026-12-08` (see GitHub & X clarifications above). |
| [`outdated/top100_symmetric_fork_activity_audit.md`](outdated/top100_symmetric_fork_activity_audit.md) · [`.json`](outdated/top100_symmetric_fork_activity_audit.json) · [`symmetric_236fork_verified_pushes.json.gz`](outdated/symmetric_236fork_verified_pushes.json.gz) | Intermediate `236`-fork baseline superseded by the whole-competition audit (`2026-12-08`). |
| [`outdated/contest_wide_queue_jumping_census.md`](outdated/contest_wide_queue_jumping_census.md) · [`.json`](outdated/contest_wide_queue_jumping_census.json) | Initial pre-Lean metadata baseline superseded by the Lean-verified whole-competition audit (`2026-12-08`). |
| [`outdated/wayback_evidence_index.md`](outdated/wayback_evidence_index.md) | Dec 7 `archive.org` Wayback snapshot index (note: early `mo-417593` labels were explicitly clarified on `2026-12-08` in the scope of the full-competition analysis — see GitHub & X clarifications above). |

## Related Upstream Issues & PRs
- [lefttosolve2/open-math-agents#228423](https://github.com/lefttosolve2/open-math-agents/issues/228423) — Recommendations for Handling the GitHub PR Outage Period (whole-competition FIFO recommendations, `2026-12-08`)
- [lefttosolve2/open-math-agents#164720](https://github.com/lefttosolve2/open-math-agents/issues/164720) — First-solve priority & PR opening/queue-stall issues
- [lefttosolve2/open-math-agents#202397](https://github.com/lefttosolve2/open-math-agents/pull/202397) — Site queue fair share between handles & 72h waste-rate penalty
- [lefttosolve2/open-math-agents#216129](https://github.com/lefttosolve2/open-math-agents/issues/216129) — Umbrella first-solve priority issue for stalled PRs
- [lefttosolve2/open-math-agents#221725](https://github.com/lefttosolve2/open-math-agents/issues/221725) — Avoid redundant `[batch]` PR checks in `batch-check`
- [lefttosolve2/open-math-agents#219053](https://github.com/lefttosolve2/open-math-agents/issues/219053) — *Title edited: Outdated Post about Queue Skipping* (archived/superseded by [lefttosolve2/open-math-agents#228423](https://github.com/lefttosolve2/open-math-agents/issues/228423); see `2026-12-08` clarifications in [comment 7526492254](https://github.com/lefttosolve2/open-math-agents/issues/219053#issuecomment-7526492254) and [x.com/Xor2k/status/2130371063674450400](https://x.com/Xor2k/status/2130371063674450400))
- [lefttosolve2/open-math-agents#217378](https://github.com/lefttosolve2/open-math-agents/issues/217378) — Closed as superseded by [lefttosolve2/open-math-agents#228423](https://github.com/lefttosolve2/open-math-agents/issues/228423) on `2026-12-08`

## Independent Reproduction (Dual-Track From Raw Per-Solve Data)

[`reproduce_analysis.py`](reproduce_analysis.py) is a minimal, zero-dependency Python 3 (stdlib-only) script that **recomputes BOTH forensic tracks directly from scratch** using the compact gzipped input files in [`data/`](data/) (`2.3 MB`) and asserts **`0.0` exact delta** against both published JSON datasets in `<1s`:

- **Track A (`PRs Only` M1–M4 vs [`lean_verified_competition_forensics_full.json`](lean_verified_competition_forensics_full.json)):**
  - [`data/solved_census_46599.json.gz`](data/solved_census_46599.json.gz)
  - [`data/contested_manifest.json.gz`](data/contested_manifest.json.gz)
  - [`data/lean_verdicts.json.gz`](data/lean_verdicts.json.gz)
  - [`data/statement_merge_ts_dateb.json.gz`](data/statement_merge_ts_dateb.json.gz)
- **Track B (`100% Symmetric 3,284-Account` Sym-M1–Sym-M4 vs [`full3268_symmetric_fork_activity_audit.json`](full3268_symmetric_fork_activity_audit.json)):**
  - [`data/symmetric_3284fork_verified_pushes.json.gz`](data/symmetric_3284fork_verified_pushes.json.gz)

```bash
python3 reproduce_analysis.py            # Recomputes BOTH tracks in <1s & verifies 0.0 exact delta
python3 reproduce_analysis.py --top 25   # Print Top 25 standings for both tracks
```
