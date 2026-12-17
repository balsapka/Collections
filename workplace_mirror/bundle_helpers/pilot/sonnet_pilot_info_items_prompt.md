# Pilot: information-on-file items in the balance check and the readout (Sonnet)

Repo `retail.collections.risk_profiling`, branch `feature/persona_finalisation`. After a review with the team, the
balance check gets four new items about how much information we hold on a customer, and the readout gets matching
splits. The spec attached below is the master (A2 table and section 4 changed); replace
`pilot_design/pilot_methodology_grr.md` with it, unchanged, and rebuild its html / pdf.

## Changes (decided)

1. **New balance items**, all as at the draw (month end), per customer:
   - transcripts UC1 holds for the customer in the 90 days before the draw (count, from the UC1 data the persona
     already reads);
   - agent remarks in DCORE in the 90 days before the draw (yes / no);
   - number of the customer's open accounts in the product, and whether they also have the other product at 61-180
     (one vs both products);
   - persona parts missing: how many of the five persona parts are Unknown or missing.
   Add them to the re-draw set and the register. Same limit rule (max(0.1, 2.6 SE)); skip an item with no spread in a
   draw. Say which datasets and fields you used; if one item has no source, leave a `TODO(sonnet)` and say so.
2. **Not in CUPED.** Do not add these items to the CUPED history.
3. **Readout splits** (information, estimates with a 95 % range from the same customer bootstrap, no significance
   test): one vs both products; rich vs sparse information (any transcript or remark in the 90 days vs none);
   persona parts missing 0 vs 1 or more. All as at the draw.

## Check in one PROD run (aggregates only)

On the existing Jul-Oct simulation: first-try balance pass rates per product and draw type (launch, monthly), old
item set vs new, 200 draws each; draws that never pass in 200; the largest standardised gap per new item in the
October test draw; share of customers in each readout split per product.

## Hard rules

- No Spark test runs in UAT: `py_compile`, black, ruff and the existing pure-Python tests only. The PROD run is the
  Spark test.
- Data only through `catalog.load(...)`; `model_id = catalog.load("params:model_id")`, in every output filename;
  cc_60_180 first, rl_60_180 second.
- Committed results are aggregates only; register and hashed keys stay in `out_dir`, never in git.
- No pipeline, catalog or registry changes.

## Deliverables

1. Phase 1: code changes, files changed, PROD command per model_id.
2. Phase 2 (after I commit the results): `tmp_validation/pilot_final/summary_info_items.md`, at most 20 lines: the
   source of each item, pass rates old -> new, never-passing draws, largest gaps, split shares, and anything that
   changes a figure in the spec (old -> new, section).

---

# Attached: the final spec

# Persona pilot: test design

*Cards and retail loans, 61-180 days past due · December 2026 · Figures from July-October 2026*

## Summary

<table class="sum">
<tr><td class="k">Question</td><td>Does allocating by persona resolve more delinquent balance than today's allocation by days-past-due bucket, without a clear fall in money collected?</td></tr>
<tr><td class="k">Design</td><td>Each customer is drawn once, when first eligible: 80 % get the persona strategy, 20 % form the control group on today's allocation by DPD bucket. The group never changes; the persona group's strategy follows the latest persona each month.</td></tr>
<tr><td class="k">Main measure</td><td>Monthly resolution rate, principal-weighted, of each group's accounts at 61-180, pooled over the decision months: cards February-March, loans February-April</td></tr>
<tr><td class="k">Guards</td><td>Money collected must not show a clear fall. Collector effort on control customers is checked each month</td></tr>
<tr><td class="k">Detectable</td><td>Cards +1.8 pts on 11.2 %, loans +5.3 pts on 19.4 %</td></tr>
<tr><td class="k">Timing</td><td>Cards start in January, decision in April. Loans start in February, decision in May</td></tr>
</table>

## 1. Who is in

Every customer with a persona at 61-180 days past due at the month end, except:

- deceased customers;
- loans in legal;
- customers on a running settlement or restructure plan: a DCORE settlement plan on any of their accounts, not
  cancelled or broken and with an instalment still due.

Together these leave out 5-9 % of card customers (mostly plans) and 6-7 % of loan customers (mostly legal).

These rules are checked once, when a customer first reaches 61-180. A customer left out then is drawn at the first
later month end when they are at 61-180 and no rule applies. A loan in legal is left out on its own; the customer's
other products stay in.
Once drawn, a customer keeps their group whatever happens to them.

## 2. How customers are split

- At launch every eligible customer is drawn. Each later month, customers eligible for the first time are drawn,
  mostly new arrivals at 61-90.
- The draw is random within each combination of product, yield persona and 30-day DPD band, and puts one in
  five customers in each into control. It is used only if the two groups match (Appendix A2); otherwise it is repeated.
- **Persona group:** each month, the strategy of the customer's latest persona, for accounts at 61-180 in products
  whose pilot has started. **Control group:** today's allocation. Below 61 both groups get today's handling.
  Collectors follow the instructions for each customer's group.
- Past 180, both groups get today's handling until the 180+ pilot starts.
- Request and dispute customers follow their yield persona; their flags are recorded at the draw. Special handling
  added later applies to the persona group only, from a recorded date.

## 3. What is measured

**Resolution rate.** Each month, for each group, take the group's accounts at 61-180 at the start of the month (its
*book*). The rate is the share of their principal in accounts that did not roll to a worse bucket by the month end,
or (loans) were closed by payment, settled or restructured. Staying in the same bucket, which takes a payment,
counts as resolved.

**Decision months.** Cards February and March; January is shown but not used, because the file goes live only around
10-12 January. Loans February to April. The decision months are combined into one rate per group.

**Money guard.** Money paid per customer of the launch group in the 3 months after the draw (for cards January counts
in full). Each customer's 3-month total is capped at AED 9,000 for cards and AED 37,000 for loans so a few very large
payments cannot decide it. Only the launch group has 3 months of payments by the decision.

**Decision rule.** The strategy passes if the 95 % range of the resolution uplift is wholly above zero and the 95 %
range of the money difference is not wholly negative. The 95 % range is the span the true difference very likely lies
in, given chance (Appendix A5). Both use the difference after removing predictable noise (CUPED, Appendix A4); the
plain difference is shown beside it.

**Checks on how the pilot runs.** Collectors work both groups within a fixed day, so the persona strategy can take
time from control customers or, by moving accounts to other teams, free time for them. Each month:

- *Control worked as today:* contact attempts and contacts per control account, against its own level in the three
  months before launch, compared with the path random sets of 61-180 accounts followed after earlier month ends
  (this includes normal ageing and seasonal swings). If control effort falls outside that normal range, the uplift
  is reported as a maximum; if it rises outside it, as a minimum.
- *Strategy followed:* per group, the share of accounts handled as their instructions say. The result stands either
  way; a low share explains a small uplift.

After rollout no control group shares collectors' time, so the real gain can differ somewhat.

Today's rate on this definition is 11.2 % for cards and 19.4 % for loans. Counting everyone at 61-180 and reading
the bucket only gives 13.3 % and 20.7 %; the gap is mainly running plans for cards (they resolve often) and write-offs
and legal for loans. Customers who agree a plan after the draw stay in, so both pilot groups will run a little higher.

## 4. What the pilot can detect

<table class="detect">
<tr><th>Level</th><th class="n">Customers at launch</th><th class="n">Today</th><th class="n">Smallest detectable change</th><th class="n">Relative to today</th></tr>
<tr class="grp"><td>Cards, resolution</td><td class="n">16,975</td><td class="n">11.2 %</td><td class="n">+1.8 pts</td><td class="n ok">16 %</td></tr>
<tr><td>&nbsp;&nbsp;61-90 days</td><td class="n">5,639</td><td class="n">11.6 %</td><td class="n">+2.3 pts</td><td class="n risk">20 %</td></tr>
<tr><td>&nbsp;&nbsp;91-180 days</td><td class="n">11,336</td><td class="n">10.6 %</td><td class="n">+3.3 pts</td><td class="n risk">31 %</td></tr>
<tr><td>&nbsp;&nbsp;High Yield</td><td class="n">2,319</td><td class="n">26.7 %</td><td class="n">+7.9 pts</td><td class="n risk">30 %</td></tr>
<tr><td>&nbsp;&nbsp;Medium Yield</td><td class="n">4,253</td><td class="n">16.4 %</td><td class="n">+4.8 pts</td><td class="n risk">29 %</td></tr>
<tr><td>&nbsp;&nbsp;Low Yield</td><td class="n">6,172</td><td class="n">6.8 %</td><td class="n">+2.5 pts</td><td class="n risk">36 %</td></tr>
<tr><td>&nbsp;&nbsp;Zero Yield</td><td class="n">4,231</td><td class="n">4.9 %</td><td class="n">+2.1 pts</td><td class="n no">42 %</td></tr>
<tr><td>Cards, money per customer</td><td class="n">16,975</td><td class="n">AED 389</td><td class="n">-AED 73</td><td class="n ok">19 %</td></tr>
<tr class="grp"><td>Loans, resolution</td><td class="n">3,403</td><td class="n">19.4 %</td><td class="n">+5.3 pts</td><td class="n risk">27 %</td></tr>
<tr><td>&nbsp;&nbsp;61-90 days</td><td class="n">1,239</td><td class="n">22.7 %</td><td class="n">+7.7 pts</td><td class="n risk">34 %</td></tr>
<tr><td>&nbsp;&nbsp;91-180 days</td><td class="n">2,164</td><td class="n">15.2 %</td><td class="n">+6.6 pts</td><td class="n no">43 %</td></tr>
<tr><td>Loans, money per customer</td><td class="n">3,403</td><td class="n">AED 3,325</td><td class="n">-AED 731</td><td class="n risk">22 %</td></tr>
</table>

<p class="key"><span class="ok">under 20 %: realistic</span><span class="risk">20-40 %: needs a large effect</span><span class="no">over 40 %: unlikely to show</span></p>

Detectable means an 80 % chance of seeing a real change of that size, with a 5 % chance of a false alarm. The decision
is one test per product; the band and yield rows show each split on its own, for planning, not as further tests.
Resolution rows: the monthly measure run on August-October 2026; money: launch group, 3 months. New customers arrive at 61-90,
so the 91-180 figures rest mostly on the launch group.

**Proposed:** decide on the overall resolution rate per product; for loans expect a direction more than a firm result.
Show as estimates with a range, not tests: bands, card yield levels, one vs both products, and rich vs sparse
information on file, all as at the draw.

## 5. Timeline

| | Cards | Loans |
|:--|:--|:--|
| Launch draw | 31 Dec, live around 10-12 Jan | 31 Jan, live around 3-4 Feb |
| Monthly draws | 31 Jan, 28 Feb, then monthly; each live around the 3rd-4th | 28 Feb, 31 Mar, then monthly |
| Months shown | January (part month), February, March | February, March, April |
| Decision months | February + March | February + March + April |
| Money read (launch group) | 31 Mar | 30 Apr |
| Decision | April | May |

## 6. Running the pilot

Each month we also confirm that the new draw put one in five into control and matches, and that no customer changed group.

Cards readout (illustrative values):

| | Persona strategy | Control (today's allocation) | Difference | CUPED difference | 95 % range |
|:--|--:|--:|--:|--:|:--|
| January (part month) | 11.6 % | 11.3 % | +0.3 pts | +0.2 pts | |
| February | 12.9 % | 11.1 % | +1.8 pts | +1.7 pts | |
| March | 13.3 % | 11.3 % | +2.0 pts | +1.9 pts | |
| **February + March (decision)** | **13.1 %** | **11.2 %** | **+1.9 pts** | **+1.8 pts** | **+0.5 to +3.1** |
| Money per customer, launch group | AED 399 | AED 389 | +AED 10 | +AED 8 | -43 to +59 |

## Appendix A. Method

### A1. Draw

- **Cells.** Customers are grouped by product × yield persona (High, Medium, Low, Zero) × band (61-90, 91-120,
  121-150, 151-180), taken from their lead account (largest principal): 16 cells per product. The smallest at launch,
  loans High Yield 151-180, has 22 customers.
- **Order.** Within each cell, customers are put in a random order built from their CIF and a code word (SHA-256
  hash), so the split can be rebuilt and audited and nobody can steer it. From a start set by the code word, every
  fifth customer goes to control.
- **Register.** For every customer drawn: CIF, group, draw month, code word, cell, request and dispute flags, plan
  status. It never changes after the draw.
- **One group per customer.** A customer's first draw fixes their group for all products. Cards are drawn first, so a
  loan customer already drawn through a card keeps that group, and a loans cell has about, not exactly, one in
  five in control. They count in the loans draw that takes in their loan, but their loan's history for CUPED is taken at their
  first draw, before any strategy reached them. The same applies to a card that reaches 61-180 after a loan draw.

### A2. Balance check

Chance can still put more of one kind of customer in one group, so each draw is checked before its file goes out:

| Checked | Why |
|:--|:--|
| Persona parts: deterioration, location, reachability, payment credibility, ability (includes UC1) | They decide the strategy's action |
| Request and dispute flags | May get their own handling later |
| Resolved and amount paid in the month before the draw, open promise | The strongest predictors of resolution |
| DCORE collector group at the draw | Who works the account today |
| Information on file: transcripts and agent remarks (last 90 days), number of accounts, persona parts missing | How well the strategy works may depend on it |

For each item, the gap between the two group averages is divided by how much customers usually differ on it (the
standardised difference). The usual limit is 0.1. Small draws show larger gaps by luck (a monthly loans draw of about
900 would fail 0.1 almost every time), so the limit is 2.6 times the typical luck gap at that draw size, never below
0.1. The table shows how often a random draw passes at the first try:

| Draw | Limit | Passes at first try |
|:--|--:|--:|
| Cards, launch | 0.10 | 100 % |
| Cards, monthly | 0.10-0.11 | 80-83 % |
| Loans, launch | 0.11-0.12 | 84 % |
| Loans, monthly | 0.23 | 82-84 % |

A failed draw is repeated with the next code word from a list fixed before launch, so nobody can pick a split. If
none of 200 passes, the best is used and reported; this happened only in 0.5-2 % of test draws, where customers
already grouped through their other product break the limit.

### A3. Outcome coding

Each month every account in a group's book is read at the month end and counts by its principal at the start of the
month.

| Account at the month end | Counts as |
|:--|:--|
| Same or better bucket | Resolved |
| Closed by full payment, settled or restructured (loans) | Resolved |
| Worse bucket, including past 180 | Not resolved |
| Written off, or in legal at the read | Not resolved |

- Order when several apply: write-off, legal, restructure, settlement, closure, bucket.
- A write-off counts in the first monthly read that shows it, whatever date it carries.
- Written-off, legal and closed accounts leave the book for good; a closure with a DCORE plan agreed before it counts
  as settled. A restructure counts in the month it happens; after that the account is treated like any other.
- Any other account that is at 61-180 at a later month start is in that month's book, in the customer's group.
- An account with no month-end record is left out of that month (0.7 % of loans in October).
- Cards have no closures in the data (a paid-up card stays open), and card plans are not used as an outcome while
  their codes are not decoded (they still exclude at the draw): cards are read on bucket, write-off and legal only.
- A plan agreed after the draw removes no one, because the persona strategy may itself lead to more plans.
- Results split by persona, band or product **as they were at the draw** are fair comparisons. Splits by a later
  month's persona or band are for information only, because the strategy itself changes who ends up where.

**Money** is the cash paid on the customer's accounts that were at 61-180 at the draw; waived amounts are neither added nor deducted.
The caps bind on about 1 % of card and 1.3 % of eligible loan customers (July-August).

### A4. CUPED: removing predictable noise

Some customers are far more likely to resolve than others whatever the strategy, for example those who paid last
month. This makes the result noisy and the 95 % range wide. CUPED takes out the part of each customer's result that
could be predicted before the draw.

1. **History (x)**, known at the draw: resolved in the month before the draw (0 for a new arrival, who just rolled
   in), amount paid in the month before the draw, principal tier, UC1 reading on file, draw month and cell.
2. **Result (y)** for each customer, counted once: for resolution, their resolved principal and their principal in
   the book, each added up over the decision months (zero if never in a book); for money, the capped amount paid. All
   customers taken in by the draws up to the last one that feeds the decision months are included (cards 28 Feb,
   loans 31 Mar), whichever draw set their group.
3. On both groups together, a regression finds θ: how strongly each history item predicts the result. Then adjust:

<p class="formula">y adjusted = y − θ × (x − average x over all drawn customers)</p>

Example with one history item, x = 1 if the customer resolved last month, else 0. With 30 % at x = 1 and θ = 0.4,
0.4 × (1 − 0.3) = 0.28 is taken off the results of those who resolved and 0.4 × 0.3 = 0.12 added to the others. This
removes the first group's head start and the second's handicap.

The adjustment does not tilt the result towards either group: the history was fixed before the draw and every drawn
customer is included. Nothing the strategy can change (a later bucket, persona or who is still in the book) is used.
On the earlier one-month card backtest it gained about as much as doubling the customers.

### A5. 95 % range and A/A test

To see how much the uplift varies by luck, the whole calculation, CUPED included, is redone 1,000 times. Each time
the same number of customers is re-picked at random from the drawn ones, so some appear twice and some not at all
(the bootstrap), within each draw, cell and group (cells with fewer than 5 control customers combined by band). The
middle 95 % of the 1,000 uplifts is the range.

A copy always takes all of a customer's months together. Their months are linked (one who did not pay in February
often does not pay in March), so picking months one by one would make the range too narrow and show false uplifts.

**A/A test.** Both groups get the same treatment, so a sound method should rarely find an uplift. The whole method was
run 200 times per product on July-October 2026 history, with both groups on today's allocation:

| | Average uplift | Runs whose range excludes zero (should be about 5 %) | Our range width vs the true luck spread (should be about 1) |
|:--|--:|--:|--:|
| Cards | 0.00 pts | 5.0 % | 1.03 |
| Loans | +0.06 pts | 9.0 % | 0.92 |

The loans range is slightly narrow, so it is widened by 1.09 (1 / 0.92) to bring false alarms back to about 5 %.

### A6. Limits

- **Second product.** A drawn customer's other product can reach 61-180 later partly because of the first product's
  strategy, so results are also shown without these late entries.
- **91-180 at launch.** These switch strategy midway, not from 61, so the pilot may understate the effect there.
- **Running plans.** DCORE plan codes are not yet decoded. Plans with status B resolve like customers with no plan
  (11-25 %), so they are read as broken and stay in; every plan type counts. The backtest shares rise each month
  partly because cancellations are known only as of today; the live draw is exact.
