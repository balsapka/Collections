# Persona pilot: test design

*Credit cards and retail loans, 61-180 days past due · For GRR and the data team, December 2026 · Figures from
July-October 2026. Sections 1-7 are the design; the appendices hold the method and answers to review questions.*

## At a glance

| | |
|:--|:--|
| **Question** | Does the persona strategy resolve more of the delinquent balance than today's allocation by days-past-due bucket, without collecting less money? |
| **Who** | Every customer at 61-180 days past due at the month end: cards from January, loans from February |
| **Groups** | Random draw: 80 % persona strategy, 20 % today's allocation |
| **Unit** | The customer: all their cards and loans stay in one group for the whole pilot |
| **Main measure** | Resolution rate, as agreed with GRR |
| **Guard** | Money collected must not fall |
| **Can detect** | Cards: +1.6 points on today's 11.9 %. Loans: +6.0 points on 19.5 %, so loans give a direction |
| **Decision** | Cards in April, loans in May |

## 1. Who is in

Every customer with a persona at 61-180 days past due at the month end. Left out before the draw, because their
handling cannot change: deceased customers, loans in legal, and customers on a running settlement or restructure
plan. A plan is running when it is not cancelled at the draw and has at least one instalment due after the month end,
read from the same DCORE plan and instalment records that payment credibility uses. This is about 4 % of card
customers by October and under 1 % of loan customers, likely more at the live draw (Appendix A6). A customer left out
is drawn in the first month they become eligible, for example when their plan ends or breaks.

## 2. How customers are split

- Each customer is drawn once, in their first pilot month, and keeps that group. New customers are drawn each month.
- The draw is within each persona and days-past-due band, so every part has 20 % held back.
- Each draw is checked: both groups must match on what predicts resolution today and on what the strategy acts on.
  If they do not, the draw is redone (Appendix A2).
- The draw uses a fixed code word, so it can be audited and repeated. Collectors do not see the group.
- Request and dispute customers are worked by their yield persona. Their flags are kept as at the draw, in case GRR
  later handles them differently.

## 3. What we measure

- **Resolution rate (main).** The share of outstanding principal whose account, at the month end after the draw, is
  in the same or a better bucket, or was closed by full payment or settlement. Written off (any write-off recorded by
  then, whatever its date), moved to legal or a worse bucket: not resolved.
- Each customer is read once, over a full month of the strategy, in the group they were drawn into: at the month end
  after their draw. The exception is the cards launch group. Its first month starts only around 10-12 January, so it
  is read on February (bucket on 28 February against 31 January), counting every launch customer wherever they are
  by then. January is shown for tracking.
- **Money guard.** Money collected per customer in the 3 months after the draw, capped at the top 1 % of each
  product (cards AED 9,000, loans AED 37,000), must not be lower in the persona group.
- **Also shown:** the launch group 3 months after the draw, and the share resolved through a restructure or
  settlement, with amounts waived, by group.

## 4. What the pilot can detect

Smallest uplift seen with 80 % probability (5 % significance). In brackets: as a share of today's rate.

| Level | Customers at launch | Today's rate | Launch group | All three draws |
|:--|--:|--:|--:|--:|
| **Cards overall** | 17,856 | 11.9 % | +1.8 pts (15 %) | +1.6 pts (12 %) |
| Cards High Yield | 2,544 | 34.8 % | +7.4 pts (21 %) | +6.2 pts (18 %) |
| Cards Medium Yield | 4,291 | 18.5 % | +4.6 pts (25 %) | +4.1 pts (21 %) |
| Cards Low Yield | 6,712 | 4.5 % | +1.9 pts (41 %) | +1.8 pts (31 %) |
| Cards Zero Yield | 4,308 | 4.5 % | +2.3 pts (51 %) | +1.8 pts (36 %) |
| Cards 61-90 | 5,364 | 19.8 % | +4.0 pts (20 %) | +2.3 pts (15 %) |
| Cards 91-180 | 12,492 | 8.6 % | +1.9 pts (21 %) | +1.9 pts (21 %) |
| **Loans overall** | 3,214 | 19.5 % | +6.7 pts (34 %) | +6.0 pts (28 %) |
| Loans High Yield | 352 | 46.0 % | +27.2 pts (59 %) | +22.4 pts (52 %) |
| Loans Medium Yield | 817 | 33.1 % | +16.5 pts (50 %) | +13.5 pts (41 %) |
| Loans Low Yield | 1,204 | 14.1 % | +10.4 pts (74 %) | +10.0 pts (54 %) |
| Loans Zero Yield | 842 | 10.0 % | +9.4 pts (94 %) | +9.2 pts (76 %) |
| Loans 61-90 | 1,114 | 29.8 % | +13.5 pts (45 %) | +8.7 pts (34 %) |
| Loans 91-180 | 2,100 | 14.1 % | +7.1 pts (50 %) | +7.5 pts (48 %) |

- **Launch group:** customers drawn at launch, each read once. **All three draws:** everyone drawn in the first three
  months, each read once. New customers join at 61-90, so 91-180 results come mainly from the launch group. The
  figures are for a first-month read; for the cards launch group's February read they are still to be confirmed.
- Today's rate is for the pilot customers. With everyone at 61-180 it is 13.3 % for cards and 20.7 % for loans: the
  difference is mostly customers on running plans, who resolved 78 % of the time in the history and are left out.
- The money guard can see a fall of about AED 55 per card customer (today 436) and AED 620 per loan customer
  (today 3,263) after 3 months.

**Proposed:** decide on the overall rate per product; show card personas and bands as estimates with a range; read
loans overall as a direction.

## 5. Running the pilot

- **Monthly checks:** 20 % held back, no group changes, groups still match, each group allocated as its strategy
  says (in-house or agency).
- **The decision is taken at the planned read.** Monthly readouts track progress.
- **Both groups run in the same months,** so Ramadan (about 8 February to 9 March 2027) and any policy change reach
  both. Held-back customers get today's treatment, so nobody is treated worse than now.

Readout layout (illustrative values):

| Scope | Persona strategy | Today | Uplift | 95 % range | Reading |
|:--|--:|--:|--:|:--|:--|
| Cards, resolution | 13.6 % | 11.8 % | +1.8 pts | +0.6 to +3.0 | uplift |
| Cards, money per customer (AED) | 446 | 436 | +10 | -37 to +57 | not lower |
| Loans, resolution | 20.0 % | 19.4 % | +0.6 pts | -3.7 to +4.9 | not yet clear |

## 6. Timeline

| | Cards | Loans |
|:--|:--|:--|
| First allocation file | December month end, live around 10-12 January | January month end, live around 3-4 February |
| Monthly draws | January, February, March (live around the 3rd-4th from February) | February, March, April |
| Launch group read | February (January is a part month) | February |
| Decision | April | May |

## 7. To agree before launch

| Item | Owner | Proposed |
|:--|:--|:--|
| Levels at which results are read | GRR | Overall per product; card personas and bands as estimates |
| Smallest uplift worth rolling out | GRR | Compared with section 4 |
| Exclusions (deceased, loans in legal, running plans) | GRR | Left out before the draw; drawn once eligible. Plan types decoded with DCORE |
| Cap on money per customer | GRR | Top 1 % per product: cards AED 9,000, loans AED 37,000 |
| Request and dispute customers | GRR | Worked by yield persona; any later special handling in the persona group only, from a recorded date |
| Monthly allocation file; held-back customers on today's allocation | GRR / Collections | |
| Code word and register of groups | GRR | Fixed before the first file |

## Appendix A: method (data team)

### A1. The draw

- **Cells:** product x persona x days-past-due band (16 per product), from the lead account (largest principal).
  The persona is the recommended action, so every action has 20 % held back. Cells are used only to draw; the
  smallest is loans High Yield 151-180 (22 customers).
- **Shuffle:** a SHA-256 hash of CIF and code word orders customers within each cell; every fifth, from a random
  start, goes to control.
- **Register:** CIF, group, code word, cell, request and dispute flags and plan status, as at the draw. Groups never
  change; later months draw only customers not drawn before (new at 61-180, or eligible again after a plan).
- **Loans customers with a card** (about a third) take their card's group, so each loans cell holds back 20 % on
  average rather than exactly.

### A2. The balance check

| Characteristic | Why |
|:--|:--|
| The persona's five parts | Groups match below the persona label |
| Team change versus today (28 % of cards, 33 % of loans) | The strategy acts through the team |
| Request flag; dispute flag | GRR may later handle them differently; flagged Low and Zero Yield customers resolve 2-3.6 times as often today |
| Resolved last month; paid in the draw month; open promise | Strongest predictors today |
| Collector group at the draw | Who works the account today |

- **Measure:** standardised difference = gap between group averages / pooled standard deviation.
- **Limit:** the larger of 0.1 and 2.6 standard errors of the gap: 0.10 for cards, 0.11-0.12 for the loans launch,
  0.20-0.23 for loans intakes. A flat 0.1 would fail almost every loans intake by chance. A fair draw passes first
  time 77-87 % of the time.
- **Failed draw:** the next code word from a list fixed before launch (re-randomisation). The loans check covers
  customers drawn through their card.
- **Launch table:** 42-44 further characteristics shown, no re-draw. October test draw: largest gap 0.042 (cards),
  0.091 (loans).

### A3. The measure

- **Exits at T+1**, in order: written off, legal, restructured, settled, closed paid, then the bucket. A write-off recorded by
  T+1 counts even if dated before the draw (the spine cannot see it at the draw). Card data holds no closures or
  settlements (a cured card stays open), so cards resolve through the bucket only.
- **Read once:** after the first month, who is still at 61-180 depends on the group, so re-reading only the customers
  still there would no longer be a random comparison. Every read later than the first month (the cards launch
  group's February read, the 3-month read) therefore counts everyone drawn, wherever they are: an account closed by
  payment stays resolved, one written off or in legal stays not resolved.
- **Intention to treat:** everyone counts in the group drawn into.
- **Money cap:** the top 1 % over July-October. On months with a full 3-month window the loans top 1 % is AED
  41,000-46,000; the AED 37,000 cap binds on about 1.3 % of loan customers.

### A4. The estimate

- **CUPED:** takes out the part of the outcome predictable from history at the draw (resolved last month, paid in
  the draw month, principal tier, UC1 reading on file, cell). Cuts the smallest detectable cards uplift from 2.5 to
  1.8 points. Never uses history after the draw.
- The plain difference is shown beside the adjusted one; 95 % ranges count each customer once.

### A5. Validation

The full draw and readout on July-October 2026 history, no strategy change, 200 draws per product:

| | Read | Average uplift | Chance results (target 5 %) | Range vs actual spread |
|:--|:--|--:|--:|--:|
| Cards | Each customer, one month after the draw | -0.03 pts | 2.5 % | 1.06 |
| Cards | Launch group, 3 months | -0.01 pts | 4.5 % | 0.96 |
| Loans | Each customer, one month after the draw | +0.25 pts | 4.5 % | 1.08 |
| Loans | Launch group, 3 months | +0.10 pts | 2.0 % | 1.26 |

No uplift on average, chance results at or below 5 %, ranges right or slightly cautious. The balance check redrew
10 % of card and 19 % of loan draws. The cards launch group's February read uses the same rule but was not run
separately.

### A6. Known limits

- Collectors and agencies work both groups, so workload changes reach both.
- Launch customers at 91-180 switch strategy partway through their journey; after rollout they would have had it
  from 61.
- Team change uses GRR's route (High and Medium Yield in the country and reachable go in-house) until a
  persona-to-team map exists.
- Running plans come from DCORE's plan and instalment records, read as payment credibility reads them; the plan
  types (PRA, DPS, PR, RGL) are still to be decoded with DCORE. The history drops plans cancelled later, so the
  backtest's excluded group is mostly plans that held: at the live draw more customers will be left out and today's
  rates will move. The register stores each customer's plan status at the draw.

## Appendix B: questions raised in review

| Question | Answer |
|:--|:--|
| Measure per customer (worst account)? | The draw is per customer and each customer counts once in the ranges. Only 3 % of card and 4 % of loan customers have two accounts in the product. |
| Is a random draw enough when groups differ so much? | Yes: the draw is within persona and band, and the estimate adjusts for history. |
| Balance on UC1 evidence? | Every eligible customer is in, so evidence shares match the rollout. UC1 feeds the persona's ability part; the flags are in the balance check. |
| Compute the recommended action for everyone and draw within it? | Yes: the persona is computed for everyone, hidden from collectors, and the draw is within it. |
| Does the share whose action changes set the pilot size? | Every eligible customer is already in, so it sets the uplift to expect. Team change is in the balance check. |
| Leave out customers whose action cannot change? | Yes: deceased, loans in legal, running plans. Customers whose new action matches today's stay in, as after rollout. |
| Draw within collector? | No. The draw spreads collectors across both groups; the collector group is checked. |
| Is the group fixed? | Yes, for the whole pilot, including after leaving 61-180 and coming back. |

## Appendix C: customers per month by persona and band

July-October 2026 average, lead account, before exclusions.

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

## Appendix D: terms

- **Persona:** High, Medium, Low or Zero Yield, from the customer's credibility, ability and deterioration path.
- **Points (pts):** percentage points, the gap between two rates.
- **CIF:** the bank's customer number.
- **UC1:** signals read from collection calls (reason, intent, capacity, requests, disputes).
- **Standardised difference:** a gap between group averages in units of the usual variation between customers.
