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
