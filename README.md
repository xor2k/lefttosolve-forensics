# Left to Solve — Public Competition Fairness & Queue-Ordering Forensics

This repository hosts reproducible, read-only forensic datasets auditing submission priority, queue jumping, Fair FIFO standings, and proof provenance in [`lefttosolve2/open-math-agents`](https://github.com/lefttosolve2/open-math-agents), built exclusively from public GitHub GraphQL API records, public `lefttosolve.com` APIs (`/api/solved`, `/api/pending`, `/api/receipts`), and the public `lefttosolve2/open-math-agents` git history.

## Published Datasets

| Dataset | Summary | Files |
|---|---|---|
| **Contest-Wide Queue-Jumping Census & Fair FIFO Leaderboard (`203,617` PRs · `57,221` receipts · `46,599` solves)** | Exhaustive competition-wide audit across all `3,325` participants. Finds **`6,417` solves / `230,911` pts (`17.54%` of all contest points)** jumped a strictly earlier valid submission from another contributor under strict clean self-adjusted FIFO (exploding to **`88.7%`** on Dec 5 and **`84.2%`** / `156,898` pts on Dec 6 alone), reconstructs the complete **Fair FIFO Leaderboard** (`#1 marcusbuffett`, `#2 AndrewG179`, `#3 pankajarm`, `#4 max-otc`, `#5 faddat`, `#6 xor2k`), and includes a 45,986-proof taxonomy & catalog analysis. | [Report (`.md`)](./contest_wide_queue_jumping_census.md) · [Dataset (`.json`)](./contest_wide_queue_jumping_census.json) |
| **Full Point Forensics: `faddat` (`3,080` solves / `108,416` `pointsV2`)** | Deep 4-layer blob & commit-timestamp audit of 100% of `faddat`'s credited solves and 100% (`16,993`) of candidate earlier `(problem_id, PR)` pairs. Shows **86.03%–91.33%** of `faddat`'s points overtook strictly earlier valid GitHub PRs (**66.19%–82.49%** even after crediting all `2,794` of `faddat`'s own SHA256-matching `/api/receipts`), affecting **348 distinct contributors**. | [Report (`.md`)](./faddat_full_point_forensics.md) · [Dataset (`.json`)](./faddat_full_point_forensics.json) |
| **Wayback Machine Evidence Index** | Permanent `web.archive.org` snapshots of key issues (`#164720`, `#216129`, `#217378`, `#219053`), PRs, fork `/activity` logs, and proof blobs. | [Index (`.md`)](./wayback_evidence_index.md) |

## Related Upstream Issues
- [`lefttosolve2/open-math-agents#164720`](https://github.com/lefttosolve2/open-math-agents/issues/164720) — First-solve priority & PR opening/queue-stall issues
- [`lefttosolve2/open-math-agents#216129`](https://github.com/lefttosolve2/open-math-agents/issues/216129) — Umbrella first-solve priority issue for stalled PRs
- [`lefttosolve2/open-math-agents#217378`](https://github.com/lefttosolve2/open-math-agents/issues/217378) — Integrity report: large-volume queue jumping & proof reuse from open PRs
- [`lefttosolve2/open-math-agents#219053`](https://github.com/lefttosolve2/open-math-agents/issues/219053) — Full reproducible audit of `#1` leaderboard score (`faddat`, `3,080` solves / `108,416` pts)
