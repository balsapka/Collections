# Sonnet prompt: GRR combination workbook, simplified redo

Paste everything below the line into the workplace UAT Sonnet.

---

## This round (GRR liked v2; apply only these changes, everything else stays)

1. Sheet names: `Persona counts` → `UC2`, `UC1 counts` → `UC1`.
**Wait for bundle 34 (A2 fix) to be applied and the persona e2e rerun before building this round.**

2. Deceased: Reachability is empty (not `Not applicable`); Deceased appears under Location only, in every sheet.
3. UC1 tied values stay as UC1 gives them (`estimated_value` = `a|b`, shown `Lost employment / Has employment`):
   it is UC1's own estimate (two levels scored equal). In `Positive or not` a tie is `Positive` only if every tied
   level is positive.
4. Overview cells at the top of `All combinations`, `Key signals`, `Positive or not` and `Accounts`, next to
   `Accounts shown`: `Combinations shown` (visible rows; on Accounts: distinct visible combinations),
   `Segments shown`, `UC2 combinations shown`, `UC1 combinations shown` (UC1 = that sheet's UC1 columns). All
   recalculate with the filters: count distinct values among visible rows (a hidden helper column
   `SUBTOTAL(103, …)` per row works). If a formula makes a sheet slow to filter, say which and use the fastest
   option that still follows the filters.

## Goal

Rework the GRR combination workbook you built in `tmp_validation/grr_combination_workbook/`. GRR found it
unreadable: too many sheets, too much text, code names. Keep the same data and joins (persona states at
`MONTH_END`, UC1 `customer_signal_export` at the same `snapshot_date`, join on `cif_id`, `MONTH_END` one line at
the top, default `2026-08-31`). Change only what the workbook shows. **Readable and concise is the bar:** a GRR manager opens any sheet and
understands it in seconds, with no explanation. Less is better: if in doubt, leave it out. Before handing it back,
open each sheet and cut anything that is not a header, a value, a count or a share.

## Rules for every sheet

- **Axis order and names:** Deterioration, Location, Reachability, Credibility, Ability. Never show A1-A4.
- **Locatability is two columns:** Location (Skip, In country, Unknown, Deceased) and Reachability
  (Reachable, Non-reachable, Unknown; empty for Deceased). Split the `<location>__<reach>` cell.
- **Plain labels, no code names:** Credibility `Low / Moderate / High` (not `payment_credibility_low`);
  Ability `Low / Moderate / High / Unknown`; Deterioration in words (`Straight roller, seasoned`, `Early payment
  default`, `Stabilised`, ...). UC1 values the same way (`With delay`, `Has employment`); `NA` → `Not detected`;
  tied values `a|b` → `Lost employment / Has employment`; confidence `High / Medium / Low`. Column headers in words
  (`Payment intent`, `Payment intent confidence`), no underscores.
- **Value order:** Deterioration by family (curing now, cure history, stopped suddenly, never paid, unknown);
  Location, Reachability, Credibility, Ability as listed above; UC1 levels as in the UC1 guide, Not detected last.
- **Format:** shares as `0.0%`, counts with thousands separators, bold header row, frozen header, filters on,
  columns sized to content. No notes, definitions, policy text or theoretical counts anywhere.
- Signals with no value in the data (the three `repayment_specifics` slots are all N/A now) are left out.
- Confidence is shown, never used to filter.

## Sheets (seven, in this order)

**How the dynamic shares work (sheets 4-7).** Each data sheet is one Excel table with filters on. Above it, two
cells: `Accounts shown` = `SUBTOTAL(109, <accounts column>)` (sheet 7: `SUBTOTAL(103, <account id column>)`) and
`Share of all accounts` = that / the total. In sheets 4-6 the last column `Share of shown` =
`<row accounts> / SUBTOTAL(109, <accounts column>)`. When GRR filters any columns, both cells and `Share of shown`
recalculate, so they see the relative shares of exactly the combinations they kept. Use plain A1 ranges in the
formulas (no structured references). GRR can also insert their own PivotTable on any of these tables.

1. **Values** — one column per dimension, its values listed down, nothing else: Deterioration, Location,
   Reachability, Credibility, Ability, then Delinquency reason, Payment intent, Payment capacity, then the other
   UC1 signals. Header fill for the three key UC1 signals.
2. **UC2** — one small table per axis (value, accounts, share), in axis order.
3. **UC1** — one line on coverage (accounts with a UC1 record, share of all). Then one small table per
   signal (value, accounts, share of all accounts, share of accounts with UC1), key signals first and highlighted.
4. **All combinations** — no account rows: one row per distinct full combination of the five persona columns +
   every UC1 signal value (no confidence), with `Accounts`, `Share of all accounts`, `Share of shown`. Largest first.
   Columns: Segment, the five persona columns, then the UC1 signals (key signals first).
5. **Key signals** (reduction 1) — the same, with UC1 cut to the three key signals at their full values
   (Delinquency reason, Payment intent, Payment capacity; `Not detected`, `No UC1 record`); other signals dropped.
   One row per persona combination × key-signal combination.
6. **Positive or not** (reduction 2) — UC1 cut to three columns, each `Positive` / `Not positive` / `No UC1
   record`: Delinquency reason (has employment), Payment intent (payback full, partial, with delay), Payment capacity
   (full, partial). Not detected and negative values are both `Not positive`. One row per persona combination ×
   these three columns.
7. **Accounts** — the full data, one row per account: account id, CIF, Segment, the five persona columns, then per
   UC1 signal its value and its confidence (key signals first). For GRR's own filters and combinations.

`Segment` = the G3 group in words, e.g. `Stopped suddenly · Non-reachable · Neither credible nor able`, so GRR can
filter on the broader groups too. Drop the old Dimensions text, Reduction data and Reduction view sheets.

## Deliverables

- Script updated and committed in `tmp_validation/grr_combination_workbook/`; workbook for cc_60_180 first
  (outside git), then the other three model_ids.
- Paste back: the seven sheet names with their column headers, and the row count of each table. No account data.
