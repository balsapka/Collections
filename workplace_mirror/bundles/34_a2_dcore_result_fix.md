# Mirror bundle 34 — DCORE result reference: ENBD row per code + A2 failed-call guard (reachability back to the deck)

apply_bundle version: 7 · built 2026-12-01 from `7bda244..e592f45` · source: 2 added, 3 replaced, 0 deleted · helpers: 0

## Steps — do these in order, from the workplace repo root

The bundle file and the apply script live in `data/input/mirror_bundles/` (gitignored) and are
never committed; only `src/` and `conf/` are (step 5). Copy each command
block exactly as it is.

### In UAT

**Step 1.** Work on a branch (the apply script refuses to run on main):

```bash
git checkout -b feature/a2_dcore_result_fix
```

**Step 2.** Create the folder, then save this file **raw** (GitHub → Raw → copy all) as `data/input/mirror_bundles/34_a2_dcore_result_fix.md`:

```bash
mkdir -p data/input/mirror_bundles
```

**Step 3.** Write the apply script, apply, and list what changed — must end with `APPLY PASSED`:

```bash
python -c "import pathlib, re; d = pathlib.Path('data/input/mirror_bundles'); md = (d / '34_a2_dcore_result_fix.md').read_text(encoding='utf-8'); sec = md.split('\n## Apply script\n', 1)[1]; m = re.search(r'^(\x60{5,})python\n(.*?)\n\1$', sec, re.S | re.M); (d / 'apply_bundle.py').write_text(m.group(2) + '\n', encoding='utf-8'); print('apply_bundle.py written')" && python data/input/mirror_bundles/apply_bundle.py data/input/mirror_bundles/34_a2_dcore_result_fix.md --apply && git status --short
```

A file this repo changed since the bundle's copy (an edit at work, a lint fix) is
merged, not refused: the apply lists it as `MERGED`. Look at its `git diff` before
committing.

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

**Step 5.** Commit the source only, and push:

```bash
git add src conf && git commit -m "Bundle 34: DCORE result reference keeps ENBD's row per code; A2 failed-call guard; temporary b34 check" && git push -u origin feature/a2_dcore_result_fix
```

**Undo** (before step 5) — puts every touched file back to the last commit:

```bash
python data/input/mirror_bundles/apply_bundle.py data/input/mirror_bundles/34_a2_dcore_result_fix.md --revert
```

### In PROD

**Step 6.** Get the branch:

```bash
git fetch origin && git checkout feature/a2_dcore_result_fix && git pull
```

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

**When you are done**, give the *Cleanup prompt* at the bottom to the workplace
assistant in UAT.

## What this bundle does

**What this bundle does.** Brings A2 reachability back to the figures in the GRR persona deck (cards 61–180 Reachable 21.0%, loans 26.2% at 2026-08-31), with two fixes. **Apply on top of bundles 25–33, their cleanups and the persona e2e master.**

- **Why.** `col_mst_result` has one row per result code and business unit. `stg_dcore_mst_result` kept one row per code by latest `dtupdtimestamp` only. Code 323 RINGING NO RESPONSE is UNS for ENBD and SUC for EI (EI updated 2026-11-02). After the staging rebuild, EI's SUC won. A2 counts any outbound SUC call as a contact, so unanswered ringing calls made customers reachable: 57% of Reachable accounts, cc 40% / rl 50% instead of 21% / 26%. The reach-jump check reproduced the deck exactly once failed calls are not counted as contacts.
- **Fix 1, staging** (`nodes/staging/dcore/stg_dcore_mst_result.py`): still one row per `szresultcode`. It now takes the latest `edp_load_date`, then the business unit in order ENBD, EI, KSA, EGYPT (others last), then the latest `dtupdtimestamp`. Codes with no ENBD row keep their EI / KSA / EGYPT row, so no category goes missing. The file is replaced whole: the old `dedup_latest` call goes, and `utils/dedup.py` is untouched.
- **Fix 2, A2 guard** (`crx_persona/a2_locatability/signals.py`): a failed-call result (`_dcore_codes.FAILED_CALL`) is never a contact, whatever its category. This keeps A2 safe from future reference changes.
- **Who else is affected.** `dcore_prm_followup_outcomes` takes `result_category` from the reference. Readers downstream: `int_dcore_contact` (SUC / UNS / PTP counts), the location feature, and A1–A3 through the follow-up. A1 and A3 read result names only, so they should not move. The check shows it.
- **Temporary check:** `crx_persona/b34_check.py`, `catalog_tmp_b34_check.yml` (2 entries) and 4 registry lines. The snapshot copies all four axes' states before the rerun. The compare prints:
  - the codes whose category changed and their events;
  - per month: rows and changed states, plus the Reachable share old / new / expected;
  - the 08-31 crosstabs.

Tested in the mirror:
- Staging spec `checks/dcore_mst_result_spec.py` (6/6): ENBD beats a later EI update, the no-ENBD fallback order, latest snapshot first, one row per code.
- A2 spec `checks/a2_engine_spec.py` (37/37), including a new case: ringing calls tagged SUC stay failed. It fails without the guard.
- Check module run on toy data.
- Smoke at baseline plus the two temp entries.
- black, ruff and pylint clean on the touched files.

## Instructions for the workplace assistant

1. Do not retype or hand-edit code from this file; `apply_bundle.py` writes it.
2. `--apply` must print **APPLY PASSED**. A `MERGED` file differed from the copy
   this bundle was built from; show the user its `git diff` before committing.
3. `DAMAGED` means the markdown copy was altered — recopy the raw file.
4. If an import fails, run `--revert` and report.
5. Touch nothing outside the manifest. Never commit `data/input/mirror_bundles/`.

## Manifest

| Action | Path |
|---|---|
| add | `conf/base/catalog/catalog_tmp_b34_check.yml` |
| replace | `src/enbd_collections/nodes/staging/dcore/stg_dcore_mst_result.py` |
| replace | `src/enbd_collections/pipeline_registry.py` |
| replace | `src/enbd_collections/pipelines/crx_persona/a2_locatability/signals.py` |
| add | `src/enbd_collections/pipelines/crx_persona/b34_check.py` |

## Files

### FILE: `conf/base/catalog/catalog_tmp_b34_check.yml`
action: add · new sha256 `626f3e79abe55e13529b41756f661ec38356fde4e5d3494a833f013967bfa0e9` · new trailing newline: yes

New:

`````yaml
# TEMPORARY (bundle 34): the persona states before the DCORE result-code fix; removed by the bundle's cleanup.
crx_cc_b34_old_states:
  type: spark.SparkDataset
  file_format: parquet
  filepath: "${_project.hdfs_path}/${globals:model_id}/${globals:folders.persona}/b34_check/crx_cc_b34_old_states"
  save_args:
    mode: overwrite

crx_rl_b34_old_states:
  type: spark.SparkDataset
  file_format: parquet
  filepath: "${_project.hdfs_path}/${globals:model_id}/${globals:folders.persona}/b34_check/crx_rl_b34_old_states"
  save_args:
    mode: overwrite
`````

### FILE: `src/enbd_collections/nodes/staging/dcore/stg_dcore_mst_result.py`
action: replace · base sha256 `53a41dc96da56aa154e55bff74c5068218874847320d8c384e75ee98faf886c5` · base trailing newline: yes · new sha256 `3fca849a8c243493fad453d897912d2f63315873236ee763b73daeb4944c2d67` · new trailing newline: yes

Base (as photographed — used only for the safety check and --revert):

`````python
"""
Staging layer: stg_dcore_mst_result -> col_mst_result cleaned.

Grain: szresultcode (reference table — full load, no scope filtering)
Source: ai_tdv_dcorecapex_group_collections.col_mst_result (14 columns -> 7 kept)

Result code reference table. Decodes szresultcode in col_his_followup and
col_cur_agreementalloc into semantic categories.

szcategorycode values (observed from schema intelligence):
  INT=546  internal/informational actions
  UNS=234  unsuccessful contact attempts
  LGL=226  legal actions taken
  SUC=158  successful contacts
  PTP=30   promise to pay obtained
  BRK=12   broken promise

Used in primary layer to enrich followup outcomes with category labels.
1,206 rows — reference table, full-load.
"""


from pyspark.sql import DataFrame

from enbd_collections.nodes.utils.dedup import dedup_latest

_SELECT_COLS = [
    # Keys
    "szresultcode",  # Result code PK (289 distinct)
    # Decoded meaning
    "szresultname",  # Human-readable result name (0% null)
    "szcategorycode",  # Category: INT/UNS/LGL/SUC/PTP/BRK (0% null)
    # Business unit scope
    "szbusinessunit",  # BU: ENBD=452, EI=438, EGYPT=228, KSA=88 (0% null)
    # Flags
    "cglobalyn",  # Global (applies to all BUs): always "Y" (0% null)
    "cactive",  # Active flag: always "Y" in sample (0% null)
    # Timestamps
    "dtupdtimestamp",  # Last update timestamp
]

# Dropped: cpendingapproval (approval workflow status, not ML-relevant),
#   cinitiatesurvey (76.3% null), cgendisposition (0.17% null, workflow flag),
#   szgencode (65.8% null, GUID-like codes), szorgcode (always "001")


def build(raw_df: DataFrame) -> DataFrame:
    """Clean col_mst_result reference table (full load).

    Full-load reference table — no scope filtering.

    Args:
        raw_df: Raw col_mst_result table (1,206 rows, 14 columns).
    """
    df = dedup_latest(
        raw_df,
        partition_cols=["szresultcode"],
        order_col="dtupdtimestamp",
    )

    return df.select(*_SELECT_COLS)
`````

New:

`````python
"""
Staging layer: stg_dcore_mst_result -> col_mst_result cleaned.

Grain: szresultcode (reference table — full load, no scope filtering)
Source: ai_tdv_dcorecapex_group_collections.col_mst_result (14 columns -> 7 kept)

Result code reference table. Decodes szresultcode in col_his_followup and
col_cur_agreementalloc into semantic categories. The primary layer joins it on
szresultcode alone, so exactly one row per code is kept.

col_mst_result holds one row per result code and business unit (ENBD, EI, EGYPT, KSA)
in each edp_load_date snapshot, and the category can differ by business unit (code 323
RINGING NO RESPONSE: ENBD UNS, EI SUC). The kept row per code: the latest snapshot,
then the business unit in _BUSINESS_UNIT_ORDER (ENBD first; any other unit last), then
the latest dtupdtimestamp.

szcategorycode values (observed from schema intelligence):
  INT=546  internal/informational actions
  UNS=234  unsuccessful contact attempts
  LGL=226  legal actions taken
  SUC=158  successful contacts
  PTP=30   promise to pay obtained
  BRK=12   broken promise

Used in primary layer to enrich followup outcomes with category labels.
1,206 rows — reference table, full-load.
"""

from pyspark.sql import Column, DataFrame, Window
from pyspark.sql import functions as F

# The business unit whose row wins for a code, in order; any other unit comes last.
_BUSINESS_UNIT_ORDER = ("ENBD", "EI", "KSA", "EGYPT")

_SELECT_COLS = [
    # Keys
    "szresultcode",  # Result code PK (289 distinct)
    # Decoded meaning
    "szresultname",  # Human-readable result name (0% null)
    "szcategorycode",  # Category: INT/UNS/LGL/SUC/PTP/BRK (0% null)
    # Business unit scope
    "szbusinessunit",  # BU: ENBD=452, EI=438, EGYPT=228, KSA=88 (0% null)
    # Flags
    "cglobalyn",  # Global (applies to all BUs): always "Y" (0% null)
    "cactive",  # Active flag: always "Y" in sample (0% null)
    # Timestamps
    "dtupdtimestamp",  # Last update timestamp
]

# Dropped: cpendingapproval (approval workflow status, not ML-relevant),
#   cinitiatesurvey (76.3% null), cgendisposition (0.17% null, workflow flag),
#   szgencode (65.8% null, GUID-like codes), szorgcode (always "001")


def _business_unit_rank() -> Column:
    """Position of ``szbusinessunit`` in ``_BUSINESS_UNIT_ORDER``; others after it."""
    unit = F.upper(F.trim(F.col("szbusinessunit")))
    rank = F.lit(len(_BUSINESS_UNIT_ORDER))
    for position, name in enumerate(_BUSINESS_UNIT_ORDER):
        rank = F.when(unit == name, position).otherwise(rank)
    return rank


def build(raw_df: DataFrame) -> DataFrame:
    """Clean col_mst_result reference table (full load): one row per szresultcode,
    chosen as the module docstring says.

    Args:
        raw_df: Raw col_mst_result table (1,206 rows, 14 columns).
    """
    order = Window.partitionBy("szresultcode").orderBy(
        F.col("edp_load_date").desc(),
        _business_unit_rank(),
        F.col("dtupdtimestamp").desc(),
        F.col("szbusinessunit"),
    )
    return (
        raw_df.withColumn("_rn", F.row_number().over(order))
        .filter(F.col("_rn") == 1)
        .select(*_SELECT_COLS)
    )
`````

### FILE: `src/enbd_collections/pipeline_registry.py`
action: replace · base sha256 `44210339d936d6a4d94b20dd98dbf82064aa60e18e919c36e26bb7d2a2bf272d` · base trailing newline: yes · new sha256 `3af79060001305e62f3bad0a61a6ac3feced04a3f0e575f0898b31ac8f1f43e9` · new trailing newline: yes

Base (as photographed — used only for the safety check and --revert):

`````python
"""Project pipeline registry."""

from kedro.pipeline import Pipeline

from enbd_collections.pipelines import schema_intelligence as si
from enbd_collections.pipelines import credit_card as cc_dpl
from enbd_collections.pipelines import credit_card_way4 as cc_way4
from enbd_collections.pipelines import demographics as demo
from enbd_collections.pipelines import bureau
from enbd_collections.pipelines import retail_loans

from enbd_collections.pipelines.credit_card import staging as cc_dpl_stg
from enbd_collections.pipelines.credit_card import primary as cc_dpl_prm
from enbd_collections.pipelines.credit_card import features as cc_dpl_feat
from enbd_collections.pipelines.credit_card import spine as cc_dpl_spine
from enbd_collections.pipelines.credit_card import model_input as cc_dpl_mi

from enbd_collections.pipelines.credit_card_way4 import staging as cc_way4_stg
from enbd_collections.pipelines.credit_card_way4 import primary as cc_way4_prm
from enbd_collections.pipelines.credit_card_way4 import features as cc_way4_feat
from enbd_collections.pipelines.credit_card_way4 import spine as cc_way4_spine
from enbd_collections.pipelines.credit_card_way4 import target as cc_way4_target
from enbd_collections.pipelines.demographics import staging as demo_stg
from enbd_collections.pipelines.demographics import intermediate as demo_int
from enbd_collections.pipelines.demographics import primary as demo_prm
from enbd_collections.pipelines.demographics import features as demo_feat

from enbd_collections.pipelines.bureau import staging as bureau_stg
from enbd_collections.pipelines.bureau import primary as bureau_prm
from enbd_collections.pipelines.bureau import intermediate as bureau_int
from enbd_collections.pipelines.bureau import features as bureau_feat
from enbd_collections.pipelines.bureau import salary_bounces as bureau_salary_bounces

from enbd_collections.pipelines.casa import primary as casa_prm
from enbd_collections.pipelines.casa import features as casa_feat
from enbd_collections.pipelines.casa import windows as casa_win
from enbd_collections.pipelines.casa import windows_all_models as casa_win_all
from enbd_collections.pipelines.casa import windows_casa as casa_win_casa
from enbd_collections.pipelines.casa import windows_casa_all_models as casa_win_casa_all
from enbd_collections.pipelines.products import features as products_feat
from enbd_collections.pipelines.products import primary as products_prm

from enbd_collections.pipelines.retail_loans import staging as retail_loans_stg
from enbd_collections.pipelines.retail_loans import primary as retail_loans_prm
from enbd_collections.pipelines.retail_loans import intermediate as retail_loans_int
from enbd_collections.pipelines.retail_loans import features as retail_loans_feat
from enbd_collections.pipelines.retail_loans import spine as retail_loans_spine
from enbd_collections.pipelines.retail_loans import target as retail_loans_target

from enbd_collections.pipelines import dcore
from enbd_collections.pipelines.dcore import staging as dcore_stg
from enbd_collections.pipelines.dcore import primary as dcore_prm
from enbd_collections.pipelines.dcore import intermediate as dcore_int
from enbd_collections.pipelines.dcore import features as dcore_feat

from enbd_collections.pipelines.sampling import dpl as sampling_dpl
from enbd_collections.pipelines.sampling import overdue as sampling_overdue
from enbd_collections.pipelines.sampling import aecb as sampling_aecb
from enbd_collections.pipelines.sampling import demographics as sampling_demo
from enbd_collections.pipelines.sampling import ddi as sampling_ddi
from enbd_collections.pipelines.sampling import way4 as sampling_way4
from enbd_collections.pipelines.sampling import retail_loans as sampling_retail
from enbd_collections.pipelines.sampling import dcore as sampling_dcore
from enbd_collections.pipelines.validation import mpdpd as validation_mpdpd
from enbd_collections.pipelines.validation import (
    demographics as validation_demographics,
)
from enbd_collections.pipelines.validation import (
    validate_dcore_cc_180_plus as validation_dcore_cc_180_plus,
)
from enbd_collections.pipelines.bureau import validation as validation_bureau
from enbd_collections.pipelines import model_input
from enbd_collections.pipelines import model_training
from enbd_collections.pipelines import model_reporting
from enbd_collections.pipelines.crx_persona import (
    cc_full_history as crx_cc_full_history,
)
from enbd_collections.pipelines.crx_persona import (
    cc_raw_extract as crx_cc_raw_extract,
)
from enbd_collections.pipelines.crx_persona import (
    cc_a4_deterioration as crx_cc_a4_deterioration,
)
from enbd_collections.pipelines.crx_persona import (
    cc_a2_locatability as crx_cc_a2_locatability,
)
from enbd_collections.pipelines.crx_persona import (
    cc_a1_ability as crx_cc_a1_ability,
)
from enbd_collections.pipelines.crx_persona import obs_base as crx_obs_base
from enbd_collections.pipelines.crx_persona import master as crx_master

from enbd_collections.pipelines.crx_persona import (
    cc_a3_payment_credibility as crx_cc_a3_payment_credibility,
)
from enbd_collections.pipelines.crx_persona import (
    rl_full_history as crx_rl_full_history,
)
from enbd_collections.pipelines.crx_persona import (
    rl_a4_deterioration as crx_rl_a4_deterioration,
)
from enbd_collections.pipelines.crx_persona import rl_a1_ability as crx_rl_a1_ability
from enbd_collections.pipelines.crx_persona import (
    rl_a2_locatability as crx_rl_a2_locatability,
)
from enbd_collections.pipelines.crx_persona import (
    rl_a3_payment_credibility as crx_rl_a3_payment_credibility,
)
from enbd_collections.pipelines.crx_persona import cc_uc1_stated as crx_cc_uc1_stated
from enbd_collections.pipelines.crx_persona import rl_uc1_stated as crx_rl_uc1_stated
from enbd_collections.pipelines import digital_login as dl
from enbd_collections.pipelines.location import pipeline as location_features
from enbd_collections.pipelines import genesys


def register_pipelines() -> dict[str, Pipeline]:
    """Pipeline registry."""

    return {
        # -- Model input (cross-domain) ------------------------------------
        "model_input": model_input.create_pipeline(),
        "model_input_base": model_input.create_base_pipeline(),
        "model_input_features": model_input.create_features_pipeline(),
        # -- Model training & reporting ------------------------------------
        "model_training": model_training.create_pipeline(),
        "model_reporting": model_reporting.create_pipeline(),
        # -- Credit card DPL (domain) --------------------------------------
        "cc_dpl": cc_dpl.create_pipeline(),
        "cc_dpl_data_spine": cc_dpl_spine.create_data_spine_pipeline(),
        "cc_dpl_staging": cc_dpl_stg.create_pipeline(),
        "cc_dpl_primary": cc_dpl_prm.create_pipeline(),
        "cc_dpl_spine_target": cc_dpl_spine.create_pipeline(),
        "cc_dpl_spine_recovery_target": cc_dpl_spine.create_recovery_pipeline(),
        "cc_dpl_features": cc_dpl_feat.create_pipeline(),
        "cc_dpl_model_input": cc_dpl_mi.create_pipeline(),
        # -- Credit card Way4 (domain) -------------------------------------
        "cc_way4_spine": cc_way4_spine.create_pipeline(),
        "cc_way4_staging": cc_way4_stg.create_pipeline(),
        "cc_way4_primary": cc_way4_prm.create_pipeline(),
        "cc_way4_target": cc_way4_target.create_pipeline(),
        "cc_way4_features": cc_way4_feat.create_pipeline(),
        # -- Demographics (domain) -----------------------------------------
        "demographics": demo.create_pipeline(cif_obs_spine="rl_cif_obs_spine"),
        "demographics_cc": demo.create_pipeline(cif_obs_spine="cc_cif_obs_spine"),
        "demographics_staging": demo_stg.create_pipeline(),
        "demographics_primary": demo_prm.create_pipeline(),
        "demographics_intermediate": demo_int.create_pipeline(),
        "demographics_features": demo_feat.create_pipeline(
            cif_obs_spine="rl_cif_obs_spine"
        ),
        "demographics_features_cc": demo_feat.create_pipeline(
            cif_obs_spine="cc_cif_obs_spine"
        ),
        # -- Bureau / AECB (domain) ----------------------------------------
        "bureau": bureau.create_pipeline(),
        "bureau_staging": bureau_stg.create_pipeline(),
        "bureau_primary": bureau_prm.create_pipeline(),
        "bureau_intermediate": bureau_int.create_pipeline(),
        "bureau_features": bureau_feat.create_pipeline(),
        "bureau_salary_bounces": bureau_salary_bounces.create_pipeline(),
        # -- CASA (domain) ---------------------------------------------------
        "casa_primary": casa_prm.create_pipeline(),
        "casa_features": casa_feat.create_pipeline(),
        "casa_windows": casa_win.create_pipeline(),
        "casa_windows_all_models": casa_win_all.create_pipeline(),
        "casa_windows_casa": casa_win_casa.create_pipeline(),
        "casa_windows_casa_all_models": casa_win_casa_all.create_pipeline(),
        "product_primary": products_prm.create_pipeline(),
        "product_features": products_feat.create_pipeline(),
        # -- Retail Loans (domain) -----------------------------------------
        "retail_loans": retail_loans.create_pipeline(),
        "retail_loans_staging": retail_loans_stg.create_pipeline(),
        "retail_loans_primary": retail_loans_prm.create_pipeline(),
        "retail_loans_intermediate": retail_loans_int.create_pipeline(),
        "retail_loans_features": retail_loans_feat.create_pipeline(),
        # -- Schema intelligence -------------------------------------------
        "schema_intelligence": si.create_pipeline(),
        # -- Sampling ------------------------------------------------------
        "dpl_sampling": sampling_dpl.create_pipeline(),
        "overdue_sampling": sampling_overdue.create_pipeline(),
        "aecb_sampling": sampling_aecb.create_pipeline(),
        "demographics_sampling": sampling_demo.create_pipeline(),
        "ddi_sampling": sampling_ddi.create_pipeline(),
        "way4_sampling": sampling_way4.create_pipeline(),
        "retail_loans_sampling": sampling_retail.create_pipeline(),
        "dcore_sampling": sampling_dcore.create_pipeline(),
        # -- Validation ----------------------------------------------------
        "validate_mpdpd": validation_mpdpd.create_pipeline(),
        "validate_bureau_alerts": validation_bureau.create_pipeline(),
        "validate_demographics": validation_demographics.create_pipeline(),
        "validate_dcore_cc_180_plus": validation_dcore_cc_180_plus.create_pipeline(),
        # -- DCORE (Collections Management System) -------------------------
        "dcore": dcore.create_pipeline(),
        "dcore_staging": dcore_stg.create_pipeline(),
        "dcore_primary": dcore_prm.create_pipeline(),
        "dcore_intermediate": dcore_int.create_pipeline(),
        "dcore_features": dcore_feat.create_pipeline(),
        # -- Model variant pipelines (namespaced by model_id) --------------
        # Full pipelines — run with: kedro run --env=dev --pipeline=<model_id>
        "cc_60_180": cc_way4.create_pipeline(),
        "cc_180_plus": cc_way4.create_180_plus_pipeline(),
        "rl_60_180": retail_loans.create_rl_60_180_pipeline(),
        "rl_180_plus": retail_loans.create_rl_180_plus_pipeline(),
        # Sub-pipelines for incremental cc_60_180 runs
        "cc_60_180.spine": cc_way4_spine.create_pipeline(),
        "cc_60_180.staging": cc_way4_stg.create_pipeline(),
        "cc_60_180.target": cc_way4_target.create_pipeline(),
        "cc_60_180.features": cc_way4_feat.create_pipeline(),
        "cc_60_180.rl_scope": retail_loans.create_cc_scoped_pipeline(),
        # Bureau scoped to this model's spine CIFs (model_id set by ModelConfigHook)
        "cc_60_180.bureau": bureau.create_pipeline(),
        # Sub-pipelines for incremental cc_180_plus runs
        "cc_180_plus.spine": cc_way4_spine.create_180_plus_pipeline(),
        "cc_180_plus.staging": cc_way4_stg.create_pipeline(),
        "cc_180_plus.target": cc_way4_target.create_recovery_pipeline(),
        "cc_180_plus.features": cc_way4_feat.create_pipeline(),
        "cc_180_plus.rl_scope": retail_loans.create_cc_scoped_pipeline(),
        "cc_180_plus.bureau": bureau.create_pipeline(),
        # Sub-pipelines for incremental rl_60_180 / rl_180_plus runs
        "rl_60_180.spine": retail_loans_spine.create_pipeline(),
        "rl_60_180.staging": retail_loans_stg.create_pipeline(),
        "rl_60_180.target": retail_loans_target.create_pipeline(),
        "rl_60_180.features": retail_loans_feat.create_pipeline(),
        "rl_60_180.primary": retail_loans_prm.create_pipeline(),
        "rl_60_180.intermediate": retail_loans_int.create_pipeline(),
        "rl_60_180.cc_scope": cc_way4.create_rl_scoped_pipeline(),
        "rl_60_180.bureau": bureau.create_pipeline(),
        "rl_180_plus.spine": retail_loans_spine.create_180_plus_pipeline(),
        "rl_180_plus.staging": retail_loans_stg.create_pipeline(),
        "rl_180_plus.target": retail_loans_target.create_recovery_pipeline(),
        "rl_180_plus.features": retail_loans_feat.create_rl_180_plus_pipeline(),
        "rl_180_plus.primary": retail_loans_prm.create_pipeline(),
        "rl_180_plus.intermediate": retail_loans_int.create_pipeline(),
        "rl_180_plus.cc_scope": cc_way4.create_rl_scoped_pipeline(),
        "rl_180_plus.bureau": bureau.create_pipeline(),
        # -- CRX Persona (experimental, additive) ---------------------------
        # Revert: remove this entry + the import above + rm -r crx_persona/
        "crx_cc_full_history": crx_cc_full_history.create_pipeline(),
        "crx_cc_raw_extract": crx_cc_raw_extract.create_pipeline(),
        "crx_cc_a4_deterioration": crx_cc_a4_deterioration.create_pipeline(),
        "crx_cc_a2_locatability": crx_cc_a2_locatability.create_pipeline(),
        "crx_cc_a1_ability": crx_cc_a1_ability.create_pipeline(),
        "crx_cc_obs_base": crx_obs_base.create_cc_pipeline(),
        "crx_rl_obs_base": crx_obs_base.create_rl_pipeline(),
        "crx_cc_uc1_stated": crx_cc_uc1_stated.create_pipeline(),
        "crx_rl_uc1_stated": crx_rl_uc1_stated.create_pipeline(),
        "crx_cc_a3_payment_credibility": (
            crx_cc_a3_payment_credibility.create_pipeline()
        ),
        "crx_rl_full_history": crx_rl_full_history.create_pipeline(),
        "crx_rl_a4_deterioration": crx_rl_a4_deterioration.create_pipeline(),
        "crx_rl_a1_ability": crx_rl_a1_ability.create_pipeline(),
        "crx_rl_a2_locatability": crx_rl_a2_locatability.create_pipeline(),
        "crx_rl_a3_payment_credibility": (
            crx_rl_a3_payment_credibility.create_pipeline()
        ),
        # Master e2e: upstream domains + every persona axis for one model_id.
        # Name prefix = model_id so ModelConfigHook sets the model config.
        "cc_60_180.persona_e2e": crx_master.create_cc_60_180_pipeline(),
        "cc_180_plus.persona_e2e": crx_master.create_cc_180_plus_pipeline(),
        "rl_60_180.persona_e2e": crx_master.create_rl_60_180_pipeline(),
        "rl_180_plus.persona_e2e": crx_master.create_rl_180_plus_pipeline(),
        # -- Digital login (OMB) --------------------------------------------
        "digital_login": dl.create_pipeline(),
        "location_features": location_features.create_pipeline(),
        # -- Genesys / PCA interactions ----------------------------------------
        "genesys": genesys.create_pipeline(),
        # -- Default ---------------------------------------------------------
        "__default__": cc_way4.create_pipeline(),
        "rerun": model_input.create_features_pipeline()
        + model_training.create_pipeline()
        + model_reporting.create_pipeline(),
        "rerun_full": model_input.create_base_pipeline()
        + model_input.create_features_pipeline()
        + model_training.create_pipeline()
        + model_reporting.create_pipeline(),
    }
`````

New:

`````python
"""Project pipeline registry."""

from kedro.pipeline import Pipeline

from enbd_collections.pipelines import schema_intelligence as si
from enbd_collections.pipelines import credit_card as cc_dpl
from enbd_collections.pipelines import credit_card_way4 as cc_way4
from enbd_collections.pipelines import demographics as demo
from enbd_collections.pipelines import bureau
from enbd_collections.pipelines import retail_loans

from enbd_collections.pipelines.credit_card import staging as cc_dpl_stg
from enbd_collections.pipelines.credit_card import primary as cc_dpl_prm
from enbd_collections.pipelines.credit_card import features as cc_dpl_feat
from enbd_collections.pipelines.credit_card import spine as cc_dpl_spine
from enbd_collections.pipelines.credit_card import model_input as cc_dpl_mi

from enbd_collections.pipelines.credit_card_way4 import staging as cc_way4_stg
from enbd_collections.pipelines.credit_card_way4 import primary as cc_way4_prm
from enbd_collections.pipelines.credit_card_way4 import features as cc_way4_feat
from enbd_collections.pipelines.credit_card_way4 import spine as cc_way4_spine
from enbd_collections.pipelines.credit_card_way4 import target as cc_way4_target
from enbd_collections.pipelines.demographics import staging as demo_stg
from enbd_collections.pipelines.demographics import intermediate as demo_int
from enbd_collections.pipelines.demographics import primary as demo_prm
from enbd_collections.pipelines.demographics import features as demo_feat

from enbd_collections.pipelines.bureau import staging as bureau_stg
from enbd_collections.pipelines.bureau import primary as bureau_prm
from enbd_collections.pipelines.bureau import intermediate as bureau_int
from enbd_collections.pipelines.bureau import features as bureau_feat
from enbd_collections.pipelines.bureau import salary_bounces as bureau_salary_bounces

from enbd_collections.pipelines.casa import primary as casa_prm
from enbd_collections.pipelines.casa import features as casa_feat
from enbd_collections.pipelines.casa import windows as casa_win
from enbd_collections.pipelines.casa import windows_all_models as casa_win_all
from enbd_collections.pipelines.casa import windows_casa as casa_win_casa
from enbd_collections.pipelines.casa import windows_casa_all_models as casa_win_casa_all
from enbd_collections.pipelines.products import features as products_feat
from enbd_collections.pipelines.products import primary as products_prm

from enbd_collections.pipelines.retail_loans import staging as retail_loans_stg
from enbd_collections.pipelines.retail_loans import primary as retail_loans_prm
from enbd_collections.pipelines.retail_loans import intermediate as retail_loans_int
from enbd_collections.pipelines.retail_loans import features as retail_loans_feat
from enbd_collections.pipelines.retail_loans import spine as retail_loans_spine
from enbd_collections.pipelines.retail_loans import target as retail_loans_target

from enbd_collections.pipelines import dcore
from enbd_collections.pipelines.dcore import staging as dcore_stg
from enbd_collections.pipelines.dcore import primary as dcore_prm
from enbd_collections.pipelines.dcore import intermediate as dcore_int
from enbd_collections.pipelines.dcore import features as dcore_feat

from enbd_collections.pipelines.sampling import dpl as sampling_dpl
from enbd_collections.pipelines.sampling import overdue as sampling_overdue
from enbd_collections.pipelines.sampling import aecb as sampling_aecb
from enbd_collections.pipelines.sampling import demographics as sampling_demo
from enbd_collections.pipelines.sampling import ddi as sampling_ddi
from enbd_collections.pipelines.sampling import way4 as sampling_way4
from enbd_collections.pipelines.sampling import retail_loans as sampling_retail
from enbd_collections.pipelines.sampling import dcore as sampling_dcore
from enbd_collections.pipelines.validation import mpdpd as validation_mpdpd
from enbd_collections.pipelines.validation import (
    demographics as validation_demographics,
)
from enbd_collections.pipelines.validation import (
    validate_dcore_cc_180_plus as validation_dcore_cc_180_plus,
)
from enbd_collections.pipelines.bureau import validation as validation_bureau
from enbd_collections.pipelines import model_input
from enbd_collections.pipelines import model_training
from enbd_collections.pipelines import model_reporting
from enbd_collections.pipelines.crx_persona import (
    cc_full_history as crx_cc_full_history,
)
from enbd_collections.pipelines.crx_persona import (
    cc_raw_extract as crx_cc_raw_extract,
)
from enbd_collections.pipelines.crx_persona import (
    cc_a4_deterioration as crx_cc_a4_deterioration,
)
from enbd_collections.pipelines.crx_persona import (
    cc_a2_locatability as crx_cc_a2_locatability,
)
from enbd_collections.pipelines.crx_persona import (
    cc_a1_ability as crx_cc_a1_ability,
)
from enbd_collections.pipelines.crx_persona import obs_base as crx_obs_base
from enbd_collections.pipelines.crx_persona import master as crx_master
from enbd_collections.pipelines.crx_persona import b34_check  # TEMPORARY

from enbd_collections.pipelines.crx_persona import (
    cc_a3_payment_credibility as crx_cc_a3_payment_credibility,
)
from enbd_collections.pipelines.crx_persona import (
    rl_full_history as crx_rl_full_history,
)
from enbd_collections.pipelines.crx_persona import (
    rl_a4_deterioration as crx_rl_a4_deterioration,
)
from enbd_collections.pipelines.crx_persona import rl_a1_ability as crx_rl_a1_ability
from enbd_collections.pipelines.crx_persona import (
    rl_a2_locatability as crx_rl_a2_locatability,
)
from enbd_collections.pipelines.crx_persona import (
    rl_a3_payment_credibility as crx_rl_a3_payment_credibility,
)
from enbd_collections.pipelines.crx_persona import cc_uc1_stated as crx_cc_uc1_stated
from enbd_collections.pipelines.crx_persona import rl_uc1_stated as crx_rl_uc1_stated
from enbd_collections.pipelines import digital_login as dl
from enbd_collections.pipelines.location import pipeline as location_features
from enbd_collections.pipelines import genesys


def register_pipelines() -> dict[str, Pipeline]:
    """Pipeline registry."""

    return {
        # -- Model input (cross-domain) ------------------------------------
        "model_input": model_input.create_pipeline(),
        "model_input_base": model_input.create_base_pipeline(),
        "model_input_features": model_input.create_features_pipeline(),
        # -- Model training & reporting ------------------------------------
        "model_training": model_training.create_pipeline(),
        "model_reporting": model_reporting.create_pipeline(),
        # -- Credit card DPL (domain) --------------------------------------
        "cc_dpl": cc_dpl.create_pipeline(),
        "cc_dpl_data_spine": cc_dpl_spine.create_data_spine_pipeline(),
        "cc_dpl_staging": cc_dpl_stg.create_pipeline(),
        "cc_dpl_primary": cc_dpl_prm.create_pipeline(),
        "cc_dpl_spine_target": cc_dpl_spine.create_pipeline(),
        "cc_dpl_spine_recovery_target": cc_dpl_spine.create_recovery_pipeline(),
        "cc_dpl_features": cc_dpl_feat.create_pipeline(),
        "cc_dpl_model_input": cc_dpl_mi.create_pipeline(),
        # -- Credit card Way4 (domain) -------------------------------------
        "cc_way4_spine": cc_way4_spine.create_pipeline(),
        "cc_way4_staging": cc_way4_stg.create_pipeline(),
        "cc_way4_primary": cc_way4_prm.create_pipeline(),
        "cc_way4_target": cc_way4_target.create_pipeline(),
        "cc_way4_features": cc_way4_feat.create_pipeline(),
        # -- Demographics (domain) -----------------------------------------
        "demographics": demo.create_pipeline(cif_obs_spine="rl_cif_obs_spine"),
        "demographics_cc": demo.create_pipeline(cif_obs_spine="cc_cif_obs_spine"),
        "demographics_staging": demo_stg.create_pipeline(),
        "demographics_primary": demo_prm.create_pipeline(),
        "demographics_intermediate": demo_int.create_pipeline(),
        "demographics_features": demo_feat.create_pipeline(
            cif_obs_spine="rl_cif_obs_spine"
        ),
        "demographics_features_cc": demo_feat.create_pipeline(
            cif_obs_spine="cc_cif_obs_spine"
        ),
        # -- Bureau / AECB (domain) ----------------------------------------
        "bureau": bureau.create_pipeline(),
        "bureau_staging": bureau_stg.create_pipeline(),
        "bureau_primary": bureau_prm.create_pipeline(),
        "bureau_intermediate": bureau_int.create_pipeline(),
        "bureau_features": bureau_feat.create_pipeline(),
        "bureau_salary_bounces": bureau_salary_bounces.create_pipeline(),
        # -- CASA (domain) ---------------------------------------------------
        "casa_primary": casa_prm.create_pipeline(),
        "casa_features": casa_feat.create_pipeline(),
        "casa_windows": casa_win.create_pipeline(),
        "casa_windows_all_models": casa_win_all.create_pipeline(),
        "casa_windows_casa": casa_win_casa.create_pipeline(),
        "casa_windows_casa_all_models": casa_win_casa_all.create_pipeline(),
        "product_primary": products_prm.create_pipeline(),
        "product_features": products_feat.create_pipeline(),
        # -- Retail Loans (domain) -----------------------------------------
        "retail_loans": retail_loans.create_pipeline(),
        "retail_loans_staging": retail_loans_stg.create_pipeline(),
        "retail_loans_primary": retail_loans_prm.create_pipeline(),
        "retail_loans_intermediate": retail_loans_int.create_pipeline(),
        "retail_loans_features": retail_loans_feat.create_pipeline(),
        # -- Schema intelligence -------------------------------------------
        "schema_intelligence": si.create_pipeline(),
        # -- Sampling ------------------------------------------------------
        "dpl_sampling": sampling_dpl.create_pipeline(),
        "overdue_sampling": sampling_overdue.create_pipeline(),
        "aecb_sampling": sampling_aecb.create_pipeline(),
        "demographics_sampling": sampling_demo.create_pipeline(),
        "ddi_sampling": sampling_ddi.create_pipeline(),
        "way4_sampling": sampling_way4.create_pipeline(),
        "retail_loans_sampling": sampling_retail.create_pipeline(),
        "dcore_sampling": sampling_dcore.create_pipeline(),
        # -- Validation ----------------------------------------------------
        "validate_mpdpd": validation_mpdpd.create_pipeline(),
        "validate_bureau_alerts": validation_bureau.create_pipeline(),
        "validate_demographics": validation_demographics.create_pipeline(),
        "validate_dcore_cc_180_plus": validation_dcore_cc_180_plus.create_pipeline(),
        # -- DCORE (Collections Management System) -------------------------
        "dcore": dcore.create_pipeline(),
        "dcore_staging": dcore_stg.create_pipeline(),
        "dcore_primary": dcore_prm.create_pipeline(),
        "dcore_intermediate": dcore_int.create_pipeline(),
        "dcore_features": dcore_feat.create_pipeline(),
        # -- Model variant pipelines (namespaced by model_id) --------------
        # Full pipelines — run with: kedro run --env=dev --pipeline=<model_id>
        "cc_60_180": cc_way4.create_pipeline(),
        "cc_180_plus": cc_way4.create_180_plus_pipeline(),
        "rl_60_180": retail_loans.create_rl_60_180_pipeline(),
        "rl_180_plus": retail_loans.create_rl_180_plus_pipeline(),
        # Sub-pipelines for incremental cc_60_180 runs
        "cc_60_180.spine": cc_way4_spine.create_pipeline(),
        "cc_60_180.staging": cc_way4_stg.create_pipeline(),
        "cc_60_180.target": cc_way4_target.create_pipeline(),
        "cc_60_180.features": cc_way4_feat.create_pipeline(),
        "cc_60_180.rl_scope": retail_loans.create_cc_scoped_pipeline(),
        # Bureau scoped to this model's spine CIFs (model_id set by ModelConfigHook)
        "cc_60_180.bureau": bureau.create_pipeline(),
        # Sub-pipelines for incremental cc_180_plus runs
        "cc_180_plus.spine": cc_way4_spine.create_180_plus_pipeline(),
        "cc_180_plus.staging": cc_way4_stg.create_pipeline(),
        "cc_180_plus.target": cc_way4_target.create_recovery_pipeline(),
        "cc_180_plus.features": cc_way4_feat.create_pipeline(),
        "cc_180_plus.rl_scope": retail_loans.create_cc_scoped_pipeline(),
        "cc_180_plus.bureau": bureau.create_pipeline(),
        # Sub-pipelines for incremental rl_60_180 / rl_180_plus runs
        "rl_60_180.spine": retail_loans_spine.create_pipeline(),
        "rl_60_180.staging": retail_loans_stg.create_pipeline(),
        "rl_60_180.target": retail_loans_target.create_pipeline(),
        "rl_60_180.features": retail_loans_feat.create_pipeline(),
        "rl_60_180.primary": retail_loans_prm.create_pipeline(),
        "rl_60_180.intermediate": retail_loans_int.create_pipeline(),
        "rl_60_180.cc_scope": cc_way4.create_rl_scoped_pipeline(),
        "rl_60_180.bureau": bureau.create_pipeline(),
        "rl_180_plus.spine": retail_loans_spine.create_180_plus_pipeline(),
        "rl_180_plus.staging": retail_loans_stg.create_pipeline(),
        "rl_180_plus.target": retail_loans_target.create_recovery_pipeline(),
        "rl_180_plus.features": retail_loans_feat.create_rl_180_plus_pipeline(),
        "rl_180_plus.primary": retail_loans_prm.create_pipeline(),
        "rl_180_plus.intermediate": retail_loans_int.create_pipeline(),
        "rl_180_plus.cc_scope": cc_way4.create_rl_scoped_pipeline(),
        "rl_180_plus.bureau": bureau.create_pipeline(),
        # -- CRX Persona (experimental, additive) ---------------------------
        # Revert: remove this entry + the import above + rm -r crx_persona/
        "crx_cc_full_history": crx_cc_full_history.create_pipeline(),
        "crx_cc_raw_extract": crx_cc_raw_extract.create_pipeline(),
        "crx_cc_a4_deterioration": crx_cc_a4_deterioration.create_pipeline(),
        "crx_cc_a2_locatability": crx_cc_a2_locatability.create_pipeline(),
        "crx_cc_a1_ability": crx_cc_a1_ability.create_pipeline(),
        "crx_cc_obs_base": crx_obs_base.create_cc_pipeline(),
        "crx_rl_obs_base": crx_obs_base.create_rl_pipeline(),
        "crx_cc_uc1_stated": crx_cc_uc1_stated.create_pipeline(),
        "crx_rl_uc1_stated": crx_rl_uc1_stated.create_pipeline(),
        "crx_cc_a3_payment_credibility": (
            crx_cc_a3_payment_credibility.create_pipeline()
        ),
        "crx_rl_full_history": crx_rl_full_history.create_pipeline(),
        "crx_rl_a4_deterioration": crx_rl_a4_deterioration.create_pipeline(),
        "crx_rl_a1_ability": crx_rl_a1_ability.create_pipeline(),
        "crx_rl_a2_locatability": crx_rl_a2_locatability.create_pipeline(),
        "crx_rl_a3_payment_credibility": (
            crx_rl_a3_payment_credibility.create_pipeline()
        ),
        # Master e2e: upstream domains + every persona axis for one model_id.
        # Name prefix = model_id so ModelConfigHook sets the model config.
        "cc_60_180.persona_e2e": crx_master.create_cc_60_180_pipeline(),
        "cc_180_plus.persona_e2e": crx_master.create_cc_180_plus_pipeline(),
        "rl_60_180.persona_e2e": crx_master.create_rl_60_180_pipeline(),
        "rl_180_plus.persona_e2e": crx_master.create_rl_180_plus_pipeline(),
        # TEMPORARY (bundle 34): removed by the cleanup
        "crx_cc_b34_snapshot": b34_check.create_snapshot_pipeline("cc"),
        "crx_rl_b34_snapshot": b34_check.create_snapshot_pipeline("rl"),
        "crx_cc_b34_compare": b34_check.create_compare_pipeline("cc"),
        "crx_rl_b34_compare": b34_check.create_compare_pipeline("rl"),
        # -- Digital login (OMB) --------------------------------------------
        "digital_login": dl.create_pipeline(),
        "location_features": location_features.create_pipeline(),
        # -- Genesys / PCA interactions ----------------------------------------
        "genesys": genesys.create_pipeline(),
        # -- Default ---------------------------------------------------------
        "__default__": cc_way4.create_pipeline(),
        "rerun": model_input.create_features_pipeline()
        + model_training.create_pipeline()
        + model_reporting.create_pipeline(),
        "rerun_full": model_input.create_base_pipeline()
        + model_input.create_features_pipeline()
        + model_training.create_pipeline()
        + model_reporting.create_pipeline(),
    }
`````

### FILE: `src/enbd_collections/pipelines/crx_persona/a2_locatability/signals.py`
action: replace · base sha256 `2403f09bbe58da9fa3d00b52b8630d6ad5d470de82b67820e18e30bd70c7ba89` · base trailing newline: yes · new sha256 `662a20576164d7d5493eb15deed0092280ea1e110f9e02b7bac166649cabf651` · new trailing newline: yes

Base (as photographed — used only for the safety check and --revert):

`````python
"""A2 locatability evidence at (account_id, observation_date), shared by CC and RL.

Spec: ``workplace_mirror/specs/A2_locatability_spec.md``. Run through
``crx_cc_a2_locatability`` / ``crx_rl_a2_locatability``.

Observation dates are month ends; the window W is the observation month and the months
before it (``_common.window_months``: 3 at 60–180, 6 at 180+). Evidence counts when dated
on or before the observation date, compared by day; no age limit unless a rule says so.
The latest evidence wins on both dimensions:

* location     — ``feat_cif_location_monthly`` (logins, in-person card use, departure
                 notes, travel purchases; all of the customer's accounts);
* reachability — DCORE calls on the scored account's agreement, all history up to the
                 observation date (D-A2-8);
* deceased     — DCORE results, Way4 block code ``D`` on any of the customer's cards,
                 the demographics flag.
"""

from __future__ import annotations

from pyspark.sql import Column, DataFrame
from pyspark.sql import functions as F

from .._common import (
    GONE_DARK_DAYS,
    GRAIN,
    dcore_account_events,
    left_join_all,
    require_columns,
    scoped,
    segment,
    window_months,
    window_start,
)
from .._dcore_codes import (
    CALL_CODES,
    DECEASED,
    FAILED_CALL,
    IGNORED,
    IGNORED_PREFIX,
    INBOUND_CODES,
    OUTBOUND_CODES,
    RIGHT_PARTY_CONTACT,
    SKIP_TRACE,
    SUCCESS_CATEGORY,
)

# Travel rule (L2, D-A2-18): the latest UAE evidence at most this many months after
# the last ticket, and none for at least SILENCE months before the observation date.
TRAVEL_GAP_MONTHS = 3
TRAVEL_SILENCE_MONTHS = 1
WAY4_DECEASED_BLOCK = "D"  # block_code_2
# Per-month evidence columns of feat_cif_location_monthly, latest as of the observation.
LOCATION_EVIDENCE = [
    "last_uae_date",
    "last_uae_source",
    "last_foreign_date",
    "last_foreign_source",
    "last_travel_date",
]


def _cif_rows(obs_base: DataFrame) -> DataFrame:
    """``GRAIN + cif_id`` of the observation rows that have a CIF."""
    return obs_base.filter(F.col("cif_id").isNotNull()).select(*GRAIN, "cif_id")


def _latest(date_col: str, source_col: str) -> Column:
    """The row with the latest ``date_col`` as a struct (date, source)."""
    return F.max(F.when(F.col(date_col).isNotNull(), F.struct(date_col, source_col)))


# ── Location ──────────────────────────────────────────────────────────────────


def _latest_evidence(obs: DataFrame, location_features: DataFrame) -> DataFrame:
    """Per ``GRAIN``: the latest UAE and foreign evidence (date and source) and the last
    travel purchase, from the monthly rows up to the observation date."""
    return (
        obs.join(scoped(location_features, obs, "cif_id"), on="cif_id")
        .filter(F.col("month_end") <= F.col("observation_date"))
        .groupBy(*GRAIN)
        .agg(
            _latest("last_uae_date", "last_uae_source").alias("_uae"),
            _latest("last_foreign_date", "last_foreign_source").alias("_foreign"),
            F.max("last_travel_date").alias("last_travel_date"),
        )
        .select(
            *GRAIN,
            F.col("_uae.last_uae_date").alias("last_uae_date"),
            F.col("_uae.last_uae_source").alias("last_uae_source"),
            F.col("_foreign.last_foreign_date").alias("last_foreign_date"),
            F.col("_foreign.last_foreign_source").alias("last_foreign_source"),
            "last_travel_date",
        )
    )


def _location_rule(window: int) -> Column:
    """The first of the rules L1–L4 that fires (see ``build_location_signals``);
    ``window`` is W in months."""
    uae, foreign, travel = map(
        F.col, ("last_uae_date", "last_foreign_date", "last_travel_date")
    )
    obs_date = F.col("observation_date")
    return (
        F.when(foreign.isNotNull() & (uae.isNull() | (foreign >= uae)), "L1")
        .when(
            travel.isNotNull()
            & (
                uae.isNull()
                | (
                    (uae <= F.add_months(travel, TRAVEL_GAP_MONTHS))
                    & (uae <= F.add_months(obs_date, -TRAVEL_SILENCE_MONTHS))
                )
            ),
            "L2",
        )
        .when(uae >= window_start(window), "L3")
        .otherwise("L4")
    )


def build_location_signals(
    obs_base: DataFrame, location_features: DataFrame, model_id: str
) -> DataFrame:
    """``location_state`` (skip / in_country / unknown), the rule that fired
    (``location_rule`` L1–L4), ``location_unknown_reason`` and the evidence behind it.

    L1 skip        the latest foreign evidence is on or after the latest UAE evidence
                   (D-A2-3; the same day: foreign wins, D-A2-14)
    L2 skip        a travel purchase, the latest UAE evidence at most TRAVEL_GAP_MONTHS
                   after the last one (or none), and none for TRAVEL_SILENCE_MONTHS
                   (D-A2-15, D-A2-18)
    L3 in_country  the latest UAE evidence is in W (D-A2-3)
    L4 unknown     no_evidence · domestic_before_window
    """
    require_columns(
        location_features,
        ["cif_id", "month_end", *LOCATION_EVIDENCE],
        "feat_cif_location_monthly",
    )
    latest = _latest_evidence(_cif_rows(obs_base), location_features)
    rule = _location_rule(window_months(model_id))
    return (
        left_join_all(obs_base, [latest])
        .withColumn("location_rule", rule)
        .withColumn(
            "location_state",
            F.when(F.col("location_rule").isin("L1", "L2"), "skip")
            .when(F.col("location_rule") == "L3", "in_country")
            .otherwise("unknown"),
        )
        .withColumn(
            "location_unknown_reason",
            F.when(F.col("location_rule") != "L4", None)
            .when(F.col("last_uae_date").isNull(), "no_evidence")
            .otherwise("domestic_before_window"),
        )
    )


# ── Reachability (+ DCORE deceased) ───────────────────────────────────────────


def _dcore_days(events: DataFrame) -> DataFrame:
    """One row per ``(account_id, day)`` of ``dcore_account_events``, with the day's
    flags: ``_attempt`` (an outbound call), ``_contact`` (see ``build_dcore_signals``),
    ``_all_failed`` (every outbound call failed, NULL without one), ``_deceased`` and
    ``_skip_trace`` (a result of that kind). Reduced to days before the join with the
    observations."""
    code, category, name = F.col("action_code"), F.col("category"), F.col("name")
    call = (
        code.isin(*CALL_CODES) & ~name.isin(*IGNORED) & ~name.startswith(IGNORED_PREFIX)
    )
    outbound = call & code.isin(*OUTBOUND_CODES)
    contact = call & (
        code.isin(*INBOUND_CODES)
        | (outbound & (category == SUCCESS_CATEGORY))
        | name.isin(*RIGHT_PARTY_CONTACT)
    )
    return events.groupBy("account_id", "day").agg(
        F.max(outbound.cast("int")).alias("_attempt"),
        F.max(contact.cast("int")).alias("_contact"),
        F.min(F.when(outbound, name.isin(*FAILED_CALL).cast("int"))).alias(
            "_all_failed"
        ),
        F.max(name.isin(*DECEASED).cast("int")).alias("_deceased"),
        F.max(name.isin(*SKIP_TRACE).cast("int")).alias("_skip_trace"),
    )


def gone_dark_days(model_id: str) -> int:
    """The failed-call-day streak that makes ``model_id``'s segment Non-Reachable."""
    return GONE_DARK_DAYS[segment(model_id)]


def _gone_dark(streak: int, w_start: Column) -> Column:
    """D-A2-7, D-A2-20: the last ``streak`` call days all failed, the oldest in W, and
    no contact since. Reads ``_last_calls`` and ``last_contact_date``."""
    oldest_call = F.array_min("_last_calls.day")
    last_contact = F.col("last_contact_date")
    return (
        (F.size("_last_calls") == streak)
        & F.forall("_last_calls", lambda call: call["failed"])
        & (oldest_call >= w_start)
        & (last_contact.isNull() | (last_contact < oldest_call))
    )


def _reachable(w_start: Column) -> Column:  # D-A2-7: a contact in W
    return F.col("last_contact_date") >= w_start


def build_dcore_signals(  # pylint: disable=too-many-locals
    obs_base: DataFrame, followup: DataFrame, agreements: DataFrame, model_id: str
) -> DataFrame:
    """``reachability_state`` (non_reachable / reachable / unknown) and its evidence, plus
    ``dcore_deceased_date`` and ``last_skip_trace_date``.

    A call day is a day with an outbound call; it failed when every outbound call that
    day failed (``_dcore_codes.FAILED_CALL``) and no contact was confirmed. A contact
    is an inbound call, an outbound call in category SUC, or a right-party result
    (off-list codes: D-A2-17).

    non_reachable  the last ``gone_dark_days`` call days all failed, the oldest in W,
                   and no contact since (D-A2-7, D-A2-20)
    reachable      a contact in W
    unknown        no_dcore_record · no_contact_in_window
    """
    w_start = window_start(window_months(model_id))
    streak = gone_dark_days(model_id)
    days = (
        obs_base.select(*GRAIN)
        .join(
            _dcore_days(dcore_account_events(obs_base, followup, agreements)),
            on="account_id",
        )
        .filter(F.col("day") <= F.col("observation_date"))
    )
    day = F.col("day")
    attempt = F.col("_attempt") == 1
    contact = F.col("_contact") == 1
    failed = ~contact & (F.col("_all_failed") == 1)
    # The last ``streak`` call days, newest first; non-attempt days are never collected.
    last_calls = F.slice(
        F.sort_array(
            F.collect_list(F.when(attempt, F.struct(day, failed.alias("failed")))),
            asc=False,
        ),
        1,
        streak,
    )
    summary = days.groupBy(*GRAIN).agg(
        F.max(F.when(F.col("_deceased") == 1, day)).alias("dcore_deceased_date"),
        F.max(F.when(F.col("_skip_trace") == 1, day)).alias("last_skip_trace_date"),
        F.lit(1).alias("_dcore_record"),
        F.max(F.when(contact, day)).alias("last_contact_date"),
        F.max(F.when(attempt, day)).alias("last_attempt_date"),
        F.count(F.when(attempt & (day >= w_start), day)).alias(
            "attempt_days_in_window"
        ),
        last_calls.alias("_last_calls"),
    )
    return (
        left_join_all(obs_base, [summary])
        .withColumn(
            "reachability_state",
            F.when(_gone_dark(streak, w_start), "non_reachable")
            .when(_reachable(w_start), "reachable")
            .otherwise("unknown"),
        )
        .withColumn(
            "reachability_unknown_reason",
            F.when(F.col("reachability_state") != "unknown", None)
            .when(F.col("_dcore_record").isNull(), "no_dcore_record")
            .otherwise("no_contact_in_window"),
        )
        .withColumn(
            "attempt_days_in_window", F.coalesce("attempt_days_in_window", F.lit(0))
        )
        .drop("_dcore_record", "_last_calls")
    )


# ── Deceased (Way4, demographics) ─────────────────────────────────────────────


def build_way4_deceased(
    obs_base: DataFrame, contracts: DataFrame, clients: DataFrame
) -> DataFrame:
    """``way4_deceased_flag`` (D-A2-9): block code 2 = D on the latest ``prm_contract``
    snapshot on or before the observation date, on any of the customer's cards. Rows
    with a card only."""
    require_columns(
        contracts,
        ["contract_id", "client_id", "observation_date", "block_code_2"],
        "prm_contract",
    )
    require_columns(clients, ["client_id", "cif_id"], "prm_client")
    obs = _cif_rows(obs_base)
    cifs = obs.select("cif_id").distinct()
    snapshots = contracts.select(
        F.col("contract_id").cast("string").alias("contract_id"),
        "client_id",
        F.to_date("observation_date").alias("snapshot_date"),
        F.upper(F.trim("block_code_2")).alias("block_code_2"),
    )
    cards = (
        snapshots.select("contract_id", "client_id")
        .distinct()
        .join(clients.select("client_id", "cif_id").distinct(), on="client_id")
        .join(F.broadcast(cifs), on="cif_id", how="leftsemi")
        .select("contract_id", "cif_id")
    )
    deceased = F.coalesce(F.col("block_code_2") == WAY4_DECEASED_BLOCK, F.lit(False))
    return (
        obs.join(cards, on="cif_id")
        .join(
            scoped(snapshots.drop("client_id"), cards, "contract_id"), on="contract_id"
        )
        .filter(F.col("snapshot_date") <= F.col("observation_date"))
        .groupBy(*GRAIN, "contract_id")
        .agg(
            F.max(F.struct("snapshot_date", deceased.cast("int").alias("flag"))).alias(
                "_latest"
            )
        )
        .groupBy(*GRAIN)
        .agg(F.max("_latest.flag").alias("way4_deceased_flag"))
    )


def build_demographics_deceased(
    obs_base: DataFrame, demographics: DataFrame
) -> DataFrame:
    """``demographics_deceased_flag`` (D-A2-9): ``ft_deceased_flag`` of the customer (a
    death is permanent: the largest value per CIF, no date). Rows with a demographics
    record only."""
    require_columns(
        demographics, ["cif_id", "ft_deceased_flag"], "feat_demographics_cif"
    )
    obs = _cif_rows(obs_base)
    people = demographics.select(
        F.col("cif_id").cast("string").alias("cif_id"), "ft_deceased_flag"
    )
    flags = (
        scoped(people, obs, "cif_id")
        .groupBy("cif_id")
        .agg(
            F.max((F.col("ft_deceased_flag").cast("int") == 1).cast("int")).alias(
                "demographics_deceased_flag"
            )
        )
    )
    return obs.join(flags, on="cif_id").select(*GRAIN, "demographics_deceased_flag")
`````

New:

`````python
"""A2 locatability evidence at (account_id, observation_date), shared by CC and RL.

Spec: ``workplace_mirror/specs/A2_locatability_spec.md``. Run through
``crx_cc_a2_locatability`` / ``crx_rl_a2_locatability``.

Observation dates are month ends; the window W is the observation month and the months
before it (``_common.window_months``: 3 at 60–180, 6 at 180+). Evidence counts when dated
on or before the observation date, compared by day; no age limit unless a rule says so.
The latest evidence wins on both dimensions:

* location     — ``feat_cif_location_monthly`` (logins, in-person card use, departure
                 notes, travel purchases; all of the customer's accounts);
* reachability — DCORE calls on the scored account's agreement, all history up to the
                 observation date (D-A2-8);
* deceased     — DCORE results, Way4 block code ``D`` on any of the customer's cards,
                 the demographics flag.
"""

from __future__ import annotations

from pyspark.sql import Column, DataFrame
from pyspark.sql import functions as F

from .._common import (
    GONE_DARK_DAYS,
    GRAIN,
    dcore_account_events,
    left_join_all,
    require_columns,
    scoped,
    segment,
    window_months,
    window_start,
)
from .._dcore_codes import (
    CALL_CODES,
    DECEASED,
    FAILED_CALL,
    IGNORED,
    IGNORED_PREFIX,
    INBOUND_CODES,
    OUTBOUND_CODES,
    RIGHT_PARTY_CONTACT,
    SKIP_TRACE,
    SUCCESS_CATEGORY,
)

# Travel rule (L2, D-A2-18): the latest UAE evidence at most this many months after
# the last ticket, and none for at least SILENCE months before the observation date.
TRAVEL_GAP_MONTHS = 3
TRAVEL_SILENCE_MONTHS = 1
WAY4_DECEASED_BLOCK = "D"  # block_code_2
# Per-month evidence columns of feat_cif_location_monthly, latest as of the observation.
LOCATION_EVIDENCE = [
    "last_uae_date",
    "last_uae_source",
    "last_foreign_date",
    "last_foreign_source",
    "last_travel_date",
]


def _cif_rows(obs_base: DataFrame) -> DataFrame:
    """``GRAIN + cif_id`` of the observation rows that have a CIF."""
    return obs_base.filter(F.col("cif_id").isNotNull()).select(*GRAIN, "cif_id")


def _latest(date_col: str, source_col: str) -> Column:
    """The row with the latest ``date_col`` as a struct (date, source)."""
    return F.max(F.when(F.col(date_col).isNotNull(), F.struct(date_col, source_col)))


# ── Location ──────────────────────────────────────────────────────────────────


def _latest_evidence(obs: DataFrame, location_features: DataFrame) -> DataFrame:
    """Per ``GRAIN``: the latest UAE and foreign evidence (date and source) and the last
    travel purchase, from the monthly rows up to the observation date."""
    return (
        obs.join(scoped(location_features, obs, "cif_id"), on="cif_id")
        .filter(F.col("month_end") <= F.col("observation_date"))
        .groupBy(*GRAIN)
        .agg(
            _latest("last_uae_date", "last_uae_source").alias("_uae"),
            _latest("last_foreign_date", "last_foreign_source").alias("_foreign"),
            F.max("last_travel_date").alias("last_travel_date"),
        )
        .select(
            *GRAIN,
            F.col("_uae.last_uae_date").alias("last_uae_date"),
            F.col("_uae.last_uae_source").alias("last_uae_source"),
            F.col("_foreign.last_foreign_date").alias("last_foreign_date"),
            F.col("_foreign.last_foreign_source").alias("last_foreign_source"),
            "last_travel_date",
        )
    )


def _location_rule(window: int) -> Column:
    """The first of the rules L1–L4 that fires (see ``build_location_signals``);
    ``window`` is W in months."""
    uae, foreign, travel = map(
        F.col, ("last_uae_date", "last_foreign_date", "last_travel_date")
    )
    obs_date = F.col("observation_date")
    return (
        F.when(foreign.isNotNull() & (uae.isNull() | (foreign >= uae)), "L1")
        .when(
            travel.isNotNull()
            & (
                uae.isNull()
                | (
                    (uae <= F.add_months(travel, TRAVEL_GAP_MONTHS))
                    & (uae <= F.add_months(obs_date, -TRAVEL_SILENCE_MONTHS))
                )
            ),
            "L2",
        )
        .when(uae >= window_start(window), "L3")
        .otherwise("L4")
    )


def build_location_signals(
    obs_base: DataFrame, location_features: DataFrame, model_id: str
) -> DataFrame:
    """``location_state`` (skip / in_country / unknown), the rule that fired
    (``location_rule`` L1–L4), ``location_unknown_reason`` and the evidence behind it.

    L1 skip        the latest foreign evidence is on or after the latest UAE evidence
                   (D-A2-3; the same day: foreign wins, D-A2-14)
    L2 skip        a travel purchase, the latest UAE evidence at most TRAVEL_GAP_MONTHS
                   after the last one (or none), and none for TRAVEL_SILENCE_MONTHS
                   (D-A2-15, D-A2-18)
    L3 in_country  the latest UAE evidence is in W (D-A2-3)
    L4 unknown     no_evidence · domestic_before_window
    """
    require_columns(
        location_features,
        ["cif_id", "month_end", *LOCATION_EVIDENCE],
        "feat_cif_location_monthly",
    )
    latest = _latest_evidence(_cif_rows(obs_base), location_features)
    rule = _location_rule(window_months(model_id))
    return (
        left_join_all(obs_base, [latest])
        .withColumn("location_rule", rule)
        .withColumn(
            "location_state",
            F.when(F.col("location_rule").isin("L1", "L2"), "skip")
            .when(F.col("location_rule") == "L3", "in_country")
            .otherwise("unknown"),
        )
        .withColumn(
            "location_unknown_reason",
            F.when(F.col("location_rule") != "L4", None)
            .when(F.col("last_uae_date").isNull(), "no_evidence")
            .otherwise("domestic_before_window"),
        )
    )


# ── Reachability (+ DCORE deceased) ───────────────────────────────────────────


def _dcore_days(events: DataFrame) -> DataFrame:
    """One row per ``(account_id, day)`` of ``dcore_account_events``, with the day's
    flags: ``_attempt`` (an outbound call), ``_contact`` (see ``build_dcore_signals``),
    ``_all_failed`` (every outbound call failed, NULL without one), ``_deceased`` and
    ``_skip_trace`` (a result of that kind). Reduced to days before the join with the
    observations."""
    code, category, name = F.col("action_code"), F.col("category"), F.col("name")
    call = (
        code.isin(*CALL_CODES) & ~name.isin(*IGNORED) & ~name.startswith(IGNORED_PREFIX)
    )
    outbound = call & code.isin(*OUTBOUND_CODES)
    contact = (
        call
        & ~name.isin(*FAILED_CALL)
        & (
            code.isin(*INBOUND_CODES)
            | (outbound & (category == SUCCESS_CATEGORY))
            | name.isin(*RIGHT_PARTY_CONTACT)
        )
    )
    return events.groupBy("account_id", "day").agg(
        F.max(outbound.cast("int")).alias("_attempt"),
        F.max(contact.cast("int")).alias("_contact"),
        F.min(F.when(outbound, name.isin(*FAILED_CALL).cast("int"))).alias(
            "_all_failed"
        ),
        F.max(name.isin(*DECEASED).cast("int")).alias("_deceased"),
        F.max(name.isin(*SKIP_TRACE).cast("int")).alias("_skip_trace"),
    )


def gone_dark_days(model_id: str) -> int:
    """The failed-call-day streak that makes ``model_id``'s segment Non-Reachable."""
    return GONE_DARK_DAYS[segment(model_id)]


def _gone_dark(streak: int, w_start: Column) -> Column:
    """D-A2-7, D-A2-20: the last ``streak`` call days all failed, the oldest in W, and
    no contact since. Reads ``_last_calls`` and ``last_contact_date``."""
    oldest_call = F.array_min("_last_calls.day")
    last_contact = F.col("last_contact_date")
    return (
        (F.size("_last_calls") == streak)
        & F.forall("_last_calls", lambda call: call["failed"])
        & (oldest_call >= w_start)
        & (last_contact.isNull() | (last_contact < oldest_call))
    )


def _reachable(w_start: Column) -> Column:  # D-A2-7: a contact in W
    return F.col("last_contact_date") >= w_start


def build_dcore_signals(  # pylint: disable=too-many-locals
    obs_base: DataFrame, followup: DataFrame, agreements: DataFrame, model_id: str
) -> DataFrame:
    """``reachability_state`` (non_reachable / reachable / unknown) and its evidence, plus
    ``dcore_deceased_date`` and ``last_skip_trace_date``.

    A call day is a day with an outbound call; it failed when every outbound call that
    day failed (``_dcore_codes.FAILED_CALL``) and no contact was confirmed. A contact
    is an inbound call, an outbound call in category SUC, or a right-party result
    (off-list codes: D-A2-17); a failed-call result is never a contact, whatever its
    category.

    non_reachable  the last ``gone_dark_days`` call days all failed, the oldest in W,
                   and no contact since (D-A2-7, D-A2-20)
    reachable      a contact in W
    unknown        no_dcore_record · no_contact_in_window
    """
    w_start = window_start(window_months(model_id))
    streak = gone_dark_days(model_id)
    days = (
        obs_base.select(*GRAIN)
        .join(
            _dcore_days(dcore_account_events(obs_base, followup, agreements)),
            on="account_id",
        )
        .filter(F.col("day") <= F.col("observation_date"))
    )
    day = F.col("day")
    attempt = F.col("_attempt") == 1
    contact = F.col("_contact") == 1
    failed = ~contact & (F.col("_all_failed") == 1)
    # The last ``streak`` call days, newest first; non-attempt days are never collected.
    last_calls = F.slice(
        F.sort_array(
            F.collect_list(F.when(attempt, F.struct(day, failed.alias("failed")))),
            asc=False,
        ),
        1,
        streak,
    )
    summary = days.groupBy(*GRAIN).agg(
        F.max(F.when(F.col("_deceased") == 1, day)).alias("dcore_deceased_date"),
        F.max(F.when(F.col("_skip_trace") == 1, day)).alias("last_skip_trace_date"),
        F.lit(1).alias("_dcore_record"),
        F.max(F.when(contact, day)).alias("last_contact_date"),
        F.max(F.when(attempt, day)).alias("last_attempt_date"),
        F.count(F.when(attempt & (day >= w_start), day)).alias(
            "attempt_days_in_window"
        ),
        last_calls.alias("_last_calls"),
    )
    return (
        left_join_all(obs_base, [summary])
        .withColumn(
            "reachability_state",
            F.when(_gone_dark(streak, w_start), "non_reachable")
            .when(_reachable(w_start), "reachable")
            .otherwise("unknown"),
        )
        .withColumn(
            "reachability_unknown_reason",
            F.when(F.col("reachability_state") != "unknown", None)
            .when(F.col("_dcore_record").isNull(), "no_dcore_record")
            .otherwise("no_contact_in_window"),
        )
        .withColumn(
            "attempt_days_in_window", F.coalesce("attempt_days_in_window", F.lit(0))
        )
        .drop("_dcore_record", "_last_calls")
    )


# ── Deceased (Way4, demographics) ─────────────────────────────────────────────


def build_way4_deceased(
    obs_base: DataFrame, contracts: DataFrame, clients: DataFrame
) -> DataFrame:
    """``way4_deceased_flag`` (D-A2-9): block code 2 = D on the latest ``prm_contract``
    snapshot on or before the observation date, on any of the customer's cards. Rows
    with a card only."""
    require_columns(
        contracts,
        ["contract_id", "client_id", "observation_date", "block_code_2"],
        "prm_contract",
    )
    require_columns(clients, ["client_id", "cif_id"], "prm_client")
    obs = _cif_rows(obs_base)
    cifs = obs.select("cif_id").distinct()
    snapshots = contracts.select(
        F.col("contract_id").cast("string").alias("contract_id"),
        "client_id",
        F.to_date("observation_date").alias("snapshot_date"),
        F.upper(F.trim("block_code_2")).alias("block_code_2"),
    )
    cards = (
        snapshots.select("contract_id", "client_id")
        .distinct()
        .join(clients.select("client_id", "cif_id").distinct(), on="client_id")
        .join(F.broadcast(cifs), on="cif_id", how="leftsemi")
        .select("contract_id", "cif_id")
    )
    deceased = F.coalesce(F.col("block_code_2") == WAY4_DECEASED_BLOCK, F.lit(False))
    return (
        obs.join(cards, on="cif_id")
        .join(
            scoped(snapshots.drop("client_id"), cards, "contract_id"), on="contract_id"
        )
        .filter(F.col("snapshot_date") <= F.col("observation_date"))
        .groupBy(*GRAIN, "contract_id")
        .agg(
            F.max(F.struct("snapshot_date", deceased.cast("int").alias("flag"))).alias(
                "_latest"
            )
        )
        .groupBy(*GRAIN)
        .agg(F.max("_latest.flag").alias("way4_deceased_flag"))
    )


def build_demographics_deceased(
    obs_base: DataFrame, demographics: DataFrame
) -> DataFrame:
    """``demographics_deceased_flag`` (D-A2-9): ``ft_deceased_flag`` of the customer (a
    death is permanent: the largest value per CIF, no date). Rows with a demographics
    record only."""
    require_columns(
        demographics, ["cif_id", "ft_deceased_flag"], "feat_demographics_cif"
    )
    obs = _cif_rows(obs_base)
    people = demographics.select(
        F.col("cif_id").cast("string").alias("cif_id"), "ft_deceased_flag"
    )
    flags = (
        scoped(people, obs, "cif_id")
        .groupBy("cif_id")
        .agg(
            F.max((F.col("ft_deceased_flag").cast("int") == 1).cast("int")).alias(
                "demographics_deceased_flag"
            )
        )
    )
    return obs.join(flags, on="cif_id").select(*GRAIN, "demographics_deceased_flag")
`````

### FILE: `src/enbd_collections/pipelines/crx_persona/b34_check.py`
action: add · new sha256 `7eb30e000768cbe7008e4d2ff029203a33e6c01a0481b4ebfda1d54bdba57106` · new trailing newline: yes

New:

`````python
"""TEMPORARY (bundle 34): persona states before and after the DCORE result-code fix.

``crx_<p>_b34_snapshot`` (run before the rerun) copies the persisted state columns of
all four axes into ``crx_<p>_b34_old_states`` (explicit entries in
``catalog_tmp_b34_check.yml``). ``crx_<p>_b34_compare`` (run after the rerun) logs, for
``model_id``:

- ``B34 REFERENCE``: result codes whose category changes between the old reference rule
  (latest ``dtupdtimestamp`` per code) and the rebuilt ``dcore_stg_mst_result``, with
  their outbound / all events since 2026-03-01; codes without an ENBD row;
- ``B34 ROWS``: per month, rows old / new / both and rows whose state changed, per axis;
- ``B34 A2``: per month, the Reachable share old / new / expected (the GRR persona deck's
  figures, which the reach-jump check reproduced); at 2026-08-31 reachability and
  location old x new;
- ``B34 OTHER AXES``: at 2026-08-31 the changed rows of A1, A3 and A4 (expected none).

Removed by the bundle's cleanup.

    kedro run --env=dev --pipeline=crx_<p>_b34_snapshot      (before the rerun)
    kedro run --env=dev --pipeline=crx_<p>_b34_compare       (after the rerun)
"""

import logging

from kedro.pipeline import Pipeline, node, pipeline
from pyspark.sql import DataFrame, Window
from pyspark.sql import functions as F

from ._common import GRAIN

logger = logging.getLogger(__name__)
TAGS = ["crx_persona", "crx", "b34_check"]
STATE_COLUMNS = {
    "a1": ["a1_state"],
    "a2": ["a2_state", "location_state", "reachability_state"],
    "a3": ["a3_state"],
    "a4": ["det_state"],
}
CHECK_MONTH = "2026-08-31"
EVENTS_FROM = "2026-03-01"
OUTBOUND_CODES = ("OC", "CB")
# Reachable share (%) per month end in the GRR persona deck / the reach-jump check (VF).
EXPECTED_REACHABLE = {
    "cc_60_180": {
        "2026-03-31": 27.9,
        "2026-04-30": 26.4,
        "2026-05-31": 26.5,
        "2026-06-30": 25.1,
        "2026-07-31": 22.0,
        "2026-08-31": 21.0,
        "2026-09-30": 21.2,
        "2026-10-31": 21.2,
    },
    "rl_60_180": {
        "2026-03-31": 32.9,
        "2026-04-30": 29.8,
        "2026-05-31": 30.5,
        "2026-06-30": 28.5,
        "2026-07-31": 28.5,
        "2026-08-31": 26.2,
        "2026-09-30": 27.9,
        "2026-10-31": 28.4,
    },
    "cc_180_plus": {"2026-08-31": 3.7},
    "rl_180_plus": {"2026-08-31": 4.8},
}


def snapshot(a1: DataFrame, a2: DataFrame, a3: DataFrame, a4: DataFrame) -> DataFrame:
    """``GRAIN`` and the state columns of each axis (those the table has)."""
    out = None
    for axis, df in (("a1", a1), ("a2", a2), ("a3", a3), ("a4", a4)):
        part = df.select(*GRAIN, *(c for c in STATE_COLUMNS[axis] if c in df.columns))
        out = part if out is None else out.join(part, list(GRAIN), "full")
    return out


def _block(name: str, model_id: str, lines: list[str]) -> None:
    body = "\n".join([f"  model_id {model_id}", *lines])
    logger.info("\n=== %s START ===\n%s\n=== %s END ===", name, body, name)


def _crosstab(df: DataFrame, col: str, changed_only: bool = False) -> list[str]:
    """``old_<col>`` x ``new_<col>`` counts (only the changed pairs if asked)."""
    old, new = f"old_{col}", f"new_{col}"
    if old not in df.columns or new not in df.columns:
        return [f"  {col}: not in both tables"]
    df = df.filter(F.col(old).isNotNull() | F.col(new).isNotNull())
    if changed_only:
        df = df.filter(~F.col(old).eqNullSafe(F.col(new)))
    rows = df.groupBy(old, new).count().orderBy(old, new).collect()
    label = " (changed only)" if changed_only else ""
    return [f"  {col} old | new{label}:"] + (
        [f"    {r[old]} | {r[new]}: {r['count']}" for r in rows] or ["    none"]
    )


def _changed(col: str, columns: list[str]):
    """1 where a row on both sides changed ``col``."""
    old, new = f"old_{col}", f"new_{col}"
    if old not in columns or new not in columns:
        return F.lit(None).cast("int")
    both = F.col("old_row").isNotNull() & F.col("new_row").isNotNull()
    return (both & ~F.col(old).eqNullSafe(F.col(new))).cast("int")


def _reference_lines(
    raw_result: DataFrame, stg_result: DataFrame, followup: DataFrame
) -> list[str]:
    """The ``B34 REFERENCE`` lines: category changes old rule -> rebuilt reference."""
    old_rule = Window.partitionBy("szresultcode").orderBy(
        F.col("dtupdtimestamp").desc()
    )
    old = (
        raw_result.withColumn("_rn", F.row_number().over(old_rule))
        .filter("_rn = 1")
        .select(
            "szresultcode",
            F.col("szcategorycode").alias("old_category"),
            F.col("szbusinessunit").alias("old_unit"),
        )
    )
    new = stg_result.select(
        "szresultcode",
        "szresultname",
        F.col("szcategorycode").alias("new_category"),
        F.col("szbusinessunit").alias("new_unit"),
    )
    changed = old.join(new, "szresultcode").filter(
        ~F.col("old_category").eqNullSafe(F.col("new_category"))
    )
    name = F.upper(F.trim("result_name"))
    events = (
        followup.filter(F.to_date("action_ts") >= F.lit(EVENTS_FROM))
        .groupBy(name.alias("szresultname_key"))
        .agg(
            F.count(F.lit(1)).alias("events"),
            F.sum(
                F.upper(F.trim("action_code")).isin(*OUTBOUND_CODES).cast("int")
            ).alias("outbound"),
        )
    )
    rows = (
        changed.join(
            events,
            F.upper(F.trim("szresultname")) == F.col("szresultname_key"),
            "left",
        )
        .orderBy(F.desc_nulls_last("outbound"), "szresultcode")
        .collect()
    )
    no_enbd = (
        raw_result.groupBy("szresultcode")
        .agg(
            F.max((F.upper(F.trim("szbusinessunit")) == "ENBD").cast("int")).alias("e")
        )
        .filter("e = 0")
        .count()
    )
    stg_rows, stg_codes = (
        stg_result.count(),
        stg_result.select("szresultcode").distinct().count(),
    )
    return [
        (
            f"  rebuilt reference: {stg_rows} rows, {stg_codes} codes (must be equal);"
            f" codes without an ENBD row: {no_enbd}"
        ),
        (
            f"  codes whose category changes (old rule -> new), events since"
            f" {EVENTS_FROM} (outbound / all, matched on the result name):"
        ),
    ] + (
        [
            f"    {r['szresultcode']} {r['szresultname']}: {r['old_category']}"
            f" ({r['old_unit']}) -> {r['new_category']} ({r['new_unit']}),"
            f" {r['outbound'] or 0} / {r['events'] or 0}"
            for r in rows
        ]
        or ["    none"]
    )


def compare(  # pylint: disable=too-many-arguments,too-many-locals
    *,
    old: DataFrame,
    a1: DataFrame,
    a2: DataFrame,
    a3: DataFrame,
    a4: DataFrame,
    raw_result: DataFrame,
    stg_result: DataFrame,
    followup: DataFrame,
    model_id: str,
) -> None:
    """Log the ``B34`` blocks (module docstring)."""
    _block(
        "B34 REFERENCE", model_id, _reference_lines(raw_result, stg_result, followup)
    )
    new = snapshot(a1, a2, a3, a4)

    def side(df: DataFrame, prefix: str) -> DataFrame:
        return df.select(
            *GRAIN,
            F.lit(1).alias(f"{prefix}_row"),
            *(F.col(c).alias(f"{prefix}_{c}") for c in df.columns if c not in GRAIN),
        )

    pairs = (
        side(old, "old").join(side(new, "new"), list(GRAIN), "full").localCheckpoint()
    )
    states = ["a1_state", "a2_state", "a3_state", "det_state"]
    month = F.last_day("observation_date").alias("month")

    def reachable(prefix: str):
        col = F.col(f"{prefix}_reachability_state")
        return F.avg(
            F.when(F.col(f"{prefix}_row").isNotNull(), (col == "reachable").cast("int"))
        )

    per_month = (
        pairs.groupBy(month)
        .agg(
            F.sum("old_row").alias("old"),
            F.sum("new_row").alias("new"),
            F.sum(F.col("old_row") * F.col("new_row")).alias("both"),
            *(F.sum(_changed(c, pairs.columns)).alias(c) for c in states),
            (100 * reachable("old")).alias("old_reach"),
            (100 * reachable("new")).alias("new_reach"),
        )
        .orderBy("month")
        .collect()
    )
    _block(
        "B34 ROWS",
        model_id,
        ["  month: rows old / new / both; changed a1 / a2 / a3 / det (rows in both)"]
        + [
            f"    {r['month']}: {r['old']} / {r['new']} / {r['both']};"
            f" {r['a1_state']} / {r['a2_state']} / {r['a3_state']} / {r['det_state']}"
            for r in per_month
        ],
    )
    expected = EXPECTED_REACHABLE.get(model_id, {})
    at_month = pairs.filter(F.last_day("observation_date") == F.lit(CHECK_MONTH))
    _block(
        "B34 A2",
        model_id,
        ["  month: Reachable % old / new / expected (deck)"]
        + [
            f"    {r['month']}: {r['old_reach'] or 0:.1f} / {r['new_reach'] or 0:.1f}"
            f" / {expected.get(str(r['month']), '-')}"
            for r in per_month
        ]
        + [f"  at {CHECK_MONTH}:"]
        + _crosstab(at_month, "reachability_state")
        + _crosstab(at_month, "location_state", changed_only=True),
    )
    _block(
        "B34 OTHER AXES",
        model_id,
        [f"  at {CHECK_MONTH}:"]
        + _crosstab(at_month, "a1_state", changed_only=True)
        + _crosstab(at_month, "a3_state", changed_only=True)
        + _crosstab(at_month, "det_state", changed_only=True),
    )


def _axis_inputs(product: str) -> dict[str, str]:
    return {
        "a1": f"crx_{product}_a1_ability",
        "a2": f"crx_{product}_a2_locatability",
        "a3": f"crx_{product}_a3_payment_credibility",
        "a4": f"crx_{product}_a4_deterioration",
    }


def create_snapshot_pipeline(product: str) -> Pipeline:
    """Copy the persisted states of ``product`` before the rerun."""
    return pipeline(
        [
            node(
                func=snapshot,
                inputs=_axis_inputs(product),
                outputs=f"crx_{product}_b34_old_states",
                name=f"crx_{product}_b34_snapshot",
                tags=TAGS,
            )
        ]
    )


def create_compare_pipeline(product: str) -> Pipeline:
    """Log the ``B34`` blocks of ``product`` after the rerun."""
    return pipeline(
        [
            node(
                func=compare,
                inputs={
                    "old": f"crx_{product}_b34_old_states",
                    **_axis_inputs(product),
                    "raw_result": "col_mst_result",
                    "stg_result": "dcore_stg_mst_result",
                    "followup": "dcore_prm_followup_outcomes",
                    "model_id": "params:model_id",
                },
                outputs=None,
                name=f"crx_{product}_b34_compare",
                tags=TAGS,
            )
        ]
    )
`````

## Apply script

Written to `data/input/mirror_bundles/apply_bundle.py` by step 3.

`````python
"""Apply a mirror bundle (.md) to the workplace repo — safely.

Run from the workplace repo root:

    python data/input/mirror_bundles/apply_bundle.py data/input/mirror_bundles/<bundle>.md --check
        -> dry run, changes nothing. Must end with "CHECK PASSED".
    python data/input/mirror_bundles/apply_bundle.py data/input/mirror_bundles/<bundle>.md --apply
        -> writes the files, verifies them, compiles and imports every touched module.
           Must end with "APPLY PASSED".
    python data/input/mirror_bundles/apply_bundle.py data/input/mirror_bundles/<bundle>.md --revert
        -> puts every touched file back the way it was before --apply (uncommitted work only).

When a repo file differs from the copy the bundle was built from (an edit made at work, a
lint fix, a photo slip), the bundle still applies — it never stops on a difference:
  * replace: three-way merge (git merge-file) of this repo's file, the bundle's base copy and
    the bundle's new version. Edits made here survive wherever the bundle did not change the
    same lines; where both changed the same lines, the bundle's version wins.
  * delete: the file is deleted (git history keeps it).
  * add over an existing file: the bundle's version is written.
Each such file is listed as MERGED; review it with `git diff <path>` before committing.

Safety rules:
  * refuses to write on main/master, or when a touched file has uncommitted changes, so
    `git diff` shows exactly what the bundle did and --revert restores HEAD.
  * the bundle carries a SHA-256 for every block, so a damaged copy (rendered instead of raw
    markdown, smart quotes, lost lines) is detected before anything is written.

Options: --no-import skips the import check (e.g. outside the dev container).
"""

from __future__ import annotations

import argparse
import ast
import difflib
import hashlib
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

APPLY_VERSION = 7
PROTECTED_BRANCHES = {"main", "master"}
FENCE = re.compile(r"^(`{5,})")


def _norm(text: str) -> str:
    return text.replace("\r\n", "\n")


# Separator lines in comments (``# ── Node 1 ─────``, ``#######``) are transcribed from
# photos, where their exact length cannot be read. Runs of 4+ identical separator
# characters therefore compare equal whatever their length; so do trailing spaces.
_RULE_RUN = re.compile(r"([─━═=\-#*~_])\1{3,}")


def _loose(text: str) -> str:
    return "\n".join(
        _RULE_RUN.sub(r"\1\1\1\1", line.rstrip()) for line in _norm(text).split("\n")
    )


def _strip_docstrings(tree):
    for node in ast.walk(tree):
        body = getattr(node, "body", None)
        if (
            isinstance(body, list)
            and body
            and isinstance(body[0], ast.Expr)
            and isinstance(getattr(body[0], "value", None), ast.Constant)
            and isinstance(body[0].value.value, str)
        ):
            node.body = body[1:] or [ast.Pass()]
    return tree


def _same_code(path: str, a: str, b: str) -> bool:
    """Same Python code (comments and docstrings aside) or the same YAML content."""
    try:
        if path.endswith(".py"):
            return ast.dump(_strip_docstrings(ast.parse(a))) == ast.dump(
                _strip_docstrings(ast.parse(b))
            )
        if path.endswith((".yml", ".yaml")):
            import yaml  # pylint: disable=import-outside-toplevel  # optional

            return yaml.safe_load(a) == yaml.safe_load(b)
    except Exception:  # pylint: disable=broad-except
        return False
    return False


def _is_new(current: str, e: dict) -> bool:
    """The repo file already holds the bundle's new version (comment noise aside)."""
    return _loose(current) == _loose(e["new"]) or _same_code(
        e["path"], current, e["new"]
    )


def _code_text(path: str, text: str) -> str:
    """The text with comments and docstrings removed (Python) or normalised (YAML)."""
    try:
        if path.endswith(".py"):
            return ast.unparse(_strip_docstrings(ast.parse(text)))
        if path.endswith((".yml", ".yaml")):
            import yaml  # pylint: disable=import-outside-toplevel  # optional

            return yaml.safe_dump(yaml.safe_load(text), sort_keys=True)
    except Exception:  # pylint: disable=broad-except
        pass
    return _loose(text)


def _matches_base(current: str | None, e: dict) -> bool:
    """The repo file is the version the bundle was built from: identical up to
    separator lengths and trailing spaces, or — since comments and docstrings are
    transcribed from photos — the same code / YAML content."""
    if current is None:
        return False
    if _loose(current) == _loose(e["base"]):
        return True
    return _same_code(e["path"], current, e["base"])


def _rebase(new: str, base: str, current: str) -> str:
    """``new`` with every line the bundle did not change taken from ``current``.

    ``current`` matches ``base`` line by line up to separator lengths (``_matches_base``),
    so the repo's own separators survive and ``git diff`` shows only real changes.
    """
    base_l, new_l, cur_l = (_norm(t).split("\n") for t in (base, new, current))
    if len(cur_l) != len(base_l):  # comments wrapped differently: no line alignment
        return new
    out: list[str] = []
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(
        None, base_l, new_l, autojunk=False
    ).get_opcodes():
        out += cur_l[i1:i2] if tag == "equal" else new_l[j1:j2]
    return "\n".join(out)


def _merge3(current: str, base: str, new: str) -> str:
    """Three-way merge: this repo's edits on top of the bundle's change (git merge-file;
    on overlapping lines the bundle's version wins). Without git: the bundle's version.
    """
    with tempfile.TemporaryDirectory() as tmp:
        paths = []
        for name, text in (("current", current), ("base", base), ("new", new)):
            f = pathlib.Path(tmp) / name
            f.write_text(_norm(text), encoding="utf-8")
            paths.append(str(f))
        try:
            out = subprocess.run(
                ["git", "merge-file", "-p", "--theirs", *paths],
                capture_output=True,
                check=False,
            )
        except OSError:
            return new
    return out.stdout.decode("utf-8") if out.returncode >= 0 else new


def _sha(text: str) -> str:
    return hashlib.sha256(_norm(text).encode("utf-8")).hexdigest()


def _read(path: pathlib.Path) -> str | None:
    if not path.is_file():
        return None
    return path.read_bytes().decode("utf-8")


# ── Parsing ──────────────────────────────────────────────────────────────────


def parse_bundle(md: str) -> list[dict]:
    """Return one dict per file: path, action, base/new sha and text."""
    lines = _norm(md).split("\n")
    entries, i = [], 0
    while i < len(lines):
        m = re.match(r"^### FILE: `([^`]+)`\s*$", lines[i])
        if not m:
            i += 1
            continue
        meta = lines[i + 1]
        entry = {
            "path": m.group(1),
            "action": re.search(r"action: (add|replace|delete)", meta).group(1),
            "base_sha": None,
            "new_sha": None,
            "base": None,
            "new": None,
        }
        for kind in ("base", "new"):
            sm = re.search(kind + r" sha256 `([0-9a-f]{64})`", meta)
            if sm:
                entry[kind + "_sha"] = sm.group(1)
        j = i + 2
        for kind in ("base", "new"):
            if entry[kind + "_sha"] is None:
                continue
            while not FENCE.match(lines[j]):
                j += 1
            fence = FENCE.match(lines[j]).group(1)
            k = j + 1
            while lines[k] != fence:
                k += 1
            body = "\n".join(lines[j + 1 : k])
            if re.search(kind + r" trailing newline: yes", meta) and body:
                body += "\n"
            entry[kind] = body
            j = k + 1
        entries.append(entry)
        i = j
    return entries


def verify_bundle(entries: list[dict]) -> list[str]:
    """Blocks whose content no longer matches the checksum (a damaged copy)."""
    errors = []
    for e in entries:
        for kind in ("base", "new"):
            if e[kind + "_sha"] and _sha(e[kind]) != e[kind + "_sha"]:
                errors.append(f"{e['path']}: {kind} block does not match its checksum")
    return errors


# ── Git guards ───────────────────────────────────────────────────────────────


def _git(*args: str) -> str | None:
    try:
        return subprocess.run(
            ["git", *args], capture_output=True, text=True, check=True
        ).stdout
    except (OSError, subprocess.CalledProcessError):
        return None


def _head_version(path: str) -> str | None:
    """The committed (HEAD) content of a file, byte-exact, or None."""
    try:
        out = subprocess.run(
            ["git", "show", f"HEAD:{path}"], capture_output=True, check=True
        ).stdout
    except (OSError, subprocess.CalledProcessError):
        return None
    return out.decode("utf-8")


def git_problems(entries: list[dict]) -> list[str]:
    """Reasons to refuse: a protected branch, or uncommitted edits in a touched file."""
    problems = []
    branch = _git("rev-parse", "--abbrev-ref", "HEAD")
    if branch is not None:
        branch = branch.strip()
    if branch is None:
        print("note: not a git repository (or git missing) — branch checks skipped")
        return problems
    if branch in PROTECTED_BRANCHES:
        problems.append(
            f"you are on '{branch}' — create a branch first: git checkout -b <name>"
        )
    # Files already in their final state may be uncommitted (applied, not yet committed).
    pending = [e["path"] for e in entries if file_status(e) != "done"]
    dirty = _git("status", "--porcelain", "--", *pending) if pending else ""
    for line in (dirty or "").splitlines():
        if line[:2] != "??":  # untracked files are compared by content below
            problems.append(f"uncommitted change in a touched file: {line[3:]}")
    return problems


# ── Status ───────────────────────────────────────────────────────────────────


def file_status(e: dict) -> str:  # pylint: disable=too-many-return-statements
    """One of: todo, done, merge (the repo file differs from the bundle's base copy)."""
    current = _read(pathlib.Path(e["path"]))
    cur_sha = None if current is None else _sha(current)
    if e["action"] == "add":
        if current is None:
            return "todo"
        return "done" if cur_sha == e["new_sha"] else "merge"
    if e["action"] == "replace":
        if current is not None and _loose(current) == _loose(e["new"]):
            return "done"
        if current is not None and _loose(current) == _loose(e["base"]):
            return "todo"
        if current is not None and _same_code(e["path"], current, e["new"]):
            return "done"
        if _matches_base(current, e):
            return "todo"
        return "merge"
    # delete
    if current is None:
        return "done"
    return "todo" if _matches_base(current, e) else "merge"


def explain_merge(e: dict) -> None:
    """One line on what happened to a file that differed from the bundle's copy."""
    what = {
        "replace": "merged with this repo's own edits",
        "delete": "deleted, although it had edits the bundle's copy lacks (git keeps them)",
        "add": "already existed with other content; replaced by the bundle's version",
    }[e["action"]]
    print(f"MERGED {e['path']}: {what} — review: git diff -- {e['path']}")


def _comment_only(e: dict) -> bool:
    current = _read(pathlib.Path(e["path"]))
    return (
        e["action"] in ("replace", "delete")
        and current is not None
        and _loose(current) != _loose(e["base"])
        and _matches_base(current, e)
    )


def print_table(entries: list[dict], statuses: list[str]) -> None:
    """One line per bundle file: its action and status."""
    word = {
        "todo": "will apply",
        "done": "already applied",
        "merge": "will apply — MERGED (differs from the bundle's copy)",
    }
    width = max(len(e["path"]) for e in entries)
    for e, s in zip(entries, statuses):
        note = ""
        if s == "todo" and _comment_only(e):
            note = "  (comments differ from the bundle's copy — fine)"
        print(f"  {e['action']:<8} {e['path']:<{width}}  {word[s]}{note}")


# ── Post-apply checks ────────────────────────────────────────────────────────


def _module_name(path: str) -> str | None:
    p = pathlib.PurePosixPath(path)
    if p.suffix != ".py" or p.parts[0] != "src":
        return None
    parts = list(p.with_suffix("").parts[1:])
    if parts[-1] == "__init__":
        parts = parts[:-1]
    return ".".join(parts)


def compile_and_import(entries: list[dict], do_import: bool) -> list[str]:
    """Compile every touched .py file and import its module (plus the registry)."""
    failures = []
    existing = [
        e for e in entries if e["action"] != "delete" and e["path"].endswith(".py")
    ]
    for e in existing:
        try:
            compile(_read(pathlib.Path(e["path"])), e["path"], "exec")
        except SyntaxError as exc:
            failures.append(f"compile: {e['path']}: {exc}")
    if not do_import or failures:
        return failures
    modules = [m for m in (_module_name(e["path"]) for e in existing) if m]
    if pathlib.Path("src/enbd_collections/pipeline_registry.py").is_file():
        modules.append("enbd_collections.pipeline_registry")
    env = dict(os.environ)
    env["PYTHONPATH"] = "src" + os.pathsep + env.get("PYTHONPATH", "")
    for mod in dict.fromkeys(modules):
        r = subprocess.run(
            [sys.executable, "-c", f"import {mod}"],
            capture_output=True,
            text=True,
            env=env,
            check=False,
        )
        if r.returncode != 0:
            last = (r.stderr.strip().splitlines() or ["?"])[-1]
            failures.append(f"import: {mod}: {last}")
    return failures


def _prune_empty_dirs(folder: pathlib.Path) -> None:
    """Remove folders left with nothing but bytecode caches after a delete."""
    while folder != pathlib.Path(".") and folder.is_dir():
        rest = [p for p in folder.iterdir() if p.name != "__pycache__"]
        if rest:
            return
        shutil.rmtree(folder)
        folder = folder.parent


# ── Commands ─────────────────────────────────────────────────────────────────


def cmd_check(entries: list[dict], quiet: bool = False) -> bool:
    """Dry run: what --apply would do; False only when git refuses."""
    statuses = [file_status(e) for e in entries]
    problems = git_problems(entries)
    if not quiet:
        print_table(entries, statuses)
    for p in problems:
        print("REFUSED: " + p)
    print(
        f"\n{statuses.count('todo') + statuses.count('merge')} to apply "
        f"({statuses.count('merge')} merged), {statuses.count('done')} already applied"
    )
    print("CHECK FAILED — nothing was written" if problems else "CHECK PASSED")
    return not problems


def cmd_apply(entries: list[dict], do_import: bool) -> bool:
    """Write every file (merging where this repo differs), then verify and import."""
    if not cmd_check(entries):
        return False
    merged = []
    for e in entries:
        status = file_status(e)
        if status == "done":
            continue
        path = pathlib.Path(e["path"])
        if status == "merge":
            merged.append(e)
        if e["action"] == "delete":
            path.unlink()
            _prune_empty_dirs(path.parent)
            continue
        new = e["new"]
        if e["action"] == "replace":
            current = _read(path)
            if status == "todo":
                new = _rebase(new, e["base"], current)
            elif current is not None:  # a file missing here gets the bundle's version
                new = _merge3(current, e["base"], new)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(new.encode("utf-8"))
    print()
    for e in merged:
        explain_merge(e)
    # a merged file keeps this repo's own edits, so it need not equal the bundle's version
    merged_paths = {e["path"] for e in merged if e["action"] == "replace"}
    bad = [
        e["path"]
        for e in entries
        if e["path"] not in merged_paths and file_status(e) != "done"
    ]
    failures = [f"not in the expected final state: {p}" for p in bad]
    failures += compile_and_import(entries, do_import)
    for f in failures:
        print("FAILED " + f)
    if failures:
        print("APPLY FAILED — undo with --revert, then send the messages above back")
        return False
    print(
        f"{len(entries)} files in their new state, compile OK"
        + (", imports OK" if do_import else " (imports skipped)")
    )
    print(
        "APPLY PASSED — review with `git status` / `git diff`"
        + (f" (look closely at the {len(merged)} MERGED files)" if merged else "")
    )
    return True


def cmd_revert(entries: list[dict]) -> bool:
    """Put every touched file back to HEAD (apply refuses to run over uncommitted changes,
    so HEAD is the state before --apply); files the bundle added are removed."""
    for e in entries:
        path = pathlib.Path(e["path"])
        committed = _head_version(e["path"])
        if committed is not None:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(committed.encode("utf-8"))
        elif path.exists():
            path.unlink()
            _prune_empty_dirs(path.parent)
    print("REVERT DONE — `git status` should show none of the bundle's files")
    return True


def main() -> int:
    """Parse the arguments, verify the bundle's checksums and run the chosen mode."""
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("bundle")
    mode = ap.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--apply", action="store_true")
    mode.add_argument("--revert", action="store_true")
    ap.add_argument("--no-import", action="store_true")
    args = ap.parse_args()

    md = pathlib.Path(args.bundle).read_text(encoding="utf-8")
    need = re.search(r"apply_bundle version: (\d+)", md)
    if need and int(need.group(1)) > APPLY_VERSION:
        print(
            f"This bundle needs apply_bundle.py version {need.group(1)}; you have "
            f"{APPLY_VERSION}. Redo step 3 of the bundle."
        )
        return 1
    entries = parse_bundle(md)
    if not entries:
        print("No files found — was the raw markdown copied (not the rendered page)?")
        return 1
    errors = verify_bundle(entries)
    if errors:
        for err in errors:
            print("DAMAGED: " + err)
        print("The bundle copy is damaged — recopy the RAW file. Nothing was written.")
        return 1
    if not pathlib.Path("src").is_dir():
        print("Run this from the workplace repo root (no src/ folder here).")
        return 1
    print(f"{len(entries)} files in bundle, all checksums OK\n")
    if args.check:
        ok = cmd_check(entries)
    elif args.apply:
        ok = cmd_apply(entries, do_import=not args.no_import)
    else:
        ok = cmd_revert(entries)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
`````

## Cleanup prompt

Copy this to the workplace assistant in UAT once the bundle's PROD checks are done:

````text
Clean up after mirror bundle 34_a2_dcore_result_fix.md, on the bundle's branch.
- Remove `src/enbd_collections/pipelines/crx_persona/b34_check.py`, `conf/base/catalog/catalog_tmp_b34_check.yml`, and from `pipeline_registry.py` the `b34_check` import and the four `crx_*_b34_*` entries.
- HDFS, for each model_id that ran the check: `hdfs dfs -rm -r <hdfs_path>/<model_id>/<persona folder>/b34_check` (path from `catalog_tmp_b34_check.yml`).
- Remove `data/input/mirror_bundles/`.
- Keep the staging fix and the A2 guard.
- Delete the folder data/input/mirror_bundles/ (bundle file, apply script):
  rm -rf data/input/mirror_bundles
- Run `git status`: only the files named above may have changed, nothing under
  data/input/ is tracked or staged. Commit src/ and conf/ and push. Report what
  you removed and the hdfs commands the user still has to run in PROD.
````
