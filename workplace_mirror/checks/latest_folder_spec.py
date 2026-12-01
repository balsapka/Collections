"""Spec test: LatestFolderDataset reads the latest non-empty subfolder, never writes.

JAVA_HOME=/opt/homebrew/opt/openjdk@17 python workplace_mirror/checks/latest_folder_spec.py
"""

import os
import sys
import tempfile
import time
from pathlib import Path

from kedro.io.core import DatasetError
from pyspark.sql import SparkSession

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
# pylint: disable=wrong-import-position
from enbd_collections.datasets.latest_folder_dataset import LatestFolderDataset


def main() -> int:
    spark = SparkSession.builder.master("local[1]").getOrCreate()
    spark.sparkContext.setLogLevel("ERROR")
    root = Path(tempfile.mkdtemp()) / "customer_signal_export"
    for name, value in (("2026-11-26", 1), ("2026-11-29", 2), ("_temporary", 9)):
        spark.createDataFrame([(value,)], "v int").write.parquet(str(root / name))
    (root / "2026-11-30").mkdir()  # newer but empty: skipped
    time.sleep(1)
    os.utime(root / "2026-11-26")  # modified last: warning only
    snapshot = sorted(p.name for p in root.rglob("*"))
    checks = []

    def case(label, ok):
        checks.append(ok)
        print(f"{'ok ' if ok else 'BAD'} {label}")

    ds = LatestFolderDataset(filepath=f"file://{root}")
    case("latest non-empty folder by name", ds.load().first()["v"] == 2)
    case("exists", ds.exists())
    pinned = LatestFolderDataset(filepath=f"file://{root}", subfolder="2026-11-26")
    case("pinned subfolder", pinned.load().first()["v"] == 1)
    try:
        LatestFolderDataset(filepath=f"file://{root}", subfolder="2026-11-30").load()
        case("pinned empty folder refused", False)
    except DatasetError:
        case("pinned empty folder refused", True)
    try:
        ds.save(None)
        case("save refused", False)
    except DatasetError:
        case("save refused", True)
    case("nothing written", sorted(p.name for p in root.rglob("*")) == snapshot)
    missing = LatestFolderDataset(filepath=f"file://{root}_missing")
    case("missing root: not exists", not missing.exists())
    print(f"\n{sum(checks)}/{len(checks)} cases pass")
    return 0 if all(checks) else 1


if __name__ == "__main__":
    sys.exit(main())
