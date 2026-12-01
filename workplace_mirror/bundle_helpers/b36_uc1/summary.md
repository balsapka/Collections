**What this bundle does.** Corrects bundle 35. The UC1 team's archive keeps **one `snapshot_date=YYYY-MM-DD` folder per month end** (03-31 … 09-30), not one folder per run. Bundle 35's "latest folder" therefore read only `snapshot_date=2026-09-30`, and the GRR workbook failed for 2026-08-31. **Still read only: nothing in this bundle can write to those folders.** Apply on top of bundle 35.

- **New dataset** `enbd_collections.datasets.snapshot_folder_dataset.SnapshotFolderDataset` replaces `LatestFolderDataset`, which is deleted:
  - It reads each non-empty `snapshot_date=` folder on its own; a root load fails when a folder is empty.
  - It adds a `snapshot_date` column from the folder name when the files don't carry one.
  - `snapshot` not set: every folder, stacked, and the reader picks its month.
  - `snapshot` set: that folder, else the latest one before it, with a warning. If there is none before it, the load fails.
  - **`save` raises. Loading only lists and reads.**
- **Catalog:**

  | Entry | Reads |
  |---|---|
  | `crx_uc1_customer_signal_export` (UC1 stated pipeline) | one snapshot: `snapshot: "${globals:crx_persona.persona_end_date}"`, else the latest before it, as with the old single-snapshot shared copy |
  | `crx_uc1_full_export`, `crx_uc1_full_posteriors`, `crx_uc1_full_time_weighted` (snippets, the GRR workbook) | every month, with `snapshot_date`; the snippet picks its month |

- No pipeline or node changes.

Tested in the mirror: spec test `checks/snapshot_folder_spec.py` (local Spark, 8 cases):
- all folders stacked, with the empty and stray folders skipped;
- the exact snapshot;
- a missing snapshot → the latest before it;
- an empty snapshot → the latest before it;
- nothing before → the load fails;
- save refused, nothing written;
- a missing root.

black, ruff and pylint are clean.
