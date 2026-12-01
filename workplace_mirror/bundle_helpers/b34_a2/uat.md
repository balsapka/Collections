**Step 4.** Ask Sonnet the following in one go, and fix what it finds before committing:

> **Goal.** Bundle 34 fixes the DCORE result reference (`stg_dcore_mst_result`: one row per code, ENBD's row first) and adds an A2 guard (a failed-call result is never a contact). Read the bundle summary and the two changed modules.
>
> **Decisions already made (don't revisit):** ENBD row first, then EI, KSA, EGYPT, then any other unit; latest `edp_load_date` before business unit; codes without an ENBD row keep another unit's row.
>
> **Hard rules:** change nothing else. Node code reads only through node inputs.
>
> **Deliverables in your reply:**
> 1. `stg_dcore_mst_result.py` imports and builds on a few hand-made rows: code 323 with ENBD UNS and a later EI SUC gives UNS; one row per code. If `col_mst_result` in UAT has no `edp_load_date` column, say so and stop.
> 2. Every top-level key the apply added or removed in `pipeline_registry.py` and `conf/base/catalog/*.yml`, compared with the last commit. Expected:
>    - The registry adds the `b34_check` import and `crx_cc_b34_snapshot`, `crx_rl_b34_snapshot`, `crx_cc_b34_compare`, `crx_rl_b34_compare`.
>    - The catalog adds `catalog_tmp_b34_check.yml` (`crx_cc_b34_old_states`, `crx_rl_b34_old_states`).
>    - Nothing is removed. Put back anything else that went missing, including the four `casa_windows*` entries and the `*.persona_e2e` lines.
> 3. `kedro registry list` shows the four b34 pipelines. `col_mst_result`, `dcore_stg_mst_result` and `dcore_prm_followup_outcomes` are catalog entries.
> 4. Update any existing unit test of `stg_dcore_mst_result` and of A2's contact rule to the new behaviour (existing test style); they pass. black, ruff and pylint clean on the touched files.
