# Persona pilot: methodology and holdback selection (A/B test)

Draft 2026-12-11, cards 61-180 (loans follow the same design once sized). GRR has not yet confirmed the measure,
the lift or the holdback share; the numbers below are the working proposal. Sizing source:
`workplace_mirror/bundle_helpers/pilot/pilot_recovery_sizing_summary_cc_60_180.md` (PROD, Jul + Aug 2026 cohorts).

## 1. Question

Does allocating 61-180 customers by GRR's segments (S1-S8) recover more than today's DPD-based allocation?

- **Shared (A):** the customer gets the action of their segment (Route, Agency or Agency dedicated).
- **Held back (B):** the customer stays on today's DPD-based allocation (BAU).

One test, overall. Segments are not tested one by one.

## 2. Who is in the pilot

- Every customer (CIF) with at least one card account 61-180 DPD at the month end, covered by a segment.
- Out: deceased (S1, BAU in both arms) and the ~0.3% not covered by any segment.
- About 18,100 customers at launch (the whole book), then about 4,250 new customers a month.

## 3. Holdback selection

1. **Unit:** the customer (CIF). All of a customer's accounts get the same arm (one decision per customer).
2. **When:** once, at the customer's first month in the pilot. The arm is kept for the whole pilot, also if the
   customer leaves 61-180 and comes back. Customers already in 61-180 at launch are assigned in the launch month.
3. **Strata:** segment at assignment (S2-S8) × DPD band (61-90, 91-120, 121-150, 151-180) = 28 strata. Only these two;
   everything else is checked for balance (step 6), not stratified on.
4. **Draw:** in each stratum, sort customers by `hash(cif_id + salt)` and put the first 20% (rounded) in the holdback.
   The salt is fixed once, stored with the pilot files and not shared with collectors. The draw is reproducible and
   auditable, and gives exactly 20% in every stratum.
   *Why only these two:* random assignment already balances every feature on average, measured or not. Strata only
   add precision for features that strongly drive the outcome, and only while each stratum stays large. Segment and
   DPD band are the two strongest drivers (% paid 5-41% across segments, 23% at 61-90 down to 4.5% at 151-180) and the
   lines GRR reads results by. Each extra feature multiplies the strata (28 → 168 with UC1 recency and three tenure
   bands), leaving many with only a handful of customers a month, where the 20% split rounds unevenly and adds
   nothing. The other features give the same precision as adjustment covariates in the analysis (section 6), without
   splitting the sample. UC1 and bureau fields are missing for most customers, nationality must not drive allocation,
   and the collection group after assignment is part of the treatment, so none of these can be strata. When loans
   join, product (card / loan) becomes a third stratum.
5. **Share:** 20% held back, 80% shared (to be confirmed with GRR).
6. **Balance check at launch** (and for each monthly intake): compare the arms on DPD band, balance, payments in the
   6 months before entry, A1-A4 states, reachability, collection group before assignment, product holdings, tenure,
   nationality (analysis only, never allocation; Compliance to confirm). Flag any standardised difference above 0.1.
   A failed check is reported, not redrawn.
7. **Monthly file:** one row per CIF / account: assignment month, segment, stratum, arm, intended action. This is what
   DCORE / the strategy team receives.

## 4. Measures (fixed before launch)

- **Main:** money collected per customer in the 3 months after assignment, each payment capped at 9,000 (the p99 in
  the sizing run; the cap is fixed now and not changed later).
- **Check:** % of customers who paid in the 3 months (the existing meaningful-payment flag).
- **GRR view:** recovery ratio (collected / principal outstanding at assignment), monthly, capped and uncapped.
  Reported every month; the uncapped ratio is shown, not tested (too noisy at this size).
- **By action group (3 comparisons):** Route (S2-S4), Agency (S5, S7), Agency dedicated (S6, S8), on % paid and capped
  amount. For the two agency groups the question is "no worse, at lower cost" (pass if % paid falls by less than a
  margin agreed with GRR, e.g. 1 point), for Route "more".
- Segment-level and persona × UC1 cell results: shown as figures, not tested.

## 5. What it can detect (20% holdback, 80% power, 5% two-sided)

| Measure | At launch (~3,600 held back) | After 3 months of intake (~6,200) |
|---|---:|---:|
| Capped amount, overall | +16% | +12% |
| Recovery ratio uncapped, overall | +25% | +20% |
| % paid, overall (base 15.8%) | +1.9 points | +1.5 points |
| % paid, Route (base 27%) | +3.6 points | +2.8 points |
| % paid, Agency (base 6.7%) | +2.1 points | +1.6 points |
| % paid, Agency dedicated (base 6.5%) | +2.6 points | +2.0 points |

Regression adjustment (step 6 covariates) usually narrows these by 10-30%. GRR's target of 3-5 points overall on % paid
is covered from launch.

## 6. Analysis

- By assigned arm (intention to treat), whatever DCORE actually did.
- Each monthly intake is a cohort with its own 3-month window; cohorts are pooled with a cohort term.
- Regression adjustment on the step 6 covariates; standard errors by customer.
- GRR's monthly recovery view: customer-month outcomes, clustered by customer.

## 7. Running checks

- **Delivery:** each month, the share of shared customers whose DCORE allocation matches their segment action, and of
  held-back customers who stayed on BAU. A null result with low delivery cannot be read as "segments do not work".
- **Spillover:** the same collectors work both arms; log arm per account and report it. This biases toward no effect.
- **Stabilized on running plans:** keep the running agency or restructure plan in both arms (GRR to confirm).

## 8. Timeline

Launch on the December month end (January allocation); intake monthly; first read of the launch cohort once March
payments are in (3 months), main read after 3 monthly intakes. The ~1% random holdout at 180+ is separate and must be
in place from the first deployment.

## 9. To agree with GRR before launch

1. Main measure (capped amount proposed) and the cap; recovery ratio as the reported view.
2. Holdback share (20% proposed) and duration (3 monthly intakes proposed).
3. Allocation only, or allocation plus the framework's offers / discounts.
4. Pass margin for the agency groups ("no worse than").
5. Stabilized accounts on running plans.
