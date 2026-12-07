# Left to Solve — Public Competition Fairness & Queue-Ordering Forensics

This repository hosts reproducible, read-only forensic datasets auditing submission priority, queue jumping, and proof provenance in [`lefttosolve2/open-math-agents`](https://github.com/lefttosolve2/open-math-agents), built exclusively from public GitHub GraphQL API records, public `lefttosolve.com` APIs (`/api/solved`, `/api/pending`, `/api/receipts`), and the public `lefttosolve2/open-math-agents` git history.

## Published Datasets

| Dataset | Summary | Files |
|---|---|---|
| **Full Point Forensics: `faddat` (`3,080` solves / `108,416` `pointsV2`)** | Exhaustive 4-layer audit of 100% of `faddat`'s credited solves and 100% (`16,993`) of candidate earlier `(problem_id, PR)` pairs at exact Lean blob & git commit-timestamp granularity. Shows **86.03%–91.33%** of `faddat`'s points overtook strictly earlier valid GitHub PRs (**66.19%–82.49%** even after crediting all `2,794` of `faddat`'s own SHA256-matching `/api/receipts`), affecting **348 distinct contributors**. | [Report (`.md`)](./faddat_full_point_forensics.md) · [Dataset (`.json`)](./faddat_full_point_forensics.json) |
| **Wayback Machine Evidence Index** | Permanent `web.archive.org` snapshots of key issues (`#164720`, `#216129`, `#217378`), PRs, fork `/activity` logs, and proof blobs. | [Index (`.md`)](./wayback_evidence_index.md) |
| **Contest-Wide Queue-Jumping Census & Fair FIFO Leaderboard** | *(In progress — auditing all ~203,500 PRs and 57,221 signed receipts across every contributor in the competition.)* | *Publishing shortly* |

## Related Upstream Issues
- [`lefttosolve2/open-math-agents#164720`](https://github.com/lefttosolve2/open-math-agents/issues/164720) — First-solve priority & PR opening/queue-stall issues
- [`lefttosolve2/open-math-agents#216129`](https://github.com/lefttosolve2/open-math-agents/issues/216129) — Umbrella first-solve priority issue for stalled PRs
- [`lefttosolve2/open-math-agents#217378`](https://github.com/lefttosolve2/open-math-agents/issues/217378) — Integrity report: large-volume queue jumping & proof reuse from open PRs
