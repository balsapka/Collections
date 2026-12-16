# Follow-up for the running workplace Opus session (pilot spec update)

For the session started with the earlier version of `opus_pilot_spec_update_prompt.md` (commit `a38e9a5`). Paste
everything below the line into that session; it can arrive at any point, before or after the PROD run.

---

Update to the pilot task: the document goes to GRR for sign-off and must stay simple, only as technical as needed to
trust the result. Carry on with the facts and the PROD run as planned; extra outputs you have already built are fine
as internal information. Change these:

1. **Target document:** replace the appendix of my first message with the shorter one below (about 3 pages: GRR's part
   first, method in one closing section for the data team). Keep the methodology at this length and level of detail.
2. **Money check:** money collected per customer in the 3 months after the draw, capped at AED 9,000, gross (no
   netting of waivers or discounts). Still report what you find on waiver data (F5), but do not use it.
3. **Balance check:** the current 9 characteristics + team change versus today. Number of accounts and UC1 reading on
   file are no longer balance items. The ~100-feature launch table stays out of the document (keep it in the results
   if already built).
4. **Adjustment:** CUPED as before with draw-time covariates; the separate fit per group is dropped.
5. **Subgroups:** persona and, for cards, DPD band only (labels at the draw).
6. **Monthly checks:** 20 % held back, no group changes, balance, delivery. No workload or UC1-volume monitoring.
7. **Not in the document:** loans six intakes, account-weighted or customer-level reads.

The summary you send back stays as asked (F-results, A/A table, detectable-uplift table, text changed to fit facts,
files changed), at most 50 lines.

## Target document (replaces the earlier appendix)

### Persona pilot: test design

*Credit cards and retail loans, 61-180 days past due · Draft for GRR, December 2026 · Figures from July-October 2026*

#### At a glance

| Item | Design |
|:--|:--|
| **Question** | Does working customers by their persona strategy resolve more of the delinquent balance than today's allocation by days-past-due bucket, without collecting less money? |
| **Who** | Every customer with a card (from January) or a loan (from February) at 61-180 days past due at the month end |
| **Two groups** | 80 % worked by the persona strategy, 20 % worked exactly as today, by random draw |
| **Unit** | The customer. All of a customer's cards and loans are in the same group for the whole pilot |
| **Main measure** | Resolution rate, as agreed with GRR: the share of outstanding principal whose account does not move to a worse bucket by the next month end |
| **Check** | Money collected must not fall |
| **What it can show** | Cards: an uplift of about 1.5 points on today's 13.3 %. Loans: about 5.7 points on 20.7 %, so loans show a direction |
| **Timeline** | Cards: first file in January, decision in April. Loans: first file in February, decision in May |

#### 1. Who is in the pilot

- Customers with a card (cards pilot) or a loan (loans pilot) at 61-180 days past due at the month end, with a persona.
- Left out before the draw, because their handling cannot change: deceased customers, loans in legal, and customers on
  a running restructure or settlement plan.

#### 2. How customers are split

- Each customer is drawn once, in their first pilot month: 80 % to the persona strategy, 20 % to today's allocation.
  They keep that group for the whole pilot. New customers entering 61-180 are drawn the same way each month.
- The draw is done within each persona, days-past-due band and, where the strategy handles request and dispute
  customers separately, within those too. Every group of customers therefore has 20 % held back, and both groups have
  the same mix.
- Each draw is checked: the two groups must match on the persona's five parts, recent payments, open promises and
  collector group. If they do not match within a limit set in advance, the draw is redone.
- The draw uses a fixed code word, so it can be audited and repeated. Collectors do not see the group.

#### 3. What we measure

**Main measure: resolution rate** (agreed with GRR). An account is resolved if, at the month end after the customer's draw, its
days-past-due bucket is the same or better, or it was closed by full payment or settlement. Written-off accounts,
accounts moved to legal and accounts in a worse bucket are not resolved. The rate weights each account by its
outstanding principal.

Each customer is counted once, at the month end after their own draw, in the group they were drawn into, whether or
not the strategy was carried out for them. The three monthly intakes are added together.

**Check: money collected.** Money collected per customer in the 3 months after the draw (each customer's total capped
at AED 9,000, so a few large settlements cannot decide it) must not be lower in the persona group. This makes sure a
higher resolution rate does not come from giving more away.

**Also shown:**

- the launch group 3 months after the draw, to see that the gain holds;
- results at the levels agreed with GRR (section 4), as estimates with a range;
- the share of accounts resolved through a restructure or settlement, by group.

#### 4. What the pilot can detect

The pilot can be read overall per product, by persona or by days-past-due band. The finer the level, the fewer
customers in each part and the larger the uplift needed to show. The table gives the smallest uplift each level can
detect with 80 % probability (5 % significance, 20 % held back), to choose the levels with GRR before launch.

| Level | Customers per month | Today's rate | Launch month | As a share of today's rate | Three intakes |
|:--|--:|--:|--:|--:|--:|
| **Cards overall** | 18,300 | 13.3 % | +1.8 pts | 14 % | about +1.5 pts |
| Cards High Yield | 2,800 | 38.7 % | +7.3 pts | 19 % | |
| Cards Medium Yield | 4,500 | 20.3 % | +4.6 pts | 23 % | |
| Cards Low Yield | 6,800 | 4.8 % | +1.9 pts | 40 % | |
| Cards Zero Yield | 4,400 | 4.8 % | +2.3 pts | 48 % | |
| Cards 61-90 | 5,600 | 22.3 % | +4.0 pts | 18 % | |
| Cards 91-180 | 12,700 | 9.5 % | +1.9 pts | 20 % | |
| **Loans overall** | 3,400 | 20.7 % | +7.0 pts | 34 % | about +5.7 pts |
| Loans 61-90 | 1,200 | 31.0 % | +13.5 pts | 44 % | |
| Loans 91-180 | 2,200 | 15.4 % | +7.5 pts | 49 % | |

About 4,500 new card and 900 new loan customers join each month, mostly at 61-90. Loans need a large uplift to show
in three months, so loans results are read as a direction.

**Proposed:** decide on the overall rate per product; show personas and, for cards, the two bands as estimates with
a range.

The full method was tested on July-October 2026 history with no strategy change, over 200 random draws per product:
it found no uplift on average and flagged a chance result no more often than expected.

#### 5. Running the pilot

- **Each month we confirm** that 20 % is held back, no customer has changed group, the groups still match, and each
  group was allocated as its strategy says (in-house team or agency).
- **The decision is taken at the planned read** (cards April, loans May). Monthly readouts track progress.
- **Both groups run in the same months,** so Ramadan (about 8 February to 9 March 2027), policy and system changes
  reach both alike. Held-back customers get today's treatment, so nobody is treated worse than now.

**Readout layout** (illustrative values, not results):

| Scope | Persona strategy | Today | Uplift | 95 % range | Reading |
|:--|--:|--:|--:|:--|:--|
| Cards, resolution | 15.1 % | 13.2 % | +1.9 pts | +0.7 to +3.1 | uplift |
| Cards, money per customer (AED) | 476 | 468 | +8 | -30 to +46 | not lower |
| Loans, resolution | 21.0 % | 20.4 % | +0.6 pts | -4.5 to +5.7 | not yet clear |

#### 6. Timeline

| | Cards | Loans |
|:--|:--|:--|
| First allocation file | January (December month end) | February (January month end) |
| Monthly intakes | January, February, March | February, March, April |
| Decision | April | May |

#### 7. To agree before launch

| Item | Owner | Proposed |
|:--|:--|:--|
| Levels at which results are read (product, persona, band) | GRR | Decision overall per product; personas and card bands as estimates (section 4) |
| Smallest uplift worth rolling out, per product | GRR | Compared with section 4 before launch |
| Loans in legal; running restructure or settlement plans | GRR | Left out before the draw |
| Request and dispute customers | GRR | Drawn separately; their handling applies to the persona group only |
| Monthly allocation file; held-back customers kept on today's allocation | GRR / Collections | |
| Code word and the register of groups | GRR | Fixed before the first file |

#### Method details (for the data team)

- **Draw:** cells = product x persona x handling (standard / request / dispute) x days-past-due band of the lead
  account (largest principal). Each customer gets a number from a SHA-256 hash of CIF and code word; within each cell
  the lowest 20 % go to control, with fair rounding so the overall share is exactly 20 %. Groups are registered by
  CIF; a loans customer already drawn through their card keeps that group.
- **Balance check:** standardised difference (gap between group averages / standard deviation) on deterioration,
  locatability, reachability, credibility, ability, resolved last month, paid in the draw month, open promise,
  collector group and team change versus today. Limit 0.1; for a small monthly intake, the larger of 0.1 and 2.6
  standard errors of the gap. A failed draw moves to the next code word in a list fixed before launch.
- **Estimate:** difference in principal-weighted resolution, adjusted for each customer's history at the draw (CUPED:
  resolved last month, paid in the draw month, principal, stabilised, UC1 reading on file, cell); the plain difference
  is shown beside it. 95 % ranges count each customer once.
- **Validation (A/A):** 200 draws per product on July-October 2026 history, no strategy change: average uplift
  -0.02 pts cards, -0.05 pts loans; chance results 4.5 % and 4.0 % against a 5 % target; reported ranges match the
  real spread (ratio 1.00 and 1.04).

#### Appendix: customers per month by persona and band

July-October 2026 average, lead account.

| Cards | 61-90 | 91-120 | 121-150 | 151-180 | Total |
|:--|--:|--:|--:|--:|--:|
| High Yield | 1,196 | 716 | 510 | 355 | 2,777 |
| Medium Yield | 1,473 | 1,166 | 964 | 845 | 4,448 |
| Low Yield | 1,751 | 1,747 | 1,708 | 1,534 | 6,740 |
| Zero Yield | 1,196 | 1,114 | 1,060 | 974 | 4,344 |
| **Total** | 5,616 | 4,743 | 4,242 | 3,708 | 18,309 |

| Loans | 61-90 | 91-120 | 121-150 | 151-180 | Total |
|:--|--:|--:|--:|--:|--:|
| High Yield | 174 | 110 | 65 | 24 | 373 |
| Medium Yield | 364 | 249 | 178 | 80 | 871 |
| Low Yield | 379 | 365 | 348 | 184 | 1,276 |
| Zero Yield | 249 | 253 | 238 | 136 | 876 |
| **Total** | 1,166 | 977 | 829 | 424 | 3,396 |
