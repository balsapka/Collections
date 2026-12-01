"""Spec test: stg_dcore_mst_result keeps one row per result code (local Spark).

JAVA_HOME=/opt/homebrew/opt/openjdk@17 python workplace_mirror/checks/dcore_mst_result_spec.py
"""

import sys
from datetime import date, datetime
from pathlib import Path

from pyspark.sql import SparkSession

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
# pylint: disable=wrong-import-position
from enbd_collections.nodes.staging.dcore.stg_dcore_mst_result import build

OLD, NEW = date(2026, 7, 21), date(2026, 11, 20)
EARLY, LATE = datetime(2025, 11, 4), datetime(2026, 11, 2)

# (code, name, category, business unit, edp_load_date, dtupdtimestamp)
ROWS = [
    # 1: ENBD wins over a later-updated EI row (the RINGING NO RESPONSE case)
    ("323", "RINGING NO RESPONSE", "UNS", "ENBD", NEW, EARLY),
    ("323", "RINGING NO RESPONSE", "SUC", "EI", NEW, LATE),
    ("323", "RINGING NO RESPONSE", "SUC", "EI", OLD, LATE),
    # 2: no ENBD row: EI before KSA and EGYPT
    ("500", "EI ONLY", "INT", "EGYPT", NEW, LATE),
    ("500", "EI ONLY", "UNS", "EI", NEW, EARLY),
    ("500", "EI ONLY", "SUC", "KSA", NEW, LATE),
    # 3: the latest snapshot wins over business unit
    ("600", "SNAPSHOT", "INT", "ENBD", OLD, LATE),
    ("600", "SNAPSHOT", "SUC", "EI", NEW, EARLY),
    # 4: two ENBD rows in one snapshot: latest update wins
    ("700", "TWO ENBD", "UNS", "ENBD", NEW, EARLY),
    ("700", "TWO ENBD", "SUC", "ENBD", NEW, LATE),
    # 5: unknown business unit comes after the listed ones, case and spaces ignored
    ("800", "OTHER BU", "SUC", "XYZ", NEW, LATE),
    ("800", "OTHER BU", "UNS", " egypt ", NEW, EARLY),
]
EXPECTED = {
    "323": ("UNS", "ENBD"),
    "500": ("UNS", "EI"),
    "600": ("SUC", "EI"),
    "700": ("SUC", "ENBD"),
    "800": ("UNS", " egypt "),
}


def main() -> int:
    spark = SparkSession.builder.master("local[1]").getOrCreate()
    spark.sparkContext.setLogLevel("ERROR")
    raw = spark.createDataFrame(
        [(*r, "Y", "Y") for r in ROWS],
        "szresultcode string, szresultname string, szcategorycode string,"
        " szbusinessunit string, edp_load_date date, dtupdtimestamp timestamp,"
        " cglobalyn string, cactive string",
    )
    out = {r["szresultcode"]: r for r in build(raw).collect()}
    passed = 0
    for code, (category, unit) in EXPECTED.items():
        got = out.get(code)
        ok = got is not None and (got["szcategorycode"], got["szbusinessunit"]) == (
            category,
            unit,
        )
        passed += ok
        print(
            f"{'ok ' if ok else 'BAD'} {code} expected {category}/{unit} got "
            f"{(got['szcategorycode'], got['szbusinessunit']) if got else None}"
        )
    ok_grain = len(out) == len(EXPECTED) == build(raw).count()
    print(f"{'ok ' if ok_grain else 'BAD'} one row per code")
    print(f"\n{passed + ok_grain}/{len(EXPECTED) + 1} cases pass")
    return 0 if passed == len(EXPECTED) and ok_grain else 1


if __name__ == "__main__":
    sys.exit(main())
