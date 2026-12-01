# DCORE mst_result fix: scoping (Claude Code terminal output, 2026-12-01)

Typed from 4 photos. Branch feature/persona_refactor.

> it was a prompt for you

Understood. I'll print the files in full, then check whether any local sample data can answer items 2 and 4.

Ran 3 shell commands

Items 1 and 3 are answered from the repo. Items 2 and 4 can only be partly answered here, because there is no PROD access.

## 1. Build path (printed above)

- Node: `src/enbd_collections/nodes/staging/dcore/stg_dcore_mst_result.py`. The bug is `dedup_latest(raw_df, partition_cols=["szresultcode"], order_col="dtupdtimestamp")`, which ignores `szbusinessunit`.
- Pipeline: `src/enbd_collections/pipelines/dcore/staging.py:151-156`. The node `dcore_stage_mst_result` reads `col_mst_result` and writes `dcore_stg_mst_result`.
- Catalog:
  - Raw input `col_mst_result` is at `conf/base/catalog/catalog_raw_dcore.yml:144-149`.
  - Output `dcore_stg_mst_result` is at `conf/base/catalog/catalog_outputs.yml:248-250`.

## 2. Business units and missing ENBD codes (partly answered)

The schema-intelligence profile (`data/08_reporting/schema_intelligence/dcore/tables/col_mst_result.json`) was taken on 2026-07-21 from a single `edp_load_date`:

| szbusinessunit | Rows |
|---|---|
| ENBD | 228 |
| EI | 223 |
| EGYPT | 114 |
| KSA | 44 |

- The table has 609 rows and 293 distinct `szresultcode` values. ENBD has only 228 rows, so at least 65 codes have no ENBD row. This assumes one ENBD row per code per snapshot.
- The node comments say 1,206 rows, 289 codes, and ENBD=452, EI=438, EGYPT=228, KSA=88. That is exactly two snapshots, which matches the staging model's "two snapshots present".
- Not answerable here: the exact codes without an ENBD row and the 20 largest by cc_60_180 event rows. That needs PROD queries.
- Two decisions for the fix:
  - The dedup also has to pick the latest `edp_load_date`.
  - Codes with no ENBD row need a rule. Either fall back to the latest non-ENBD row, or leave them null. Choosing null would change `result_category` for those events.

## 3. Downstream readers

- Direct reader: only `dcore_build_prm_followup_outcomes` (`pipelines/dcore/primary.py:48-51`).
  - It calls `prm_dcore.build_followup_outcomes` (`prm_dcore.py:216-254`).
  - That does a left join on `szresultcode` alone, taking `result_name` and `result_category`.
  - Any fix must leave exactly one row per code, or follow-up events get duplicated.
- Indirect readers via `dcore_prm_followup_outcomes`:
  - `nodes/intermediate/dcore/int_dcore_contact.py` counts SUC, UNS, PTP, BRK and LGL.
  - `nodes/features/location/feat_cif_location_monthly.py:204`.
  - `crx_persona/_common.py:272-289`.
  - The A1, A2 and A3 followup inputs.
  - A2 and A3 also use `crx_persona/_dcore_codes.py`.

## 4. EI accounts in our bases (not answerable here)

- The repo's `col_his_followup` and agreement staging models have no business-unit column.
- `szbusinessunit` appears only on `col_his_activitydetails` (78% null) and the mail table, and the staging nodes drop it.
- Answering needs a PROD query on those raw tables, or on the agreement or product-portfolio reference. I can write that snippet in the `tmp_validation/a2_reach_jump/` style for you to run.

Do you want me to write the bundle-34 fix? I'd keep the ENBD row per code from the latest snapshot and make the fallback for codes with no ENBD row an explicit choice.
