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
   after the draw month end, any plan type (plan status B / L / S / C and type codes are not decoded yet). Read it from
   the same DCORE plan and instalment datasets that payment credibility (A3) reads, with the same cancelled /
   instalment logic, so the pilot and the persona agree. Store the plan status at the draw in the register.
2. **Re-entry and one group per customer.** Each monthly draw takes every eligible customer not yet in the register:
   new arrivals and customers excluded earlier whose plan has ended or broken. Confirm the code does this (not "new to
   61-180" only). One group per customer across products: the first draw that takes a customer sets it; cards are
   drawn before loans each month end. A product that reaches 61-180 later inherits the group, after its own
   exclusions are checked when it first qualifies. The every-fifth rule and re-draws assign only newly drawn
   customers; inherited customers keep their group. For them the balance-check and CUPED history (x) is taken at the
   month end of their first draw (before any strategy reached them; use an "inherited" indicator in place of the
   product cell in x). Otherwise they are treated as drawn by the loans draw that first books their loan: its cell,
   draw month, bootstrap stratum and money window (loans launch: Feb-Apr). The loans balance check covers everyone in
   the draw, inherited included, and its limit uses that count; re-draws move only the newly assigned. A drawn customer's product
   that reaches 61-180 later is checked only for legal. Inherited loan customers count in the loans book, the loans
   launch group (money) and CUPED. Cards are read on bucket, write-off and legal only (card plans are not exits). Check both directions (card first, loan first).
3. **Write-offs.** A write-off counts as not resolved in the first monthly read that shows it, whatever its date,
   including dates on or before the draw. Do not exclude cards written off before the draw: the spine cannot see them
   then. Written-off, legal and closed accounts leave the book for good (settled = a closure with a DCORE plan
   authorised on or before it, as the code has it). A restructure counts as resolved in the month it happens; afterwards the account is read like any other (in the book whenever it is at
   61-180 at a month start). An account with no month-end snapshot is left out of that month, as now.
4. **Balance check.** Remove team change (the persona-team stand-in) from the re-draw set and from the reports. The
   re-draw set is: the persona's five parts, request flag, dispute flag, resolved last month, amount paid in the draw
   month, open promise, DCORE collector group at the draw. Limit max(0.1, 2.6 SE) per draw, code-word list fixed in
   advance, as now; skip items with no spread in a draw (e.g. open promise for loans, if always zero).
5. **Monthly persona in the persona group.** The group is fixed at the draw for the whole pilot. Each month the
   allocation file gives persona-group customers the strategy of their latest persona; held-back customers get
   today's allocation. Customers who left 61-180 and came back keep their group (never redrawn). Past 180 the
   persona group's handling is not decided yet: make it a parameter (`persona_180_plus: persona | today`), default
   `today`, and flag it in the summary.
6. **Main measure = monthly rate of each group's book** (replaces the once-per-customer T+1 read and the "cards
   launch group read on February" rule). For month m and group g: book = drawn customers at 61-180 at the start of
   m (any draw up to the previous month end): their accounts in the product at 61-180 then, principal-weighted at
   the start of m; resolved = same or better bucket, or (loans) closed paid, settled or restructured at the end of m;
   worse bucket (incl. past 180), write-off (item 3) and legal = not resolved; precedence written off, legal,
   restructured, settled, closed paid, bucket (as the code has it). Cards: bucket, write-off and legal only. A plan
   agreed after the draw does not remove a customer. Decision months: cards Feb + Mar (January shown, part month),
   loans Feb + Mar + Apr. Breakdowns by persona / band / product **at the draw** are the fair splits; by current
   persona / band label them information only.
7. **CUPED and 95 % range on customers.** Per customer whose product was booked by a draw up to the last one feeding
   the decision months (cards 28 Feb, loans 31 Mar), whichever draw set their group, inherited customers included: N = resolved principal and D = book
   principal summed over the decision months (0 if never in a book). Group rate = sum N / sum D. CUPED on the ratio
   via linearisation: L = (N - R * D) / mean(D), R = pooled ratio; regress L on draw-time history x (resolved last
   month, 0 for new arrivals; paid in the draw month; principal tier; UC1 reading on file; draw month and cell) on
   both groups together; uplift = difference of adjusted L means (equals the rate difference to first order). Never
   use a later-month bucket, persona or book membership as x. Range: bootstrap 1,000 times resampling whole customers
   within draw x cell x group (cells with fewer than 5 held-back customers merged into draw x band x group),
   refitting CUPED each time. Also show the result without late second-product entries (a drawn customer's other
   product reaching 61-180 after their first draw). Do the A/A and bootstrap in pandas / numpy on the
   per-customer frame collected from Spark (kept in `out_dir`, never in git).
8. **Held back worked as today.** Monthly, held-back group: contact attempts and contacts per account-month (DCORE),
   against the same measure for accounts meeting the same entry and exclusion rules in the three months before launch and in the same months a year
   earlier (baseline; it also had Ramadan) and the three months before launch (context); use what the catalog holds
   and say which. More than 10 % lower = uplift reported as an upper bound; more than 10 % higher = lower bound.
9. **Strategy followed.** Monthly, per group: share of accounts handled as their instructions say (team / placement
   in DCORE against the allocation file). If the catalog has no DCORE placement per account, leave a `TODO(sonnet)`
   and say what data is missing.
10. **Money guard.** Launch group only: money paid on the customer's accounts in the product in the 3 months after
    the draw (cards: January counts in full), cash paid, waived amounts neither added nor deducted, capped at
    AED 9,000 (cards) and AED 37,000 (loans). Say if the code differs.
11. **Readout.** Monthly rows per product (persona, held back, difference; January part month shown for cards) and
    the decision row on the decision months with its 95 % range, plus the money row. Decision rule per product: the
    95 % range of the CUPED resolution uplift lies above zero and the 95 % range of the CUPED money difference does
    not lie wholly below zero. Report the plain difference beside the CUPED one; bands (61-90, 91-180) and, for
    cards, yield levels as estimates with a range.

## Checks in the same PROD run (aggregates only)

- **K1. Running-plan rule.** Per product and month end Jul-Oct: customers excluded under the old rule (status L) and
  the new rule (item 1), their overlap, counts by plan type, and the resolution rate of each excluded group. The
  pilot-population rate (section 4 of the spec: cards 11.9 %, loans 19.5 %) under the new rule.
- **K2. Monthly measure, A/A and detection.** Simulate the pilot on history: launch draw at 31 Jul, monthly draws at
  31 Aug and 30 Sep (new eligible customers only, groups fixed per customer), book rate for September and October
  pooled (the two "full months", like Feb + Mar for cards). 200 A/A splits with the balance check: average uplift,
  share of runs whose range excludes zero, range width vs the real spread (customer bootstrap as in item 7). Smallest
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
   K1 and K2 results with key numbers, first-try balance pass rates per product and draw type (launch, monthly), the new section 4 detection rows and A5 A/A rows ready to paste, any figure that
   differs from the attached spec (old -> new, section), and anything in the code that still differs from the spec.

---

# Attached: the final spec

# Persona pilot: test design

*Cards and retail loans, 61-180 days past due · December 2026 · Figures from July-October 2026*

## Summary

<table class="sum">
<tr><td class="k">Question</td><td>Does allocating by persona resolve more delinquent balance than today's allocation by days-past-due bucket, without a clear fall in money collected?</td></tr>
<tr><td class="k">Design</td><td>Each customer is drawn once, when first eligible: 80 % persona strategy, 20 % held back on today's allocation. The group never changes; the persona group's strategy follows the latest persona each month.</td></tr>
<tr><td class="k">Main measure</td><td>Monthly resolution rate, principal-weighted, of each group's accounts at 61-180, pooled over the decision months: cards February-March, loans February-April</td></tr>
<tr><td class="k">Guards</td><td>Money collected must not show a clear fall. Held-back effort is checked; a gap over 10 % makes the uplift a bound</td></tr>
<tr><td class="k">Detectable</td><td>Cards about +1.6 pts on 11.9 %, loans about +6 pts on 19.5 %, both on a one-month read; being recalculated for the monthly measure</td></tr>
<tr><td class="k">Timing</td><td>Cards start in January, decision in April. Loans start in February, decision in May</td></tr>
</table>

## 1. Who is in

Every customer with a persona at 61-180 days past due at the month end, except:

- deceased customers;
- loans in legal;
- customers on a running settlement or restructure plan on any account, any plan type: a DCORE plan not cancelled at the draw with an instalment
  due after the month end (1-4 % of card customers and rising, under 1 % of loan customers).

Exclusions are checked when the customer first reaches 61-180; if one applies, the customer (for legal, the loan) joins
at the first later month end when they are at 61-180 and none applies. A drawn customer's product that reaches 61-180 later is checked only for
legal. Once drawn, a customer keeps their group whatever happens to them.

## 2. How customers are split

- At launch every eligible customer is drawn. Each later month, customers eligible for the first time are drawn,
  mostly new arrivals at 61-90, so each group keeps receiving fresh customers as the real book does.
- The draw is random within product, yield persona and 30-day DPD band, and holds back one in five newly drawn
  customers in each. It is used only if the two groups match (Appendix A2); otherwise it is repeated with the next
  code word.
- **Persona group:** at 61-180 each month, in products whose pilot has started, the strategy of the customer's latest
  persona. **Held-back group:** today's
  allocation. Below 61 both groups get today's handling. Collectors follow the instructions for each customer's group.
- Past 180, the persona group's handling (180+ persona strategy or today's) is to be agreed before launch.
- Request and dispute customers follow their yield persona, flags recorded at the draw. Special handling added later
  applies to the persona group only, from a recorded date.

## 3. What is measured

**Resolution rate.** Each month, per group: of the principal in drawn customers' accounts at 61-180 at the start of
the month, the share in accounts that by the month end are in the same or a better bucket, or (loans) were closed by
payment, settled or restructured. The random units are the drawn customers; from the second month each book holds
what its own allocation left at 61-180, so the rates compare the two allocations as a whole.

**Decision months.** Cards February and March; January is shown but not used, because the file goes live only around
10-12 January. Loans February to April. The months are pooled into one rate per group.

**Money guard.** Money paid per customer of the launch group in the 3 months after the draw (for cards January counts
in full), capped at AED 9,000 for cards and AED 37,000 for loans.

**Decision rule.** The strategy passes if the 95 % range of the resolution uplift lies above zero and the 95 % range of
the money difference does not lie wholly below zero. Both use the CUPED-adjusted difference (Appendix A4); the plain
difference is shown beside it.

**Checks on how the pilot runs.** Collectors work both groups within a fixed day, so the persona strategy can take
time from held-back customers or, by moving accounts to other teams, free time for them. Each month:

- *Held back worked as today:* contact attempts and contacts per held-back account against the same months a year
  earlier (also Ramadan) on accounts meeting the same entry rules. More than 10 % lower makes the uplift an upper
  bound; more than 10 % higher, a lower bound.
- *Strategy followed:* per group, the share of accounts handled as their instructions say. The result stands either
  way; a low share explains a small uplift.

Today's rate on this definition is 11.9 % for cards and 19.5 % for loans (13.3 % and 20.7 % on everyone, read on the
bucket only; the gap is mainly running plans for cards, write-off and legal for loans). These figures drop running
plans every month; the pilot keeps plans agreed after the draw, so both groups will run somewhat higher.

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

80 % power, 5 % significance. Resolution rows: three draws, each customer read one month after the draw, to be replaced
by the monthly measure's figures. Money: launch group, 3 months. New customers arrive at 61-90, so the 91-180 figures
rest mostly on the launch group.

**Proposed:** decide on the overall resolution rate per product; for loans expect a direction more than a firm result.
Show the bands and card yield levels as estimates with a range.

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

Each month we confirm that each draw holds back one in five of the customers it assigns, no customer has changed group, the new draw matches, and the two
checks in section 3. Ramadan (about 8 February to 9 March) affects both groups alike.

Cards readout (illustrative values):

| | Persona strategy | Held back (today's allocation) | Difference | CUPED difference | 95 % range |
|:--|--:|--:|--:|--:|:--|
| January (part month) | 12.7 % | 12.4 % | +0.3 pts | +0.2 pts | |
| February | 14.2 % | 12.6 % | +1.6 pts | +1.5 pts | |
| March | 14.6 % | 12.4 % | +2.2 pts | +2.1 pts | |
| **February + March (decision)** | **14.4 %** | **12.5 %** | **+1.9 pts** | **+1.8 pts** | **+0.6 to +3.0** |
| Money per customer, launch group | AED 446 | AED 436 | +AED 10 | +AED 8 | -37 to +55 |

## Appendix A. Method

### A1. Draw

- **Cells.** Product × persona (High, Medium, Low, Zero Yield) × band (61-90, 91-120, 121-150, 151-180), from the
  customer's lead account (largest principal): 16 cells per product. The smallest at launch, loans High Yield 151-180,
  has 22 customers.
- **Order.** Within each cell, customers are sorted by a SHA-256 hash of their CIF and the code word: a random but
  repeatable order. From a start set by the code word, every fifth customer is held back.
- **Register.** For every customer drawn: CIF, group, draw month, code word, cell, request and dispute flags, plan
  status. It never changes after the draw.
- **One group per customer.** The first draw that takes a customer sets their group for every product. Cards are
  drawn before loans. About two in five loan customers already have a card group and keep it; the loans draw and
  re-draws assign only the others, so a loans cell holds back about one in five. Otherwise they are treated as drawn
  by the loans draw that first books their loan, except that their loan's history is taken at their first draw. The
  same holds for a card that reaches 61-180 after its owner's loans draw.

### A2. Balance check

Chance can still put more of one kind of customer in one group, so each draw is checked before its file goes out:

| Checked | Why |
|:--|:--|
| Persona parts: deterioration, location, reachability, payment credibility, ability | They decide the strategy's action |
| Request and dispute flags | May get their own handling later |
| Resolved last month, amount paid in the draw month, open promise | The strongest predictors of resolution |
| DCORE collector group at the draw | Who works the account today |

For each item the gap between the group averages is divided by the spread between customers (standardised
difference). The usual limit is 0.1, but chance gaps are larger in small draws (a monthly loans draw of about 900
would fail 0.1 almost every time), so the limit is the larger of 0.1 and 2.6 standard errors for that draw size:

| Draw | Limit | Passes at first try |
|:--|--:|--:|
| Cards, launch | 0.10 | about 100 % |
| Cards, monthly | 0.10 | 77-83 % |
| Loans, launch | 0.11-0.12 | about 85 % |
| Loans, monthly | 0.20-0.23 | about 85 % |

A failed draw is repeated with the next code word from a list fixed before launch, which keeps it random. In the
October test draw the largest gap was 0.042 for cards and 0.091 for loans.

### A3. Outcome coding

Each month, the group's book is its drawn customers' accounts at 61-180 at the start of the month. Each is read at the
month end and weighted by its principal at the start of the month.

| Account at the month end | Counts as |
|:--|:--|
| Same or better bucket | Resolved |
| Closed by full payment, settled or restructured (loans) | Resolved |
| Worse bucket, including past 180 | Not resolved |
| Written off, or in legal at the read | Not resolved |

- Order when several apply: write-off, legal, restructure, settlement, closure, bucket.
- A write-off counts in the first monthly read that shows it, whatever date it carries.
- Written-off, legal and closed accounts leave the book for good; a closure with a DCORE plan authorised before it
  counts as settled. A restructure counts in the month it happens; afterwards the account is read like any other. An account at 61-180 at a later month start is in that
  month's book, in the customer's group.
- An account with no month-end record is left out of that month (0.7 % of loans in October).
- Cards have no closures (a paid-up card stays open), and card plans are not used as exits while their codes are not
  decoded: cards are read on the bucket, write-off and legal.
- A plan agreed after the draw removes no one: the persona strategy may itself lead to more plans.
- Results by persona, band or product **at the draw** are fair comparisons. By persona or band in a later month they
  are information only, because the strategy itself changes who ends up where.

**Money** is the cash paid on the customer's accounts in the product in the 3 months after the draw; waived amounts are
neither added nor deducted. The fixed caps (section 3) bind on about 1 % of card and 1.3 % of eligible loan customers
(July-August, complete windows), so that a few very large payments cannot decide the result.

### A4. CUPED: removing predictable noise

Some customers are far more likely to resolve than others whatever the strategy, which widens the 95 % range. CUPED
removes the part of each customer's result that was predictable at the draw.

1. Take each drawn customer's history at the draw (x): resolved last month (0 for a new arrival, who rolled in),
   amount paid in the draw month, principal tier, UC1 reading on file, draw month and cell.
2. Take their result (y). For resolution, the rate is a ratio, so each customer's resolved principal and book
   principal are summed over the decision months, zero if never in a book, and the adjustment is applied to both
   sums. Every customer whose product was booked by a draw up to the last one feeding the decision months (cards 28 Feb,
   loans 31 Mar) counts once, whichever draw set their group.
3. On both groups together, fit a regression of y on x; its coefficients are θ. Adjust each result:

<p class="formula">y adjusted = y − θ × (x − average x over all drawn customers)</p>

Example with one history variable: 30 % of customers resolved last month and θ = 0.4. A customer who resolved last
month gets 0.4 × 0.7 = 0.28 taken off; one who did not gets 0.4 × 0.3 = 0.12 added, which removes last month's noise.

The adjustment does not bias the uplift: the history is fixed before the draw (for inherited loan customers, at their
first draw, A1), and it runs on every drawn customer, never on later buckets, personas or who is still in the book,
which the strategy shapes. In a given draw it corrects chance gaps in history between the groups. On the earlier
one-month card backtest CUPED gained about as much as doubling the customers.

### A5. 95 % range and A/A test

A customer appears in several months, and their months are linked: one who did not pay in February often does not pay
in March. The range is therefore computed by resampling whole customers within each draw, cell and group (1,000 times; cells
with fewer than 5 held-back customers merged by band), refitting CUPED each time.
Treating months as separate customers would make the range too narrow and show uplifts that are not there.

A/A test: the whole method run 200 times per product on July-October 2026 history, where the true uplift is zero:

| | Average uplift | Runs whose range excludes zero (should be about 5 %) | Range width vs real spread (should be about 1) |
|:--|--:|--:|--:|
| Cards | -0.03 pts | 2.5 % | 1.06 |
| Loans | +0.25 pts | 4.5 % | 1.08 |

The run for the monthly measure replaces these rows.

### A6. Limits

- **Shared collectors.** After rollout no held-back group shares collectors' time, so the real gain can differ
  somewhat from the measured one.
- **Second product.** A drawn customer's other product can reach 61-180 later partly because of the first product's
  strategy, so results are also shown without these late entries.
- **91-180 at launch.** These customers switch strategy midway; after rollout they would have it from 61, so the pilot
  may understate the effect at 91-180.
- **Running plans.** Plan status (B, L, S, C) and type codes are not decoded: "not cancelled" follows payment
  credibility's reading and any type counts. History lacks plans cancelled later, so the live draw will leave out a
  few more customers than the backtest, and the section 4 rates will move slightly.

## Appendix B. Review questions

- **Measure per customer (worst account)?** Draw and range are per customer; accounts are weighted by principal. 3 %
  of card and 4 % of loan customers have more than one account in the product.
- **Balance on UC1 evidence?** Everyone eligible is in, so UC1 coverage matches rollout. UC1 feeds the ability part,
  which is balance-checked; the UC1 reading is in CUPED.
- **Draw within collector?** No. Collectors work both groups; which team a persona customer goes to is part of the
  strategy. Collector group is balance-checked.
