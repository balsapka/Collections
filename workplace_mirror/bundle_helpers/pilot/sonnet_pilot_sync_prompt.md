# Pilot: align code and document with the final spec, and four data checks

You are working in the `retail.collections.risk_profiling` repo (branch `feature/persona_finalisation`). The
persona pilot design was reviewed and changed after the last session (`tmp_validation/pilot_spec_update/`, results
from PROD for cc_60_180 and rl_60_180, cohorts Jul-Oct 2026). The final spec is attached at the end of this message:
it is the master text. Your job: bring the pilot code and the methodology document in line with it, and add four
data checks to the PROD snippet. You write code in UAT; I run it in PROD and commit the results; you then analyse
them and update the document.

## Decisions already made (do not reopen)

1. **Cells = product x persona x days-past-due band** (16 per product), from the lead account (largest principal).
   Request and dispute no longer split the cells: GRR's strategy works every customer by their yield persona, and the
   request / dispute flags from UC1 do not change the action today. GRR may later handle specific request types or
   disputes differently, so:
   - store with each customer's group, as at the draw: request flag, dispute flag (separately, no "Both" merge) and
     UC1's request type (find the request-type field in the UC1 export; if there is none, say so and store the flags);
   - add the request flag and the dispute flag to the balance check (the set that can trigger a re-draw).
2. **Money cap per product = top 1 %** of money collected per customer in the 3 months after the draw: cards AED
   9,000; loans = the Jul-Oct p99 rounded to the nearest AED 1,000 (last run: 37,140, so about 37,000). Fixed
   before launch and written into the code as a parameter, not computed at read time.
3. **Balance limit for each draw** (launch and every intake): the larger of 0.1 and 2.6 standard errors of the gap.
4. **Shuffle as coded:** within each cell, customers in the order of the salted SHA-256 hash of CIF + code word,
   every fifth from a random start goes to control. Confirm in the code that the order is the hash order and nothing
   else (not CIF, not account).
5. **Today's rate shown two ways** in the document: for the pilot population (after exclusions) and for everyone at
   61-180, so GRR sees the figure they know.
6. Everything else stays as in the attached spec (read once per customer at the month end after their draw,
   intention to treat, CUPED with draw-time covariates, exclusions, launch table, monthly checks).

## Work

**A. Code.** Update the PROD snippet (`tmp_validation/pilot_spec_update/pilot_spec_snippet.py`, or a copy in a new
folder `tmp_validation/pilot_sync/`), `assign.py`, `read_pilot.py` and `run_pilot_design.py` to decisions 1-4.
`assign.py` must be ready for the January allocation file: the register holds CIF, group, code word, cell, request
flag, dispute flag and request type as at the draw; a loans customer already drawn through their card keeps that
group. Rerun the full results set (balance pass rates, October test draw, launch table, detectable uplift per level,
A/A 200 splits, money check) on the new cells so the document's numbers come from one run.

**B. Checks** (in the same PROD run, aggregates only):

- **C1. Exit rule audit.** Write down the exact rule now used for each exit (closed by full payment, settled,
  written off, legal, restructured): table, field, status codes, and how the exit date is matched to the month end
  after the draw. Counts by status code at T+1, per product and cohort month, for accounts at 61-180 at T.
- **C2. Card closures.** The last run found no card closures or settlements at all. Check every card status source
  available (contract status, block / status codes, closure date, charge-off, settlement flags) for cards at 61-180
  at T: list each field checked and its counts at T+1. If closures or settlements show up elsewhere, propose the fix
  to the exit rule; do not apply it without my OK.
- **C3. Cards rate bridge.** The last run gave cards 11.9 % (new read, after exclusions); the earlier backtest gave
  13.3 % (Jul-Oct) and 13.5 % for October. Show the cards resolution rate per cohort month Jul-Oct, step by step,
  with customers and principal at each step: (a) old read: monthly frame, everyone at 61-180, bucket rule only;
  (b) + new exit rule; (c) + each exclusion separately (deceased, legal, running plan); (d) + read once per
  customer at T+1 after their draw, lead account. Also the resolution rate of each excluded group. Same table for
  loans. Name the step that moves the rate most.
- **C4. Money.** Per product: p99 of 3-month money per customer (Jul-Oct), the share above each cap, and the
  smallest detectable fall in money per customer at the new caps (launch month and three intakes).

**C. Document.** Update `pilot_design/pilot_methodology_grr.md` (+ html / pdf) to the attached spec: keep its
structure and wording, and replace numbers only with this run's. Where a fact contradicts the spec text, change the
text minimally and list it in the summary. Update `pilot_design/analysis_plan.md` and `docs/context/TASKS.md`
(Q3, Q6) to match.

## Hard rules

- **No Spark test runs in UAT** (they always time out). Check with `py_compile`, black, ruff and pure-Python tests
  of the stats layer only. The PROD run is the Spark test; expect to fix errors from it.
- Data only through `catalog.load(...)`; no `spark.read`, no paths. `model_id = catalog.load("params:model_id")`,
  never hardcoded, and in every output filename. I switch `model_id` in `globals_dev.yml`; cards (cc_60_180) runs
  first, loans (rl_60_180) second, because loans needs the cards register.
- Committed results are aggregates only. Hashed keys and the register go to the same `out_dir` outside the repo as
  the last run, never into git.
- No changes to Kedro pipelines, catalog or registry; only the pilot folders, `tmp_validation/` and the two docs.

## Deliverables

1. Phase 1 (UAT): the code changes and the exact command I run in PROD, per model_id.
2. Phase 2 (UAT, after I commit `results_<model_id>.*`): the updated document (md + html + pdf), analysis plan and
   TASKS, and `tmp_validation/pilot_sync/summary.md`, at most 60 lines: per check C1-C4 a verdict and the key
   numbers; the new figures that changed in the document; any contradiction with the spec; anything still open.

---

# Attached: the final spec (master text)

# Persona pilot: test design

*Credit cards and retail loans, 61-180 days past due · Draft for GRR and the data team, December 2026 · Figures from
July-October 2026. Sections 1-7 are the design; the appendices hold the method and answers to questions raised in
review.*

## At a glance

| Item | Design |
|:--|:--|
| **Question** | Does working customers by their persona strategy resolve more of the delinquent balance than today's allocation by days-past-due bucket, without collecting less money? |
| **Who** | Every customer with a card (from January) or a loan (from February) at 61-180 days past due at the month end |
| **Two groups** | 80 % worked by the persona strategy, 20 % worked exactly as today, by random draw |
| **Unit** | The customer. All of a customer's cards and loans are in the same group for the whole pilot |
| **Main measure** | Resolution rate, as agreed with GRR: the share of outstanding principal whose account does not move to a worse bucket by the next month end |
| **Check** | Money collected must not fall |
| **What it can show** | Cards: an uplift of about 1.6 points on today's 11.9 %. Loans: about 6.1 points on 19.4 %, so loans show a direction |
| **Timeline** | Cards: first file in January, decision in April. Loans: first file in February, decision in May |

## 1. Who is in the pilot

- Customers with a card (cards pilot) or a loan (loans pilot) at 61-180 days past due at the month end, with a persona.
- Left out before the draw, because their handling cannot change: deceased customers, loans in legal, and customers on
  a running restructure or settlement plan (about 2.5 % of card customers, rising to 4.4 % in October, and 0.4 % of
  loan customers).

## 2. How customers are split

- Each customer is drawn once, in their first pilot month: 80 % to the persona strategy, 20 % to today's allocation.
  They keep that group for the whole pilot. New customers entering 61-180 are drawn the same way each month.
- The draw is done within each persona and days-past-due band, so every persona and band has 20 % held back, and
  both groups have the same mix.
- Each draw is checked: the two groups must match on the persona's five parts, team change versus today, resolution
  last month, recent payments, open promises, collector group and the request and dispute flags. If they do not
  match within a limit set in advance, the draw is redone (Appendix A2).
- **Request and dispute.** The strategy works every customer by their yield persona. Request and dispute flags (read
  from calls by UC1: about a third of customers by October, rising as UC1 reads more calls) do not change the action today, but GRR may later handle specific
  request types or disputes differently. Each customer's flags and request type are therefore kept as they were at
  the draw, and both groups must match on them.
- The draw uses a fixed code word, so it can be audited and repeated. Collectors do not see the group.

## 3. What we measure

**Main measure: resolution rate** (agreed with GRR). An account is resolved if, at the month end after the customer's draw, its
days-past-due bucket is the same or better, or it was closed by full payment or settlement. Written-off accounts,
accounts moved to legal and accounts in a worse bucket are not resolved. The rate weights each account by its
outstanding principal.

Each customer is counted once, at the month end after their own draw, in the group they were drawn into, whether or
not the strategy was carried out for them. The three monthly intakes are added together (why: Appendix A3).

**Check: money collected.** Money collected per customer in the 3 months after the draw (each customer's total capped
at the top 1 % of the product, AED 9,000 for cards and about AED 37,000 for loans, so a few large settlements cannot
decide it) must not be lower in the persona group. This makes sure a
higher resolution rate does not come from giving more away.

**Also shown:**

- the launch group 3 months after the draw, to see that the gain holds;
- results at the levels agreed with GRR (section 4), as estimates with a range;
- the share of accounts resolved through a restructure or settlement, and the amounts waived, by group.

## 4. What the pilot can detect

The pilot can be read overall per product, by persona or by days-past-due band. The finer the level, the fewer
customers in each part and the larger the uplift needed to show. The table gives the smallest uplift each level can
detect with 80 % probability (5 % significance, 20 % held back), for the launch month alone and for the three
intakes together, to choose the levels with GRR before launch. In brackets: the uplift as a share of today's rate.

| Level | Customers at launch | Today's rate | Launch month | Three intakes |
|:--|--:|--:|--:|--:|
| **Cards overall** | 17,856 | 11.9 % | +1.8 pts (15 %) | +1.6 pts (12 %) |
| Cards High Yield | 2,544 | 34.8 % | +7.4 pts (21 %) | +6.2 pts (18 %) |
| Cards Medium Yield | 4,291 | 18.5 % | +4.6 pts (25 %) | +4.1 pts (21 %) |
| Cards Low Yield | 6,712 | 4.5 % | +1.9 pts (41 %) | +1.8 pts (31 %) |
| Cards Zero Yield | 4,308 | 4.5 % | +2.3 pts (51 %) | +1.8 pts (36 %) |
| Cards 61-90 | 5,364 | 19.8 % | +4.0 pts (20 %) | +2.3 pts (15 %) |
| Cards 91-180 | 12,492 | 8.6 % | +1.9 pts (21 %) | +1.9 pts (21 %) |
| **Loans overall** | 3,214 | 19.4 % | +6.8 pts (35 %) | +6.1 pts (28 %) |
| Loans High Yield | 352 | 46.0 % | +27.2 pts (59 %) | +22.4 pts (52 %) |
| Loans Medium Yield | 817 | 33.1 % | +16.5 pts (50 %) | +13.5 pts (41 %) |
| Loans Low Yield | 1,204 | 14.1 % | +10.4 pts (74 %) | +10.0 pts (54 %) |
| Loans Zero Yield | 842 | 10.0 % | +9.4 pts (94 %) | +9.2 pts (76 %) |
| Loans 61-90 | 1,114 | 29.8 % | +13.5 pts (45 %) | +8.7 pts (34 %) |
| Loans 91-180 | 2,100 | 14.1 % | +7.1 pts (50 %) | +7.5 pts (48 %) |

About 4,300 new card and 900 new loan customers join each month, mostly at 61-90. Loans need a large uplift to show
in three months, so loans results are read as a direction. The money check can see a fall of about AED 67 per card
customer over 3 months (today AED 436).

**Proposed:** decide on the overall rate per product; show card personas and bands as estimates with a range. Loans
personas would need uplifts of half to all of today's rate, so for loans only the overall direction is read.

The full method was tested on July-October 2026 history with no strategy change, over 200 random draws per product:
it found no uplift on average and flagged a chance result about as often as expected (Appendix A5).

## 5. Running the pilot

- **Each month we confirm** that 20 % is held back, no customer has changed group, the groups still match, and each
  group was allocated as its strategy says (in-house team or agency).
- **The decision is taken at the planned read** (cards April, loans May). Monthly readouts track progress.
- **Both groups run in the same months,** so Ramadan (about 8 February to 9 March 2027), policy and system changes
  reach both alike. Held-back customers get today's treatment, so nobody is treated worse than now.

**Readout layout** (illustrative values, not results):

| Scope | Persona strategy | Today | Uplift | 95 % range | Reading |
|:--|--:|--:|--:|:--|:--|
| Cards, resolution | 13.6 % | 11.8 % | +1.8 pts | +0.6 to +3.0 | uplift |
| Cards, money per customer (AED) | 446 | 436 | +10 | -37 to +57 | not lower |
| Loans, resolution | 20.0 % | 19.4 % | +0.6 pts | -3.7 to +4.9 | not yet clear |

## 6. Timeline

| | Cards | Loans |
|:--|:--|:--|
| First allocation file | January (December month end) | February (January month end) |
| Monthly intakes | January, February, March | February, March, April |
| Decision | April | May |

## 7. To agree before launch

| Item | Owner | Proposed |
|:--|:--|:--|
| Levels at which results are read (product, persona, band) | GRR | Decision overall per product; personas and card bands as estimates (section 4) |
| Smallest uplift worth rolling out, per product | GRR | Compared with section 4 before launch |
| Loans in legal; running restructure or settlement plans | GRR | Left out before the draw |
| Cap on money per customer | GRR | Top 1 % of each product: AED 9,000 for cards, about AED 37,000 for loans |
| Request and dispute customers | GRR | Worked by their yield persona; flags and request type kept as at the draw. Any later special handling applies to the persona group only, from a recorded date |
| Monthly allocation file; held-back customers kept on today's allocation | GRR / Collections | |
| Code word and the register of groups | GRR | Fixed before the first file |

## Appendix A: method details

For the data team. The main text above is complete without it.

### A1. The draw

- **Cells:** product x persona (High, Medium, Low, Zero Yield) x days-past-due band (61-90, 91-120, 121-150,
  151-180), read from the customer's lead account (largest principal): 16 cells per product. The persona is the
  strategy's recommended action, so drawing within it holds back 20 % of every recommended action.
- **Shuffle:** each customer gets a number from a SHA-256 hash of their CIF and a code word fixed before launch. Within
  each cell customers are put in the order of that number and every fifth, from a random starting point, goes to
  control, so each cell holds back one in five. The same code word always gives the same split.
- **Register:** groups are stored by CIF and never change. Later months draw only new customers. A loans customer
  already drawn through their card keeps that group. The request and dispute flags and UC1's request type are stored
  with the group as they were at the draw.
- **Loans customers with a card:** about a third of loans customers also have a card at 61-180 (October: 1,294 of
  3,130) and take their card's group. That draw is random too, so each loans cell holds back 20 % on average rather
  than exactly.
- **Cells are used only to draw.** They are never read on their own, so small or empty cells do no harm (the smallest,
  loans High Yield at 151-180, has about 20-25 customers at launch).

### A2. The balance check

A random draw balances every characteristic on average, measured or not; the check guards against an unlucky draw.
It covers two kinds of characteristic:

- those that **predict resolution today**, where an unlucky gap would show up as a false uplift;
- those **the strategy uses, or may later use, to choose the action**. The history shows how customers respond to
  today's handling, not to the new one, so a characteristic that makes little difference today can make one under the strategy. Team
  change versus today and the request and dispute flags are the clearest cases. The flags also predict resolution
  today: in Low and Zero Yield, flagged customers resolve 2 to 3.6 times as often as others, likely because a flag
  means a call took place.

| Characteristic | Why |
|:--|:--|
| Deterioration, locatability, reachability, payment credibility, ability | Groups match below the persona label; location and reachability decide in-house or agency |
| Team change versus today (persona team against the DCORE team at the draw) | Where the team does not change, the strategy acts only through remediation. About 28 % of card and 33 % of loan customers change team |
| Resolved last month; amount paid in the draw month | Strongest predictors of resolution today |
| Open promise (falling due after the month end) | A promise still running at the draw (loans: always none) |
| Request flag; dispute flag (from UC1, at the draw) | GRR may later handle specific requests or disputes differently; the share flagged rises as UC1 reads more calls |
| Collector group at the draw | Who works the account today |

- **Measure:** standardised difference = (test average - control average) / standard deviation, pooled over both
  groups. For a category, each level is compared.
- **Limit:** 0.1, the usual limit for a well-balanced comparison: the groups differ by less than a tenth of the usual
  variation between customers. In small groups chance gaps are larger (for 900 customers one gap's standard error is
  about 0.08), so for each draw the limit is the larger of 0.1 and 2.6 standard errors of the gap: 0.10 for cards,
  0.12 for the loans launch and 0.20-0.23 for loans intakes. A fair draw then passes on the first code word 84-89 % of
  the time for card intakes and 81-88 % for loans; with a flat 0.1, loans intakes almost never pass.
- **Failed draw:** the next code word in a list fixed before launch is used; the file records the code word. This is
  known as re-randomisation; with the rule fixed in advance it keeps the comparison fair and makes the ranges slightly
  cautious.
- The loans check runs over the whole loans group, customers drawn through their card included.
- **Other characteristics** (43 in the design study: balance, salary, current account, product type, demographics and
  others) are shown in a balance table at launch. They do not trigger a re-draw (on the October test draw the largest
  gap was 0.11, loans number of products).

On the October 2026 test draw every checked characteristic passed on the first code word (largest gap: cards 0.047,
loans 0.095).

### A3. The measure

- **Resolved** at the month end after the draw (T+1): bucket the same as or better than at the draw (T), or the
  account was closed by full payment or settlement. Not resolved: worse bucket, written off, moved to legal. The card
  contract data shows no closures or settlements, so its close fields are checked before launch.
- **Rate** = principal at T of resolved accounts / principal at T of all accounts, per product.
- **Read once per customer.** After the first month, who is still at 61-180 depends on the group: a customer who cures
  or rolls past 180 leaves. Comparing the customers still there in month 2 or 3 would no longer be a random
  comparison. Each customer is therefore read at the month end after their own draw, and intakes are added together.
  The launch group is also followed to 3 months after the draw, counting everyone, including those who left 61-180.
- **Intention to treat:** every customer counts in the group they were drawn into, whether or not the strategy was
  carried out for them.
- **Money check:** money collected per customer in the 3 months after the draw, each customer's total capped at the
  product's top 1 % (cards AED 9,000; loans about AED 37,000, since a AED 9,000 cap would bind on 10 % of loan
  customers). Met when the 95 % range of the difference does not lie wholly below zero.

### A4. The estimate

- **Adjustment for history (CUPED).** Part of each customer's outcome is predictable from their history. Taking that
  part out leaves less noise, so a smaller uplift can be seen; it does not change the groups or move the average. The
  history used is taken at the draw: resolved last month, amount paid in the draw month, principal and its tier,
  stabilised, UC1 reading on file, cell. History from after the draw is never used, because the strategy has already
  acted on it. On cards this cuts the smallest detectable uplift from 2.5 to 1.8 points, worth about twice the
  customers.
- The plain test-minus-control difference is shown beside the adjusted one.
- **Uncertainty:** a 95 % range for every uplift, with each customer counted once.

### A5. Validation

The full draw and readout were run on July-October 2026 history with no strategy change: 200 random draws per
product, with the balance check and the adjustment.

| | Read | Average uplift found | Chance results (target 5 %) | Reported range vs actual spread |
|:--|:--|--:|--:|--:|
| Cards | Each customer at the month end after the draw | -0.03 pts | 3.5 % | 1.08 |
| Cards | Launch group, 3 months after the draw | -0.02 pts | 5.0 % | 1.02 |
| Loans | Each customer at the month end after the draw | +0.20 pts | 6.0 % | 0.99 |
| Loans | Launch group, 3 months after the draw | +0.22 pts | 3.0 % | 1.11 |

With no strategy difference the method finds no uplift on average, flags a chance result close to the expected 5 %
(the margin with 200 draws is about 3 points), and its ranges match the real spread. The balance check redrew 12 % of
card and 18 % of loan draws.

### A6. Known limits

- Collectors and agencies work both groups. If the strategy moves many accounts in-house, the same collectors also
  carry the held-back accounts, so a change in workload reaches them too.
- The main read is one month after the draw; the launch group's 3-month read shows whether the gain lasts.
- Loans need an uplift of more than a quarter of today's rate to show in three months; loans results give a
  direction.
- No persona-to-team mapping exists yet: team change uses GRR's route (High and Medium Yield customers in the country
  and reachable go in-house, the rest to an agency) against DCORE's agency flag.
- DCORE plan statuses are not yet decoded and only the latest status is held: a running plan is taken as an
  authorised plan with instalments still open at the draw.
- If GRR adds handling for specific request types or disputes during the pilot, it applies in the persona group only
  from a recorded date. The read then covers the strategy as it was run, and those customers can be read separately
  from the flags kept at the draw.

## Appendix B: questions raised in review

| Question | Answer |
|:--|:--|
| Should outcomes be measured per customer (worst account) rather than per account? | The draw is per customer: all of a customer's accounts share a group and each customer counts once in the ranges. The main figure stays principal-weighted per product. About 3 % of card and 4 % of loan customers have two or more accounts in the same product, so the two views barely differ. About a third of loan customers also have a card at 61-180; they take their card's group. |
| Payment rates differ a lot between customer groups. Is a random draw enough? | The draw is within each persona and band, so every part has 20 % held back, and the adjustment uses each customer's history. |
| Should the groups be balanced on how much call and note evidence (UC1) each customer has? | The pilot takes every eligible customer, not a sample, so evidence shares match the rollout by construction. The persona uses UC1 through its ability part; the request and dispute flags also come from UC1 and are in the balance check, and UC1 reading on file is in the adjustment. Persona and UC1 are computed for every customer before the draw with the same rules; the group is never an input. |
| Should the recommended action be computed for everyone, control included, and the draw balanced on it? | Yes, and it is: the persona is the recommended action, computed for everyone and hidden from collectors, and the draw is within it. Request and dispute flags are kept for everyone at the draw, in case GRR later handles them differently. |
| The share whose action differs from today sets how large the pilot must be. | The pilot already takes every eligible customer, so that share sets the uplift to expect, not how many to enrol. Team change versus today is in the balance check. |
| Should customers whose action cannot change be left out before the draw? | Yes for deceased customers, loans in legal and customers on a running restructure or settlement plan. Customers whose new action happens to match today's stay in: the result is then the uplift the bank would see after rollout, and for offers "same as today" cannot be known in advance. |
| Should the draw be balanced on the collector (agent)? | No. The draw spreads collectors across both groups; the collector group at the draw is in the balance check. |
| Could collection group, nationality or other features bias the result? | The draw decides the group, not these features. The key ones are in the balance check and the rest are shown in the launch balance table. |
| Is each customer's group fixed at the draw? | Yes, for the whole pilot, including after leaving 61-180 and coming back. |

## Appendix C: customers per month by persona and band

July-October 2026 average, lead account, before the exclusions in section 1 (at launch after them: cards 17,856,
loans 3,214).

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

- **Days past due (DPD) bucket:** 61-90, 91-120, 121-150, 151-180 days overdue.
- **Persona:** High, Medium, Low or Zero Yield, from the customer's credibility, ability and deterioration path.
- **Resolved:** the account did not move to a worse bucket by the next month end, or was closed by payment or
  settlement.
- **Points (pts):** percentage points, the difference between two rates.
- **CIF:** the bank's customer number.
- **UC1:** signals read from collection calls (reason, intent, capacity, requests, disputes).
- **Standardised difference:** the gap between two group averages, measured in units of the usual variation between
  customers.
