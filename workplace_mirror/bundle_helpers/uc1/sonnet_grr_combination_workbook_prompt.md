# Sonnet prompt: GRR combination workbook, simplified redo

Paste everything below the line into the workplace UAT Sonnet.

---

## This round: stakeholder design (content stays; apply these, then run all four model_ids at `MONTH_END = "2026-09-30"`)

The content of round 3 is right; the look is not. GRR will open this in a meeting, so every sheet must look
designed and read at a glance. Use `openpyxl` styling throughout (no charts needed; data bars are enough).

**Bug first:** `Share with a positive UC1 reading` is empty on `Waterfall` (rl_60_180, 2026-09-30). Fill it
(any key signal `Positive`, as in `Positive or not`), share of the group's accounts.

**One house style on every sheet**
- Hide gridlines. Font Calibri 11 (body), dark grey text `#262626`.
- Rows 1-2 of every sheet: title (bold 16, navy `#072447`) and one plain subtitle line (11, grey `#595959`) saying
  what the sheet shows: take the sheet's line from the Overview guide. Row 3 empty; the content starts on row 4.
- Every table: header row bold white on navy `#072447`, light banding `#F2F4F7` on every other row, thin borders
  `#D9D9D9`, header height 30 with wrapped text, body rows 18. The same on every table in the file.
- Numbers right-aligned, text left. Counts `#,##0`, shares `0.0%`. Columns sized to content (max 45, wrap beyond).
- Share columns get a light-blue data bar (`#9DC3E6`, solid fill, 0 to 100%), so the size of each row is visible.
- Freeze panes below the header (and right of the persona columns on the combination and Accounts sheets).
- Tab colours: Overview and Waterfall navy, UC2 and UC1 teal `#2E75B6`, the three combination sheets grey
  `#A6A6A6`, Accounts light grey `#D9D9D9`.
- Page setup: landscape, fit to one page wide.

**Overview** (the first thing GRR sees), top to bottom, nothing else:
1. Title: `Retail loans 61-180 · 30 Sep 2026` (product, DPD range, month end); subtitle: `Persona states (UC2) and
   call readings (UC1) per account · UC1 as of 30 Sep 2026`.
2. Four number tiles in one row (merged cells, light fill `#F2F4F7`, big number bold 22 navy, label 10 grey
   under it): Accounts · With a UC1 record (share) · Segments (of possible) · Persona combinations (of possible).
3. `Why a waterfall`: the five story lines, numbered, in one wide wrapped block (merged across the tile width),
   key numbers in bold (rich text). Keep the rule: a line the data does not support is rewritten, never forced.
4. `Key numbers` table (Measure · Count · Share), only: persona + UC1 combinations; persona combinations holding
   half / 80% of accounts; persona combinations with fewer than 10 accounts (share of accounts in them); the same
   for persona + UC1. The tile numbers are not repeated here.
5. `Sheets` table (Sheet · What it shows · Rows): one row per sheet, with the row count of each table (this
   replaces the three `Rows on …` lines). The filter tip as one grey line under it.

**Waterfall**: replace the step table with two parts.
1. A decision tree drawn in cells, one level per column, each node a filled box (merged cell, border) with its
   name, accounts and share, thin connector cells between levels:
   `All accounts` → `Deceased` | `Not deceased` → `Not reachable (non-reachable or unknown)` | `Reachable` →
   (not reachable) `No cure history` | `Cure history`; (reachable) `Neither credible nor able` | `Credible or able`.
   The five end groups get one colour each, reused in the table below.
2. One table, one row per end group, in tree order: Group (cell in its colour) · Path (`Not deceased → not
   reachable → no cure history`) · Accounts · Share (data bar) · Cumulative share · Persona combinations ·
   Persona + UC1 combinations · With a UC1 record · Positive UC1 reading. No `go to` rows. The illustration line
   under it in grey.

**Values**: a merged group header above the columns, `Persona (UC2)` over the five persona columns and `Call
readings (UC1)` over the signal columns; the three key signals' headers in teal instead of navy.

**UC2 / UC1**: the small tables laid out in a grid (three per row, one empty column between), each with its axis
or signal name as a bold label above it; on UC1 the coverage as one tile at the top; key signals first, their
labels in teal.

**Combination sheets and Accounts**: the house style; the persona columns header in navy, the UC1 columns header
in teal, so the two blocks are visible; `Share of shown` keeps its formula and gets the data bar too.

When done, open every sheet and check: nothing overlaps, no `####`, no default-styled table, no stray helper
column visible, every sheet starts with its title.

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
- **Format:** the house style above. Besides each sheet's title and subtitle, no notes, definitions, policy
  text or theoretical counts anywhere except `Overview`.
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

- Script updated and committed in `tmp_validation/grr_combination_workbook/`; workbook for each of the four
  model_ids at `MONTH_END = "2026-09-30"` (outside git).
- Paste back: the nine sheet names with their row counts, the `Overview` text in full and the `Waterfall` table
  for each model_id (aggregates only, no account data). The user will photograph the sheets to check the look.
