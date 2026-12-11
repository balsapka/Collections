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
3. **Strata:** segment at assignment (S2-S8) × DPD band (61-90, 91-120, 121-150, 151-180) × **action changes** (yes /
   no: whether the segment action differs from what BAU would do with this customer this month; both rules are known
   before the draw). At most 56 strata. Everything else is checked for balance (step 6), not stratified on.
4. **Draw:** in each stratum, sort customers by `hash(cif_id + salt)` and put the first 20% (rounded) in the holdback.
   The salt is fixed once, stored with the pilot files and not shared with collectors. The draw is reproducible and
   auditable, and gives exactly 20% in every stratum.
   *Why only these:* see section 11. When loans join, product (card / loan) becomes a further stratum.
5. **Share:** 20% held back, 80% shared (to be confirmed with GRR).
6. **Balance check at launch** (and for each monthly intake): compare the arms on DPD band, balance, payments in the
   6 months before entry, A1-A4 states, reachability, collection group before assignment, product holdings, tenure,
   nationality (analysis only, never allocation; Compliance to confirm). Flag any standardised difference above 0.1.
   A failed check is reported, not redrawn.
7. **Monthly file:** one row per CIF / account: assignment month, segment, stratum, arm, intended action. This is what
   DCORE / the strategy team receives.

## 4. Measures (fixed before launch)

- **Main population:** customers whose action changes (stratum flag, fixed before the draw). Where the segment
  action equals BAU the true effect is zero by construction; those customers only add noise. The effect on everyone
  randomised (= main effect × share that changes) is reported next to it as the book-level result.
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

Figures are for everyone randomised; the main population (action changes) is smaller but carries the full effect, so the net is better whenever fewer than about half the customers keep today's action. Regression adjustment (step 6 covariates) usually narrows these by 10-30%. GRR's target of 3-5 points overall on % paid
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
6. Today's DPD-based allocation rule (from DCORE operations), needed to flag whose action changes.

## 10. What gives the pilot the best chance to show a real effect

In order of impact; none of these bends the result, they stop a real effect from being lost.

1. **Measure where the action changes** (section 4). If half the customers get the same action as today, an
   everyone-in analysis halves the effect and needs four times the sample. First PROD count needed: share of
   customers per segment and DPD band whose action changes (needs today's DPD allocation rule from DCORE operations).
2. **Make sure the allocation is actually delivered** (section 7). The most common cause of "no effect" in a
   collections pilot is that the new allocation was only partly applied. Check delivery weekly in the first month,
   name an operations owner, and fix gaps before the first intake closes.
3. **Watch collector capacity.** Moving shared customers to an agency frees in-house collectors, who then have more
   time for held-back customers. That makes BAU look better than it is. Report attempts per customer by arm each
   month; if held-back customers get clearly more attention than before the pilot, raise it with GRR.
4. **A stable main measure:** capped amount (or % paid), not the uncapped ratio, which a few settlements can swing.
5. **Adjust for what we know at entry** (payments in the 6 months before, balance, DPD): narrows the result by
   10-30% at no cost.
6. **Fix the plan before launch:** one main measure, one main population, the cap, the duration, the three action-group
   comparisons. A plan written in advance is what makes a positive result believable to GRR; results chosen after
   the fact would be dismissed.
7. **Enough time:** three monthly intakes, each read after 3 months.

## 11. Answers to the team's concerns about random sampling

This is not simple random sampling: it is stratified randomisation by customer.

| Concern | Answer |
|---|---|
| Selecting on the intervention alone is risky | We do not compare customers who got a treatment with those who did not (that would be confounded, and is the weakness of every backtest under today's allocation). We decide the treatment by a random draw, which cuts every link between customer features and the arm, measured or not. |
| Base rates are very uneven across groups | Handled by the strata: every segment × DPD band gets exactly 20% held back, so both arms have the same mix by construction. Uneven base rates matter for power, which section 5 sizes per group. |
| Collection group is a confounder | Before assignment: balanced by the draw, checked and adjusted for. After assignment it is part of the treatment (the framework moves customers between in-house and agency); adjusting for it would remove the effect we want to measure. |
| UC1 signal rates are confounders | A confounder must drive both the arm and the outcome. UC1 does not decide the arm (the draw does), so it cannot confound. It may change the size of the effect: recent reading yes / no is a planned subgroup, reported, not a stratum (about 7% of customers have one). |
| Recency changes the effect size | Agreed: that is an effect modifier, not a confounder. Same planned subgroup as above; read as directional given its size. |
| KYC / nationality matter for collection | Balance check and adjustment covariate. Never a stratum or an allocation rule (conduct and fairness; Compliance to confirm). |
| Sample per persona (one draw per persona) | That is what stratifying does: the draw is done inside each segment and DPD band. Twenty personas × DPD bands would leave most cells with a handful of customers a month. The segment is the level GRR acts on. |
| Add more dimensions (last transcript date, signal confidence, CASA, holdings, tenure) | All go into the balance check and the analysis adjustment. Stratifying adds precision only in proportion to how much a feature explains beyond segment and DPD (typically 1-2% for these), while each one multiplies the strata (28 → 168 with UC1 recency and three tenure bands). Adjustment gets the same precision without splitting. UC1 and bureau fields are missing for most customers, so they cannot define strata. UC1 confidence is never used to split or filter. |
| Chance imbalance could still happen | Overall it is negligible: with ~3,600 vs ~14,500 customers, a standardised difference above 0.1 on any feature is more than 5 standard errors away. In the smallest segments it is not (S5 at launch: ~130 vs ~520, about a 1 in 3 chance per feature), which is why segment results are figures, adjusted, and not tests. |
| "No significant effect because the pilot was built wrong" | The shared worry. Section 10 lists what guards against it; the biggest are measuring where the action changes and checking delivery, not more strata. |
