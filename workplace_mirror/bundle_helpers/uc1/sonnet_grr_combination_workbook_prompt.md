# Sonnet prompt: GRR combination workbook (UC2 states + UC1 signals)

Paste everything below the line into the workplace UAT Sonnet.

---

## Goal

GRR wants an Excel workbook to judge, in theory and on real counts, which combinations of the four UC2
persona states and the UC1 signals exist, how often, and what strategy they would give each. Build a
reusable script that writes this workbook for one month end and one `model_id`. The UC1 team has just added
data to the shared folders, so take every UC1 number from the current tables; reuse no earlier figure.

## Decisions already made

- **Month end is a parameter**, set once at the top of the script: `MONTH_END = "2026-08-31"`. A rerun for
  July only changes this line. UC1 rows: the `snapshot_date` equal to `MONTH_END`; if there is none, the
  latest one before it, and print which one was used.
- **UC1 source:** `fs_current_customer_signal_export` (HDFS
  `.../05_feat/file_store/current/outputs/timelines/customer_signal_export`), one row per `cif_id` ×
  `signal` × `snapshot_date`: 7 categorical signals + 3 `repayment_specifics` slots. Use `estimated_value`
  and `confidence`. First list everything now in `.../current/outputs/timelines/` (and any new sibling
  folder): what is new, row counts, `snapshot_date` range. If a newer or cleaner per-customer table now
  replaces `customer_signal_export`, use it and say why.
- **UC2 source:** the four persona states per account at `MONTH_END` from the persona outputs (axis
  outputs or the persona master, whichever holds all four), through the catalog. State values = the values
  the code can produce, plus the distinct values found in the data.
- **Join:** UC1 is per customer, UC2 per account: join on `cif_id`. Accounts without UC1 rows stay in, with
  every UC1 field = `no UC1 record`. Several accounts of one customer carry the same UC1 values.
- **Proposed segments (G3 key, about 20-27 groups):** deterioration family × reachability × credible-or-able.
  Credible-or-able = credibility or ability at Moderate or above. Reachable = the locatability cells that
  count as reachable in the A2 code. Use the same family mapping as the earlier tier stability check (G3);
  if it is not in the code, take the families from the A4 engine and list the mapping in sheet 1.
- **Confidence is shown, never used to filter, split or hide values.**
- **Positive class for view b (default, the user may change it; keep it in one dictionary at the top of the
  script and show it in sheet 1):**
  - `payment_capacity`: full, partial = positive; none, not-detected = not positive.
  - `payment_intent`: payback_full, partial, with_delay = positive; no_payment, not-detected = not positive.
  - `delinquency_reason`: has_employment = positive; lost_employment, reduced_employment,
    increased_obligations, not-detected = not positive.
  - Other signals: detected vs not-detected (no positive / negative meaning).
  - Tied values (`a|b`): positive only if every tied level is positive.

## Hard rules

- Catalog loads only (`catalog.load`); `model_id` from `catalog.load("params:model_id")`, in the file name.
  If a UC1 table has no catalog entry, add an explicit temporary one (no dataset factories); the entries in
  `catalog_tmp_uc1_full.yml` may already cover it.
- Code in a tracked temp folder `tmp_validation/grr_combination_workbook/` (script + this prompt's
  decisions in a short README). No changes to pipelines, real catalog entries or the registry.
- The workbook holds account-level rows: write it to a PROD path outside git and never commit it. Commit only
  the script, the README and an aggregates-only results file (counts and shares, no account or CIF ids).
- Python + `openpyxl` (or `xlsxwriter`); Excel tables (`Insert > Table` style) on every data sheet so GRR can
  filter and build their own pivots.

## Workbook: `grr_combinations_<model_id>_<MONTH_END>.xlsx`

1. **Dimensions** — one row per axis or signal value: `block` (UC2 / UC1), `axis_or_signal`, `value`,
   `order` (worse → better where one exists), short plain-English definition, `positive_class` (view b, UC1
   only). Include `not-detected` for every UC1 signal and the confidence levels as their own block. At the top:
   number of values per axis / signal and the number of theoretical combinations (UC2 only; UC2 × the three
   key signals; UC2 × all signals). Add an empty `GRR strategy` column for GRR to fill. Second table: the
   G3 segment list (family, reachability, credible-or-able) with an empty `GRR strategy` column.
2. **Raw data** — one row per account: `account_id`, `cif_id`, product, the four UC2 states, the G3 segment,
   `has_uc1`, then for i = 1..10: `signal_i` (name), `signal_estimated_value_i`, `signal_confidence_i`
   (fixed signal order, same in every row). Last columns: `combination_count` and `combination_share` = how
   many accounts share this exact combination of the 4 UC2 states + the 10 estimated values, and that count
   over all accounts.
3. **UC2 frequencies** — (a) each axis: value, count, share; (b) the full 4-state combinations: count, share,
   cumulative share, sorted by count; (c) G3 segments: count, share.
4. **UC1 summary** — coverage first (accounts / customers with any UC1 row, with at least one detected
   signal). Then per signal × estimated value (incl. tied values and not-detected): count, share of all
   accounts, share of accounts with UC1; same table split by confidence. A sizing line per signal: number of
   values and how many occur. Highlight (fill colour) the three key signals: `delinquency_reason`,
   `payment_intent`, `payment_capacity`. Last table: the combinations of the three key signals, detected
   values only, with count and share.
5. **Reduction view** — UC2 + UC1 combinations at chosen levels of detail:
   - UC2 level: full 4 states · G3 segment · each single axis.
   - UC1 level: (a1) all signals, label = the detected signals with their values (not-detected left out of
     the label) · (a2) the three key signals with all their values, detected only · (b) the positive class of
     capacity, intent and reason · (b+r) view b with `delinquency_reason` at its full values instead of
     positive / not.
   - Build one long table on a helper sheet (`uc2_level`, `uc1_level`, `uc2_group`, `uc1_group`, count,
     share of all accounts, share within the UC2 group) covering every UC2 level × UC1 level pair. On the
     view sheet, two dropdowns (data validation) pick the levels and `FILTER` / `SORT` formulas show the
     matching rows, largest first. If `FILTER` is not available in the bank's Excel, write one static block
     per pair instead and say so.

## Deliverables

1. The script, README and the aggregates-only results file, committed in `tmp_validation/grr_combination_workbook/`.
2. The workbook for each of `cc_60_180`, `rl_60_180`, `cc_180_plus`, `rl_180_plus` at `MONTH_END`
   (switch `model_id` in `globals_dev.yml` between runs), saved outside git; say where.
3. A short summary to paste back: what is new in the UC1 shared folders; which UC1 table and
   `snapshot_date` you used; per model_id the account count, UC1 coverage, number of UC2 combinations
   occurring, number of G3 segments occurring, and the count of distinct full combinations; anything that
   did not match these decisions (state values, family mapping, positive classes) as open questions.
