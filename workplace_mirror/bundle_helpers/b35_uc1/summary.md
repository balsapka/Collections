**What this bundle does.** UC1's customer table, posteriors and time-weighted aggregation are read from the UC1 team's own archive, latest run folder, instead of the shared copy. The UC1 team stopped copying to the shared folder: its last update is 2026-11-26. **Read only: nothing in this bundle can write to those folders.** Apply on top of bundle 34 and its cleanup.

- **New dataset** `enbd_collections.datasets.latest_folder_dataset.LatestFolderDataset`:
  - It lists the subfolders of `filepath`, skips hidden (`_`, `.`) and empty ones, and loads the one whose name sorts last.
  - It warns when another folder was modified later, so a naming that doesn't sort by time shows in the log.
  - `subfolder:` pins one folder.
  - It logs the folder it reads.
  - **`save` raises. Loading only lists and reads**: there is no write of any kind, not even Spark's `noop` sink.
- **Catalog:** four entries now point at `hdfs://cdpprod/ai_data/sandpit_aacoe/ai_adv/risk_collections/risk_collections/dev/UC1/file_store/current/outputs/timelines/archive/<table>`:

  | Catalog file | Entry | Table |
  |---|---|---|
  | `catalog_crx.yml` | `crx_uc1_customer_signal_export` | `customer_signal_export` (used by the UC1 stated pipeline) |
  | `catalog_tmp_uc1_full.yml` | `crx_uc1_full_export` | `customer_signal_export` |
  | `catalog_tmp_uc1_full.yml` | `crx_uc1_full_posteriors` | `signal_level_posteriors` |
  | `catalog_tmp_uc1_full.yml` | `crx_uc1_full_time_weighted` | `time_weighted_signal_aggregation` |

  The other UC1 entries (metadata, evidence, conflicts, simple aggregation) are unchanged.
- No pipeline or node changes.

Tested in the mirror: spec test `checks/latest_folder_spec.py` (local Spark, 7 cases): the latest non-empty folder by name, an empty newer folder skipped, a hidden folder skipped, the pinned folder, a pinned empty folder refused, save refused, the folder unchanged after load and save, a missing root. black, ruff and pylint are clean.
