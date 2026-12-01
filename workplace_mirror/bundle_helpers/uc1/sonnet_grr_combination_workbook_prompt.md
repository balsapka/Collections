# Sonnet prompt: GRR combination workbook, simplified redo

Paste everything below the line into the workplace UAT Sonnet.

---

## This round (GRR liked v2; apply only these changes, everything else stays)

A2 was fixed since v2 (bundle 34: reachability is back near the deck, cards 61-180 Reachable ~20% at 08-31, not
40%). Rebuild from the current persona outputs.

1. Sheet names: `Persona counts` → `UC2`, `UC1 counts` → `UC1`.
2. Deceased: Reachability is empty (not `Not applicable`); Deceased appears under Location only, in every sheet.
3. UC1 tied values stay as UC1 gives them (`estimated_value` = `a|b`, shown `Lost employment / Has employment`):
   it is UC1's own estimate (two levels scored equal). In `Positive or not` a tie is `Positive` only if every tied
   level is positive.
4. **No count cells at the top of any data sheet:** drop `Accounts shown` / `Share of all accounts`. Keep the
   `Share of shown` column on the three combination sheets (per-row `SUBTOTAL`, so filters still give relative
   shares). The high-level numbers move to the new `Overview` sheet.
5. **New first sheet `Overview`** (the anchor when GRR opens the file), four short blocks, nothing else:
   - One line: product and DPD range, month end, UC1 readings as of (e.g. `Cards 61-180 · 31 Aug 2026 · UC1
     readings as of 31 Aug 2026`).
   - **Key numbers** (measure, value): accounts; accounts with a UC1 record (count, share); segments occurring
     (of possible); persona combinations occurring (of possible); persona + UC1 combinations occurring; rows on
     `All combinations`, `Key signals`, `Positive or not`; persona combinations holding half / 80% of accounts;
     persona combinations with fewer than 10 accounts (count, share of accounts in them); the same two for persona
     + UC1 combinations.
   - **Sheets**, one line each, exactly:
     - `Waterfall`: how a few states sort the whole book into groups
     - `Values`: every value each dimension can take
     - `UC2`: accounts per value of each persona dimension
     - `UC1`: UC1 coverage and accounts per value of each signal
     - `All combinations`: every persona + UC1 combination that occurs, with its share
     - `Key signals`: the same, with UC1 cut to reason, intent and capacity
     - `Positive or not`: the same, with each key signal as positive or not
     - `Accounts`: one row per account, for your own filters
     - Tip: filter any column on the combination sheets; `Share of shown` recalculates for the rows you keep.
   - **Why a waterfall**, five lines, numbers filled from the data:
     1. `[X] persona combinations and [Y] persona + UC1 combinations occur: too many to set a strategy for each.`
     2. `Half the accounts sit in [k] persona combinations; [m] hold fewer than 10 accounts each ([p]% of
        accounts): too thin to measure.`
     3. `[q]% of accounts have no UC1 record, so most combinations differ only in the persona.`
     4. `Two questions sort the whole book into five groups (Waterfall): can we reach them, then what their
        history or track record shows.`
     5. `The finer combinations matter most inside the reachable groups ([r]% of accounts), where UC1 readings
        are also most common ([s]% against [t]% elsewhere).`
     If a number does not support a line, rewrite that line to say what the data shows; never force it.
6. **New second sheet `Waterfall`**: one table, one row per step outcome, in this order:

   | Step | Question | Answer | Group |
   |---|---|---|---|
   | 1 | Deceased? | Yes | Deceased |
   | 2 | Can we reach them? (Reachability = Reachable) | No (Non-reachable or Unknown) | go to 3 |
   | 3 | Shown they can cure? (Deterioration family curing now or cure history) | No | Not reachable · no cure history |
   | 3 | | Yes | Not reachable · cure history |
   | 2 | | Yes | go to 4 |
   | 4 | Credible or able? (Credibility or Ability Moderate or High) | No | Reachable · neither credible nor able |
   | 4 | | Yes | Reachable · credible or able |

   Columns after Group, on the five group rows: accounts, share, cumulative share, persona combinations in the
   group, persona + UC1 combinations in the group, share with a UC1 record, share with a positive UC1 reading
   (`Positive or not`: any key signal Positive). One line under the table: `The steps and their order are an
   illustration for discussion.` Group names describe customers only: no actions, tiers or treatments.
7. Sheet order: Overview, Waterfall, Values, UC2, UC1, All combinations, Key signals, Positive or not, Accounts.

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
  columns sized to content. No notes, definitions, policy text or theoretical counts anywhere except `Overview`.
- Signals with no value in the data (the three `repayment_specifics` slots are all N/A now) are left out.
- Confidence is shown, never used to filter.

## Data sheets (after Overview and Waterfall)

**Dynamic shares.** Each data sheet is one Excel table with filters on. On the three combination sheets the last
column `Share of shown` = `<row accounts> / SUBTOTAL(109, <accounts column>)`, so when GRR filters any columns it
recalculates for the rows they keep. Plain A1 ranges in formulas (no structured references). GRR can also insert
their own PivotTable on any table.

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
- Paste back: the nine sheet names with their column headers and row counts, the `Overview` sheet's text in full
  and the `Waterfall` table (aggregates only, no account data).
