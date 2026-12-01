**Step 7.** In PROD after the pull, for **all four model_ids**. Set `model_id` in `conf/dev/globals_dev.yml` before each run. Use the `cc` pipelines for cc_60_180 / cc_180_plus and `rl` for rl_60_180 / rl_180_plus. Keep this order: the snapshot must run before the rerun overwrites the states.

Snapshot (seconds):

```bash
kedro run --env=dev --pipeline=crx_cc_b34_snapshot
```

```bash
kedro run --env=dev --pipeline=crx_rl_b34_snapshot
```

Rerun with the fix (DCORE staging → primary → persona axes):

```bash
kedro run --env=dev --pipeline=<model_id>.persona_e2e
```

Compare:

```bash
kedro run --env=dev --pipeline=crx_cc_b34_compare
```

```bash
kedro run --env=dev --pipeline=crx_rl_b34_compare
```

Paste back, per model_id, the `=== B34 REFERENCE / B34 ROWS / B34 A2 / B34 OTHER AXES … START ===` … `END ===` blocks.

Expected:
- B34 A2 new ≈ expected in every month (cc_60_180 08-31: 21.0%; rl_60_180: 26.2%).
- Only Reachable moves, to Non-Reachable or Unknown (cc 08-31 ≈ 3,110 / 593; rl ≈ 752 / 198).
- Location unchanged; A1, A3 and det unchanged.
- One row per code in the reference.

Small differences can come from codes whose category moves to ENBD's. B34 REFERENCE lists them.
