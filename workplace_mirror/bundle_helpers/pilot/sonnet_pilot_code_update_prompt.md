# Pilot: final code updates before the January file

Repo `retail.collections.risk_profiling`, branch `feature/persona_finalisation`. The persona pilot design is final;
the signed-off text is attached at the end of this message and is the master. The pilot code (`assign.py`,
`read_pilot.py`, `run_pilot_design.py`, the snippet in `tmp_validation/pilot_sync/`) still differs from it in the
points below. Bring the code in line, then add two checks to one PROD run. You write the code in UAT; I run it in
PROD and commit the results; you then analyse them.

The first allocation file is built on 4 January from the 31 December snapshot, so `assign.py` must be ready for that.

## Changes (decided, do not reopen)

1. **Running plan = exclusion rule.** Replace the "status L, instalments open" rule. A customer is on a running plan
   when any of their accounts has a DCORE plan that is not cancelled at the draw and has at least one instalment due
   after the draw month end, any plan type (the type codes PRA / DPS / PR / RGL are not translated yet). Read it from
   the same DCORE plan and instalment datasets that payment credibility (A3) reads, with the same cancelled /
   instalment logic, so the pilot and the persona agree. Store the plan status at the draw in the register.
2. **Re-entry.** Each monthly draw takes every eligible customer not yet in the register: new arrivals and customers
   excluded earlier whose plan has ended or broken. Confirm the code does this (not "new to 61-180" only).
3. **Write-offs.** A write-off recorded by the month-end read counts as not resolved whatever its date, including dates on or before
   the draw. Do not exclude cards written off at T before the draw: the spine cannot see them then.
4. **Balance check.** Remove team change (the persona-team stand-in) from the re-draw set and from the reports. The
   re-draw set is: the persona's five parts, request flag, dispute flag, resolved last month, amount paid in the draw
   month, open promise, DCORE collector group at the draw. Limit max(0.1, 2.6 SE) per draw, code-word list fixed in
   advance, as now.
5. **Monthly persona in the persona group.** The group is fixed at the draw for the whole pilot. Each month the
   allocation file gives persona-group customers the strategy of their latest persona; held-back customers get
   today's allocation. Customers who left 61-180 and came back keep their group (never redrawn). Past 180 the
   persona group's handling is not decided yet: make it a parameter (`persona_180_plus: persona | today`), default
   `today`, and flag it in the summary.
6. **Main measure = monthly rate of each group's book** (replaces the once-per-customer T+1 read and the "cards
   launch group read on February" rule). For month m and group g: book = drawn customers at 61-180 at the start of
   m (any draw up to the previous month end), principal-weighted at the start of m; resolved = same or better bucket
   or closed by payment / settlement at the end of m; worse bucket (incl. past 180), write-off (recorded by the read,
   whatever its date) and legal = not resolved; precedence write-off, legal, settlement, closure, bucket. A plan
   agreed after the draw does not remove a customer. Decision months: cards Feb + Mar (January shown, part month),
   loans Feb + Mar + Apr. Breakdowns by persona / band / product **at the draw** are the fair splits; by current
   persona / band label them information only.
7. **95 % range by customer.** Customer-months are not independent: resample whole customers within cell (1,000
   bootstrap replicates; the pooled-months ratio and its CUPED version recomputed in each). CUPED uses draw-time
   history only (resolved last month, paid in the draw month, principal tier, UC1 reading on file, cell), never the
   state at the start of a later month.
8. **Held back runs as today.** Monthly, held-back group: contact attempts and contacts per account (DCORE) and its
   resolution rate, against the same measures for the whole eligible book in the three months before launch and in
   the same months a year earlier (use what the catalog holds; say which). Flag when the held-back group is clearly
   below its earlier level.
9. **Strategy followed.** Monthly, per group: share of accounts handled as their instructions say (team / placement
   in DCORE against the allocation file). If the catalog has no DCORE placement per account, leave a `TODO(sonnet)`
   and say what data is missing.
10. **Per-customer curve (information).** Per draw: share of principal resolved 1 and 2 months after the draw
    against the bucket at the draw, on everyone drawn wherever they are.
11. **Money guard.** Launch group only: money paid per customer in the 3 months after the draw, capped at AED 9,000
   (cards) and AED 37,000 (loans).
12. **Readout.** Monthly view per product (persona, held back, difference, held back before the pilot) and the
    decision readout on the decision months. Decision rule per product: the 95 % range of the CUPED resolution uplift
    lies above zero and the 95 % range of the money difference does not lie wholly below zero. Report the plain
    difference beside the CUPED one; bands (61-90, 91-180) and, for cards, yield levels as estimates with a range.

## Checks in the same PROD run (aggregates only)

- **K1. Running-plan rule.** Per product and month end Jul-Oct: customers excluded under the old rule (status L) and
  the new rule (item 1), their overlap, counts by plan type, and the resolution rate of each excluded group. The
  pilot-population rate (section 4 of the spec: cards 11.9 %, loans 19.5 %) under the new rule.
- **K2. Monthly measure, A/A and detection.** Simulate the pilot on history: launch draw at 31 Jul, monthly draws at
  31 Aug and 30 Sep (new eligible customers only, groups fixed per customer), book rate for September and October
  pooled (the two "full months", like Feb + Mar for cards). 200 A/A splits with the balance check: average uplift,
  share of runs showing an uplift, range width vs the real spread (customer bootstrap as in item 7). Smallest
  detectable uplift (80 % power, 5 % significance), CUPED and plain, overall, 61-90 / 91-180 at the draw and, for
  cards, yield levels; today's pooled rate. Also the same with customer-months treated as independent, to show the
  clustering effect. Loans: same, three months if history allows, else two and say so.

## Hard rules

- **No Spark test runs in UAT** (they always time out). Check with `py_compile`, black, ruff and pure-Python tests of
  the stats layer only. The PROD run is the Spark test; expect to fix errors from it.
- Data only through `catalog.load(...)`; no `spark.read`, no paths. `model_id = catalog.load("params:model_id")`,
  never hardcoded, and in every output filename. I switch `model_id` in `globals_dev.yml`; cc_60_180 runs first,
  rl_60_180 second (loans needs the cards register).
- Committed results are aggregates only. Hashed keys and the register go to the same `out_dir` outside the repo as
  before, never into git.
- No changes to Kedro pipelines, catalog or registry; only the pilot folders, `tmp_validation/`, the analysis plan,
  TASKS and the methodology document.

## Also

- Replace `pilot_design/pilot_methodology_grr.md` with the attached text, unchanged (the detection and A/A rows are
  updated after K2, not by you), and rebuild its html / pdf with
  the existing tooling (the section 4 table is raw HTML with colour classes `ok` / `risk` / `no`; keep it).
- Update `pilot_design/analysis_plan.md` and `docs/context/TASKS.md` (Q3, Q6) to match.

## Deliverables

1. Phase 1 (UAT): the code changes, the list of files changed, and the exact PROD command per model_id.
2. Phase 2 (UAT, after I commit `results_<model_id>.*`): `tmp_validation/pilot_final/summary.md`, at most 40 lines:
   K1 and K2 results with key numbers, the new section 4 detection rows and A6 A/A rows ready to paste, any figure that
   differs from the attached spec (old -> new, section), and anything in the code that still differs from the spec.

---

# Attached: the final spec

# Persona pilot: test design

*Cards and retail loans, 61-180 days past due · December 2026 · Figures from July-October 2026*

## Summary

<table class="sum">
<tr><td class="k">Question</td><td>Does allocating by persona resolve more delinquent balance than today's allocation by days-past-due bucket, without collecting less?</td></tr>
<tr><td class="k">Design</td><td>Random draw per customer when they first qualify: 80 % persona strategy, 20 % held back on today's allocation. The group never changes; in the persona group the strategy follows the latest persona each month.</td></tr>
<tr><td class="k">Main measure</td><td>Monthly resolution rate of each group's customers at 61-180. Decision on the full months: cards February-March, loans February-April</td></tr>
<tr><td class="k">Guards</td><td>Money collected must not fall. The held-back group must run as it does today</td></tr>
<tr><td class="k">Detectable</td><td>Cards +1.6 pts on 11.9 %. Loans +6.0 pts on 19.5 %</td></tr>
<tr><td class="k">Timing</td><td>Cards start in January, decision in April. Loans start in February, decision in May</td></tr>
</table>

## 1. Who is in

Every customer with a persona at 61-180 days past due at the month end, except:

- deceased customers;
- loans in legal;
- customers on a running settlement or restructure plan, meaning a DCORE plan not cancelled at the draw with an
  instalment still due (about 4 % of card customers, under 1 % of loan customers).

An excluded customer enters the draw in the first month they qualify. These rules apply at the draw only: once drawn,
a customer stays in the pilot whatever happens to them.

## 2. How customers are split

- At launch every eligible customer is drawn. Each later month the customers qualifying for the first time are
  drawn, mostly new arrivals at 61-90. This keeps each group's customers like the real book, with fresh 61-90
  customers every month.
- The draw is random within each persona and days-past-due band, so each holds back 20 %.
- A draw is used only if the two groups match on the characteristics in Appendix A2. Otherwise it is repeated with
  the next code word.
- The group never changes, also after a customer leaves 61-180 and comes back.
- Persona group: the strategy follows the customer's latest persona each month. Held-back group: today's allocation,
  unchanged. Collectors follow the instructions for each customer's group.
- Customers who pass 180 days during the pilot: the persona group's handling (180+ persona strategy or today's) is
  to be agreed before launch.
- Request and dispute customers follow their yield persona; their flags are recorded at the draw. Any special
  handling added later applies to the persona group only, from a recorded date.

## 3. What is measured

**Resolution rate.** Each month, for each group: the share of principal, among drawn customers at 61-180 at the start
of the month, in accounts that by the month end are in the same or a better bucket or were closed by payment or
settlement. Worse bucket, write-off and legal count as not resolved. This is the rate tracked today, computed on each
group's own customers.

Each group is a random share of the same customers and the same monthly arrivals, so the two monthly rates can be
compared directly: each shows what the whole book would do under that group's allocation.

**Decision period.** Cards: February and March together. January is shown but not used, because the first file goes
live only around 10-12 January. Loans: February to April.

**Money guard.** Money collected per customer in the 3 months after the draw, on the launch group, capped at AED 9,000
for cards and AED 37,000 for loans.

**Held back runs as today.** Collectors work both groups and their day is fixed. If persona customers take more of
it, held-back customers could get less than today and the uplift would look larger than it is. Each month the
held-back group's contact attempts and contacts per account, and its resolution rate, are compared with the same
measures before the pilot. If the held-back group falls clearly below its earlier level, the uplift is reported as an
upper bound.

**Strategy followed.** Each month, per group, the share of accounts handled as their instructions say. The result
stands either way, as the strategy was actually run; a low share explains a small uplift.

**Decision rule.** The strategy passes if the 95 % range of the resolution uplift lies above zero and the 95 % range of
the money difference does not lie wholly below zero.

Today's rate is 11.9 % for cards and 19.5 % for loans. Including the customers on running plans, who are left out, it
is 13.3 % and 20.7 %.

## 4. What the pilot can detect

<table class="detect">
<tr><th>Level</th><th class="n">Customers</th><th class="n">Today</th><th class="n">Smallest detectable change</th><th class="n">Relative to today</th></tr>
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

Resolution: all three monthly draws, each customer read one month after their draw. Money: launch group, 3 months.
80 % power, 5 % significance. New customers arrive at 61-90, so the 91-180 figures rest mostly on the launch group.
The monthly measure counts most customers in two months, so its detectable changes are expected to be similar or
smaller; the resolution rows are replaced when that calculation is back.

**Proposed:** decide on the overall resolution rate per product. Show the card bands and yield levels as estimates
with a range, and read loans as a direction.

## 5. Timeline

| | Cards | Loans |
|:--|:--|:--|
| Launch draw | 31 Dec, live around 10-12 Jan | 31 Jan, live around 3-4 Feb |
| Monthly draws | 31 Jan, 28 Feb, each live around the 3rd-4th | 28 Feb, 31 Mar |
| Monthly rate shown | January (part month), February, March | February, March, April |
| Decision months | February + March | February + March + April |
| Money read (launch group) | 31 Mar | 30 Apr |
| Decision | April | May |

## 6. Running the pilot

Each month we check that 20 % of each draw is held back, no customer has changed group, each new draw matches,
the held-back group runs as today and each group was handled as its instructions say. Both groups run through the same
months, Ramadan (about 8 February to 9 March) included. Results are reported monthly; the decision is taken only on
the decision months.

Monthly view, cards (illustrative values):

| Month | Persona strategy | Held back (today's allocation) | Difference | Held back before the pilot |
|:--|--:|--:|--:|--:|
| January (part month) | 12.2 % | 11.9 % | +0.3 pts | 12.0 % |
| February | 13.4 % | 11.8 % | +1.6 pts | 11.7 % |
| March | 14.0 % | 11.9 % | +2.1 pts | 12.1 % |

Decision readout (illustrative values):

| | Persona strategy | Held back (today's allocation) | Difference | 95 % range | Reading |
|:--|--:|--:|--:|:--|:--|
| Cards, resolution, Feb-Mar | 13.7 % | 11.9 % | +1.8 pts | +0.6 to +3.0 | uplift |
| Cards, money per customer | AED 446 | AED 436 | +AED 10 | -37 to +57 | not lower |
| Loans, resolution, Feb-Apr | 20.0 % | 19.4 % | +0.6 pts | -3.7 to +4.9 | not clear |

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
  Nothing in it changes after the draw; the persona used for the strategy is recomputed every month.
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

Each month, every account of a customer in the group's book is read at the month end and weighted by its principal at
the start of the month:

| Account at the month end | Counts as |
|:--|:--|
| Same or better bucket | Resolved |
| Closed by full payment or by settlement | Resolved |
| Worse bucket, including past 180 | Not resolved |
| Written off | Not resolved |
| Moved to legal | Not resolved |

- When more than one applies, write-off comes first, then legal, settlement, closure, bucket.
- A write-off entered after the month end but dated earlier still counts: the draw could not see it.
- Card data records no closures or settlements, and a card paid up stays open, so cards are read on the bucket only.
- Every customer counts in the group they were drawn into, whether or not the strategy reached them.

**The book.** Each month a group's book is its drawn customers at 61-180 at the start of the month. Customers who
leave (below 61, past 180, closed, written off, legal) leave the book; if they return to 61-180 they return in their
group. A plan agreed after the draw does not remove a customer: the persona strategy may itself lead to more plans,
so removing them would favour one group.

**Breakdowns.** By persona, band and product at the draw, the comparison is fair, because the draw is random within
them. By persona or band at the start of a later month it is for information only, because the strategy itself
changes who ends up where.

**Per-customer curve (information).** For each draw, the share of principal resolved one and two months after the
draw, against the bucket at the draw, read on everyone drawn wherever they are by then (below 61, past 180, closed or
written off). It shows whether the effect builds up per customer.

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

Only history from before the draw is used, also in later months. A customer's bucket or persona at the start of a
later month is already shaped by the strategy; adjusting for it would remove part of the effect.

The history is fixed before the draw, so both groups have the same average history up to chance. The adjustment
therefore cannot create or remove an uplift; it only narrows the range. On cards it lowers the smallest detectable
uplift from 2.5 to 1.8 points, the same gain as doubling the customers. The plain difference is reported next to the
adjusted one.

### A5. 95 % range

The same customer appears in several months, and their months are linked: a customer who did not pay in February often
does not pay in March. The range is therefore computed by resampling whole customers within each cell (1,000 times),
not single months. Treating each month as a separate customer would make the range too narrow and show uplifts that
are not there.

### A6. A/A test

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
or slightly wide (loans 3 months). The balance check repeated 10 % of card and 19 % of loan draws. These runs read each
customer once; the run for the monthly measure (groups fixed per customer, monthly draws, customer resampling)
replaces the resolution rows when it is back.

### A7. Limits

- **Shared collectors.** The same collectors and agencies work both groups, each by its own instructions. Their time
  is fixed, so extra effort on persona customers could come out of held-back customers' time and make the uplift look
  larger. The held-back check in section 3 watches for this. After rollout there is no held-back group to take time
  from, so the real gain can be somewhat smaller than the measured one.
- **January.** The cards file goes live around 10-12 January, so January has about three weeks of the strategy and is
  left out of the decision.
- **91-180 at launch.** These customers switch to the persona strategy midway through their delinquency. After
  rollout they would have had it from 61, so the pilot may understate the effect at 91-180.
- **Running plans.** Excluded customers are found in DCORE's plan records. The plan type codes (PRA, DPS, PR, RGL)
  are not yet translated, so until they are, every plan that is not cancelled and has an instalment due counts as
  running, whatever its type. The history also lacks plans that were cancelled later, so the live draw will leave
  out more customers than the backtest did, and the rates in section 4 will move slightly.

## Appendix B. Review questions

| Question | Answer |
|:--|:--|
| Measure per customer (worst account)? | The draw is per customer and the ranges resample customers. 3 % of card and 4 % of loan customers have more than one account in the product. |
| Is a random draw enough when segments differ this much? | It is drawn within persona and band, and CUPED adjusts for history. |
| Balance on UC1 evidence? | All eligible customers are in, so evidence shares match the rollout. UC1 feeds the ability part of the persona; the request and dispute flags are in the balance check. |
| Compute the recommended action for everyone and draw within it? | Yes. The persona is computed for everyone every month and the draw is within it; the held-back group's persona is not used for its allocation. |
| Does the share whose action changes set the pilot size? | It sets the uplift to expect; every eligible customer is already in. |
| Leave out customers whose action cannot change? | Yes: deceased, loans in legal, running plans. Customers whose new action matches today's stay in, as they would after rollout. |
| Draw within collector? | No. Every collector works both groups, so collector differences hit both equally; collector group is in the balance check. |
| Is the group fixed? | Yes, for the whole pilot, including after leaving 61-180 and coming back. The persona group's strategy follows the latest persona. |
| Why not follow only the launch group? | New arrivals at 61-90 would be missing after the first month, and a closed group thins out to customers who did not resolve. Monthly draws keep each group like the real book. |
