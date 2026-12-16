# Persona pilot: test design

*Cards and retail loans, 61-180 days past due · December 2026 · Figures from July-October 2026*

## Summary

<table class="sum">
<tr><td class="k">Question</td><td>Does allocating by persona resolve more delinquent balance than today's allocation by days-past-due bucket, without collecting less?</td></tr>
<tr><td class="k">Design</td><td>Random draw per customer: 80 % persona strategy, 20 % today's allocation. All of a customer's accounts share one group for the whole pilot.</td></tr>
<tr><td class="k">Main measure</td><td>Resolution rate one month after the draw (T+1)</td></tr>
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
- Request and dispute customers follow their yield persona; their flags are recorded at the draw. Any special
  handling added later applies to the persona group only, from a recorded date.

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
<tr><td>&nbsp;&nbsp;High Yield</td><td class="n">2,544</td><td class="n">34.8 %</td><td class="n">+6.2 pts</td><td class="n ok">18 %</td></tr>
<tr><td>&nbsp;&nbsp;Medium Yield</td><td class="n">4,291</td><td class="n">18.5 %</td><td class="n">+4.1 pts</td><td class="n risk">22 %</td></tr>
<tr><td>&nbsp;&nbsp;Low Yield</td><td class="n">6,712</td><td class="n">4.5 %</td><td class="n">+1.8 pts</td><td class="n risk">40 %</td></tr>
<tr><td>&nbsp;&nbsp;Zero Yield</td><td class="n">4,308</td><td class="n">4.5 %</td><td class="n">+1.8 pts</td><td class="n risk">40 %</td></tr>
<tr><td>Cards, money per customer</td><td class="n">17,856</td><td class="n">AED 436</td><td class="n">-AED 67</td><td class="n ok">15 %</td></tr>
<tr class="grp"><td>Loans, resolution</td><td class="n">3,214</td><td class="n">19.5 %</td><td class="n">+6.0 pts</td><td class="n risk">31 %</td></tr>
<tr><td>&nbsp;&nbsp;61-90 days</td><td class="n">1,114</td><td class="n">29.8 %</td><td class="n">+8.7 pts</td><td class="n risk">29 %</td></tr>
<tr><td>&nbsp;&nbsp;91-180 days</td><td class="n">2,100</td><td class="n">14.1 %</td><td class="n">+7.5 pts</td><td class="n no">53 %</td></tr>
<tr><td>Loans, money per customer</td><td class="n">3,214</td><td class="n">AED 3,263</td><td class="n">-AED 770</td><td class="n risk">24 %</td></tr>
</table>

<p class="key"><span class="ok">under 20 %: realistic</span><span class="risk">20-40 %: needs a strong effect</span><span class="no">over 40 %: unlikely to show</span></p>

Resolution: all three monthly draws, each customer read once. Money: launch group, 3 months. 80 % power, 5 %
significance. New customers arrive at 61-90, so the 91-180 figures rest mostly on the launch group.

**Proposed:** decide on the overall resolution rate per product. Show the card bands and yield levels as estimates
with a range, and read loans as a direction.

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

---

## Appendix A. Method

### A1. Draw

- **Cells.** Product × persona (High, Medium, Low, Zero Yield) × band (61-90, 91-120, 121-150, 151-180), taken from
  the customer's lead account (largest principal). 16 cells per product; the smallest, loans High Yield 151-180, has
  22 customers.
- **Order.** Within each cell, customers are sorted by a SHA-256 hash of their CIF and the code word, which is a
  random but repeatable order. Starting from a random position, every fifth customer goes to the held-back group, so
  each cell holds back one in five.
- **Register.** For every customer drawn: CIF, group, code word, cell, request and dispute flags, plan status.
  Nothing in it changes after the draw.
- **Customers with a card and a loan.** About a third of loan customers also have a card at 61-180. They keep the
  group their card drew.

### A2. Balance check

A random draw can still, by chance, put noticeably more of one kind of customer in one group. The check catches
this before the file goes out.

| Checked | Why |
|:--|:--|
| Persona parts: deterioration, location, reachability, payment credibility, ability | They decide the strategy's action |
| Request and dispute flags | May get their own handling later |
| Resolved last month, amount paid in the draw month, open promise | The strongest predictors of resolution |
| DCORE collector group at the draw | Who works the account today |

**Measure.** For each item, the gap between the two group averages divided by the usual spread between customers
(standardised difference). 0.1 means the groups differ by a tenth of that spread.

**Limit.** 0.1 is the usual standard, but chance gaps are larger in small draws: a monthly loans draw of about 900
customers would fail 0.1 almost every time. The limit is therefore the larger of 0.1 and 2.6 times the gap expected
by chance for that draw size:

| Draw | Limit | Passes at first try |
|:--|--:|--:|
| Cards, launch | 0.10 | about 100 % |
| Cards, monthly | 0.10 | 77-83 % |
| Loans, launch | 0.11-0.12 | 81-88 % |
| Loans, monthly | 0.20-0.23 | 82-87 % |

**If a draw fails**, it is repeated with the next code word from a list fixed before launch, and the code word used
is recorded. Fixing the list in advance keeps the draw random.

A further 42-44 characteristics (balance, salary, product, demographics and others) are reported at launch for
information. In the October test draw the largest gap on the checked items was 0.042 for cards and 0.091 for loans.

### A3. Outcome coding

Each account is read at the month end after the draw (T+1) and weighted by its principal at the draw:

| Account at T+1 | Counts as |
|:--|:--|
| Same or better bucket | Resolved |
| Closed by full payment or by settlement | Resolved |
| Worse bucket | Not resolved |
| Written off | Not resolved |
| Moved to legal | Not resolved |

- When more than one applies, write-off comes first, then legal, settlement, closure, bucket.
- A write-off entered after the month end but dated earlier still counts: the draw could not see it.
- Card data records no closures or settlements, and a card paid up stays open, so cards are read on the bucket only.
- Every customer counts in the group they were drawn into, whether or not the strategy reached them.

**Reads after the first month** (the cards launch group in February, the 3-month follow-up) include everyone drawn,
wherever they are by then: below 61, past 180, closed or written off. Reading only customers still at 61-180 would
compare different customers in the two groups, because the strategy changes who stays.

**Money** is the total paid by the customer in the 3 months after the draw, capped at AED 9,000 for cards and AED
37,000 for loans (top 1 % over July-October) so that a few very large payments cannot decide the result.

### A4. CUPED: removing predictable noise

Some customers are much more likely to resolve than others whatever the strategy, for example those who paid last
month. This difference between customers is the same in both groups on average, but it blurs the comparison: the
95 % range around the uplift is wider than it needs to be. CUPED removes the part of each outcome that was
predictable at the draw.

1. Take each customer's history at the draw (x): resolved last month, amount paid in the draw month, principal tier,
   UC1 reading on file, cell.
2. On both groups together, fit a regression of the outcome (y) on that history. Its coefficients are θ.
3. Adjust each outcome:

<p class="formula">y adjusted = y − θ × (x − average x over all customers)</p>

The two groups are then compared on the adjusted outcome instead of the raw one.

Example with one history variable: 30 % of customers resolved last month and θ = 0.4. A customer who resolved last
month gets 0.4 × 0.7 = 0.28 taken off their outcome; one who did not gets 0.4 × 0.3 = 0.12 added. The expected
outcome no longer depends on last month, so the noise it caused is gone.

The history is fixed before the draw, so both groups have the same average history up to chance. The adjustment
therefore cannot create or remove an uplift; it only narrows the range. On cards it lowers the smallest detectable
uplift from 2.5 to 1.8 points, the same gain as doubling the customers. The plain difference is reported next to the
adjusted one.

### A5. A/A test

To check the method before using it, it was run 200 times per product on July-October 2026 history, where both
"groups" had today's allocation and the true uplift is zero. Each run made a new random split with the balance check
and produced a readout.

| | Read | Average uplift | Runs showing an uplift (should be about 5 %) | Range width vs real spread (should be about 1) |
|:--|:--|--:|--:|--:|
| Cards | One month after the draw | -0.03 pts | 2.5 % | 1.06 |
| Cards | Launch group, 3 months | -0.01 pts | 4.5 % | 0.96 |
| Loans | One month after the draw | +0.25 pts | 4.5 % | 1.08 |
| Loans | Launch group, 3 months | +0.10 pts | 2.0 % | 1.26 |

The method finds no uplift where there is none, false alarms stay at or below 5 %, and the reported ranges are right
or slightly wide (loans 3 months). The balance check repeated 10 % of card and 19 % of loan draws. The cards launch
group's February read was not tested separately; it uses the same rule.

### A6. Limits

- **Shared collectors.** The same collectors and agencies work both groups. If the strategy changes their workload,
  held-back customers are affected too, which narrows the measured difference.
- **91-180 at launch.** These customers switch to the persona strategy midway through their delinquency. After
  rollout they would have had it from 61, so the pilot may understate the effect at 91-180.
- **Running plans.** Excluded customers are found in DCORE's plan records. The plan type codes (PRA, DPS, PR, RGL)
  are not yet translated, so until they are, every plan that is not cancelled and has an instalment due counts as
  running, whatever its type. The history also lacks plans that were cancelled later, so the live draw will leave
  out more customers than the backtest did, and the rates in section 4 will move slightly.

## Appendix B. Review questions

| Question | Answer |
|:--|:--|
| Measure per customer (worst account)? | The draw is per customer and each customer counts once in the ranges. 3 % of card and 4 % of loan customers have more than one account in the product. |
| Is a random draw enough when segments differ this much? | It is drawn within persona and band, and CUPED adjusts for history. |
| Balance on UC1 evidence? | All eligible customers are in, so evidence shares match the rollout. UC1 feeds the ability part of the persona; the request and dispute flags are in the balance check. |
| Compute the recommended action for everyone and draw within it? | Yes. The persona is computed for everyone, hidden from collectors, and the draw is within it. |
| Does the share whose action changes set the pilot size? | It sets the uplift to expect; every eligible customer is already in. |
| Leave out customers whose action cannot change? | Yes: deceased, loans in legal, running plans. Customers whose new action matches today's stay in, as they would after rollout. |
| Draw within collector? | No. The draw spreads collectors across both groups; collector group is in the balance check. |
| Is the group fixed? | Yes, for the whole pilot, including after leaving 61-180 and coming back. |
