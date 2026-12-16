# Persona pilot: test design

*Cards and retail loans, 61-180 days past due · December 2026 · Figures from July-October 2026*

## Summary

<table class="sum">
<tr><td class="k">Question</td><td>Does allocating by persona resolve more delinquent balance than today's allocation by days-past-due bucket, without collecting less?</td></tr>
<tr><td class="k">Design</td><td>Random draw per customer: 80 % persona strategy, 20 % today's allocation. All of a customer's accounts share one group for the whole pilot.</td></tr>
<tr><td class="k">Main measure</td><td>Resolution rate one month after the draw (T+1), agreed with GRR</td></tr>
<tr><td class="k">Guard</td><td>Money collected must not fall</td></tr>
<tr><td class="k">Detectable</td><td>Cards +1.6 pts on 11.9 %. Loans +6.0 pts on 19.5 %</td></tr>
<tr><td class="k">Timing</td><td>Cards start in January, decision in April. Loans start in February, decision in May</td></tr>
</table>

## 1. Who is in

Every customer with a persona at 61-180 days past due at the month end, except:

- deceased customers;
- loans in legal;
- customers on a running settlement or restructure plan, meaning a DCORE plan not cancelled at the draw with an
  instalment still due (about 4 % of card customers, under 1 % of loan customers).

An excluded customer enters the draw in the first month they qualify.

## 2. How customers are split

- At launch every eligible customer is drawn. Each later month only customers not drawn before are added, mostly new
  arrivals at 61-90.
- The draw is random within each persona and days-past-due band, so each holds back 20 %.
- A draw is used only if the two groups match on the characteristics in Appendix A2. Otherwise it is repeated with
  the next code word.
- Groups stay fixed for the whole pilot and are hidden from collectors.
- Request and dispute customers follow their yield persona; their flags are recorded at the draw.

## 3. What is measured

**Resolution rate.** Share of principal in accounts that, one month after the draw, are in the same or a better bucket
or were closed by payment or settlement. Worse bucket, write-off and legal count as not resolved.

Each customer is read once, in the group they were drawn into. The cards launch group is read on February rather
than January, because the first file goes live only around 10-12 January.

**Money guard.** Money collected per customer in the 3 months after the draw, on the launch group, capped at AED 9,000
for cards and AED 37,000 for loans.

**Decision rule.** The strategy passes if the 95 % range of the resolution uplift lies above zero and the 95 % range of
the money difference does not lie wholly below zero.

Today's rate is 11.9 % for cards and 19.5 % for loans. Including the customers on running plans, who are left out, it
is 13.3 % and 20.7 %.

## 4. What the pilot can detect

<table class="detect">
<tr><th>Level</th><th class="n">Customers at launch</th><th class="n">Today</th><th class="n">Smallest detectable change</th><th class="n">Relative to today</th></tr>
<tr class="grp"><td>Cards, resolution</td><td class="n">17,856</td><td class="n">11.9 %</td><td class="n">+1.6 pts</td><td class="n ok">13 %</td></tr>
<tr><td>&nbsp;&nbsp;61-90 days</td><td class="n">5,364</td><td class="n">19.8 %</td><td class="n">+2.3 pts</td><td class="n ok">12 %</td></tr>
<tr><td>&nbsp;&nbsp;91-180 days</td><td class="n">12,492</td><td class="n">8.6 %</td><td class="n">+1.9 pts</td><td class="n risk">22 %</td></tr>
<tr><td>Cards, money per customer</td><td class="n">17,856</td><td class="n">AED 436</td><td class="n">-AED 67</td><td class="n ok">15 %</td></tr>
<tr class="grp"><td>Loans, resolution</td><td class="n">3,214</td><td class="n">19.5 %</td><td class="n">+6.0 pts</td><td class="n risk">31 %</td></tr>
<tr><td>&nbsp;&nbsp;61-90 days</td><td class="n">1,114</td><td class="n">29.8 %</td><td class="n">+8.7 pts</td><td class="n risk">29 %</td></tr>
<tr><td>&nbsp;&nbsp;91-180 days</td><td class="n">2,100</td><td class="n">14.1 %</td><td class="n">+7.5 pts</td><td class="n no">53 %</td></tr>
<tr><td>Loans, money per customer</td><td class="n">3,214</td><td class="n">AED 3,263</td><td class="n">-AED 770</td><td class="n risk">24 %</td></tr>
</table>

<p class="key"><span class="ok">under 20 %: realistic</span><span class="risk">20-40 %: needs a strong effect</span><span class="no">over 40 %: unlikely to show</span></p>

Resolution: all three monthly draws, each customer read once. Money: launch group, 3 months. 80 % power, 5 %
significance. New customers arrive at 61-90, so the 91-180 figures rest mostly on the launch group.

**Proposed:** decide on the overall resolution rate per product. Show the two bands as estimates with a range, and
read loans as a direction.

## 5. Timeline

| | Cards | Loans |
|:--|:--|:--|
| Launch draw | 31 Dec, live around 10-12 Jan | 31 Jan, live around 3-4 Feb |
| Monthly draws | 31 Jan, 28 Feb, each live around the 3rd-4th | 28 Feb, 31 Mar |
| Resolution read | 28 Feb (launch and January draws), 31 Mar (February draw) | 28 Feb, 31 Mar, 30 Apr |
| Money read (launch group) | 31 Mar | 30 Apr |
| Decision | April | May |

## 6. Running the pilot

Each month we check that 20 % is held back, no customer has changed group, the groups still match, and each group was
allocated as its strategy says. Both groups run through the same months, Ramadan (about 8 February to 9 March)
included. Results are reported monthly; the decision is taken only at the planned read.

Readout layout (illustrative values):

| | Persona strategy | Held back (today's allocation) | Difference | 95 % range | Reading |
|:--|--:|--:|--:|:--|:--|
| Cards, resolution | 13.6 % | 11.8 % | +1.8 pts | +0.6 to +3.0 | uplift |
| Cards, money per customer | AED 446 | AED 436 | +AED 10 | -37 to +57 | not lower |
| Loans, resolution | 20.0 % | 19.4 % | +0.6 pts | -3.7 to +4.9 | not clear |

## 7. To agree with GRR before launch

| Item | Proposed |
|:--|:--|
| Level of the decision | Overall rate per product; bands as estimates; loans as a direction |
| Smallest uplift worth rolling out | Set against section 4 |
| Exclusions | Deceased, loans in legal, running plans (plan types decoded with DCORE) |
| Money cap | AED 9,000 for cards, AED 37,000 for loans (top 1 %) |
| Request and dispute | Yield persona; any special handling added later applies to the persona group only, from a recorded date |
| Allocation file and register | Held-back customers stay on today's allocation; code word and register fixed before the first file |

---

## Appendix A. Method

### A1. Draw

- Cells: product × persona (High, Medium, Low, Zero Yield) × band (61-90, 91-120, 121-150, 151-180), read from the
  lead account (largest principal). 16 cells per product; the smallest, loans High Yield 151-180, has 22 customers.
- Order: within each cell, customers are sorted by a SHA-256 hash of CIF and code word. Every fifth customer from a
  random start goes to control.
- Register: CIF, group, code word, cell, request and dispute flags and plan status, all as at the draw.
- Loans customers who also have a card at 61-180 (about a third) take their card's group.

### A2. Balance check

| Characteristic | Reason |
|:--|:--|
| The persona's five parts | Groups match below the persona label |
| Team change versus today (28 % of cards, 33 % of loans) | The strategy works through the team |
| Request flag, dispute flag | May get their own handling later; flagged Low and Zero Yield customers resolve 2-3.6 times as often today |
| Resolved last month, paid in the draw month, open promise | Strongest predictors of resolution |
| Collector group at the draw | Who works the account today |

For each characteristic: standardised difference = (test mean − control mean) / pooled standard deviation.

The limit is the larger of 0.1 and 2.6 standard errors of that difference: 0.10 for cards, 0.11-0.12 for the loans
launch, 0.20-0.23 for loans monthly draws. A flat 0.1 would reject almost every loans monthly draw by chance (one
difference on 900 customers has a standard error of about 0.08). A fair draw passes at the first code word 77-87 % of
the time; a failed draw moves to the next code word on a list fixed before launch.

A further 42-44 characteristics are reported at launch but never reject a draw. October test draw, largest gap:
cards 0.042, loans 0.091.

### A3. Outcome coding

- Exits at T+1, first match wins: written off, legal, restructured, settled, closed paid, then the bucket.
- A write-off recorded by T+1 counts even if dated before the draw, since the spine cannot see it at the draw.
- Card data holds no closures or settlements, and a cured card stays open, so cards resolve through the bucket only.
- After the first month, who is still at 61-180 depends on the group. Any later read (the cards launch group in
  February, the 3-month follow-up) therefore counts everyone drawn, wherever they are: closed by payment stays
  resolved, written off or legal stays not resolved.
- Intention to treat: each customer counts in the group drawn, whether or not the strategy reached them.
- Money cap: top 1 % over July-October. On months with a full 3-month window the loans top 1 % is AED 41,000-46,000;
  the AED 37,000 cap binds on about 1.3 % of loan customers.

### A4. CUPED

CUPED (controlled experiment using pre-experiment data) narrows the range around the uplift using what was known
about each customer before the draw.

Resolution varies widely between customers for reasons the strategy does not touch. A customer who paid last month is
much more likely to resolve this month than one who did not. That variation is noise in the comparison, and it widens
the range. CUPED removes the part of each customer's outcome that history already predicts:

<p class="formula">adjusted outcome = outcome − θ × (history − average history over all customers)</p>

θ comes from a regression of the outcome on the history variables, fitted on both groups together. The history
variables are resolved last month, amount paid in the draw month, principal tier, UC1 reading on file and cell, all
frozen at the draw.

Because the history is fixed before the draw, both groups have the same average history up to chance, and the
adjustment does not move the expected uplift. It only narrows the range: on cards the smallest detectable uplift falls
from 2.5 to 1.8 points, the same gain as doubling the number of customers. Nothing measured after the draw is used,
because the strategy may have changed it. The unadjusted difference is reported alongside.

### A5. Validation

The full draw, balance check and readout were run 200 times per product on July-October 2026 history, with no
strategy change:

| | Read | Average uplift | False uplift (target 5 %) | Range vs actual spread |
|:--|:--|--:|--:|--:|
| Cards | One month after the draw | -0.03 pts | 2.5 % | 1.06 |
| Cards | Launch group, 3 months | -0.01 pts | 4.5 % | 0.96 |
| Loans | One month after the draw | +0.25 pts | 4.5 % | 1.08 |
| Loans | Launch group, 3 months | +0.10 pts | 2.0 % | 1.26 |

No uplift on average, false uplifts at or below 5 %, ranges accurate or slightly wide. 10 % of card and 19 % of loan
draws were repeated by the balance check.

### A6. Limits

- The same collectors and agencies work both groups, so workload changes reach both.
- Launch customers at 91-180 switch strategy midway; after rollout they would have had it from 61.
- Team change uses GRR's route (High and Medium Yield, in the country and reachable, go in-house) until a
  persona-to-team map exists.
- Plan types (PRA, DPS, PR, RGL) are not yet decoded. History drops plans cancelled later, so more customers will be
  excluded at the live draw than in the backtest, and today's rates will shift.
- The detection figures and validation are for a one-month read; the cards launch group's February read uses the
  same rule but was not run separately.

## Appendix B. Review questions

| Question | Answer |
|:--|:--|
| Measure per customer (worst account)? | The draw is per customer and each customer counts once in the ranges. 3 % of card and 4 % of loan customers have more than one account in the product. |
| Is a random draw enough when segments differ this much? | It is drawn within persona and band, and CUPED adjusts for history. |
| Balance on UC1 evidence? | All eligible customers are in, so evidence shares match the rollout. UC1 feeds the ability part of the persona; the request and dispute flags are in the balance check. |
| Compute the recommended action for everyone and draw within it? | Yes. The persona is computed for everyone, hidden from collectors, and the draw is within it. |
| Does the share whose action changes set the pilot size? | It sets the uplift to expect; every eligible customer is already in. Team change is in the balance check. |
| Leave out customers whose action cannot change? | Yes: deceased, loans in legal, running plans. Customers whose new action matches today's stay in, as they would after rollout. |
| Draw within collector? | No. The draw spreads collectors across both groups; collector group is in the balance check. |
| Is the group fixed? | Yes, for the whole pilot, including after leaving 61-180 and coming back. |
