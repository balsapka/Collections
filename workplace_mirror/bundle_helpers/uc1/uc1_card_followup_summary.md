# UC1 card follow-up: summary (cc_60_180, rl_60_180; 180+ not run)

Source: `uc1_card_followup_<model_id>.{md,json}` (full run, l1 rerun in `*_l1.*` after a bug fix in l1).
Export snapshot 2026-08-31, UC1 read calls end 2026-07-16, DCORE ends 2026-11-25,
persona end 2026-09-30. Exploration only. Aggregates only; collectors appear as counts and quantiles.
Association only wherever levers meet outcomes.

## a. Tie-outs (month end 2026-07-31, 61-180; cards / loans)

| item | expected | computed | status |
|---|---|---|---|
| accounts | 18,397 / 3,728 | 18,397 / 3,728 | match |
| UC1 reading of any age (frame) | 3,525 / 679 | 3,525 / 679 | match |
| gates anchors (b) | 17,781 / 3,217 | read calls in (b): 17,781 / 3,217 (h1 table); the tie-out row compared **all staged** calls: 20,686 / 4,130 | match; **the row compared the wrong set (my slip, fixed in the snippet)** |
| card-view customers | 4,161 / 728 | 4,161 / 728 | match |
| read calls with a same-day DCORE handler | 28.1% / 11.1% | 31.0% / 12.6% (30.5% / 12.5% inside (b)) | **MISMATCH**, not adjusted. UC1 reads still end 07-16, so it is not "moved"; DCORE now runs to 11-25 (cause not proved) |
| read calls inside 61-180 by the monthly rule vs month-end count | 1,013 / 936 | 1,001 / 934 | close (-12 / -2) |

## b. Verdict

- **Plans:** codes still open. `col_mst_codes` is not in the database (TABLE_OR_VIEW_NOT_FOUND), so no code
  list exists and `SETTLEMENT_LEVELS` stays empty. Where a proposer is on record (35% cards / 30% loans of
  plans) it is a DCORE conversation user for **79% / 56%**; `szauthrizedby` has the same fill and share
  (likely the same value) and `authorised_ts` is 0%.
- **Handler map:** read calls with a handler **31.0% / 12.6% -> 100% / 100%**. It agrees with the same-day
  DCORE row for 90.9% (n=8,086) / 86.5% (n=602); index `agent_id` = staging `agentemailid` for 100% of 13,541
  / 2,672. Coverage is 100% because every read call has an agent id, not because the map is exact: 9-14% of
  the testable calls disagree.
- **Collector spread (cards only):** only **days to the next attempt** varies by collector (IQR 3.6 days,
  reliability 0.92, 69 collectors with 30+ rows, 27 in both halves). Promise follow-up has a real but small
  spread (IQR 7.3 points, reliability 0.98: under the 10-point bar). Plans, waiver, escalation: little spread.
  Promise amount and date: fewer than 10 collectors. Loans: nothing readable (17 collectors, reliability not
  computable).
- **Inside 61-180:** the next conversation is handled by the call's handler for only **1.2% / 2.1%** of
  anchors (allocated collector 3.4% / 2.2%, someone else 64% / 70%, none within 90 days 30% / 24%). Yes,
  whoever works the account next did not hear the call. The allocation part is weak (see f).
- **E6:** no reaction survives a handover (no `travels`). Set b: 6 (cards) / 3 (loans) values read "another
  handler only (odd)"; on the 61-180 anchors every value is "too thin" (491 / 522 calls).

## c0. DPD bucket of the account in the call's month (monthly rule)

Cards: native `dlq_bucket` 4-7 = 61-180, 8+ = 180+ (value counts: 4: 45k, 5: 40k, 6: 36k, 7: 32k, 8: 29k, 9:
381k account-month rows; 9 is large, check it is a charged-off code). Loans: 3-6 = 61-180, 7 = 180+.

| set (cards) | calls | inside | before | after | never |
|---|---|---|---|---|---|
| all calls | 55,466 | 2.8% | 80.1% | 0.9% | 16.1% |
| UC1-read calls | 39,883 | 2.6% | 83.2% | 0.9% | 13.3% |
| read, FRESHFLOW / cards / loans / PREDUE | 19,459 / 15,615 / 1,605 / 3,139 | 1.8 / 1.6 / 23.4 / 1.1% | 84.2 / 85.4 / 41.9 / 86.9% | 0.1 / 0.1 / 18.3 / 0.3% | 13.8 / 12.7 / 16.3 / 11.6% |

| set (loans) | calls | inside | before | after | never |
|---|---|---|---|---|---|
| all calls | 9,663 | 17.4% | 68.8% | 3.1% | 9.2% |
| UC1-read calls | 6,917 | 13.5% | 75.4% | 2.3% | 7.5% |
| read, FRESHFLOW / cards / loans / PREDUE | 2,406 / 2,010 / 1,997 / 458 | 14.7 / 14.1 / 10.5 / 16.6% | 74.4 / 75.9 / 76.0 / 78.2% | 3.1 / 2.7 / 1.2 / 1.3% | 6.3 / 5.3 / 12.2 / 2.8% |

Months from the call to 61-180 (read calls, before): cards 1: 17%, 2: 38%, 3: 17%, 4-6: 27%, 7+: 2%; loans 24
/ 22 / 19 / 33 / 2%.
**Cards: "most read calls came before 61-180" is true (83.2%) and is a property of the calls (all calls
80.1%). Loans: true (75.4%), and partly of which calls UC1 read (all calls 68.8%).** Cards' own "loans" queue
is the exception (23% inside, 18% after).

## c. s1 plans and waivers

Plans: cards 14,575 (3,248 proposed since March), loans 1,103 (292). Codes (cards, all plans): PRA 10,984, PR
1,826, DPS 529, RGLA 527, RGL 515, ND 120, HXBL 45; loans PRA 610, PR 204, RGL 184, DPS 69, RGLA 24. No
meaning guessed.

| code (plans since March, cards) | plans | below total due | median discount | median instalments / tenor (months) | schedule | waiver row | WAIVER_RULE |
|---|---|---|---|---|---|---|---|
| PRA | 2,256 | 99.8% | 72.9% | 6 / 5.0 | 96.6% | 99.5% | 83.0% |
| DPS | 527 | **0.0%** | - | 12 / 10.9 | 100% | 100% | 100% |
| RGLA | 199 | 97.0% | 75.7% | 3 / 1.8 | 87.9% | 95.5% | 69.8% |
| PR | 160 | 98.8% | 76.9% | 3 / 1.8 | 100% | 98.8% | 90.6% |
| RGL | 83 | 91.6% | 64.5% | 7 / 0.9 | 84.3% | 91.6% | 43.4% |

Loans (all plans): PRA and PR are one instalment, tenor 0, 100% below the total due (median discount 81%); RGL
7 instalments / 11 months; DPS never below the total due (cards and loans), 12 instalments, 100% waiver. Over
all plans nearly every plan has a waiver row (cards 94-99% of the big codes), so "a waiver row exists" does
not separate anything.
Date and actor (cards / loans): `proposed_ts` 34.8% / 29.9%, raw `dtproposedon` 34.7% / 30.2%, `szproposedby`
and `szauthrizedby` 34.7% / 30.2%, `szuserid` 80.7% / 74.4% (only 9.3% / 7.4% of those are collectors, so it
is the creating system user, not the proposer). 517 / 189 distinct conversation users.
Waiver size (plans with a waived amount, % of total due): cards p10 3.4, p50 12.0, p90 43.5; loans p10 3.3,
p50 12.5, p90 80.6. By fee line: CHARGES and INTEREST are waived 100% of the line but only 4.7% / 3.5% (cards)
and 0.4% / 1.0% (loans) of the plan's due; PRINCIPLE is the real concession (median 4.4% of the plan's due on
cards, 13.2% on loans; median AED 2.6k on cards, 33k on loans). **`WAIVER_RULE` (>= 5% of total due) keeps
4,113 of 14,575 card plans and 266 of 1,103 loan plans.** For cards only 4,910 plans reach 1% against 14,113
with a waived amount, so `total_due` is probably missing on many plans and the rule cannot see them (to
check). A simpler rule on the PRINCIPLE line alone fits the table better.

## d. h1 handler map
Table in b. Disagreements with the same-day row are counted and the same-day row wins: 739 (cards) / 81
(loans) read calls. Coverage: same-day row only 31.0% / 12.6% (17,781 / 3,217 read calls in (b): 30.5% /
12.5%); with the map 100% / 100%.

## e. g1b collector spread (months 2026-03 to 2026-08, 30+ rows per collector)

Collectors with 10 / 20 / 30 rows: cards 150 / 93 / 69, loans 39 / 23 / 17 (promise amount and date: 14 / 7 /
4 and 8 / 4 / 1).

| lever (cards) | collector p10 / p25 / p50 / p75 / p90 (points, standardised) | IQR | reliability (collectors in both halves) | variance between | reading |
|---|---|---|---|---|---|
| promise within 14 days | -11.5 / -9.4 / -4.8 / -2.1 / +11.2 | 7.3 | 0.98 (27) | 36% | little spread |
| days to next attempt (days) | -3.1 / -2.1 / -1.0 / +1.5 / +4.3 | 3.6 | 0.92 (27) | 13% | **varies by collector** |
| any plan 14 d | -5.8 / -4.3 / -1.9 / +2.4 / +10.5 | 6.7 | 0.96 (27) | 10% | little spread |
| waiver 14 d (rule) | -5.3 / -4.0 / -1.7 / +1.9 / +10.6 | 5.9 | 0.95 (27) | 9% | little spread |
| escalation 14 d | -0.5 / -0.4 / -0.3 / -0.2 / +0.3 | 0.3 | 0.56 (27) | 1.5% | little spread |

Each plan code on its own: little spread (PRA 6.7 IQR, others near 0). Loans: every lever "little spread" or
"not visible"; the reliability needs 10 collectors in both halves and only 4-5 had them. Plans carry no
collector in the data except the proposer (see c).

## f. g2b handover inside 61-180 (anchors: read calls 61-180 in the call's month by c0; no DPD field in allocation_state)

| | cards | loans |
|---|---|---|
| anchors (analysed) | 1,001 | 934 |
| call's handler known | 100% | 100% |
| `collector_id` filled in snapshot rows | 88.8% (1.66M rows) | 85.1% (369k) |
| anchors with an allocated collector in the month / exactly one | 59.4% / 45.6% | 22.4% / 21.3% |
| call made by the allocated collector | 0.8% (n=595) | 10.0% (n=209) |
| allocated collector holds >= 80% of the month's conversations / <= 60% | 21.1% / 76.7% (n=180) | 24.2% / 71.7% (n=99); median share 0% both |
| next conversation by: call's handler / allocated / someone else / none in 90 d | 1.2 / 3.4 / 64.0 / 29.8% | 2.1 / 2.2 / 69.9 / 23.8% |

Within 0-3 days the next conversation is someone else for 92% (cards) / 91% (loans). **Caution:** an allocated
collector who almost never appears as a handler (median share 0%) points to different identities in
`collector_id` and in `agent_id` / the mail name (or a pool allocation), so the allocated-collector rows are
not reliable. The call's-handler result does not depend on it.
Already in the remarks (0-3 days after the call; same / another / none): reason 39 / 14 / 47% (cards), 41 / 10
/ 49% (loans); capacity 2 / 3 / 95% and 4 / 2 / 95%; intent 25 / 24 / 50% and 28 / 28 / 44%; request 0 / 56 /
44% and 0 / 55 / 45%; dispute 15 / 0 / 85% and 8 / 0 / 92%. "No remark reading" is not "no remark": UC1 drops
remark days it cannot map.

## g. e6b collector reaction (handler = h1 handler)

Set b (gates anchors, 3,367 cards / 1,274 loans calls): cards 10 too thin, 15 no difference that counts, 3 no
reaction seen, 6 another handler only; loans 19 / 7 / 3 / 3. Set g2 (491 / 522 calls): all too thin. "Another
handler only" values: cards: reason reduced_employment (attempt), reason has_employment (promise), capacity
none (promise), intent no_payment (promise), request deferral (attempt and promise); loans: capacity full
(attempt), capacity none (promise), intent partial (attempt). Plans and waiver are in the tables as any-actor
levers (no actor in the data). Read with care: these are 3-6 of ~65 tested cells and the call's handler is the
mail name, wrong for 9-14% of calls.

## h. a1 reading age and e4b said against data (card view, snapshot 2026-08-31)

- **Age:** no reading is under 31 days old (UC1 reads end 07-16); all sit in 31-90 and 91-180 days (cards
  capacity: 393 vs 1,531). Source of the latest observation: capacity is mostly transcript (cards 1,595 of
  1,949), reason / intent / request / dispute mostly remark (reason 1,699 of 2,952, intent 1,934 of 3,523).
  The latest observation names another level than the card value for 0-4.2% of customers (cards) and 0-3.9%
  (loans).
- **Why no call date last time:** the EDA aged only transcript calls (20-33% of customers on cards, 41-65% on
  loans); every field with a level now has a date (100%) from the evidence table, mostly through remarks. The
  three repayment slots (amount, date, plan) get **no date (0%)**: the slot match on the evidence level did
  not work, still open.
- **Latest conversation of any kind:** 0-30 days 10.5% (cards) / 17.9%, 31-90 37.8% / 34.5%, 91-180 51.7% /
  47.7%. It is more than 30 days newer than the latest evidence for capacity in 40.2% / 38.4%, intent 29.0% /
  32.6%, reason 31.3% / 35.1%.

| stated capacity x Ability (cards, n=1,924 with one level; loans n=358) | Matches | Says more than data | Says less than data | Data can't see income |
|---|---|---|---|---|
| full (386 / 66) | 24.4% / 15.2% | 31.3%* / 43.9% | 0 | 44.3%* / 40.9% |
| partial (952 / 195) | 58.1%* / 71.8%* | 0 | 0 | 41.9%* / 28.2% |
| none (586 / 97) | 39.4%* / 53.6% | 0 | 18.4%* / 14.4% | 42.2%* / 32.0% |
| all | 45.6%* / 56.4%* | 6.3%* / 8.1% | 5.6%* / 3.9% | 42.5%* / 31.6%* |

(* cell has 100 or more customers; cards / loans.) No single stated level: cards 2,237 of 4,161, loans 370 of
728. Cards by reading age: Matches 52.9% (31-90) vs 43.8% (91-180), can't see income 35.1% vs 44.4%.
Intent x promise record (cards, one stated intent level): will pay 3,052: credibility High / Moderate 73.3%,
Low with promises 15.7%, no promise on record 11.1%; did not offer to pay 263: 39.5% / 27.4% / 33.1% (the last
two under 100). Loans: will pay 531: 55.2% / 12.8% / 32.0%; did not offer to pay 31, too thin. Credibility
Unknown with promises is 0 in both (an empty cell by construction). Loans by product: only Personal Cash Loans
reaches 100 (Matches 63.1%).

## i. l1 levers in use on in-house accounts (tier from `uc1_reach_frame`; month ends 03-31 to 07-31; levers in 90 days; association only)

Cards: 10,139 in-house account-months (of 80,395 in 61-180). Promise 6.2% (on a salary day 2.6%), plan 6.7% (=
waiver or discount: every plan carries a discount or waiver), none of these **87.9%**, collected AED 1,717 per
account. PRA 5.0%, DPS 1.0%, RGLA 0.5%; no reschedule code decoded. Three segments hold 96% (cure_history |
reachable | able 4,189; curing_now | reachable | able 4,120; curing_now | non_reachable | able 1,418): promise
6.1 / 7.5 / 3.5%, plan 9.0 / 4.4 / 6.3%. Non-reachable gets fewest promises.
With a UC1 reading (16.6% of in-house): promise 9.1% vs 5.6%, plan 10.7% vs 5.9%, collected 1,683 vs 1,721
(reading customers are called more; association, not effect). Match / differ (reason against income; 345 / 232
account-months): promise 10.1% / 6.5% (bank sees no income 7.8%), plan 11.9% / 11.2% (7.8%): match is no
different in plans, promises somewhat higher. Ability cells: matches 9.8% promise, 11.3% plan; says-more /
says-less cells under 100.
Loans: 2,642 in-house account-months: promise 7.6% (salary day 4.5%), plan 2.9%, none 89.7%, collected AED
5,996. With reading promise 11.8% vs 6.8%, plan 2.5% vs 3.0%. All match / differ and intent cells are under
100 account-months: no read.
**Levers concentrate in promises (cards also plans) in the reachable segments; about 9 in 10 in-house accounts
get none of the three in 90 days; match / differ shows no different plan mix.**

## j. r1 deck numbers, old against new (snapshot 2026-08-31)

| number | old | new cards | new loans |
|---|---|---|---|
| one stated ability level, Ability Unknown | 817 of 1,924 (cards) | **817 of 1,924 (same)** | 113 of 358 |
| say they lost their job: income stopped / dropped | 185 of 395; 97 of 195 | 434 of 1,100 (39%, moved) | 87 of 224 (39%, moved) |
| ... income continues / bank sees no income | - | 17.6% / 42.9% | 17.9% / 43.3% |
| still working: income continues | 154 of 339; 54 of 134 | 391 of 1,238 (32%, moved) | 53 of 212 (25%, moved) |
| ... stopped or dropped / no income | - | 40.2% / 28.2% | 47.6% / 27.4% |
| stated dispute | 870 of 4,161; 144 of 728 | same | same |
| ... no DCORE dispute code / no Credibility flag next month end | 98.8% / 99.9% | 94.6% / 98.2% (n=870) | 99.3% / 100.0% (n=144) |

Dispute types (cards): system_problem 714, other 102, customer_scammed 43; loans system_problem 133. The job
and dispute rows are **not like for like**: the old numbers used customers with a reading in the last 90 days
at month end (395), the new ones every card customer with the value (1,100), and the "no DCORE dispute code"
window here is all rows since March. The Ability row is the clean tie.

## Open items
`col_mst_codes` missing (ask DCORE ops for the code list location); the `total_due` gap on cards;
repayment-slot evidence match; whether card bucket 9 is charged-off; the same-day handler 31.0% vs 28.1%; the
allocation identity; a UC1 refresh (reads end 07-16, so no reading is under 31 days old).
