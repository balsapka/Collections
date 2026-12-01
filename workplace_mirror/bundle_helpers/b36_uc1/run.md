**Step 7.** In PROD after the pull. Read only; nothing is rebuilt.

1. List the month folders (paste the output):

```bash
for t in customer_signal_export signal_level_posteriors time_weighted_signal_aggregation; do hdfs dfs -ls hdfs://cdpprod/ai_data/sandpit_aacoe/ai_adv/risk_collections/risk_collections/dev/UC1/file_store/current/outputs/timelines/archive/$t; done
```

2. Load each entry once and print the rows per `snapshot_date` (paste the output):

```bash
python -c "
import logging; logging.basicConfig(level=logging.INFO)
from pathlib import Path
from kedro.framework.startup import bootstrap_project
from kedro.framework.session import KedroSession
bootstrap_project(Path.cwd())
with KedroSession.create(env='dev') as s:
    cat = s.load_context().catalog
    for name in ['crx_uc1_customer_signal_export', 'crx_uc1_full_export', 'crx_uc1_full_posteriors', 'crx_uc1_full_time_weighted']:
        print(name, sorted(cat.load(name).groupBy('snapshot_date').count().collect()))
"
```

3. Run the GRR workbook snippet for cc_60_180 (`MONTH_END = 2026-08-31`).

Expected:
- `crx_uc1_customer_signal_export` reads one snapshot: the persona end date, or the latest before it.
- The three `crx_uc1_full_*` entries read every month folder, 03-31 to 09-30.
- The workbook uses UC1 `snapshot_date` 2026-08-31.

If posteriors or time-weighted have no `snapshot_date=` folders, the load fails with "no non-empty snapshot_date folder". Paste that.
