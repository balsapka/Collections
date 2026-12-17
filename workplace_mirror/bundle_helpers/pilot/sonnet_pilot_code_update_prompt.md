# Pilot: final code updates before the January file

Repo `retail.collections.risk_profiling`, branch `feature/persona_finalisation`. The persona pilot design is final;
the signed-off text is attached at the end of this message and is the master. The pilot code (`assign.py`,
`read_pilot.py`, `run_pilot_design.py`, the snippet in `tmp_validation/pilot_sync/`) still differs from it in the
points below. Bring the code in line, then add three checks to one PROD run. You write the code in UAT; I run it in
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
   re-draw set is: the persona's five parts, request flag, dispute flag, resolved last month, amount paid in the month
   ending on the draw date, open promise, DCORE collector group at the draw. Limit max(0.1, 2.6 SE) per draw, code-word list fixed in
   advance, as now; skip items with no spread in a draw (e.g. open promise for loans, if always zero).
5. **Monthly persona in the persona group.** The group is fixed at the draw for the whole pilot. Each month the
   allocation file gives persona-group customers the strategy of their latest persona; control customers get
   today's allocation. Customers who left 61-180 and came back keep their group (never redrawn). Past 180 both
   groups get today's allocation until the 180+ pilot starts (decided); keep it a parameter
   (`persona_180_plus: persona | today`, set to `today`) so the 180+ kickoff is a switch.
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
   month, 0 for new arrivals; paid in the month ending on the draw date; principal tier; UC1 reading on file; draw month and cell) on
   both groups together; uplift = difference of adjusted L means (equals the rate difference to first order). Never
   use a later-month bucket, persona or book membership as x. Range: bootstrap 1,000 times resampling whole customers
   within draw x cell x group (cells with fewer than 5 control customers merged into draw x band x group),
   refitting CUPED each time. Also show the result without late second-product entries (a drawn customer's other
   product reaching 61-180 after their first draw). Do the A/A and bootstrap in pandas / numpy on the
   per-customer frame collected from Spark (kept in `out_dir`, never in git).
8. **Control worked as today.** Monthly: contact attempts and contacts per control account-month (DCORE), against
   the control group's own level in the three months before launch (Oct-Dec for cards, Nov-Jan for loans), when
   both groups were handled alike. Take out changes that hit everyone using accounts outside the pilot worked by the
   same collectors in the same months (find which exist from DCORE allocation: e.g. 31-60, 180+, excluded customers;
   say which and how many). Net change = control's change vs its own baseline minus the outside accounts' change
   over the same months. **No fixed threshold: derive the normal swing from history (placebo in time).** At each
   month end in 2026 that has 3 months before and 3 after in the data (as many as history allows, say how many),
   pick a random 20 % of the eligible 61-180 accounts within the draw cells as pretend control (50 picks per date),
   and compute the same net change for months 1, 2 and 3 after. Per product and measure (attempts, contacts), report
   the 2.5th and 97.5th percentiles of these net changes (the normal band) and their spread. In the pilot, flag a
   month whose net change is below the band (uplift = maximum) or above it (minimum). If no outside accounts exist,
   do the same on the own-level change only and say so. Put the band per product in the summary for the spec.
9. **Strategy followed.** Monthly, per group: share of accounts handled as their instructions say (team / placement
   in DCORE against the allocation file). If the catalog has no DCORE placement per account, leave a `TODO(sonnet)`
   and say what data is missing.
10. **Money guard.** Launch group only: money paid on the customer's accounts in the product in the 3 months after
    the draw (cards: January counts in full), cash paid, waived amounts neither added nor deducted, the cap applies
    to the customer's 3-month total per product (not per month): AED 9,000 (cards) and AED 37,000 (loans). Say if the
    code differs.
11. **Readout.** Monthly rows per product (persona, control, difference; January part month shown for cards) and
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
- **K3. Card and loan overlap, checked carefully (it decides how many loan customers the loans draw assigns).** An
  earlier run reported 36 % of loan customers with a card at 61-180 in the same month (Oct: 1,294 of 3,130 took their
  group from the card draw). That looks high; treat it as unverified. Always compare **the same month end**. For each
  month end Jul-Oct, on distinct CIFs:
  - loans pilot population (eligible, after exclusions); of them, CIFs with (a) any open card account, (b) a card
    account at 61-180 at the same month end, (c) a card account in the cards pilot population at the same month end;
    and the reverse: cards pilot population with a loan at 61-180 / in the loans pilot population at the same month end;
  - the same counts under each join you could reasonably use (raw CIF, trimmed / zero-padded / cast CIF) and the
    number of CIFs that match only under one of them;
  - date alignment: the card source's own date per row and how you map it to the month end. Card tables (`cc_spine`,
    `prm_contract`, `dcore_observation_spine`) carry mid-month billing dates in PROD: never join them on the date;
    take the latest record on or before the month end (or `last_day` first) and say which;
  - duplicates: rows per CIF before and after `distinct` on both sides; any CIF linked to more than one customer key;
  - what the pilot code actually does today: how many loan customers it marks as inherited per draw, and whether that
    equals (c) above; if not, why.
  Effect on the loans pilot: per loans draw, customers the loans draw assigns itself, the control share per loans
  cell after inheritance, and the K2 loans detectable uplift with and without inherited customers.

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
   K1, K2 and K3 results with key numbers (K3 as a small table per month end with the counts and the join check), first-try balance pass rates per product and draw type (launch, monthly), the new section 4 detection rows and A5 A/A rows ready to paste, any figure that
   differs from the attached spec (old -> new, section), and anything in the code that still differs from the spec.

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
<tr><td class="k">Detectable</td><td>Cards +1.6 pts on 11.9 %, loans +6 pts on 19.5 % (one-month read; figures for the monthly measure pending)</td></tr>
<tr><td class="k">Timing</td><td>Cards start in January, decision in April. Loans start in February, decision in May</td></tr>
</table>

## 1. Who is in

Every customer with a persona at 61-180 days past due at the month end, except:

- deceased customers;
- loans in legal;
- customers on a running settlement or restructure plan: a DCORE plan of any type, on any of their accounts, not
  cancelled and with an instalment still due (1-4 % of card customers and rising, under 1 % of loan customers).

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
payments cannot decide it. Only
the launch group has 3 months of payments by the decision.

**Decision rule.** The strategy passes if the 95 % range of the resolution uplift is wholly above zero and the 95 %
range of the money difference is not wholly negative. The 95 % range is the span the true difference very likely lies
in, given chance (Appendix A5). Both use the difference after removing predictable noise (CUPED, Appendix A4); the
plain difference is shown beside it.

**Checks on how the pilot runs.** Collectors work both groups within a fixed day, so the persona strategy can take
time from control customers or, by moving accounts to other teams, free time for them. Each month:

- *Control worked as today:* contact attempts and contacts per control account against its own level in the three
  months before launch, when both groups were handled alike. Changes that hit everyone (staffing, Ramadan, dialler)
  are removed by subtracting the change seen on non-pilot accounts the same collectors work. The normal swing of
  this net change comes from 2026 history: the same calculation is repeated from earlier pretend launch dates on
  randomly chosen accounts. A change outside the middle 95 % of those repeats counts as a real shift. If control
  effort falls by that much, the uplift is reported as a maximum (part may come from lost effort); if it rises, as
  a minimum.
- *Strategy followed:* per group, the share of accounts handled as their instructions say. The result stands either
  way; a low share explains a small uplift.

After rollout no control group shares collectors' time, so the real gain can differ somewhat.

Today's rate on this definition is 11.9 % for cards and 19.5 % for loans. Counting everyone at 61-180 and reading
the bucket only gives 13.3 % and 20.7 %; the gap is mainly running plans for cards (they resolve often) and write-offs
and legal for loans. Customers who agree a plan after the draw stay in, so both pilot groups will run a little higher.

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

<p class="key"><span class="ok">under 20 %: realistic</span><span class="risk">20-40 %: needs a large effect</span><span class="no">over 40 %: unlikely to show</span></p>

Detectable means an 80 % chance of seeing a real change of that size, with a 5 % chance of a false alarm. Resolution
rows: three draws, each customer read one month after the draw. Money: launch group, 3 months. New customers arrive at 61-90, so the 91-180 figures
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

Each month we also confirm that the new draw put one in five into control and matches, and that no customer changed group.

Cards readout (illustrative values):

| | Persona strategy | Control (today's allocation) | Difference | CUPED difference | 95 % range |
|:--|--:|--:|--:|--:|:--|
| January (part month) | 12.7 % | 12.4 % | +0.3 pts | +0.2 pts | |
| February | 14.2 % | 12.6 % | +1.6 pts | +1.5 pts | |
| March | 14.6 % | 12.4 % | +2.2 pts | +2.1 pts | |
| **February + March (decision)** | **14.4 %** | **12.5 %** | **+1.9 pts** | **+1.8 pts** | **+0.6 to +3.0** |
| Money per customer, launch group | AED 446 | AED 436 | +AED 10 | +AED 8 | -37 to +55 |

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

For each item, the gap between the two group averages is divided by how much customers usually differ on it (the
standardised difference). The usual limit is 0.1. Small draws show larger gaps by luck (a monthly loans draw of about
900 would fail 0.1 almost every time), so the limit is 2.6 times the typical luck gap at that draw size, never below
0.1. The table shows how often a random draw passes at the first try:

| Draw | Limit | Passes at first try |
|:--|--:|--:|
| Cards, launch | 0.10 | about 100 % |
| Cards, monthly | 0.10 | 77-83 % |
| Loans, launch | 0.11-0.12 | about 85 % |
| Loans, monthly | 0.20-0.23 | about 85 % |

A failed draw is repeated with the next code word from a list fixed before launch, so nobody can pick a split. In the
October test draw the largest gap was 0.042 for cards and 0.091 for loans.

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

**Money** is the cash paid on the customer's accounts in the product; waived amounts are neither added nor deducted.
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
| Cards | -0.03 pts | 2.5 % | 1.06 |
| Loans | +0.25 pts | 4.5 % | 1.08 |

The run for the monthly measure replaces these rows.

### A6. Limits

- **Second product.** A drawn customer's other product can reach 61-180 later partly because of the first product's
  strategy, so results are also shown without these late entries.
- **91-180 at launch.** These switch strategy midway, not from 61, so the pilot may understate the effect there.
- **Running plans.** DCORE plan codes are not yet decoded, so "not cancelled" follows payment credibility's reading
  and every type counts; section 4 rates may shift slightly.
