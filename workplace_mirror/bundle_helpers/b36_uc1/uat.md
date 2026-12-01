**Step 4.** Ask Sonnet the following in one go, and fix what it finds before committing:

> **Goal.** Bundle 36 replaces `LatestFolderDataset` with `enbd_collections.datasets.snapshot_folder_dataset.SnapshotFolderDataset`, a read-only dataset for the UC1 archive's `snapshot_date=` month folders. Read its docstring.
>
> **Hard rules:** the dataset must never write. Don't add any save, overwrite, `noop` write or delete. Change nothing else in `src` / `conf`.
>
> **Deliverables in your reply:**
> 1. No catalog top-level key was added or removed against the last commit; only the four UC1 entries changed. `latest_folder_dataset.py` and its test are gone, and nothing imports or names `LatestFolderDataset`.
> 2. `python -c "import enbd_collections.datasets.snapshot_folder_dataset"` imports. A `DataCatalog.from_config` of the four entries builds, with no load.
> 3. A unit test in the existing test style, replacing the bundle 35 one, on a local temp folder with `snapshot_date=` subfolders:
>    - all folders stacked;
>    - an exact snapshot;
>    - a missing snapshot → the latest before it;
>    - `save` raises;
>    - the folder is unchanged afterwards.
>
>    It passes. black, ruff and pylint are clean.
> 4. In `tmp_validation/grr_combination_workbook/grr_workbook_snippet.py`, UC1 comes from `catalog.load("crx_uc1_full_export")` (every month, with `snapshot_date`). The snippet keeps `MONTH_END` and picks that month itself, else the latest before it, as `uc1_rows` already does. The inventory step no longer builds path-based temp entries for this table. Commit the snippet in its temp folder.
