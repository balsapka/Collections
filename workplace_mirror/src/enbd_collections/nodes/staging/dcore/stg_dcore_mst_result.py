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
