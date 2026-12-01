# Sonnet prompt: why did A2 Reachable double for cc_60_180 at 2026-08-31?

Paste everything below the line into the workplace UAT Sonnet.

---

## Goal

The GRR persona deck (built 2026-11-15) showed A2 locatability for cards 61-180 at 2026-08-31 as Reachable
21.0%, Non-Reachable 67.6%, Unknown 11.4% (loans Reachable 26.2%). The current persona output, used in the GRR
combination workbook, gives Reachable 40.1% (7,727 of 19,292), Non-Reachable 51.4%, Unknown 8.1%. Location is
unchanged (Skip ~44%, Unknown ~32% in both). Only reachability moved. Find out why, and say which number is
right to show GRR.

## What we know

- A2 code (`crx_persona/a2_locatability/`, `_dcore_codes.py`) has not changed since 2026-11-09 in our mirror.
  Shared pieces changed after 11-15: council refactor (bundle 25), spell tables removed / obs base (bundle 30),
  WM snapshots (bundles 32-33), persona e2e rerun (late November).
- Reachability = DCORE calls on the scored account's agreement, all history up to the observation date, with the
  `RIGHT_PARTY_CONTACT` list. That list holds payment postings and e-mails as well as calls. An earlier note had
  cc_60_180 Reachable at 07-31 going from 4,046 to 7,524 after a rerun.
- The DCORE contact source now runs to about 2026-10-14. When the deck was built it may have ended earlier.

## Questions (cc_60_180 first, then rl_60_180)

1. **Is there an older A2 output?** Look for any copy from before the late-November rerun: versioned datasets,
   HDFS trash, check snapshots, the persona deck run in `tmp_validation/`. If one exists, crosstab old vs new
   reachability at 08-31 and 07-31.
2. **Reachable share per month end**, 2026-03-31 to the latest, from the current output. Is the jump at every
   month end or only the late ones?
3. **Data arrival:** do the DCORE contact rows that decide Reachable at 08-31 carry a load / ingestion date? How
   many of them arrived after 2026-11-15? Recompute Reachable at 08-31 using only rows loaded by 2026-11-15.
4. **What makes them reachable now:** for Reachable accounts at 08-31, the result name of the contact that
   decides it (top 20 by accounts), its class from the RPC check (conversation / not a conversation / unclear,
   `tmp_validation/uc1_rpc_check/`), and its month.
5. **Code path:** with today's data, does the pre-11-15 code (bundle 25 / 30 changes undone in a temp copy, or
   reasoning from the diffs if that is too heavy) give a different count? Point to the line that changes it,
   if any.

## Hard rules

- Catalog loads only; `model_id` from `catalog.load("params:model_id")`, in the file names.
- Code in a tracked temp folder `tmp_validation/a2_reach_jump/`; results aggregates only (counts, shares, result
  names; no account, CIF or agent ids), committed there. No pipeline, catalog or registry changes.

## Deliverable

A summary to paste back: per question the numbers and a one-line verdict; then the cause in two lines and which
reachable share (and as of which data) we should show GRR.
