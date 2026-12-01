"""Read-only Kedro dataset: a table another team keeps as ``snapshot_date=`` folders.

The UC1 team's archive keeps one folder per month end, e.g.
``.../outputs/timelines/archive/customer_signal_export/snapshot_date=2026-08-31``. Each
non-empty folder is read on its own (a load of the root fails when a folder is empty)
and gets a ``snapshot_date`` column (``YYYY-MM-DD``) from its folder name when the files
do not carry one.

- ``snapshot`` not set: every non-empty folder, stacked (``unionByName``). The reader
  picks its month.
- ``snapshot`` set: that folder; when it is missing or empty, the latest one before it,
  with a warning. When there is none before it, the load fails.

The dataset never writes: ``save`` raises, and loading only lists and reads.

Catalog example::

    crx_uc1_customer_signal_export:
      type: enbd_collections.datasets.snapshot_folder_dataset.SnapshotFolderDataset
      filepath: "hdfs://.../UC1/file_store/current/outputs/timelines/archive/customer_signal_export"
      snapshot: "${globals:crx_persona.persona_end_date}"
"""

from __future__ import annotations

import logging
import re
from functools import reduce
from typing import Any

from kedro.io.core import AbstractDataset, DatasetError
from pyspark.sql import DataFrame, SparkSession
from pyspark.sql import functions as F

logger = logging.getLogger(__name__)
_FOLDER = re.compile(r"snapshot_date=(\d{4}-\d{2}-\d{2})$")


# Kedro aliases load / save to _load / _save; there is no base __init__ to call.
# pylint: disable=abstract-method,super-init-not-called
class SnapshotFolderDataset(AbstractDataset[None, DataFrame]):
    """One or all ``snapshot_date=`` folders of ``filepath``, read only."""

    def __init__(  # pylint: disable=too-many-arguments
        self,
        *,
        filepath: str,
        snapshot: str | None = None,
        file_format: str = "parquet",
        load_args: dict[str, Any] | None = None,
        metadata: dict[str, Any] | None = None,
    ) -> None:
        self._root = filepath.rstrip("/")
        self._snapshot = str(snapshot) if snapshot else None
        self._format = file_format
        self._load_args = load_args or {}
        self.metadata = metadata

    def _describe(self) -> dict[str, Any]:
        return {"filepath": self._root, "snapshot": self._snapshot}

    def _save(self, data: None) -> None:
        raise DatasetError(f"{self._root} belongs to another team; read only.")

    def _exists(self) -> bool:
        return bool(self.snapshots())

    def _load(self) -> DataFrame:
        days = self.choose(self.snapshots())
        logger.info("%s: reading snapshot_date %s", self._root, ", ".join(days))
        return reduce(
            lambda a, b: a.unionByName(b, allowMissingColumns=True),
            (self._read(day) for day in days),
        )

    def choose(self, available: list[str]) -> list[str]:
        """The snapshot dates to read from ``available`` (module docstring)."""
        if not available:
            raise DatasetError(f"{self._root}: no non-empty snapshot_date folder")
        if not self._snapshot:
            return sorted(available)
        before = [d for d in available if d <= self._snapshot]
        if not before:
            raise DatasetError(
                f"{self._root}: no snapshot_date on or before {self._snapshot};"
                f" found {sorted(available)}"
            )
        day = max(before)
        if day != self._snapshot:
            logger.warning(
                "%s: no snapshot_date=%s; reading %s", self._root, self._snapshot, day
            )
        return [day]

    def snapshots(self) -> list[str]:
        """The dates of the non-empty ``snapshot_date=YYYY-MM-DD`` folders."""
        spark = SparkSession.builder.getOrCreate()
        jvm, jsc = spark._jvm, spark._jsc  # pylint: disable=protected-access
        root = jvm.org.apache.hadoop.fs.Path(self._root)
        fs = root.getFileSystem(jsc.hadoopConfiguration())
        if not fs.exists(root):
            return []
        found = []
        for status in fs.listStatus(root):
            match = _FOLDER.match(status.getPath().getName())
            if not (status.isDirectory() and match):
                continue
            if fs.getContentSummary(status.getPath()).getLength() > 0:
                found.append(match.group(1))
        return found

    def _read(self, day: str) -> DataFrame:
        spark = SparkSession.builder.getOrCreate()
        df = (
            spark.read.format(self._format)
            .options(**self._load_args)
            .load(f"{self._root}/snapshot_date={day}")
        )
        if "snapshot_date" in df.columns:
            return df
        return df.withColumn("snapshot_date", F.lit(day))
