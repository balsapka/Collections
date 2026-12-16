# Pilot: answers to Sam's and Kris's points (16 Dec 2026)

Sam's email and note "Pilot selection - considerations" (4 points + detail) and Kris's Teams reply. Each answer says
what the design does now. The spec is `pilot_design.md` (+ `.pdf`).

## Ready-to-send reply (Teams / email)

> Hi Sam, Kris, thanks, these line up well with the design. Short version:
>
> 1. **Customer level:** the draw is per customer (CIF); all of a customer's accounts are in the same group and each
>    customer counts once in the uncertainty. The main figure stays principal-weighted per product; we show the
>    customer-level (worst account) result beside it, and the number of delinquent accounts is in the balance check.
> 2. **Evidence:** the pilot takes every eligible customer, not a sample, so evidence shares match the rollout by
>    construction. Persona and UC1 are computed for everyone before the draw with the same rules; the group is never an
>    input. "UC1 reading on file" is in the balance check and the adjustment, and we track UC1 volume by group monthly.
> 3. **Recommended action for everyone:** that is the persona, computed for control too and hidden from collectors.
>    The draw is done within persona cells, and (Kris's point) request and dispute customers get their own cells, so
>    every recommended action has 20 % held back. Team change versus today (persona team against the DCORE team at the draw) is in the balance
>    check and is read as a subgroup.
> 4. **Exclusions:** before the draw we leave out deceased, loans in legal and customers on a running restructure or
>    settlement plan. Customers whose new action happens to match today's stay in (Kris's point): that is what the
>    rollout will look like, and for offers "same as today" cannot be known in advance.
>
> One more change: the balance check no longer rests only on what predicts payment today. Anything the strategy uses
> to choose the action (request, dispute, location, reachability, team change) is balanced too, because the new
> handling can make it matter even if it doesn't today; the ~100 other features go in a launch balance table.
>
> Also agreed: no blocking on agent; group fixed at the draw. Two changes from the review: each customer is read at the
> first month end after their own draw (the multi-month frame compared survivors), and money collected is a guard next
> to the resolution rate. Spec attached.

## Point by point

| # | Point | Answer | In the spec |
|---|---|---|---|
| S1 | Measure per customer (worst account); block on number of delinquent accounts | Unit of the draw is already the customer. Main measure stays principal-weighted per product (what GRR manages); the customer-level worst-account rate is shown beside it. Cards 61-180: 2.9 % of customers have 2+ accounts, so they agree closely; it matters more once loans join. Number of accounts (1 / 2+) added to the balance check, not the cells. | Measures, balance check |
| S2 | Balance on evidence tier 0-3; same extraction rule and budget for all; check evidence volume monthly | The pilot enrols the whole eligible population, so tier shares match the rollout without matching. The yield persona does not use UC1; UC1 enters through the request / dispute flags. "UC1 reading on file" goes into the balance check and the adjustment; the finer tiers would only split it further. Same rules: yes, persona and UC1 run for everyone before the draw. Monthly UC1 volume by group: added to the checks. Thinning evidence mid-pilot is also what the rollout would face; the volume check makes it visible. | Balance check, monthly checks |
| S3 | Compute the recommended action for everyone (control hidden) and block on it; changed share sets the size | Done by design: the persona is the recommended action and the draw is within persona cells; request / dispute get their own cells. The pilot takes everyone, so the changed share does not set how many to enrol; it sets the uplift to expect. Today's team is known at the draw (DCORE), so team change is in the balance check and read as a subgroup. Offers have no "today's action" to compare with. | Draw, readout |
| S4 | Exclude customers whose action can't change, before the draw | Agreed for deceased, loans in legal and running restructure / settlement plans. Not for customers whose new action equals today's: keeping them gives the uplift GRR would see after rollout. | Population |
| S-d | Don't block on agent | Agreed. Only the collector group at the draw is in the balance check. | Balance check |
| S-d | Fix each customer's group at the draw | Done (register by CIF). | Draw |
| K-note | Yield personas have their own actions; request and dispute have special handling; split request / dispute evenly | Adopted: cells = product x persona x handling (standard / request / dispute) x DPD band. | Draw |
| K1 | CIF level likely, business call; cards first | Both reported. Agreed that with cards alone the two nearly coincide. | Measures |
| K4 | No SOP for today's action; same-action customers stay | Agreed. Today's team comes from DCORE at the draw, so no SOP is needed for the team share. | Population, readout |

## Not taken

- Evidence tiers 0-3 as cells or matched shares: the population is not sampled, and more cells add nothing a random
  draw does not already give; one balance item covers it.
- Oversampling a small tier: there is no sample to oversample.
