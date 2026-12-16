# Workplace prompt (Opus, UAT): bring the pilot methodology in line with the reviewed spec

Paste everything below the line into a workplace Opus session on the branch that holds the pilot methodology
(`pilot_methodology_grr` source + the validation snippets behind it). Self-contained: the workplace has no access to
this repo. The appendix is a copy of `docs/context/results/pilot_design.md`; regenerate it after any spec change.

---

## Goal

The persona pilot methodology for GRR (`pilot_methodology_grr.pdf`, cards and loans 61-180, run of 16 Dec 2026) was
reviewed. Bring it, its source and the pilot context docs in line with the reviewed design, refresh the figures the
changes touch, and send back a short summary. Everything you need is in this prompt: the decisions below and the
target document in the appendix.

The document is one file for GRR and the data team: sections 1-7 are the design in plain words for GRR, the method
sits in its Appendix A and answers to review questions in Appendix B. Keep it at the target's length and detail. Our code and
PROD figures win on facts: where a fact contradicts the appendix, change the text to the fact and list it in the
summary.

## Why the design changed (short)

- Reading customers again in month 2-3 compares survivors: who is still at 61-180 depends on the group.
- "Same or better bucket" also rises through restructures and settlements, so money collected is checked.
- The 0.1 balance limit fails most fair draws of a ~900-customer loan intake (one gap's standard error ~0.083).
- Request / dispute customers get their own handling in the strategy, so they are drawn separately.
- Team change versus today is what the strategy acts on, so it joins the balance check even though it does not
  separate resolution under today's handling.

## Decisions already made (do not reopen)

1. **Read each customer once**, at the first month end after their own draw; add up the monthly intakes (cards Jan,
   Feb, Mar; loans Feb, Mar, Apr). Customers who leave 61-180 stay in. Second read: the launch group 3 months after
   the draw.
2. **Adjustment (CUPED) uses history at the draw only:** resolved last month, paid in the draw month, principal,
   stabilised, UC1 reading on file, cell.
3. **Resolved** = same or better bucket, or closed by full payment or settlement; written off, legal, worse bucket =
   not resolved. Show the share resolved through restructure or settlement by group.
4. **Money check:** money collected per customer in the 3 months after the draw, capped at AED 9,000 per customer; met
   when the 95 % range of the difference is not wholly below zero.
5. **Cells** = product x persona x handling (standard / request / dispute) x DPD band, lead account.
6. **Balance check:** the current 9 characteristics + team change versus today (persona team vs DCORE team at the
   draw). Limit per comparison = max(0.1, 2.6 x standard error of the gap). Loans check over the whole loans group,
   card-drawn customers included. The ~100 design-study features go in a launch balance table (no re-draw).
7. **Left out before the draw:** deceased, loans in legal, running restructure / settlement plan at the month end.
8. **Subgroups** (persona, cards band) use the labels at the draw.
9. **Monthly checks:** 20 % held back, no group changes, balance, and delivery (share of each group allocated as its
   strategy says, in-house team or agency, from DCORE). The decision is taken at the planned read.
10. Main measure: principal-weighted resolution, agreed with GRR. Reading level (overall, persona, band) is still to be
    discussed with GRR; section 4 shows what each level can detect. Loans read as a direction.

## Facts to confirm (report each: confirmed / differs + number)

- F1 How the current "3 months" column, the A/A validation and the adjustment were built: monthly frame or entry
  cohort; covariates per month or at the draw. If they already read entry cohorts with draw-time covariates, say so.
- F2 How closed, settled, written-off, legal and restructured accounts are coded at T+1 today.
- F3 Request and dispute: definition, source, share by persona (cards, loans), overlap.
- F4 A running restructure / settlement plan flag at the month end: source and share (cards, loans).
- F5 Share of customers whose persona team differs from their DCORE team at the draw, by persona (Oct 2026).
- F6 First-code-word pass rate for monthly intakes (cards ~4,500, loans ~900) under 0.1 and under the new limit.

## PROD run (one snippet, both model_ids)

Extend the existing validation snippet in a temp tracked folder (`tmp_validation/pilot_spec_update/`). Rules: data only
through `catalog.load`, `model_id` from `params:model_id` (the user switches `globals_dev.yml` between `cc_60_180` and
`rl_60_180`), aggregates only in the results file, model_id in the file name, no pipeline or catalog changes. Outputs:

- F2-F6 numbers;
- A/A validation (200 draws per product) on decisions 1, 2 and 6, for the three intakes and the launch group at
  3 months: average uplift, chance-result rate, range / spread ratio;
- smallest detectable uplift for cards and loans: overall, each persona, bands 61-90 / 91-180; launch month and three
  intakes, and as a share of today's rate; and for the money check;
- the launch balance table over the ~100 design-study features.

The user runs it in PROD and commits the results; then analyse in UAT.

## Update the documents

- The methodology source + PDF: rewrite to match the appendix, with the refreshed figures replacing the old ones
  (only current numbers). Plain English, short sentences, proposed defaults rather than questions to GRR, no
  collection actions suggested, no internal terms (pipelines, snippets, model_ids). Export `.md` + `.pdf`.
- Pilot context docs (TASKS.md Q3 and any pilot notes): record the decisions above and the F-results; remove what they
  replace.
- Do not touch persona pipeline code.

## Send back

`tmp_validation/pilot_spec_update/summary.md`, at most 50 lines: F1-F6 verdict + number each; the A/A table; the
detectable-uplift table; every place the appendix text was changed to fit a fact; files changed. The user pastes it
back.

## Appendix: target document

## Persona pilot: test design

*Credit cards and retail loans, 61-180 days past due · Draft for GRR and the data team, December 2026 · Figures from
July-October 2026. Sections 1-7 are the design; the appendices hold the method and answers to questions raised in
review.*

### At a glance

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

### 1. Who is in the pilot

- Customers with a card (cards pilot) or a loan (loans pilot) at 61-180 days past due at the month end, with a persona.
- Left out before the draw, because their handling cannot change: deceased customers, loans in legal, and customers on
  a running restructure or settlement plan.

### 2. How customers are split

- Each customer is drawn once, in their first pilot month: 80 % to the persona strategy, 20 % to today's allocation.
  They keep that group for the whole pilot. New customers entering 61-180 are drawn the same way each month.
- The draw is done within each persona, days-past-due band and, where the strategy handles request and dispute
  customers separately, within those too. Every group of customers therefore has 20 % held back, and both groups have
  the same mix.
- Each draw is checked: the two groups must match on the persona's five parts, recent payments, open promises and
  collector group. If they do not match within a limit set in advance, the draw is redone (Appendix A2).
- The draw uses a fixed code word, so it can be audited and repeated. Collectors do not see the group.

### 3. What we measure

**Main measure: resolution rate** (agreed with GRR). An account is resolved if, at the month end after the customer's draw, its
days-past-due bucket is the same or better, or it was closed by full payment or settlement. Written-off accounts,
accounts moved to legal and accounts in a worse bucket are not resolved. The rate weights each account by its
outstanding principal.

Each customer is counted once, at the month end after their own draw, in the group they were drawn into, whether or
not the strategy was carried out for them. The three monthly intakes are added together (why: Appendix A3).

**Check: money collected.** Money collected per customer in the 3 months after the draw (each customer's total capped
at AED 9,000, so a few large settlements cannot decide it) must not be lower in the persona group. This makes sure a
higher resolution rate does not come from giving more away.

**Also shown:**

- the launch group 3 months after the draw, to see that the gain holds;
- results at the levels agreed with GRR (section 4), as estimates with a range;
- the share of accounts resolved through a restructure or settlement, by group.

### 4. What the pilot can detect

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
it found no uplift on average and flagged a chance result no more often than expected (Appendix A5).

### 5. Running the pilot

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

### 6. Timeline

| | Cards | Loans |
|:--|:--|:--|
| First allocation file | January (December month end) | February (January month end) |
| Monthly intakes | January, February, March | February, March, April |
| Decision | April | May |

### 7. To agree before launch

| Item | Owner | Proposed |
|:--|:--|:--|
| Levels at which results are read (product, persona, band) | GRR | Decision overall per product; personas and card bands as estimates (section 4) |
| Smallest uplift worth rolling out, per product | GRR | Compared with section 4 before launch |
| Loans in legal; running restructure or settlement plans | GRR | Left out before the draw |
| Request and dispute customers | GRR | Drawn separately; their handling applies to the persona group only |
| Monthly allocation file; held-back customers kept on today's allocation | GRR / Collections | |
| Code word and the register of groups | GRR | Fixed before the first file |

### Appendix A: method details

For the data team. The main text above is complete without it.

#### A1. The draw

- **Cells:** product x persona (High, Medium, Low, Zero Yield) x handling (standard, request, dispute) x days-past-due
  band (61-90, 91-120, 121-150, 151-180), read from the customer's lead account (largest principal). Persona and
  handling are the strategy's recommended action, so drawing within them holds back 20 % of every recommended action.
- **Shuffle:** each customer gets a number from a SHA-256 hash of their CIF and a code word fixed before launch. Within
  each cell the lowest 20 % go to control; small cells are rounded fairly so the overall share is exactly 20 %. The
  same code word always gives the same split.
- **Register:** groups are stored by CIF and never change. Later months draw only new customers. A loans customer
  already drawn through their card keeps that group.
- **Cells are used only to draw.** They are never read on their own, so small or empty cells do no harm (the smallest,
  loans High Yield at 151-180, has about 24 customers at launch).

#### A2. The balance check

A random draw balances every characteristic on average, measured or not; the check guards against an unlucky draw.
It covers two kinds of characteristic:

- those that **predict resolution today**, where an unlucky gap would show up as a false uplift;
- those **the strategy uses to choose the action**. The history shows how customers respond to today's handling, not
  to the new one, so a characteristic that makes no difference today can make one under the strategy. Request and
  dispute (drawn within cells) and team change versus today are the clearest cases.

| Characteristic | Why |
|:--|:--|
| Deterioration, locatability, reachability, payment credibility, ability | Groups match below the persona label; location and reachability decide in-house or agency |
| Team change versus today (persona team against the DCORE team at the draw) | Where the team does not change, the strategy acts only through remediation |
| Resolved last month; amount paid in the draw month | Strongest predictors of resolution today |
| Open promise (falling due after the month end) | A promise still running at the draw (loans: always none) |
| Collector group at the draw | Who works the account today |

- **Measure:** standardised difference = (test average - control average) / standard deviation, pooled over both
  groups. For a category, each level is compared.
- **Limit:** 0.1, the usual limit for a well-balanced comparison: the groups differ by less than a tenth of the usual
  variation between customers. Monthly intakes are small (about 4,500 card and 900 loan customers), and chance gaps
  there are larger (for 900 customers one gap's standard error is about 0.08). For an intake the limit is the larger
  of 0.1 and 2.6 standard errors of the gap, so a fair draw passes about four times in five.
- **Failed draw:** the next code word in a list fixed before launch is used; the file records the code word. This is
  known as re-randomisation; with the rule fixed in advance it keeps the comparison fair and makes the ranges slightly
  cautious.
- The loans check runs over the whole loans group, customers drawn through their card included.
- **Other characteristics** (about 100 compared in the design study: balance, salary, current account, product type,
  demographics and others) are shown in a balance table at launch. They do not trigger a re-draw: with 18,000 card
  customers, chance gaps on them are small.

On the October 2026 test draw every characteristic passed on the first code word (largest gap: cards 0.037, loans
0.075).

#### A3. The measure

- **Resolved** at the month end after the draw (T+1): bucket the same as or better than at the draw (T), or the
  account was closed by full payment or settlement. Not resolved: worse bucket, written off, moved to legal.
- **Rate** = principal at T of resolved accounts / principal at T of all accounts, per product.
- **Read once per customer.** After the first month, who is still at 61-180 depends on the group: a customer who cures
  or rolls past 180 leaves. Comparing the customers still there in month 2 or 3 would no longer be a random
  comparison. Each customer is therefore read at the month end after their own draw, and intakes are added together.
  The launch group is also followed to 3 months after the draw, counting everyone, including those who left 61-180.
- **Intention to treat:** every customer counts in the group they were drawn into, whether or not the strategy was
  carried out for them.
- **Money check:** money collected per customer in the 3 months after the draw, each customer's total capped at
  AED 9,000 (about the top 1 %). Met when the 95 % range of the difference does not lie wholly below zero.

#### A4. The estimate

- **Adjustment for history (CUPED).** Part of each customer's outcome is predictable from their history. Taking that
  part out leaves less noise, so a smaller uplift can be seen; it does not change the groups or move the average. The
  history used is taken at the draw: resolved last month, amount paid in the draw month, principal and its tier,
  stabilised, UC1 reading on file, cell. History from after the draw is never used, because the strategy has already
  acted on it. On cards this cuts the smallest detectable uplift from 2.5 to 1.8 points, worth about twice the
  customers.
- The plain test-minus-control difference is shown beside the adjusted one.
- **Uncertainty:** a 95 % range for every uplift, with each customer counted once.

#### A5. Validation

The full draw and readout were run on July-October 2026 history with no strategy change: 200 random draws per
product, with the balance check and the adjustment.

| | Average uplift found | Chance results (target 5 %) | Reported range vs actual spread |
|:--|--:|--:|--:|
| Cards | -0.02 pts | 4.5 % | 1.00 |
| Loans | -0.05 pts | 4.0 % | 1.04 |

With no strategy difference the method finds no uplift on average, flags a chance result at or below the expected 5 %
(the margin with 200 draws is about 3 points), and its ranges match the real spread.

#### A6. Known limits

- Collectors and agencies work both groups. If the strategy moves many accounts in-house, the same collectors also
  carry the held-back accounts, so a change in workload reaches them too.
- The main read is one month after the draw; the launch group's 3-month read shows whether the gain lasts.
- Loans need about a third more than today's rate to show in three months; loans results give a direction.

### Appendix B: questions raised in review

| Question | Answer |
|:--|:--|
| Should outcomes be measured per customer (worst account) rather than per account? | The draw is per customer: all of a customer's accounts share a group and each customer counts once in the ranges. The main figure stays principal-weighted per product. With cards first, about 3 % of customers have two or more accounts in scope, so the two views barely differ. |
| Payment rates differ a lot between customer groups. Is a random draw enough? | The draw is within each persona and band, so every part has 20 % held back, and the adjustment uses each customer's history. |
| Should the groups be balanced on how much call and note evidence (UC1) each customer has? | The pilot takes every eligible customer, not a sample, so evidence shares match the rollout by construction. The persona does not use UC1; UC1 enters through the request and dispute handling, which is drawn separately, and UC1 reading on file is in the adjustment. Persona and UC1 are computed for every customer before the draw with the same rules; the group is never an input. |
| Should the recommended action be computed for everyone, control included, and the draw balanced on it? | Yes, and it is: the persona and the request / dispute handling are the recommended action, computed for everyone and hidden from collectors, and the draw is within them. |
| The share whose action differs from today sets how large the pilot must be. | The pilot already takes every eligible customer, so that share sets the uplift to expect, not how many to enrol. Team change versus today is in the balance check. |
| Should customers whose action cannot change be left out before the draw? | Yes for deceased customers, loans in legal and customers on a running restructure or settlement plan. Customers whose new action happens to match today's stay in: the result is then the uplift the bank would see after rollout, and for offers "same as today" cannot be known in advance. |
| Should the draw be balanced on the collector (agent)? | No. The draw spreads collectors across both groups; the collector group at the draw is in the balance check. |
| Could collection group, nationality or other features bias the result? | The draw decides the group, not these features. The key ones are in the balance check and the rest are shown in the launch balance table. |
| Is each customer's group fixed at the draw? | Yes, for the whole pilot, including after leaving 61-180 and coming back. |

### Appendix C: customers per month by persona and band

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

### Appendix D: terms

- **Days past due (DPD) bucket:** 61-90, 91-120, 121-150, 151-180 days overdue.
- **Persona:** High, Medium, Low or Zero Yield, from the customer's credibility, ability and deterioration path.
- **Resolved:** the account did not move to a worse bucket by the next month end, or was closed by payment or
  settlement.
- **Points (pts):** percentage points, the difference between two rates.
- **CIF:** the bank's customer number.
- **UC1:** signals read from collection calls (reason, intent, capacity).
- **Standardised difference:** the gap between two group averages, measured in units of the usual variation between
  customers.
