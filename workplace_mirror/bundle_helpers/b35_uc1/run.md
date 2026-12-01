**Step 7.** In PROD after the pull. Read only; nothing is rebuilt.

1. List the run folders the dataset chooses from (paste the output):

```bash
for t in customer_signal_export signal_level_posteriors time_weighted_signal_aggregation; do hdfs dfs -ls hdfs://cdpprod/ai_data/sandpit_aacoe/ai_adv/risk_collections/risk_collections/dev/UC1/file_store/current/outputs/timelines/archive/$t; done
```

2. Load each entry once and print the folder read, the row count and the `snapshot_date` range (paste the output):

```bash
python -c "
import logging; logging.basicConfig(level=logging.INFO)
from pathlib import Path
from pyspark.sql import functions as F
from kedro.framework.startup import bootstrap_project
from kedro.framework.session import KedroSession
bootstrap_project(Path.cwd())
with KedroSession.create(env='dev') as s:
    cat = s.load_context().catalog
    for name in ['crx_uc1_customer_signal_export', 'crx_uc1_full_export', 'crx_uc1_full_posteriors', 'crx_uc1_full_time_weighted']:
        df = cat.load(name)
        rng = df.agg(F.min('snapshot_date'), F.max('snapshot_date')).first() if 'snapshot_date' in df.columns else None
        print(name, df.count(), rng)
"
```

Expected: each entry logs `... reading <latest run folder>`, with no `modified last` warning. If that warning shows, paste it: the folder names may not sort by time, and the entry can be pinned with `subfolder:`.
