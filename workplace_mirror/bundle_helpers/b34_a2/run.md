**Step 7.** In PROD after the pull, for **all four model_ids**. Set `model_id` in `conf/dev/globals_dev.yml` before each run. Use `cc` in the pipeline names for cc_60_180 / cc_180_plus and `rl` for rl_60_180 / rl_180_plus. Keep this order: the snapshot must run before the A2 rerun overwrites the states. No persona e2e is needed: A1, A3 and A4 read result names only, so only the result reference, the follow-up outcomes and A2 are rebuilt.

1. Snapshot the persisted states (seconds):

```bash
kedro run --env=dev --pipeline=crx_cc_b34_snapshot
```

2. Rebuild the result reference with the fix:

```bash
kedro run --env=dev --pipeline=dcore_staging --nodes=dcore_stage_mst_result
```

3. Rebuild the follow-up outcomes, which carry the category:

```bash
kedro run --env=dev --pipeline=dcore_primary --nodes=dcore_build_prm_followup_outcomes
```

4. Rerun A2:

```bash
kedro run --env=dev --pipeline=crx_cc_a2_locatability
```

5. Compare:

```bash
kedro run --env=dev --pipeline=crx_cc_b34_compare
```

If Kedro does not find a node name, `kedro registry describe dcore_staging` / `dcore_primary` lists the right names. If the DCORE tables are not stored per model_id, steps 2 and 3 only need to run once; running them again is harmless.

Paste back, per model_id, the `=== B34 REFERENCE / B34 ROWS / B34 A2 / B34 OTHER AXES … START ===` … `END ===` blocks.

Expected:
- B34 A2 new ≈ expected in every month (cc_60_180 08-31: 21.0%; rl_60_180: 26.2%).
- Only Reachable moves, to Non-Reachable or Unknown (cc 08-31 ≈ 3,110 / 593; rl ≈ 752 / 198).
- Location unchanged.
- One row per code in the reference.

B34 OTHER AXES shows no change because A1, A3 and A4 were not rerun. Small A2 differences can come from codes whose category moves to ENBD's; B34 REFERENCE lists them.
