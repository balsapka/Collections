**Step 4.** Ask Sonnet the following in one go, and fix what it finds before committing:

> **Goal.** Bundle 35 switches four UC1 catalog entries to the UC1 team's archive (latest run folder) through a new read-only dataset, `enbd_collections.datasets.latest_folder_dataset.LatestFolderDataset`. Read its docstring.
>
> **Hard rules:** the dataset must never write. Don't add any save, overwrite, `noop` write or delete. Change nothing else.
>
> **Deliverables in your reply:**
> 1. Every top-level key the apply added or removed in `conf/base/catalog/*.yml`, compared with the last commit. Expected: none added, none removed; only the four entries' `type` / `filepath` changed. Put back anything else that changed.
> 2. `src/enbd_collections/datasets/__init__.py` exists, and `python -c "import enbd_collections.datasets.latest_folder_dataset"` imports. A `DataCatalog.from_config` of the four entries builds without error, with no load.
> 3. No catalog entry of the four is an output of any registered pipeline (search the node outputs).
> 4. A unit test in the existing test style, on a local temp folder: the latest non-empty folder is read, `save` raises, and the folder is unchanged afterwards. It passes. black, ruff and pylint are clean on the touched files.
