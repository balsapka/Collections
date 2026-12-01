# Sonnet prompt: GRR combination workbook, simplified redo

Paste everything below the line into the workplace UAT Sonnet.

---

## Goal

Rework the GRR combination workbook you built in `tmp_validation/grr_combination_workbook/`. GRR found it
unreadable: too many sheets, too much text, code names. Keep the same data and joins (persona states at
`MONTH_END`, UC1 `customer_signal_export` at the same `snapshot_date`, join on `cif_id`, `MONTH_END` one line at
the top, default `2026-08-31`). Change only what the workbook shows. Less is better: if in doubt, leave it out.

## Rules for every sheet

- **Axis order and names:** Deterioration, Location, Reachability, Credibility, Ability. Never show A1-A4.
- **Locatability is two columns:** Location (Skip, In country, Unknown, Deceased) and Reachability
  (Reachable, Non-reachable, Unknown; `Not applicable` for Deceased). Split the `<location>__<reach>` cell.
- **Plain labels, no code names:** Credibility `Low / Moderate / High` (not `payment_credibility_low`);
  Ability `Low / Moderate / High / Unknown`; Deterioration in words (`Straight roller, seasoned`, `Early payment
  default`, `Stabilised`, ...). UC1 values the same way (`With delay`, `Has employment`); `NA` → `Not detected`;
  tied values `a|b` → `Partial / With delay`; confidence `High / Medium / Low`. Column headers in words
  (`Payment intent`, `Payment intent confidence`), no underscores.
- **Value order:** Deterioration by family (curing now, cure history, stopped suddenly, never paid, unknown);
  Location, Reachability, Credibility, Ability as listed above; UC1 levels as in the UC1 guide, Not detected last.
- **Format:** shares as `0.0%`, counts with thousands separators, bold header row, frozen header, filters on,
  columns sized to content. No notes, definitions, policy text or theoretical counts anywhere.
- Signals with no value in the data (the three `repayment_specifics` slots are all N/A now) are left out.
- Confidence is shown, never used to filter.

## Sheets (five, in this order)

1. **Values** — one column per dimension, its values listed down, nothing else: Deterioration, Location,
   Reachability, Credibility, Ability, then Delinquency reason, Payment intent, Payment capacity, then the other
   UC1 signals. Header fill for the three key UC1 signals.
2. **Accounts** — one row per account: account id, CIF, the five persona columns, then per UC1 signal its value
   and its confidence (key signals first: reason, intent, capacity). Two summary columns at the end:
   - `UC1 key signals`: the detected key signals in words, e.g. `Reason: Has employment · Intent: With delay`;
     `No UC1 record` / `Nothing detected` otherwise.
   - `UC1 positive`: `Positive` if any of reason has employment, intent payback full / partial / with delay,
     capacity full / partial is detected; else `Not positive`; `No UC1 record` where there is none.
   No `signal_i` name columns, no combination count / share columns.
3. **Persona counts** — one small table per axis (value, accounts, share), side by side or stacked, in axis order.
   Below: the five-column combinations (count, share, cumulative share), largest first.
4. **UC1 counts** — one line on coverage (accounts with a UC1 record, share of all). Then one small table per
   signal (value, accounts, share of all accounts, share of accounts with UC1), key signals first and highlighted.
5. **Persona × UC1** — one crosstab: rows = the five persona columns (one row per combination, largest first),
   columns = `No UC1 record`, `Not positive`, `Positive`, total; cells = accounts. A second copy of the same table
   with columns = `UC1 key signals` values that cover at least 1% of UC1 accounts (rest in `Other`).

Drop the Dimensions text, Reduction data and Reduction view sheets.

## Deliverables

- Script updated and committed in `tmp_validation/grr_combination_workbook/`; workbook for cc_60_180 first
  (outside git), then the other three model_ids.
- Paste back: the five sheet names with their column headers, and the row count of each table. No account data.
