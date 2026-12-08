#!/usr/bin/env python3
"""Minimal, self-auditable reproduction script for Left-to-Solve Lean-verified forensics.

Zero external dependencies (Python 3.9+ stdlib only). Recomputes BOTH forensic tracks
directly FROM SCRATCH using the five compact gzipped input datasets in `./data/` (~2.3 MB total):

  Track A — PRs Only (100% upstream PRs + signed /api/receipts, Exact Date B):
    - data/solved_census_46599.json.gz          : all 46,599 credited solves & pointsV2
    - data/contested_manifest.json.gz           : earlier competing PRs & signed /api/receipts
    - data/lean_verdicts.json.gz                : 13,100 Lean v4.33.1 official + own-stmt verdicts
    - data/statement_merge_ts_dateb.json.gz     : exact statement PR mergedAt timestamps (Date B)

  Track B — 100%-of-Competition Symmetric 3,284-Account /activity + Lean v4.33.1 (Sym-M1..Sym-M4):
    - data/symmetric_3284fork_verified_pushes.json.gz : 19,550 Lean v4.33.1-accepted earliest
      public-fork /activity proof pushes across 100% of all 3,284 competition accounts
      (3,268 unique PR authors U 16 site-only solvers; 3,244 live public forks) on the
      46,599 census solves.

Usage:
    python3 reproduce_analysis.py                # Recompute BOTH tracks & verify 0.0 delta
    python3 reproduce_analysis.py --top 25       # Print Top 25 standings for both tracks
    python3 reproduce_analysis.py --write-json out.json
"""
from __future__ import annotations

import argparse
import collections
import gzip
import json
import re
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE / "data"
PUBLISHED_PRS_JSON = HERE / "lean_verified_competition_forensics_full.json"
PUBLISHED_SYM_JSON = HERE / "full3268_symmetric_fork_activity_audit.json"


def load_gz(name: str):
    with gzip.open(DATA / name, "rt", encoding="utf-8") as f:
        return json.load(f)


STEP_RE = re.compile(r"^(.+?)\.R\d+.*$")


def root_pid(pid: str) -> str:
    m = STEP_RE.match(pid)
    return m.group(1) if m else pid


def detailed_verdict(key: str, main_v: dict[str, str], own_v: dict[str, str]) -> str:
    vd = main_v.get(key)
    if not vd:
        return "NOT_TESTED"
    if vd == "LEAN_COMPILE_ERROR" and key in own_v:
        return "OWN_STATEMENT_MISMATCH_VALID" if own_v[key] == "LEAN_ACCEPTED" else "OWN_STATEMENT_MISMATCH_BROKEN"
    return vd


def compute_all_models() -> dict:
    solved = load_gz("solved_census_46599.json.gz")["rows"]
    manifest = load_gz("contested_manifest.json.gz")
    verdicts = load_gz("lean_verdicts.json.gz")
    stmt_merge_ts: dict[str, float] = load_gz("statement_merge_ts_dateb.json.gz")
    sym_data = load_gz("symmetric_3284fork_verified_pushes.json.gz")

    main_v: dict[str, str] = verdicts["main"]
    own_v: dict[str, str] = verdicts["own_stmt"]
    jobs_by_pid = {j["pid"]: j for j in manifest["jobs"]}
    rec_only_by_pid = {r["pid"]: r for r in manifest["receipt_only"]}

    cutoff_ts: float = float(sym_data["cutoff_ts"])
    handle_tiers: dict[str, str] = sym_data["handle_tiers"]
    pushes_by_pid: dict[str, list] = sym_data["pushes_by_pid"]
    base_w_sub_ts: dict[str, float | None] = sym_data["baseline_winner_sub_ts"]

    display_name: dict[str, str] = dict(sym_data.get("display_names") or {})
    scopes = {}
    for sc_name in ("overall", "with_statement", "without_statement"):
        scopes[sc_name] = {
            "solves": 0, "points": 0.0,
            "pre_stmt_solves": 0, "pre_stmt_pts": 0.0,
            "actual_pts": collections.defaultdict(float),
            "m1_pts": collections.defaultdict(float), "m1_j_solves": 0, "m1_j_pts": 0.0,
            "m2_pts": collections.defaultdict(float), "m2_j_solves": 0, "m2_j_pts": 0.0,
            "m3_pts": collections.defaultdict(float), "m3_j_solves": 0, "m3_j_pts": 0.0,
            "m4_pts": collections.defaultdict(float), "m4_j_solves": 0, "m4_j_pts": 0.0,
        }

    # Track B accumulators (100%-of-Competition Symmetric 3,284-Account overlay on the exact same 46,599 solves)
    sym_pts = {m: collections.defaultdict(float) for m in ("m1", "m2", "m3", "m4")}
    sym_flips = {
        m: {
            "count": 0,
            "pts": 0.0,
            "jumped_vs_raw_count": 0,
            "jumped_vs_raw_pts": 0.0,
            "by_tier_rows": collections.Counter(),
            "by_tier_pts": collections.defaultdict(float),
        }
        for m in ("m1", "m2", "m3", "m4")
    }

    for pid, handle_raw, pts, _is_step, cat in solved:
        winner = handle_raw.lower()
        if winner and winner not in display_name:
            display_name[winner] = handle_raw
        smts = stmt_merge_ts.get(root_pid(pid))

        win_m = {"actual": winner, "m1": winner, "m2": winner, "m3": winner, "m4": winner}
        w_sub_ts = base_w_sub_ts.get(pid)
        win_ts = {"actual": w_sub_ts, "m1": w_sub_ts, "m2": w_sub_ts, "m3": w_sub_ts, "m4": w_sub_ts}
        pre_stmt_first = False

        job = jobs_by_pid.get(pid)
        rec_only = rec_only_by_pid.get(pid)

        if job is not None:
            cands = job["candidates"]
            other_recs = job["other_recs"]
            self_rec_ts = job["self_rec_ts"]
            job_w_sub_ts = float(job["winner_sub_ts"])
            if w_sub_ts is None:
                w_sub_ts = job_w_sub_ts
                for mk in ("actual", "m1", "m2", "m3", "m4"):
                    win_ts[mk] = w_sub_ts

            # M1: Earliest PR passing Lean v4.33.1 against official merged statement
            c_m1 = next((c for c in cands if detailed_verdict(f"{c['pr']}__{pid}", main_v, own_v) == "LEAN_ACCEPTED"), None)
            if c_m1 is not None:
                if c_m1["is_winner_self"]:
                    win_ts["m1"] = min(win_ts["m1"], float(c_m1["ts"]))
                else:
                    win_m["m1"] = c_m1["handle"].lower()
                    win_ts["m1"] = float(c_m1["ts"])
                    if smts is not None and c_m1["ts"] < smts - 60:
                        pre_stmt_first = True

            # M2: Earliest PR passing Lean against official statement OR its own bundled statement
            c_m2 = next(
                (c for c in cands if detailed_verdict(f"{c['pr']}__{pid}", main_v, own_v) in ("LEAN_ACCEPTED", "OWN_STATEMENT_MISMATCH_VALID")),
                None,
            )
            if c_m2 is not None:
                if c_m2["is_winner_self"]:
                    win_ts["m2"] = min(win_ts["m2"], float(c_m2["ts"]))
                else:
                    win_m["m2"] = c_m2["handle"].lower()
                    win_ts["m2"] = float(c_m2["ts"])

            # M3 (Exact Date B): Earliest official Lean-accepted PR filed AFTER statement merged onto main
            c_m3 = next(
                (
                    c for c in cands
                    if (smts is None or c["ts"] >= smts - 60)
                    and detailed_verdict(f"{c['pr']}__{pid}", main_v, own_v) == "LEAN_ACCEPTED"
                ),
                None,
            )
            if c_m3 is not None:
                if c_m3["is_winner_self"]:
                    win_ts["m3"] = min(win_ts["m3"], float(c_m3["ts"]))
                else:
                    win_m["m3"] = c_m3["handle"].lower()
                    win_ts["m3"] = float(c_m3["ts"])

            # M4: Official Lean PRs (M1) combined with signed /api/receipts
            events = [(job_w_sub_ts, winner)]
            if self_rec_ts is not None:
                events.append((float(self_rec_ts), winner))
            for r in other_recs:
                events.append((float(r["ts"]), r["handle"].lower()))
            if c_m1 is not None:
                events.append((float(c_m1["ts"]), winner if c_m1["is_winner_self"] else c_m1["handle"].lower()))
            events.sort(key=lambda x: x[0])
            w_early = min(t for t, h in events if h == winner)
            if events[0][1] != winner and events[0][0] < w_early - 1.0:
                win_m["m4"] = events[0][1]
                win_ts["m4"] = events[0][0]
            else:
                win_ts["m4"] = w_early

        elif rec_only is not None:
            events = [(float(rec_only["winner_sub_ts"]), winner)]
            if rec_only["self_rec_ts"] is not None:
                events.append((float(rec_only["self_rec_ts"]), winner))
            for r in rec_only["other_recs"]:
                events.append((float(r["ts"]), r["handle"].lower()))
            events.sort(key=lambda x: x[0])
            w_early = min(t for t, h in events if h == winner)
            if events[0][1] != winner and events[0][0] < w_early - 1.0:
                win_m["m4"] = events[0][1]
                win_ts["m4"] = events[0][0]
            else:
                win_ts["m4"] = w_early

        # Record Track A (PRs Only)
        for sc_key in (["overall", cat] if cat in ("with_statement", "without_statement") else ["overall"]):
            sc = scopes[sc_key]
            sc["solves"] += 1
            sc["points"] += pts
            sc["actual_pts"][winner] += pts
            if pre_stmt_first:
                sc["pre_stmt_solves"] += 1
                sc["pre_stmt_pts"] += pts
            for mk in ("m1", "m2", "m3", "m4"):
                w_m = win_m[mk]
                sc[f"{mk}_pts"][w_m] += pts
                if w_m != winner:
                    sc[f"{mk}_j_solves"] += 1
                    sc[f"{mk}_j_pts"] += pts

        # Record Track B (100%-of-Competition Symmetric 3,284-Account /activity + Lean v4.33.1 overlay)
        fork_pushes = pushes_by_pid.get(pid)
        for mk in ("m1", "m2", "m3", "m4"):
            bw = win_m[mk]
            bw_ts = win_ts[mk]
            sw = bw
            if fork_pushes:
                pool = []
                if bw_ts is not None:
                    pool.append((float(bw_ts), bw, "baseline"))
                for h_raw, rts, _sha, _bsha in fork_pushes:
                    if rts > cutoff_ts:
                        continue
                    if mk == "m3" and smts is not None and rts < smts - 60:
                        continue
                    hl = h_raw.lower()
                    pool.append((float(rts), hl, handle_tiers.get(hl, "other")))
                if pool:
                    pool.sort(key=lambda e: e[0])
                    bw_best = min((e[0] for e in pool if e[1] == bw), default=float("inf"))
                    best_ts, best_h, best_tier = pool[0]
                    if best_h != bw and best_ts < bw_best - 1.0:
                        sw = best_h
                        sf = sym_flips[mk]
                        sf["count"] += 1
                        sf["pts"] += pts
                        sf["by_tier_rows"][best_tier] += 1
                        sf["by_tier_pts"][best_tier] += pts
            sym_pts[mk][sw] += pts
            if sw != winner:
                sym_flips[mk]["jumped_vs_raw_count"] += 1
                sym_flips[mk]["jumped_vs_raw_pts"] += pts

    return {
        "scopes": scopes,
        "sym_pts": sym_pts,
        "sym_flips": sym_flips,
        "display_name": display_name,
        "handle_tiers": handle_tiers,
    }


def fmt(x: float | int) -> str:
    return f"{int(round(float(x))):,}"


def fmt_delta(x: float) -> str:
    n = int(round(float(x)))
    return f"+{n:,}" if n > 0 else f"{n:,}"


def main() -> int:
    t0 = time.monotonic()
    ap = argparse.ArgumentParser(
        description="Recompute both PRs-Only and 100%-of-Competition (3,284-Account) Symmetric Lean-verified models from raw data."
    )
    ap.add_argument("--top", type=int, default=15, help="Rows to print in Top-N tables (default: 15)")
    ap.add_argument("--write-json", type=Path, default=None, help="Optional path to write recomputed summary JSON")
    args = ap.parse_args()

    res = compute_all_models()
    scopes = res["scopes"]
    sym_pts = res["sym_pts"]
    sym_flips = res["sym_flips"]
    dn = res["display_name"]
    ov = scopes["overall"]

    # Exact zero-sum conservation check across all 46,599 solves on BOTH tracks
    tot_act = sum(ov["actual_pts"].values())
    for mk in ("m1", "m2", "m3", "m4"):
        tot_m = sum(ov[f"{mk}_pts"].values())
        assert abs(tot_m - tot_act) < 1e-6, f"PRs-Only zero-sum failed for {mk}: {tot_m} vs {tot_act}"
        tot_s = sum(sym_pts[mk].values())
        assert abs(tot_s - tot_act) < 1e-6, f"Symmetric 3,284-Account zero-sum failed for {mk}: {tot_s} vs {tot_act}"

    print("=" * 98)
    print("LEFT-TO-SOLVE LEAN-VERIFIED FORENSICS — DUAL-TRACK FROM-SCRATCH REPRODUCTION (data/*.json.gz)")
    print("=" * 98)
    print(f"Census recomputed: {ov['solves']:,} solves / {fmt(ov['points'])} pointsV2 (0.0 exact zero-sum on BOTH tracks)")
    print("\n--- TRACK A: PRs Only (Upstream PRs + Signed /api/receipts, Exact Date B) ---")
    for lbl, key in [
        ("Cat 1: WITH Statements Handed In", "with_statement"),
        ("Cat 2: WITHOUT Statements Handed In", "without_statement"),
        ("Combined Contest Total", "overall"),
    ]:
        s = scopes[key]
        print(
            f"  {lbl:36s}: {s['solves']:5,d} / {fmt(s['points']):>9s} | "
            f"M1={s['m1_j_solves']:,}/{fmt(s['m1_j_pts'])} | M2={s['m2_j_solves']:,}/{fmt(s['m2_j_pts'])} | "
            f"M3(DateB)={s['m3_j_solves']:,}/{fmt(s['m3_j_pts'])} | M4={s['m4_j_solves']:,}/{fmt(s['m4_j_pts'])}"
        )
    print(f"  Pre-statement-merge PRs (Date B):     {ov['pre_stmt_solves']:,} solves / {fmt(ov['pre_stmt_pts'])} pts")

    handles = (
        set(ov["actual_pts"])
        | set(ov["m1_pts"]) | set(ov["m2_pts"]) | set(ov["m3_pts"]) | set(ov["m4_pts"])
        | set(sym_pts["m1"]) | set(sym_pts["m2"]) | set(sym_pts["m3"]) | set(sym_pts["m4"])
    )
    ranks_pr = {
        mk: {h: i + 1 for i, h in enumerate(sorted(handles, key=lambda h: (-ov[f"{mk}_pts"][h], h)))}
        for mk in ("actual", "m1", "m2", "m3", "m4")
    }
    top_pr = sorted(handles, key=lambda h: ranks_pr["m1"][h])[: args.top]
    print(f"\nTop {args.top} Combined — Track A: PRs Only (Ranked by Model 1):")
    print(f"  {'Rk':>3s} {'Act':>4s} {'Handle':20s} {'Actual':>9s} {'M1':>9s} {'M2':>9s} {'M3(DateB)':>10s} {'M4':>9s}")
    for h in top_pr:
        print(
            f"  #{ranks_pr['m1'][h]:2d} #{ranks_pr['actual'][h]:3d} {dn.get(h, h):20s} "
            f"{fmt(ov['actual_pts'][h]):>9s} {fmt(ov['m1_pts'][h]):>9s} {fmt(ov['m2_pts'][h]):>9s} "
            f"{fmt(ov['m3_pts'][h]):>10s} {fmt(ov['m4_pts'][h]):>9s}"
        )

    print("\n--- TRACK B: 100%-of-Competition Symmetric 3,284-Account /activity + Lean v4.33.1 (Sym-M1..Sym-M4) ---")
    for mk in ("m1", "m2", "m3", "m4"):
        sf = sym_flips[mk]
        print(
            f"  Sym-{mk.upper()}: {sf['jumped_vs_raw_count']:5,d} jumped vs Raw ({fmt(sf['jumped_vs_raw_pts']):>7s} pts) | "
            f"{sf['count']:5,d} flipped vs PRs-Only ({fmt(sf['pts']):>7s} pts) | tiers={dict(sf['by_tier_rows'])}"
        )

    ranks_sym = {
        mk: {h: i + 1 for i, h in enumerate(sorted(handles, key=lambda h: (-sym_pts[mk][h], h)))}
        for mk in ("m1", "m2", "m3", "m4")
    }
    top_sym = sorted(handles, key=lambda h: ranks_sym["m1"][h])[: args.top]
    print(f"\nTop {args.top} Combined — Track B: 100% Symmetric 3,284-Account (Ranked by Sym-M1):")
    print(
        f"  {'Rk':>3s} {'Act':>4s} {'Handle':20s} {'Base M1':>9s} {'Sym-M1':>9s} {'Δ M1':>9s} "
        f"{'Sym-M2':>9s} {'Sym-M3(B)':>10s} {'Sym-M4':>9s}"
    )
    for h in top_sym:
        print(
            f"  #{ranks_sym['m1'][h]:2d} #{ranks_pr['actual'][h]:3d} {dn.get(h, h):20s} "
            f"{fmt(ov['m1_pts'][h]):>9s} {fmt(sym_pts['m1'][h]):>9s} {fmt_delta(sym_pts['m1'][h] - ov['m1_pts'][h]):>9s} "
            f"{fmt(sym_pts['m2'][h]):>9s} {fmt(sym_pts['m3'][h]):>10s} {fmt(sym_pts['m4'][h]):>9s}"
        )

    # Cross-check exact 0.0 match against Track A published JSON
    if PUBLISHED_PRS_JSON.is_file():
        pub = json.loads(PUBLISHED_PRS_JSON.read_text(encoding="utf-8"))
        pub_m = pub["overall"]["summary"]["models"]
        for mk in ("m1", "m2", "m3", "m4"):
            assert ov[f"{mk}_j_solves"] == pub_m[mk]["jumped_solves"], f"PRs-Only {mk} solves mismatch!"
            assert abs(ov[f"{mk}_j_pts"] - pub_m[mk]["jumped_pts"]) < 1e-6, f"PRs-Only {mk} pts mismatch!"
        assert ov["pre_stmt_solves"] == pub["overall"]["summary"]["pre_stmt_merge_first_lean_solves"]
        for row in pub["overall"]["top30_m1"]:
            h = row["handle"].lower()
            for mk in ("m1", "m2", "m3", "m4"):
                assert abs(ov[f"{mk}_pts"][h] - row[f"{mk}_pts"]) < 1e-6, f"PRs-Only {h} {mk} mismatch!"
        print(
            "\n[PASS] TRACK A (PRs Only): 0.0 EXACT DELTA verified across all 4 models, all categories, "
            "and all Top-30 handles vs lean_verified_competition_forensics_full.json!"
        )

    # Cross-check exact 0.0 match against Track B published JSON (100% 3,284-account audit)
    if PUBLISHED_SYM_JSON.is_file():
        pub_s = json.loads(PUBLISHED_SYM_JSON.read_text(encoding="utf-8"))
        cws = pub_s["competition_wide_symmetric_standings"]
        assert ov["solves"] == cws["census_total_problems"], "Census total problems mismatch!"
        for mk in ("m1", "m2", "m3", "m4"):
            fs = cws["flip_summary_vs_prs_only"][mk]
            sf = sym_flips[mk]
            assert sf["count"] == fs["total_flipped_problems_vs_prs_only"], (
                f"Sym-{mk} flip count mismatch: {sf['count']} vs {fs['total_flipped_problems_vs_prs_only']}"
            )
            assert abs(sf["pts"] - fs["total_flipped_pts_vs_prs_only"]) < 1e-6, (
                f"Sym-{mk} flip pts mismatch: {sf['pts']} vs {fs['total_flipped_pts_vs_prs_only']}"
            )
            assert dict(sf["by_tier_rows"]) == fs["by_tier_rows"], f"Sym-{mk} tier rows mismatch!"
            for tk, tv in fs["by_tier_pts"].items():
                assert abs(sf["by_tier_pts"][tk] - tv) < 1e-6, f"Sym-{mk} tier {tk} pts mismatch!"
        checked = set()
        for list_key in (
            "top_100_sym_m1",
            "top_25_sym_m2",
            "top_25_sym_m3_date_b",
            "top_25_sym_m4",
            "top_25_tail3048_climbers_m1",
            "biggest_gainers_236_to_3284_m1",
            "biggest_losers_236_to_3284_m1",
        ):
            for row in cws.get(list_key, []):
                h = row["handle_lower"]
                if h in checked:
                    continue
                checked.add(h)
                assert abs(ov["actual_pts"][h] - row["raw_pts"]) < 1e-6, (
                    f"Raw {h} pts mismatch: {ov['actual_pts'][h]} vs {row['raw_pts']}"
                )
                assert abs(ov["m1_pts"][h] - row["base_m1_pts"]) < 1e-6, (
                    f"Base-M1 {h} pts mismatch: {ov['m1_pts'][h]} vs {row['base_m1_pts']}"
                )
                for mk in ("m1", "m2", "m3", "m4"):
                    assert abs(sym_pts[mk][h] - row[f"sym_{mk}_pts"]) < 1e-6, (
                        f"Sym-{mk} {h} pts mismatch: {sym_pts[mk][h]} vs {row[f'sym_{mk}_pts']}"
                    )
        elapsed = time.monotonic() - t0
        print(
            f"[PASS] TRACK B (100% Symmetric 3,284-Account): 0.0 EXACT DELTA verified across Sym-M1..Sym-M4, "
            f"all flip counts/tier breakdowns, and all {len(checked)} published handles vs "
            f"full3268_symmetric_fork_activity_audit.json in {elapsed:.2f}s!"
        )

    if args.write_json:
        summary = {
            "prs_only": {
                k: {
                    "solves": s["solves"], "points": round(s["points"], 1),
                    "pre_stmt_solves": s["pre_stmt_solves"], "pre_stmt_pts": round(s["pre_stmt_pts"], 1),
                    **{f"{mk}_jumped_solves": s[f"{mk}_j_solves"] for mk in ("m1", "m2", "m3", "m4")},
                    **{f"{mk}_jumped_pts": round(s[f"{mk}_j_pts"], 1) for mk in ("m1", "m2", "m3", "m4")},
                }
                for k, s in scopes.items()
            },
            "symmetric_3284accounts": {
                mk: {
                    "jumped_vs_raw_problems": sym_flips[mk]["jumped_vs_raw_count"],
                    "jumped_vs_raw_pts": round(sym_flips[mk]["jumped_vs_raw_pts"], 1),
                    "flipped_vs_prs_only_problems": sym_flips[mk]["count"],
                    "flipped_vs_prs_only_pts": round(sym_flips[mk]["pts"], 1),
                    "by_tier_rows": dict(sym_flips[mk]["by_tier_rows"]),
                    "by_tier_pts": {tk: round(tv, 1) for tk, tv in sym_flips[mk]["by_tier_pts"].items()},
                }
                for mk in ("m1", "m2", "m3", "m4")
            },
        }
        args.write_json.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
        print(f"Wrote {args.write_json}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
