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

The document goes to GRR for sign-off, so it stays simple: only as much method as GRR needs to trust the result. Keep
it at the appendix's length and level of detail; the method lives in its last section for the data team. Our code and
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
   card-drawn customers included.
7. **Left out before the draw:** deceased, loans in legal, running restructure / settlement plan at the month end.
8. **Subgroups** (persona, cards band) use the labels at the draw.
9. **Monthly checks:** 20 % held back, no group changes, balance, and delivery (share of each group allocated as its
   strategy says, in-house team or agency, from DCORE). The decision is taken at the planned read.
10. Main measure stays principal-weighted resolution; loans read as a direction.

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
- smallest detectable uplift (launch month and three intakes; overall, persona, cards band) and for the money check.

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

*Credit cards and retail loans, 61-180 days past due · Draft for GRR, December 2026 · Figures from July-October 2026*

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
  collector group. If they do not match within a limit set in advance, the draw is redone.
- The draw uses a fixed code word, so it can be audited and repeated. Collectors do not see the group.

### 3. What we measure

**Main measure: resolution rate** (agreed with GRR). An account is resolved if, at the month end after the customer's draw, its
days-past-due bucket is the same or better, or it was closed by full payment or settlement. Written-off accounts,
accounts moved to legal and accounts in a worse bucket are not resolved. The rate weights each account by its
outstanding principal.

Each customer is counted once, at the month end after their own draw, in the group they were drawn into, whether or
not the strategy was carried out for them. The three monthly intakes are added together.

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
it found no uplift on average and flagged a chance result no more often than expected.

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

### Method details (for the data team)

- **Draw:** cells = product x persona x handling (standard / request / dispute) x days-past-due band of the lead
  account (largest principal). Each customer gets a number from a SHA-256 hash of CIF and code word; within each cell
  the lowest 20 % go to control, with fair rounding so the overall share is exactly 20 %. Groups are registered by
  CIF; a loans customer already drawn through their card keeps that group.
- **Balance check:** standardised difference (gap between group averages / standard deviation) on deterioration,
  locatability, reachability, credibility, ability, resolved last month, paid in the draw month, open promise,
  collector group and team change versus today. Limit 0.1; for a small monthly intake, the larger of 0.1 and 2.6
  standard errors of the gap. A failed draw moves to the next code word in a list fixed before launch.
- **Estimate:** difference in principal-weighted resolution, adjusted for each customer's history at the draw (CUPED:
  resolved last month, paid in the draw month, principal, stabilised, UC1 reading on file, cell); the plain difference
  is shown beside it. 95 % ranges count each customer once.
- **Validation (A/A):** 200 draws per product on July-October 2026 history, no strategy change: average uplift
  -0.02 pts cards, -0.05 pts loans; chance results 4.5 % and 4.0 % against a 5 % target; reported ranges match the
  real spread (ratio 1.00 and 1.04).

### Appendix: customers per month by persona and band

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
