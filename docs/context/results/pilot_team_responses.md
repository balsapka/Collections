# Pilot: answers to Sam's and Kris's points (16 Dec 2026)

Sam's email and note "Pilot selection - considerations" (4 points + detail) and Kris's Teams reply. Each answer says
what the design does now. The spec is `pilot_design.md` (+ `.pdf`), kept simple for GRR sign-off.

## Ready-to-send reply (Teams / email)

> Hi Sam, Kris, thanks, these line up well with the design. Short version:
>
> 1. **Customer level:** the draw is per customer (CIF); all of a customer's accounts are in the same group and each
>    customer counts once. The main figure stays principal-weighted per product; with cards first, only ~3 % of
>    customers have two or more accounts in scope, so the customer-level view barely differs.
> 2. **Evidence:** the pilot takes every eligible customer, not a sample, so evidence shares match the rollout by
>    construction. Persona and UC1 are computed for everyone before the draw with the same rules; the group is never
>    an input. UC1 reading on file is in the adjustment.
> 3. **Recommended action for everyone:** that is the persona, computed for control too and hidden from collectors.
>    The draw is done within persona cells, and (Kris's point) request and dispute customers are drawn separately, so
>    every recommended action has 20 % held back. Team change versus today is in the balance check.
> 4. **Exclusions:** before the draw we leave out deceased, loans in legal and customers on a running restructure or
>    settlement plan. Customers whose new action happens to match today's stay in (Kris's point): that is what the
>    rollout will look like, and for offers "same as today" cannot be known in advance.
>
> Also agreed: no blocking on agent; group fixed at the draw. Two changes from the review: each customer is read at the
> month end after their own draw, and money collected is checked next to the resolution rate. Spec attached.

## Point by point

| # | Point | Answer |
|---|---|---|
| S1 | Measure per customer (worst account); block on number of delinquent accounts | The draw is already per customer. Main measure stays principal-weighted per product. Cards 61-180: 2.9 % of customers have 2+ accounts, so the two views agree closely. |
| S2 | Balance on evidence tier 0-3; same extraction rule for all; check evidence volume | The pilot enrols the whole eligible population, so tier shares match the rollout without matching. The yield persona does not use UC1; UC1 enters through request / dispute, which are drawn separately. Same rules for both groups: yes. |
| S3 | Compute the recommended action for everyone and block on it; changed share sets the size | Done by design: persona and request / dispute are the recommended action and the draw is within them. The pilot takes everyone, so the changed share sets the uplift to expect, not how many to enrol. Team change versus today is in the balance check. |
| S4 | Exclude customers whose action can't change | Agreed for deceased, loans in legal and running plans. Not for customers whose new action equals today's. |
| S-d | Don't block on agent; fix the group at the draw | Agreed; both are in the design. |
| K-note | Request and dispute have special handling; split them evenly | Adopted: drawn separately within each persona. |
| K1 | CIF level likely, business call; cards first | Agreed. |
| K4 | No SOP for today's action; same-action customers stay | Agreed. Today's team comes from DCORE at the draw. |
