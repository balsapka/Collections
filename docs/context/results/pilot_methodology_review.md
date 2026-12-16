# Review: persona pilot methodology (GRR draft, 16 Dec 2026)

Internal review of `pilot_methodology_grr.pdf` (6 pages, cards and loans 61-180), written for the team. The
shareable spec that folds these fixes in is `pilot_design.md` (+ `.pdf`). Team points are answered in the spec's Appendix B.

**Kept in the spec (user 2026-12-16: one doc for GRR + team, method in appendices):** H1, H2 (money check, gross capped), H3, H4, M5, M6 (delivery only), M7, L9, and from H5 team change in the balance check plus the ~100-feature launch table (no re-draw). **Dropped as our own options:** group-wise adjustment, number of accounts / UC1 reading as balance items, workload and UC1-volume monitoring, customer-level and account-weighted reads, loans six intakes, CUPAC.

## What holds

- Customer (CIF) as the unit, all accounts in one group, group kept for the whole pilot, cross-product carry-over.
- Hash draw (SHA-256 of CIF + code word) inside cells, fair rounding, register by CIF: reproducible and auditable.
- Re-draw on a failed balance check with a pre-agreed code-word list, code word recorded.
- Intention to treat, adjustment for pre-pilot history (CUPED) with the simple difference shown beside it.
- The no-effect (A/A) validation: 200 splits, false alarms 3.0-4.5 %, ranges match the spread. Strong evidence the
  launch-month read and its 95 % range are sound.
- Honest power table: loans read overall only, persona results as estimates, not pass / fail.
- Cells used only for the draw, never read alone.

## Findings (most serious first)

**H1. The multi-month read compares survivors.** After the first month, who is still at 61-180 depends on the group
(a test customer who cures leaves the frame; one who rolls past 180 leaves too). A month-2 or month-3 comparison of the
customers still in the frame is no longer a randomised comparison. The same applies to the adjustment if "resolved last
month" and "paid in month T" are taken at each month for carried-over customers: for them these are outcomes of the
strategy, and adjusting on them removes part of the effect. The A/A test cannot show this bias (with no strategy
difference, nobody leaves differently). Fix: read every customer once, at the first month end after their own draw,
pooled over the intakes; take all adjustment variables at the draw; a second read follows the launch group to three
months after the draw, counting everyone, including those who left 61-180.

**H2. "Resolved" can rise while money falls.** Same-or-better bucket counts restructures, settlements and waivers that
lower the overdue amount as resolved, and the remediation side of the strategy differs by persona. Without a money
guard the test group could look better while collecting less. Fix: define exits (closed after full payment or
settlement = resolved; written off, legal, worse bucket = not resolved), show the share resolved through a
restructure or settlement by group, and make money collected per customer (capped at AED 9,000) a guard that must not
fall.

**H3. The 0.1 balance limit fails most fair loan intakes.** From month 2 only new entrants are drawn: ~900 loans
customers (720 / 180). The chance gap of one comparison then has a standard error of ~0.083, so 0.1 is only 1.2
standard errors; with ~20 level comparisons a fair draw passes well under 10 % of the time. Cards intakes (~4,500,
standard error ~0.037) are fine. Fix: limit per comparison = the larger of 0.1 and 2.6 standard errors of the gap
(a fair draw passes ~4 in 5), validated in the A/A rerun.

**H4. Request / dispute handling contradicts the strategy.** The draft says "same handling in both groups"; Kris
reports that GRR gives request and dispute customers their own handling within each persona. If that handling is part
of the strategy it can only apply to the test group, and then these customers need their own cells so both groups hold
the same share. Fix: cells = product x persona x handling (standard / request / dispute) x DPD band.

**H5. The balance characteristics were chosen on today's outcomes only.** Request, dispute and the ~100 design-study features were left out because they do not separate resolution under today's handling. Under the strategy they can: request and dispute get their own handling, location / reachability / team change decide in-house or agency. A chance gap on a characteristic the strategy acts on biases the uplift even if it predicts nothing today. Fix: gate the draw on what predicts resolution today and on what decides the action (cells for persona, handling, band; check for the axes, team change vs today, plus the current set); show the ~100 others in a launch balance table without re-draw; fit the adjustment separately per group (group x covariate), so it stays unbiased when the effect differs by customer.

**M5. Subgroup reads must use the draw-time labels.** Persona and DPD band move with the strategy (credibility moves
with promises kept, bands with payments). Persona and band results must use the labels at the draw.

**M6. No delivery check.** The monthly confirmations cover the split (20 %, no switches, balance), not whether the
test group got the persona allocation and the control group today's. A null result cannot be read without it. Fix:
monthly share of each group placed as intended (team and agency), from DCORE.

**M7. Monthly readouts invite an early call.** Three monthly looks, each labelled "uplift" when the range clears zero,
raise the chance of a false signal (either direction) at some look from 5 % to about 11 %, more with persona and band
rows, if any look is acted on. Fix: monthly reads are for
tracking; the decision is taken at the planned read.

**M8. Principal weighting costs loans most of their power.** Unweighted, the loans launch read would detect ~4.9 pp
before adjustment; principal-weighted it is 7.9 pp (about 2.6 times the customers). Cards lose about 2x. Kept as is
(principal is what GRR manages), but loans results should be framed as direction at three intakes; six intakes give
~4.6 pp.

**L9. Running restructure / settlement plans are not addressed.** Their handling cannot change, so they only water
down the comparison. Fix: leave them out before the draw (as for deceased and legal), counted in the readout.

**L10. Collectors and agencies work both groups.** If the strategy moves many accounts in-house, the same collectors
carry the control accounts, so workload changes reach the control group. Fix: track accounts per collector and per
agency by group each month; say so in the limits.

**L11. Small items.** Cards 61-90 is 5,616 customers in the appendix (~5,600), the power table says ~5,700. Loans
customers drawn through their card are not drawn within loans cells: run the loans balance check over the whole loans
frame, card-drawn customers included. Define "resolved" on the first page for business readers (it means "did not roll
to a worse bucket", not cured).

## To confirm in the workplace code

How the 3-month column and the adjustment were built (frame or cohort; covariates per month or at the draw), how exits
are coded at T+1, request / dispute definitions and shares, a running-plan flag, waiver / discount data with dates,
first-code-word pass rates for monthly intakes, share whose persona team differs from today's DCORE team. Prompt:
`workplace_mirror/bundle_helpers/pilot/opus_pilot_spec_update_prompt.md`.
