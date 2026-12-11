# Sonnet prompt: cut the output validation pipeline down (no GX, ~30-40 checks)

Paste everything below the line into the workplace UAT Sonnet.

---

## Goal

You built a monthly validation pipeline for the persona outputs (L0-L7, about 160 checks per model, GX Core, a
capture run + master run + validation run). Keep the idea, make it proportionate: one validation run after the
persona master, about 30-40 checks per model, plain PySpark, catching the incidents we actually had. A FAIL will
later block the monthly DCORE card load, so every check that can FAIL must be worth stopping the load for.

Incidents it must catch: A2 Reachable share doubling after a reference-table change (21% → 40%); a source not
refreshed so states slide to Unknown; a stage dropping rows; evidence dated after the observation date; join
fan-out duplicates. A code change breaking a rule is caught by the unit and spec tests, not here.

## Decisions already made (do not change)

1. **Drop GX entirely.** Remove the dependency, the adapter, the sanitiser and the GX module. One aggregation pass
   per output dataset computes the counts; checks are plain comparisons on those numbers.
2. **No capture run, no account-level snapshots.** Drop the capture pipeline and its HDFS snapshot folder. Baseline =
   an append-only **aggregate history** dataset: one row per (`model_id`, `observation_date`, axis, state) with count
   and share, plus one row per tracked input-coverage metric. Written by the validation run after it passes or warns
   (re-running a month replaces that month's rows). Aggregates only, never account ids.
3. **Keep, in this form:**
   - **L0 freshness:** source tables loaded through the observation month-end. **Add:** log the partition / snapshot
     date each fallback dataset actually used (`WMSnapshotDataset` `adv_load_date`, `SnapshotFolderDataset` UC1
     `snapshot_date`); FAIL if older than the allowed age (set per source, state the values you chose).
   - **L1 contract:** required columns, key uniqueness on `(account_id, observation_date)` per output (this is the
     fan-out check), not-null on keys and state columns, states within vocabulary. **Add:** every row's `model_id`
     equals `params:model_id` and `observation_date` equals the expected month-end (and is a month-end).
   - **L2 population:** spine ↔ every axis ↔ master reconcile both ways, dropped-row counts. **Add:** spine count vs
     the source book in the model's DPD range at the month-end (rows lost before the spine).
   - **L3, cheap invariants only:** no evidence date after `observation_date`; Unknown implies no evidence; A3
     points ↔ level. Drop the A4 decision-tree replay and every other full re-derivation.
   - **L5 drift, slim:** per axis and state, share move in percentage points vs the previous month in the history;
     Unknown share per axis vs a bound; states appearing or vanishing. States under 2% share are reported, never
     FAIL. Drop PSI, level / numeric drift and trailing-range checks.
   - **New, reference codes:** DCORE result codes in the month that are unmapped in `_dcore_codes`, and codes whose
     A2 category changed vs the previous month's mapping (keep the mapping's per-code category in the history as
     aggregates).
   - **New, input coverage:** share of accounts with CASA, internal salary, bureau salary, any DCORE contact at the
     month-end, tracked in the history and drift-checked like states (WARN only).
4. **Drop:** L4 (fold id agreement into L1/L2), L6 (stayers, two-rung jumps, restatement hashes), L7 from the run
   (outcome lag of 3 months; if worth keeping, a separate quarterly report pipeline, not part of this gate),
   acknowledgement machinery beyond a simple per-check, per-month `acknowledged` list in parameters.
5. **Thresholds:** derive from history, not defaults. Rebuild the aggregate history from the persona outputs that
   exist for past month-ends (as far back as available, at least 2026-03 to 2026-10, per model_id). Per state:
   WARN at max observed month-to-month move + 2 pp, FAIL at 2 × that (minimum 5 pp). Unknown bound = highest
   observed Unknown share + 5 pp. Put every threshold in parameters, one block per model_id.
6. **Rollout:** gate is **warn-only** (report, never fail the run) until a parameter flag is switched; we switch it
   after 2-3 live months.
7. Tests: one pass case and one firing case per check, nothing more. Delete the mutation tests and the tests of
   removed checks.

## Hard rules

- Kedro I/O only through node inputs / outputs, never `spark.read` or paths; `model_id` from `params:model_id`.
- Explicit catalog entries only (our Kedro does not resolve dataset-factory patterns).
- Reports and history are aggregates only: no account ids, CIFs or row samples anywhere.
- Do not change persona pipeline code (`crx_persona` axes, obs base, master) in this task. If a check needs a column
  the outputs don't carry, list it instead of adding it.
- Before editing `catalog_crx.yml` / `pipeline_registry.py`, list their top-level keys; after, confirm none were
  removed.
- black (88) + ruff + pylint on every changed file.

## Deliverables

1. The cut-down pipeline (validation run only), its parameters per model_id, catalog entries for the report and the
   aggregate history, tests as in decision 7. Removed modules / datasets / HDFS folders listed.
2. A PROD run snippet that backfills the aggregate history for all four model_ids from existing past outputs, then
   runs validation on the latest month in warn-only mode.
3. A short summary to paste back (after the PROD run): check count per layer before → after; per model_id the verdict
   and every WARN / FAIL with its number and threshold; the thresholds derived in decision 5 (table per model_id);
   fallback dates used; any check you think will fire falsely and why; columns you needed but the outputs lack.
