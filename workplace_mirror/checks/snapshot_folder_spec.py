"""Spec test: SnapshotFolderDataset reads snapshot_date= folders, never writes.

JAVA_HOME=/opt/homebrew/opt/openjdk@17 python workplace_mirror/checks/snapshot_folder_spec.py
"""

import sys
import tempfile
from pathlib import Path

from kedro.io.core import DatasetError
from pyspark.sql import SparkSession

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
# pylint: disable=wrong-import-position
from enbd_collections.datasets.snapshot_folder_dataset import SnapshotFolderDataset


def main() -> int:  # pylint: disable=too-many-locals
    spark = SparkSession.builder.master("local[1]").getOrCreate()
    spark.sparkContext.setLogLevel("ERROR")
    root = Path(tempfile.mkdtemp()) / "customer_signal_export"
    # 07-31 without a snapshot_date column, 08-31 with one, 09-30 empty, a stray folder
    spark.createDataFrame([("c1",)], "cif_id string").write.parquet(
        str(root / "snapshot_date=2026-07-31")
    )
    spark.createDataFrame(
        [("c2", "2026-08-31")], "cif_id string, snapshot_date string"
    ).write.parquet(str(root / "snapshot_date=2026-08-31"))
    (root / "snapshot_date=2026-09-30").mkdir()
    spark.createDataFrame([("x",)], "cif_id string").write.parquet(str(root / "_tmp"))
    before = sorted(str(p) for p in root.rglob("*"))
    url = f"file://{root}"
    checks = []

    def case(label, ok):
        checks.append(ok)
        print(f"{'ok ' if ok else 'BAD'} {label}")

    def dates(ds):
        return sorted(r["snapshot_date"] for r in ds.load().collect())

    case(
        "all folders, empty one skipped",
        dates(SnapshotFolderDataset(filepath=url)) == ["2026-07-31", "2026-08-31"],
    )
    case(
        "exact snapshot",
        dates(SnapshotFolderDataset(filepath=url, snapshot="2026-08-31"))
        == ["2026-08-31"],
    )
    case(
        "missing snapshot: latest before",
        dates(SnapshotFolderDataset(filepath=url, snapshot="2026-08-15"))
        == ["2026-07-31"],
    )
    case(
        "empty snapshot: latest before",
        dates(SnapshotFolderDataset(filepath=url, snapshot="2026-09-30"))
        == ["2026-08-31"],
    )
    try:
        SnapshotFolderDataset(filepath=url, snapshot="2026-06-30").load()
        case("nothing before: fails", False)
    except DatasetError:
        case("nothing before: fails", True)
    try:
        SnapshotFolderDataset(filepath=url).save(None)
        case("save refused", False)
    except DatasetError:
        case("save refused", True)
    case("nothing written", sorted(str(p) for p in root.rglob("*")) == before)
    case(
        "missing root: not exists",
        not SnapshotFolderDataset(filepath=f"{url}_x").exists(),
    )
    print(f"\n{sum(checks)}/{len(checks)} cases pass")
    return 0 if all(checks) else 1


if __name__ == "__main__":
    sys.exit(main())
