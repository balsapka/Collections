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
