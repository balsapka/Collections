"""Read-only Kedro dataset: the latest subfolder of a folder written by another team.

Some stores keep one subfolder per run (e.g. the UC1 team's
``.../outputs/timelines/archive/<table>/<run>``). The dataset lists the subfolders of
``filepath``, skips hidden ones (``_`` / ``.``) and empty ones, and loads the one whose
name sorts last. Run folders named by date or timestamp sort in time order. When the
folder modified last is a different one, the load warns, so a naming that does not sort
by time shows up in the log. ``subfolder`` pins one folder instead.

The dataset never writes: ``save`` raises, and loading only lists and reads.

Catalog example::

    crx_uc1_customer_signal_export:
      type: enbd_collections.datasets.latest_folder_dataset.LatestFolderDataset
      filepath: "hdfs://.../UC1/file_store/current/outputs/timelines/archive/customer_signal_export"
"""

from __future__ import annotations

import logging
from typing import Any

from kedro.io.core import AbstractDataset, DatasetError
from pyspark.sql import DataFrame, SparkSession

logger = logging.getLogger(__name__)


# Kedro aliases load / save to _load / _save; there is no base __init__ to call.
# pylint: disable=abstract-method,super-init-not-called
class LatestFolderDataset(AbstractDataset[None, DataFrame]):
    """The latest non-empty subfolder of ``filepath``, read only."""

    def __init__(  # pylint: disable=too-many-arguments
        self,
        *,
        filepath: str,
        subfolder: str | None = None,
        file_format: str = "parquet",
        load_args: dict[str, Any] | None = None,
        metadata: dict[str, Any] | None = None,
    ) -> None:
        self._root = filepath.rstrip("/")
        self._subfolder = subfolder
        self._format = file_format
        self._load_args = load_args or {}
        self.metadata = metadata

    def _describe(self) -> dict[str, Any]:
        return {"filepath": self._root, "subfolder": self._subfolder}

    def _save(self, data: None) -> None:
        raise DatasetError(f"{self._root} belongs to another team; read only.")

    def _exists(self) -> bool:
        return bool(self.folders())

    def _load(self) -> DataFrame:
        folder = self.choose(self.folders())
        logger.info("%s: reading %s", self._root, folder)
        spark = SparkSession.builder.getOrCreate()
        return (
            spark.read.format(self._format)
            .options(**self._load_args)
            .load(f"{self._root}/{folder}")
        )

    def choose(self, folders: list[tuple[str, int]]) -> str:
        """The pinned ``subfolder``, else the name that sorts last; warns when another
        folder was modified later. ``folders`` = (name, modification time)."""
        names = {name for name, _ in folders}
        if self._subfolder:
            if self._subfolder not in names:
                raise DatasetError(
                    f"{self._root}: no non-empty subfolder {self._subfolder!r};"
                    f" found {sorted(names)}"
                )
            return self._subfolder
        if not folders:
            raise DatasetError(f"{self._root}: no non-empty subfolder")
        latest = max(names)
        newest = max(folders, key=lambda f: f[1])[0]
        if newest != latest:
            logger.warning(
                "%s: %s sorts last but %s was modified last; reading %s (pin one with"
                " subfolder)",
                self._root,
                latest,
                newest,
                latest,
            )
        return latest

    def folders(self) -> list[tuple[str, int]]:
        """(name, modification time) of each non-hidden, non-empty subfolder."""
        spark = SparkSession.builder.getOrCreate()
        jvm, jsc = spark._jvm, spark._jsc  # pylint: disable=protected-access
        root = jvm.org.apache.hadoop.fs.Path(self._root)
        fs = root.getFileSystem(jsc.hadoopConfiguration())
        if not fs.exists(root):
            return []
        found = []
        for status in fs.listStatus(root):
            name = status.getPath().getName()
            if not status.isDirectory() or name.startswith(("_", ".")):
                continue
            if fs.getContentSummary(status.getPath()).getLength() > 0:
                found.append((name, status.getModificationTime()))
        return found
