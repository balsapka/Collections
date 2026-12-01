# Sonnet ask: DCORE result reference, files for bundle 34

Paste the text below the line into the workplace UAT Sonnet.

---

We will fix the `stg_dcore_mst_result` dedup in bundle 34 (your reach-jump finding: it keeps one row per
`szresultcode` by latest `dtupdtimestamp`, so EI's SUC beat ENBD's UNS for RINGING NO RESPONSE). Decided: keep
the ENBD business unit's row per result code. Our mirror does not have the DCORE staging code. Please, without
changing or running anything:

1. Give the path of the node that builds `stg_dcore_mst_result`, its pipeline file, and its catalog entry, and
   print each in full (open them on screen so the user can photograph them).
2. Name the business-unit column in `col_mst_result`, its distinct values with row counts, and any codes that
   have no ENBD row (count, and the 20 largest by event rows in cc_60_180).
3. List every dataset or node that reads `stg_dcore_mst_result` (or the category it carries) downstream.
4. Say whether the collections accounts in our persona bases can be EI accounts at all (business unit on the
   DCORE events or agreements), in one line with counts.
