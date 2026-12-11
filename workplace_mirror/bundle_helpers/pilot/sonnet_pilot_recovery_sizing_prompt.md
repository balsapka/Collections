# Sonnet prompt: pilot sizing on monthly recovery (cards and loans 61-180)

Paste everything below the line into the workplace UAT Sonnet.

---

## Goal

We are sizing the persona pilot: each month a random share of customers (CIF) in 61-180 DPD is **held back** on
today's DPD-based allocation; the rest get GRR's segment allocation (S1-S8, `grr_strategy_outcomes.assign`). The
target is an **overall** (pooled) lift, not one inside every segment. GRR will judge the pilot on **monthly recovery:
the recovery ratio and the amounts collected**. We already know % paid needs a small holdback (+3 points ≈ 1,250
held back). Money is skewed (most accounts pay 0, a few pay a lot), so we need its real spread from PROD before we can
say how big the holdback must be. Write one reusable snippet, run it in PROD for `cc_60_180` and `rl_60_180`, then
summarise.

## Decisions already made (do not change)

- Population: account-months in the persona obs base at month ends **2026-07-31 and 2026-08-31** (the two cohorts),
  61-180 DPD, not deceased (S1 out). Payments are available to 2026-11-30, so each cohort has 3 full months after it.
- Segments and colour group from the existing `tmp_validation/grr_strategy_outcomes` assignment (reuse it, don't
  rewrite it). Colour group = Green/Yellow (S2, S3) · Orange (S4-S6) · Red (S7, S8).
- Recovery for account a, cohort month M: money collected on the account in calendar month M+k, k = 1, 2, 3. Use the
  same payment source the `% paid` outcome in `grr_strategy_outcomes` uses, so the two agree.
- Outstanding = the account's total outstanding at month end M (state which column you used, and whether it is
  principal only or total).
- Recovery ratio, two forms: per account = collected / outstanding (capped at 1, outstanding ≤ 0 left out and
  counted); portfolio = sum collected / sum outstanding (ratio of sums, GRR's likely headline).
- Randomisation unit is the CIF. Report the CIF-level view next to the account view: on cards most CIFs hold one
  account in scope, on loans check.
- Gross amounts only. If a waiver / discount / concession source is already in the catalog, report the share of
  accounts with one in M+1..M+3 and its total, nothing more; if not, say so in one line.

## Hard rules

- Kedro catalog loads only (`catalog.load(...)`), `model_id` from `catalog.load("params:model_id")`, never an
  argument, put it in the results filename. Switch model_id via `globals_dev.yml`.
- No `spark.read`, no paths, no pipeline or catalog changes, no writes to real outputs.
- Aggregates only in the results file; suppress any cell with fewer than 10 accounts (`<10`).
- Code in a new tracked folder `tmp_validation/pilot_recovery_sizing/`; results in
  `tmp_validation/pilot_recovery_sizing/results_<model_id>.md`, committed.

## What to compute (per model_id; overall, by colour group, by segment S2-S8, by DPD band 61-90 / 91-120 / 121-150 / 151-180)

1. **Counts:** accounts, CIFs, accounts per CIF (mean, share of CIFs with 2+), sum outstanding at M.
2. **Monthly amount collected per account** (each of M+1, M+2, M+3, and the 3-month sum): mean, SD, share with 0,
   p50, p75, p90, p95, p99, max; mean and SD with amounts capped at the overall p99; share of total collected coming
   from the top 1% and top 5% of accounts.
3. **Recovery ratio:** per-account ratio (mean, SD, share 0, p50, p90, p99) and the portfolio ratio of sums, monthly
   and 3-month.
4. **CIF level:** the same mean / SD / share 0 for the 3-month amount and ratio summed to CIF.
5. **Month-to-month correlation** of an account's amounts across M+1..M+3 (Pearson on capped amounts), overall only.
6. **% paid** (the existing meaningful-payment flag, 3 months) as the cross-check, overall and by colour group.
7. **Sizing table** (overall pool only, CIF level, both cohorts pooled, 80% power, 5% two-sided): number held back,
   total randomised and months of enrolment (using the monthly CIF count you measured) to detect:
   - a relative lift of +5%, +10%, +15%, +20% in (a) the portfolio recovery ratio (delta-method variance of a ratio
     of sums), (b) the capped mean 3-month amount;
   - +3 and +5 points in % paid;
   each at holdback 10%, 20%, 30%. Show the formula you used once.

## Deliverables

1. The snippet and both results files, committed and pushed.
2. A short summary I paste back, per model_id: base levels (mean 3-month amount, portfolio ratio, % paid, share 0),
   how skewed the money is (top 1% / 5% share, capped vs uncapped mean), the sizing table, and one line on which
   money measure needs the smaller holdback. Flag anything odd (negative payments, outstanding ≤ 0, ratio > 1 before
   the cap) with counts.
