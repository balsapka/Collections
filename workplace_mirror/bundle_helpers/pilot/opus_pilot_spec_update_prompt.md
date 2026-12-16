# Workplace prompt (Opus, UAT): bring the pilot methodology in line with the reviewed spec

Paste everything below the line into a workplace Opus session on the branch that holds the pilot methodology
(`pilot_methodology_grr` source + the validation snippets behind it). Self-contained: the workplace has no access to
this repo. The appendix is a copy of `docs/context/results/pilot_design.md`; regenerate it after any spec change.

---

## Goal

The persona pilot methodology for GRR (`pilot_methodology_grr.pdf`, cards and loans 61-180, run of 16 Dec 2026) was
reviewed outside this repo. Bring it, its source and the pilot context docs in line with the reviewed design, refresh
the figures the changes touch, and send back a short summary. Everything you need is in this prompt: the decisions
below (with the reason for each) and the target document text in the appendix. Do not look for other copies.

The appendix wins on design and wording; our code and PROD figures win on facts. Where a fact below contradicts the
appendix, change the text to the fact and list it in the summary.

## Why the design changed (review findings, short)

- Reading customers again in month 2-3 compares survivors: who is still at 61-180 depends on the group.
- "Same or better bucket" also rises through restructures, settlements and waivers, so money needs a guard.
- The 0.1 balance limit fails most fair draws of a ~900-customer loan intake (one gap's standard error ~0.083).
- Request / dispute customers get their own handling in the strategy, so "same handling in both groups" removes it
  from the test.
- The balance set was chosen on what separates resolution today; under the strategy, what it acts on can matter too.
- Persona and band move with the strategy, so subgroups must use draw-time labels; there was no delivery check; monthly
  "uplift" labels invite an early call.

## Decisions already made (do not reopen)

1. **Read each customer once**, at the first month end after their own draw; pool the monthly intakes (cards Jan, Feb,
   Mar; loans Feb, Mar, Apr). Customers who leave 61-180 stay in the comparison. Second read: the launch group 3 months
   after the draw. No pooled monthly-frame read.
2. **Adjustment variables taken at the draw only** (resolved last month, paid in the draw month, principal + tier,
   stabilised, UC1 reading on file, cell). Never a month-T value for a carried-over customer.
3. **Exits at T+1:** closed after full payment or settlement = resolved; written off, legal, worse bucket = not
   resolved. Show the share resolved through restructure or settlement by group.
4. **Money guard:** money collected per customer, launch group, 3 months after the draw, capped at AED 9,000 per
   customer, net of waivers / discounts where DCORE records them with a date (else gross, and say so). Guard met when
   the 95 % range of the difference is not wholly below zero.
5. **Cells** = product x persona x handling (standard / request / dispute) x DPD band, lead account.
6. **Balance check** gates on two kinds of characteristic: what predicts resolution today, and what the strategy uses
   to choose the action (a characteristic with no effect under today's handling can matter under the new one; request
   / dispute are the clear case, left out only because the backtest showed no difference under BAU). Set = current 9
   + team change vs today (persona team vs DCORE team at the draw) + number of accounts at 61-180 (1 / 2+) + UC1
   reading on file; persona, handling and band are exact through the cells. The ~100 design-study features go in a
   launch balance table, no re-draw. Adjustment fitted with group x covariate terms (separately per group). Limit
   per comparison = max(0.1, 2.6 x standard error of the gap). Loans check over the whole loans group, card-drawn
   customers included.
7. **Exclusions before the draw:** deceased, loans in legal, running restructure / settlement plan at the month end.
8. **Subgroups** (persona, request / dispute handling, team change, cards band) use the labels at the draw.
9. **Monthly checks** add: delivery (share of each group placed as intended, team / agency, DCORE), accounts per
   collector and per agency by group, UC1 reading volume by group. Monthly reads are tracking; the decision is taken at
   the planned read.
10. Main measure stays principal-weighted resolution; loans results framed as direction at three intakes.

## Facts to confirm from the code and data (report each: confirmed / differs + number)

- F1 How the current "3 months" column, the A/A validation and the adjustment were built: monthly frame or entry
  cohort; covariates per month or at the draw.
- F2 How closed, settled, written-off, legal and restructured accounts are coded at T+1 today.
- F3 Request and dispute: definition, source, share by persona (cards, loans), overlap, and whether GRR's strategy names
  their handling.
- F4 A running restructure / settlement plan flag at the month end: source and share (cards, loans).
- F5 Waiver / discount data with a date usable for the money guard.
- F6 Share of customers whose persona team differs from their DCORE team at the draw, by persona (Oct 2026).
- F7 First-code-word pass rate for monthly intakes (cards ~4,500, loans ~900) under 0.1 and under the new limit.
- F8 Share of customers with 2+ accounts at 61-180 once loans join (card + loan, loan + loan).

## PROD run (one snippet, both model_ids)

Extend the existing validation snippet in a temp tracked folder (`tmp_validation/pilot_spec_update/`). Rules: data only
through `catalog.load`, `model_id` from `params:model_id` (the user switches `globals_dev.yml` between `cc_60_180` and
`rl_60_180`), aggregates only in the results file, model_id in the file name, no pipeline or catalog changes. It
outputs:

- F2-F8 numbers;
- A/A validation (200 splits per product) on the new read (decisions 1-2, 6), for the pooled three intakes and the
  launch group at 3 months: average uplift, false-signal rate, range / spread ratio;
- smallest detectable uplift, adjusted: launch month, three intakes (overall, persona, cards band), loans six intakes,
  loans account-weighted; and for the money guard;
- first-code-word pass rates (F7) and the October draw's largest gaps under the new check;
- the launch balance table over the ~100 design-study features (largest gaps only in the summary).

The user runs it in PROD and commits the results; then analyse in UAT.

## Update the documents

- The methodology source + PDF: rewrite to match the appendix, with the refreshed figures replacing the old ones
  (no "was X, now Y"; only current numbers). Keep the tone: plain English, short sentences, business summary first,
  technical detail after, proposed defaults rather than questions to GRR, no collection actions suggested, no internal
  terms (pipelines, snippets, model_ids). Export `.md` + `.pdf`.
- Pilot context docs (TASKS.md Q3 and any pilot notes): record the decisions above and the F-results; remove what they
  replace.
- Do not touch persona pipeline code.

## Send back

`tmp_validation/pilot_spec_update/summary.md`, at most 60 lines: F1-F8 verdict + number each; the A/A table; the
detectable-uplift table; every place the appendix text was changed to fit a fact; list of files changed. The user pastes it
back.

## Appendix: target document (wording and structure)

## Persona pilot: test design

*Credit cards and retail loans, 61-180 days past due · Draft for GRR and the data team, December 2026 · Figures from
July-October 2026 history*

### At a glance

**The question.** Does working customers by their persona strategy resolve more of the delinquent balance than
today's allocation by days-past-due bucket, without collecting less money?

| Item | Design |
|:--|:--|
| **Who** | Every customer with a card (from January) or a loan (from February) at 61-180 days past due at the month end. Deceased customers, loans in legal and customers on a running restructure or settlement plan are left out before the draw |
| **Two groups** | 80 % worked by the persona strategy (test), 20 % worked exactly as today (control), by random draw |
| **Unit** | The customer. All of a customer's cards and loans are in the same group, for the whole pilot |
| **Main measure** | Resolution rate: the share of outstanding principal whose account does not move to a worse bucket by the next month end |
| **Guard** | Money collected per customer must not fall in the test group |
| **What it can show** | Cards: about +1.5 points on today's 13.3 %. Loans: about +5.7 points on 20.7 %, so loans give a direction, not a verdict, in three months |
| **Timeline** | Cards: first file in January, decision in April. Loans: first file in February, decision in May |

### 1. Who is in the pilot

- **In:** customers with at least one card (cards pilot) or loan (loans pilot) at 61-180 days past due at the month
  end, with a persona.
- **Left out before the draw:** deceased customers, loans in legal (about 8 % of loan accounts, almost no cards), and
  customers on a running restructure or settlement plan at the month end. Their handling cannot change, so they would
  only water down the comparison. They are counted in each readout.
- **Customers whose new action happens to match today's stay in.** The result then shows the uplift the bank would see
  after rollout.

### 2. Two groups, drawn at random

- **Test (80 %):** allocation and remediation by GRR's persona strategy.
- **Control (20 %):** today's allocation by days-past-due bucket and today's remediation.
- **Customer level:** the draw is per customer (CIF). A loans customer already drawn through their card keeps that
  group.
- **Fixed for the whole pilot:** a customer keeps their group, including after leaving 61-180 and coming back.
  Collectors do not see the group.
- **Monthly intake:** the first month splits everyone in scope; each later month splits only new customers.

#### How the draw works (every month)

1. **Group similar customers.** Each new customer goes into a cell of product x persona x handling x days-past-due
   band, read from their lead account (largest principal). Persona: High, Medium, Low or Zero Yield. Handling:
   standard, request or dispute, where GRR's strategy gives request and dispute customers their own handling. Bands:
   61-90, 91-120, 121-150, 151-180. The persona and handling are the recommended action, so every recommended action
   has 20 % held back.
2. **Shuffle.** Each customer gets a number from their CIF and a code word fixed before launch, through a standard
   hash function (SHA-256). Within each cell customers are sorted by this number and 20 % go to control. Small cells
   are rounded fairly so the overall share is exactly 20 %. The same code word always gives the same split, so the draw
   can be audited and re-created.
3. **Check balance** (section 3). If the check fails, the next code word in a list agreed before launch is used. The
   file records the code word used.
4. **Register.** Each customer's group is stored by CIF. Later months only add new customers.

Cells are used only to make the draw. They are never read on their own, so small or empty cells do no harm.

### 3. Balance check

A random draw balances every characteristic on average, measured or not. The check guards against an unlucky draw.
It covers two kinds of characteristic:

- those that **predict resolution today**: an unlucky gap on them would show up as a false uplift;
- those **the strategy uses to choose the action**: the history shows how customers respond to today's handling, not
  to the new one, so a characteristic that makes no difference today can make one under the strategy. Request and
  dispute are the clearest case: they barely change resolution today, but the strategy gives them their own handling.
  The same holds for location, reachability and whether the customer's team changes.

| Characteristic | Why |
|:--|:--|
| Persona; request or dispute handling; days-past-due band | Decide the action. Balanced exactly, by drawing within cells |
| Deterioration, locatability, reachability, payment credibility, ability | Decide the action below the persona label (team, agency) |
| Team changes versus today (persona team against the DCORE team at the draw) | Where the team does not change, the strategy can only act through remediation |
| Resolved last month; amount paid in the draw month | Strongest predictors of resolution today |
| Open promise (falling due after the month end) | A promise still running at the draw (loans: always none) |
| Collector group at the draw | Who works the account today |
| Number of accounts at 61-180 (1 / 2 or more) | Customers with several accounts may respond differently |
| UC1 reading on file | Whether the customer's calls have been read |

The other characteristics compared in the design study (about 100, such as balance, salary, current account,
product type and demographics) are shown in a balance table at launch. They do not trigger a re-draw: with 18,000
card customers, chance gaps on them are small. If the strategy turns out to work differently for one of them, it is
read as a subgroup at the end, not used to re-draw.

**Measure:** for each characteristic, the gap between the test and control averages divided by its standard deviation
(standardised difference).

**Limit:** 0.1, the usual limit for a well-balanced comparison. Monthly intakes are small (about 4,500 card and 900
loan customers), and pure chance gaps there are larger. For an intake the limit is the larger of 0.1 and 2.6 standard
errors of the gap, so a fair draw passes about four times in five. The loans check runs over the whole loans group,
customers drawn through their card included.

On the October 2026 test draw every characteristic passed on the first code word (largest gap: cards 0.037, loans
0.075).

### 4. What we measure

**Main measure: resolution rate.** For each customer, read at the first month end after their own draw:

- an account is **resolved** if its days-past-due bucket at that month end is the same as or better than at the draw,
  or it was closed by full payment or settlement;
- it is **not resolved** if it moved to a worse bucket, was written off or moved to legal;
- rate = outstanding principal (at the draw) of resolved accounts / outstanding principal of all accounts.

Each customer is read once, at the month after their own draw, and the three monthly intakes are pooled. Customers
who later leave 61-180 do not drop out of the comparison.

**Uplift** = test rate minus control rate, in percentage points.

**Guard: money collected.** Money collected per customer of the launch group in the 3 months after the draw (later
intakes are added as their 3 months complete), each customer's total capped
at AED 9,000 so a few large settlements cannot decide the result, net of waivers and discounts where DCORE records
them. The strategy passes the guard if the test group does not collect clearly less (the 95 % range of the difference
does not sit wholly below zero).

**Also shown:**

- the launch group 3 months after the draw (did the first-month gain hold?);
- account-weighted and customer-level (worst account) resolution;
- the share resolved through a restructure or a settlement, by group;
- the share of customers whose team changes versus today (persona team against the DCORE team at the draw);
- results by persona, request or dispute handling, team change (yes / no) and, for cards, by band (61-90, 91-180),
  using the labels at the draw. These are estimates with a range, not pass or fail.

### 5. How the result is worked out

- **Everyone counts in the group they were drawn into,** whether or not the strategy was carried out for them
  (intention to treat). This keeps the comparison fair and shows the uplift GRR would see in practice.
- **Adjustment for history (CUPED).** The estimate is adjusted for history taken at the draw: resolved last month,
  amount paid in the draw month, principal and its tier, stabilised, UC1 reading on file and the cell. This removes
  chance differences between the groups and narrows the range; it does not change the groups. It is fitted
  separately in each group, so it stays fair when the strategy works differently for different customers. The simple difference
  is shown beside it.
- **Uncertainty:** a 95 % range for every uplift, with each customer counted once.

### 6. What the pilot can detect

Smallest uplift found with 80 % probability, 5 % significance, 20 % control, after adjustment.

| Scope | New customers in the read | Today's rate | Launch month only | Three intakes |
|:--|--:|--:|--:|--:|
| **Cards overall** | 18,300 + 2 x 4,500 | 13.3 % | +1.8 pts | about +1.5 pts |
| Cards High Yield | 2,800 at launch | 38.7 % | +7.3 pts | |
| Cards Medium Yield | 4,500 at launch | 20.3 % | +4.6 pts | |
| Cards Low Yield | 6,800 at launch | 4.8 % | +1.9 pts | |
| Cards Zero Yield | 4,400 at launch | 4.8 % | +2.3 pts | |
| Cards 61-90 | 5,600 at launch | 22.3 % | +4.0 pts | |
| Cards 91-180 | 12,700 at launch | 9.5 % | +1.9 pts | |
| **Loans overall** | 3,400 + 2 x 900 | 20.7 % | +7.0 pts | about +5.7 pts |

New customers enter almost entirely at 61-90, so the later intakes add mostly to the entry band. Loans need an uplift
of a quarter of today's rate to show in three months; loans results are read as a direction, and six intakes bring the
detectable uplift to about +4.6 points.

**Validation.** The full draw and readout were run on July-October 2026 history with no strategy change: 200 random
splits per product, with the balance check and the adjustment.

| | Average uplift found | False signals (target 5 %) | Reported range vs actual spread |
|:--|--:|--:|--:|
| Cards | -0.02 pts | 4.5 % | 1.00 |
| Loans | -0.05 pts | 4.0 % | 1.04 |

With no strategy difference the method finds no uplift on average, flags a result by chance at or below the 5 % rate,
and its ranges match the real spread. The ranges in the readout can be trusted at the stated level.

### 7. Running the pilot

**Each month the readout confirms:**

- the control share is 20 % for each product, and no customer has changed group;
- the groups are still balanced;
- **delivery:** the share of each group placed as its strategy says (in-house team or agency), from DCORE;
- accounts per collector and per agency, by group (collectors and agencies work both groups, so a change in their
  workload reaches the control group too);
- UC1 reading volume by group (both groups are read by the same rules; a drop would show here).

**Monthly readouts track the pilot. The decision is taken at the planned read** (cards April, loans May), so a
chance swing in an early month does not decide it.

**Same for both groups:** both run in the same months, so seasonal effects such as Ramadan (about 8 February to
9 March 2027), policy changes and system changes reach both alike. Control customers get today's treatment, so nobody
is treated worse than now.

**Readout layout** (illustrative values, not results):

| Scope | Test | Control | Uplift (adjusted) | 95 % range | Reading |
|:--|--:|--:|--:|:--|:--|
| Cards overall, resolution | 15.1 % | 13.2 % | +1.9 pts | +0.7 to +3.1 | uplift |
| Cards overall, money per customer (AED) | 476 | 468 | +8 | -30 to +46 | guard met |
| Cards Low Yield, resolution | 5.6 % | 4.9 % | +0.7 pts | -0.6 to +2.0 | not yet clear |
| Loans overall, resolution | 21.0 % | 20.4 % | +0.6 pts | -4.5 to +5.7 | not yet clear |

### 8. Timeline

| | Cards | Loans |
|:--|:--|:--|
| First allocation file | January (December month end) | February (January month end) |
| Intakes | January, February, March | February, March, April |
| Monthly readouts | February, March | March, April |
| Decision | April | May (direction); six intakes for a firmer read |

### 9. Set before launch

| Item | Owner | Proposed |
|:--|:--|:--|
| Smallest uplift worth rolling out, per product | GRR | Compare with section 6 before launch |
| Loans in legal | GRR | Left out before the draw |
| Running restructure or settlement plans | GRR | Left out before the draw |
| Request and dispute customers | GRR | Own cells; their handling applies to the test group only |
| Monthly allocation file; control kept on today's allocation | GRR / Collections | |
| Code word list and register holder | GRR | Fixed before the first file |

### Appendix A: cell sizes

Customers per month by persona and band (lead account), July-October 2026 average, before the request / dispute split.

**Credit cards**

| Persona | 61-90 | 91-120 | 121-150 | 151-180 | Total |
|:--|--:|--:|--:|--:|--:|
| High Yield | 1,196 | 716 | 510 | 355 | 2,777 |
| Medium Yield | 1,473 | 1,166 | 964 | 845 | 4,448 |
| Low Yield | 1,751 | 1,747 | 1,708 | 1,534 | 6,740 |
| Zero Yield | 1,196 | 1,114 | 1,060 | 974 | 4,344 |
| **Total** | 5,616 | 4,743 | 4,242 | 3,708 | 18,309 |

**Retail loans**

| Persona | 61-90 | 91-120 | 121-150 | 151-180 | Total |
|:--|--:|--:|--:|--:|--:|
| High Yield | 174 | 110 | 65 | 24 | 373 |
| Medium Yield | 364 | 249 | 178 | 80 | 871 |
| Low Yield | 379 | 365 | 348 | 184 | 1,276 |
| Zero Yield | 249 | 253 | 238 | 136 | 876 |
| **Total** | 1,166 | 977 | 829 | 424 | 3,396 |

### Appendix B: common questions

| Question | Answer |
|:--|:--|
| Why not a sample per persona? | The pilot takes every eligible customer. The draw is within each persona, so every persona has 20 % held back and the mix matches the rollout. |
| Payment rates differ a lot between customers. | Every cell has 20 % held back, and the adjustment uses each customer's history. |
| Could collection group, call evidence or nationality bias the result? | The draw decides the group, not these features. Collection group and call evidence are in the balance check. |
| Customers with several accounts? | The customer is the unit; all accounts share a group. Customer-level results are shown beside the main one. |
| What if the new action equals today's for some customers? | They stay in: the result is the uplift the bank would see after rollout. The share whose team changes is reported. |
| Why read each customer only at the month after their draw? | After the first month, who is still at 61-180 depends on the group. Reading each customer once keeps the comparison random. The launch group's 3-month read shows whether the gain holds. |
| Why the money guard? | A higher resolution rate is only good if it does not come from giving more away. |

### Appendix C: terms

- **Days past due (DPD) bucket:** 61-90, 91-120, 121-150, 151-180 days overdue.
- **Persona:** High, Medium, Low or Zero Yield, from the customer's credibility, ability and deterioration path.
- **Resolved:** the account did not move to a worse bucket by the next month end (or was closed by payment or
  settlement).
- **Points (pts):** percentage points, the difference between two rates.
- **CIF:** the bank's customer number.
- **UC1:** signals read from collection calls (reason, intent, capacity).
