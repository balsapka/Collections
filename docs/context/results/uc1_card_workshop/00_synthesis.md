# UC1 on the collector card: workshop synthesis (2026-11-27)

Internal. Five papers in this folder: 1 operations, 2 causal and behavioural, 3 signal design, 4 conduct and
governance, 5 red team. Shared brief: `BRIEF.md`. Numbers in brackets name the paper. This version includes a critic
round (red team, operations, conduct).

## The question

**A/B split (user, 2026-11-29).** Goal A: who pays (ranking and allocation), where UC1 adds at the margin. Goal B:
context for the next person. GRR chooses the main goal; the deck (v29) presents both.

UC1 barely predicts who pays under today's strategy. The user's reframe: its value may be in what it tells the person
working the account, which changes their choices. Our observational tests cannot see that. UC2 decides who works the
account. UC1 is reduced to a few card data points and tested in the pilot. Agreement and disagreement between what the
customer says and what the data shows count as signals too. Missing data is ignored here (more signals are coming).

## What the workshop agreed

1. **Judge UC1 on decision value, not ranking.** A row earns its place if the best action differs by its value.
   Today's outcomes already include the reaction of the collector who heard the call (2, 3, 5).
2. **The value sits with people who did not hear the call:** the next collector (calls on one customer are a median
   4 days apart; the next conversation is with a different agent 98% of the time on cards, see G2), the other product's queue (UC1 is per
   customer; 18% of card accounts have another product overdue), the agency, team leads and strategy. Today the story
   exists only as free text spread over remarks and codes (1, 5).
3. **Not a persona axis.** UC1 does not rank inside persona states. A reading exists only after the bank calls, so
   allocation would feed on its own calls. About 37% of readings change between calls a few days apart. UC1 is per
   customer, the persona per account. The reason may come back later as a strategy split if the pilot shows money moves
   on it (1, 3).
4. **Two channels.** The card serves the call and dispute / hardship routing inside GRR's existing processes. The
   segment report serves strategy (how many customers lost their job per segment, dispute volume, how often stated and
   observed differ). UC1 is not a segment key (1, 5). **User, 2026-11-28:** UC1 can still route a case inside the
   persona allocation: a dispute, or a customer whose words differ from the data (the agreement matrices, data layer),
   may warrant a senior collector instead of a junior one. GRR owns the routing rule. If it runs only in the UC1 arm,
   that arm tests card + routing together. Route on a recent reading at load. Routing "says less than data shows"
   cases to senior collectors needs the hardship guardrails: a senior collector handles a complex case, it is not
   a verdict on the customer.
5. **Leave out:** UC1 confidence (UC1's own method; most stated values are LOW, so it is neither shown nor used to filter,
   split or judge a value: user, 2026-11-28), fraud suspicion, UC1's own bank check (`supporting_data`), transcript text, a
   "changed since last call" marker, and verdict words (refuses, won't pay, inconsistent, mismatch) everywhere,
   internal text included (all).
6. **"Mentioned" is not "promised".** A value from an older call than the last one shows its month (1, 2, 3, 4).
7. **The planned two-arm card test cannot isolate UC1.** It tests persona and UC1 together (2, 5).

## Proposed card (in-house), 15 rows → 12

What the customer said sits on the same line as the data it relates to. No tag: agreement shows by position.
Each half of a line is 1-3 words. Dates only, no counters (the card is loaded monthly).

| # | Row | Example | Source |
|---|---|---|---|
| 1-3 | Account ID · CIF ID · DPD bucket | unchanged | |
| 4 | Raised by the customer | Dispute: bank or system error · Asked to reschedule | UC1 dispute + request type |
| 5 | Last conversation | 12 Jul · card | UC1 + call metadata (product where the call's agreement is known, else "any product") |
| 6 | Reason given | Lost job · hardship mentioned | UC1 reason |
| 7 | Credibility │ customer said | Moderate · 1 kept, 1 partly, 2 not │ Pay part, later | Credibility + concluded promises │ UC1 intent |
| 8 | Ability (bank data) │ customer said | Low │ Can pay in full | Ability │ UC1 capacity |
| 9 | Mentioned, not promised | AED 2,000 · 25 Sep · after salary · plan | UC1 repayment details + period |
| 10-12 | Deterioration · Locatability · Tier | unchanged, moved to the bottom (they drive allocation, not the call) | UC2 |

Display rules:
- "Raised" comes first: a dispute changes the opening and is the conduct risk (1).
- Intent values: Pay in full / Pay part / Pay later / Did not offer to pay (4).
- Reason labels: Still working / Lost job / Less work or pay / More commitments. Lost job, less work or pay, and later
  medical or bereavement add "hardship mentioned"; medical and bereavement show only the marker, never the detail.
  GRR may attach its hardship procedure's name to the marker; we do not choose a treatment (4).
- Promise count: concluded promises only (not yet due are left out). Credibility stays the GRR-signed state; the count
  sits beside it, so "Low" with no promises reads differently from "Low" with promises not kept (4, 5).
- Ability Unknown shows "Not visible to the bank" (4).
- "No conversation read" replaces rows 4-6 and 9 when there is no reading; rows 7-8 then show the data half only.
  Inside the block a dash means "not said" (1).
- Islamic accounts: "asked to reschedule", "asked about early settlement"; the Shari'ah board approves the wording on
  Islamic accounts (4).

**Agencies.** Agencies usually work from a placement file, not DCORE. If GRR wants UC1 there: a few columns at placement
and each monthly refresh (dispute yes / no, hardship mentioned, payment period, ask type plan / settlement / reschedule,
last conversation with the bank), no promise record, ability or stated values. First confirm what agencies see, the
data-sharing basis, and that GRR's dispute and hardship rules cover placed accounts. Agency calls are not in Genesys, so
UC1 never reads them (1, 4).

## Agreement and disagreement

The user's point holds: both carry information.
- "Cannot pay" with Ability Low: consistent hardship.
- "Can pay in full" with Ability Low: money the bank cannot see, or over-promising. Loans in this cell paid more
  (+9 pp, n 165).
- "Cannot pay" with Ability High: something changed, or debts elsewhere. No payment signal so far.
- "Will pay" with no promise on record, vs "will pay" with earlier promises not kept: different situations.

**Two computed fields** (3), built in the data layer only:

Ability (stated capacity vs Ability):

| Says | High | Moderate | Low | Unknown |
|---|---|---|---|---|
| can pay in full | Matches | Matches | Says more than data shows | Data can't see income |
| can pay part | Matches | Matches | Matches | Data can't see income |
| cannot pay now | Says less than data shows | Says less than data shows | Matches | Data can't see income |

Promises (stated intent vs Credibility and promise history):

| Says | High or Moderate | Low, promises on record | No promise on record |
|---|---|---|---|
| will pay (full, part, later) | Matches | Said they'd pay; earlier promises not kept | Said they'd pay; no promise on record |
| did not offer to pay | Did not offer to pay; record is good | Matches | Matches |

The promises field uses only promises made before the call (a promise taken on that call is not the record). It
describes; it is not a credibility check.

**Where they go.** Both feed the segment report, the pilot's subgroups and the EDA. On the card, all three critics now
back side by side with no tag (operations dropped its tag version). The **ability** tag may be tested in the vignette
(G3). The **promises** tag never goes on the card, whatever G3 shows: it reads as a verdict on honesty (4).

## EDA plan (full data)

From paper 3, trimmed in the critic round. Unit: customer-month with persona states, within product, adjusted for
segment and DPD bucket. A difference counts at ≥ 5 pp with n ≥ 100 per cell and a 95% interval that excludes 0. "Same" needs the interval
inside ±5 pp. Anything else is "too thin", never "no difference" (at 100 per cell a 5 pp gap has a ±13 pp interval).
UC1's own EDA is the reference (`docs/context/reference/uc1_data_kb.md` §4.3, §5, §7: co-occurrence, 61.5% / 63.6%
same between consecutive calls, their stated-vs-data check). E2 comes free with E1's crosstabs.

| # | Question | Decision it feeds |
|---|---|---|
| E1 | Do capacity and intent (and reason and capacity) say the same thing? | Strong overlap: one of them leaves the card, stays in the data |
| E2 | Which level pairs are unexpected (lift ≥ 2)? | Segment report only, not the card |
| E3 | How stable is each signal between calls, and around script launches? | Unstable fields show their month or leave the card |
| E4 | How do stated and observed line up (at the card's month and the call's month)? | Cell sizes for the pilot subgroups; rare cells stay side by side, never relabelled |
| E5 | Do values differ on outcomes other than payment (next contact, promises made and kept, requests granted, disputes closed, roll / cure, placement, concessions)? | Same everywhere: merge into the neighbour value; too thin: keep. Lost job, cannot pay and dispute stay (duty of care) |
| E6 | Do collectors already act differently by signal: agent on the call vs next handler? | Only the first agent reacts: lost at handover, the card's case. Both react: already travels, lower priority |
| E8 | Does each computed field add over its two parts? | Adds nothing: drop it from the segment report |
| E9 | Does a customer-level reading fit each account? | Mismatch over 20%: name the product on the card |

## Pilot

**Gates, in this order** (cheap; 1, 4, 5):

| Gate | Check | If it fails |
|---|---|---|
| G4 Reading quality (first) | QA team that already scores calls labels the value the card would show (UC1's customer-level value at load, not one call's extraction) against the customer's recent calls, Arabic and English: precision ≥ 90% and a recall check on lost job and dispute (a missed hardship statement is the duty-of-care failure). Thresholds are our judgement, not a rule | The field stays off the card. Our case review read 20 loan calls with an unlogged promise: 6 clear and 2 borderline misreads (a selected set, not a precision figure) |
| G1 Room to act | DCORE, within product × bucket: spread of promise amount (% of due), promise date distance and follow-up gap by collector; share of plans, settlements, waivers, escalations, and who chose them | Little spread: UC1's case rests on the segment report and dispute / hardship routing |
| G2 Is it new? | Genesys agent id: share of next contacts by a different agent; other-product queue; 50 accounts, card vs last 3 remarks | Mostly the same agent and already in remarks: focus on handovers |
| G3 Vignette | 10-15 collectors, 40 past accounts, about 5 seconds per case, counterbalanced versions (with / without UC1 rows; ability tag vs none); record the planned action. Needs the ops manager; avoid month end and Ramadan | Under 10% of actions change: the money test will be null. Shifts mostly to concessions: guardrails first. Harsher on hardship: fix the wording |

**Design** (2, 5):
- Three arms: no card · persona card · persona + UC1 card. Randomise by CIF, stratify by segment, tier and DPD bucket,
  cluster errors by collector. If the gates delay UC1, the persona arm can start on 4 Jan and the UC1 arm join once G4
  passes (judgement).
- **Subgroups fixed at the monthly load**, never from what happens during the pilot: reading present at load; current
  owner is not the last caller at load; agreement cells and reason values at load. The card can change who gets called,
  so subgroups defined later are biased.
- **Primary outcome:** actions for UC1 vs persona (offer mix, plan length, promise amount and date, concession %, days to
  route a dispute, hardship referrals, follow-up gap, promise amounts bunching on the stated amount), measured on everyone randomised (share with a promise, not the mean among those who promised), two or three primary actions named in advance. Money for card vs
  no card. This changes the card test GRR agreed (money only), so it is a decision.
- **Money:** net = cash collected − value forgiven, plus balance left at month 6, per CIF over 90 days, on everyone
  randomised. Late charges on Islamic accounts go to charity: leave them out of both cash and value forgiven.
- **Power** (rough, judgement). Card vs no card: about 2-3 points of payment rate per monthly card cohort. UC1 vs
  persona, read on accounts with a reading at load. Ceiling (UC1 reads every conversation; ~26% of card accounts talk
  to us in 90 days, ~1,600 per arm per cohort): about 4 points of payment rate per cohort, about 2.5-3 points over
  three cohorts; action shares of ~20% detectable at about 2-3 points. Today: readings under 90 days are 7.1% of card
  accounts, ~435 per arm, 8-9 points. Loans: large effects only. Money alone is out of reach. Monthly cohorts are
  mostly the same customers, so three cohorts gain less than stated.
- **Bias toward null, stated up front:** the same collectors work every arm and carry what the card teaches them to
  other accounts (contamination). With 30+ collectors, randomise each collector's card share (30% vs 70%) to measure
  it. Only worked accounts can be affected, so the measured effect is diluted by the share worked. Results are a lower
  bound.
- **Guardrails, enforced:** stop thresholds set in advance for complaints, contact pressure on hardship accounts and
  hardship referrals; Compliance can halt an arm. Dispute routing and hardship handling run unchanged in every arm.
  Compliance approves the design.
- **Gaming:** check remark wording by arm, before vs after the start (collectors may write remarks to shape the card).
- **Freeze** card logic, UC1 version and wording. Log strategy changes. Read by month (novelty; Ramadan 2027 is about 8 Feb to 9 Mar).
- **Logging:** a field on the main screen logs no views; only a separate tab does. Ask DCORE IT early. Agencies give no
  view or action logs.
- **Timing:** from a January start, three cohorts plus 90-day money give a first read around June 2027, the month-6
  balance a full read around September 2027. Tell GRR now. Actions need no 90-day wait and can be read around April 2027.
- The signal → action hypotheses (paper 2) go into the pre-registration only. They never appear on the card or in GRR
  text: we do not suggest collection actions.

**What a null means.** Actions unchanged: an adoption or design problem, not proof UC1 is useless. Actions changed but
money did not: the new choices do not pay, or the gain is too small to see. A flat average can hide opposite effects.

**Governance:** see paper 4. Points to settle: UC1 in the AI inventory (whether formal model standards apply is Model
Risk's call); a DCORE remark code to flag a wrong reading; Data Protection checks that customers are told calls are
read by AI and have a correction route; name the bank's home regulator before any rule is quoted to GRR (paper 4 mixes
CBUAE and SAMA, partly from secondary summaries).


## Gate and EDA results (PROD, 2026-11-28)

Cards and loans 61-180 only (180+ not run). Summaries: `workplace_mirror/bundle_helpers/uc1/uc1_card_gates_summary.md`
and `uc1_card_eda_summary.md`. Tie-outs match except "reading of any age": 3 card accounts and 1 loan account off.

| Gate or check | Verdict | Key number | Open |
|---|---|---|---|
| G2 is it new | Cards: the next handler is new. Loans: unclear | After a read call the next conversation comes within 14 days for 67% / 61% (cards / loans). Different agent 98% where both are known, about what random assignment among ~200 agents gives. Median top-handler share of a customer-month's conversations: 50% cards, 100% loans. Read calls before 61-180 by the account's bucket in the call's month: 83% / 75% (follow-up c0; the first read, 94% / 71%, was a month-end approximation) | Answered by the follow-up (below) |
| G1 room to act | Partly | A promise is 1 instalment (rule), about 5% of the outstanding (p10-p90 2-11%), dated 0-16 days out, on a salary day 39-52% of the time. A promise within 14 days varies by collector (IQR 16 points; 17% of variance between collectors) | About 6 conversations per handler a month, so no collector reaches 30 rows (pooled spread, g1b). Plan codes not decoded; the waiver flag is set on 97% / 86% of plans |
| E6 do collectors react | Not answered | Same-day promise after 56% of "pays in full" calls, 0% of "no payment" calls (the reading and the action are one event). Days 1-14: nothing "travels" or "lost at handover"; 3 readings differ for another handler only | Too thin, every loan reading included. Handler known for 28% / 11% of read calls |
| EDA overlap and stability | Nothing dropped or merged | Capacity-intent overlap V 0.38-0.45 cards, 0.54 loans. Unchanged at the next call within 30 days: intent 48%, period 54-61%, reason 58-63%, capacity 65-67%, request 65-67%, amount 72%, date 79-80%, dispute 85-87%, plan 90-93%. Reason, intent and period change over 40% of the time, so they show with their date | None |
| E4 said vs data (cards, 4,161 customers) | Stays in the data layer | 54% have no single stated level; Ability Unknown for 20%; 121 say more and 108 say less than the data shows (about 6% each of customers with one level) | Sonnet counted only the diagonal as "Matches": recount with our matrix (e4b) |
| E5 other outcomes | Too thin | 2 of 291 comparisons pass, where chance gives about 14. Both are "request" on cards: cure -9 pp, waiver within 90 days +8.5 pp | Only about 500 calls per model were in 61-180 at the call |
| E9 product fit | Loans: name the product | 66% of loan readings come from a call about another product; cards 19% (borderline) | None |
| Reading age | Needs the reading-age display rule (decision 9) | 84% of card-view customers have a value but no call date (remarks, or calls outside the extract) | Remark dates (a1) |

**What this changes**
- G2, cards: the next conversation is with a different agent 98% of the time where both are known. That is about what random assignment among ~200 agents gives, so the information is new to whoever talks to the customer next. 83% / 75% of read calls came before 61-180 (follow-up c0); inside 61-180 the next conversation is the caller's for 1-2%.
- The levers collectors own today that we can see: whether to take a promise, its size and its date. Plan levers
  wait for DCORE ops to decode the codes.
- History cannot show at this volume whether collectors react. G3 and the pilot measure it.
- On loans, row 5 (last conversation) names the product of the call. Row 6 (reason) needs a date for remark readings.
- Contamination follows the allocated collector (median top-handler share 50% on cards, 100% on loans); g2b is the check.

**Follow-up results (PROD, 2026-11-29)** (`workplace_mirror/bundle_helpers/uc1/uc1_card_followup_summary.md`; prompt
removed after this sync, last `f407731`). Cards / loans 61-180; associations only.
- **c0 before 61-180:** by the account's DPD bucket in the call's month, 83% / 75% of read calls came before 61-180
  (all calls 80% / 69%, so on cards it is how calls fall, not which calls UC1 read). Inside 2.6% / 13.5%.
- **g2b handover:** inside 61-180 the next conversation is the caller's for 1.2% / 2.1%, someone else 64% / 70%,
  none within 90 days 30% / 24%; within 0-3 days someone else 91-92%. The allocated-collector rows are unreliable
  (allocated collectors almost never appear as handlers: different ids or pool allocation).
- **Already in remarks** (0-3 days, same / other / none): reason 39 / 14 / 47% cards; intent 25 / 24 / 50%; capacity
  2 / 3 / 95%; dispute 15 / 0 / 85%. About half of what UC1 read is not in a nearby remark reading.
- **h1 handler map:** handler known for 100% (was 31% / 13%); disagrees with the same-day DCORE row for 9-14%.
- **g1b collector spread** (cards, 69 collectors with 30+ rows): only days to the next attempt varies (IQR 3.6 days,
  reliability 0.92). Promise within 14 days, plans, waivers, escalations: little spread. Loans: too few collectors.
- **s1 plans:** code list table `col_mst_codes` is missing, so codes stay undecoded. PRA (most common) is below the
  total due 99.8% with a median discount of 73%; DPS is never below the total due (12 instalments). Nearly every plan
  has a waiver row; PRINCIPLE waivers are the real concession. Proposer on record for 35% / 30% of plans.
- **l1 levers on in-house accounts** (March-July month ends, 90 days): no promise, plan or waiver for 88% / 90%;
  promise 6.2% / 7.6%, plan 6.7% / 2.9%. With a UC1 reading more promises and plans (called more). Words match /
  differ: no different plan mix (cards); loans too thin.
- **e6b:** no reaction survives a handover; set g2 all too thin.
- **a1 reading age:** no reading under 31 days (UC1 reads end 16 July); every level now has a date except the three
  repayment slots (still open).
- **e4b said vs data (cards, 1,924 with one level):** Matches 45.6%, says more 6.3%, says less 5.6%, data can't see
  income 42.5% (loans 56 / 8 / 4 / 32%).
- **r1 deck numbers:** Ability Unknown 817 / 1,924 unchanged; lost job with income stopped or dropped 39% (not like
  for like with the earlier 185 / 395, which used readings under 90 days); disputes without a DCORE code 95% / 99%.

**Still open:** DCORE ops for the code list; card `total_due` gap; repayment-slot dates; card bucket 9 (charged-off?);
allocated-collector identity; same-day handler 31% vs 28% earlier; the 50-account check (card vs remarks); a UC1
refresh.

## Decisions for the user

1. Card: stated beside data with no tag. Ability tag tested in G3 only; promises tag never on the card.
   *Review position (Fable, 2026-11-28):* yes.
2. Labels: Credibility stays, with the concluded-promise count beside it; Ability shown as "Ability (bank data)",
   Unknown as "Not visible to the bank". This touches the 26 Nov layout and labels GRR signed off.
   *Review position:* yes; the promise counts come from the Credibility engine so the two never disagree.
3. Card test: three arms, randomised by CIF, subgroups fixed at load; persona arm from 4 Jan, UC1 arm after G4.
   *Review position:* yes, with a minimum number of readings at load, and re-randomise the persona arm when the UC1
   arm joins.
4. Primary outcome: actions for UC1 vs persona, money for card vs no card (GRR agreed money only).
   *Review position:* yes, with two or three primary actions named in advance.
5. Gates: G4 first, then G1-G3, before the UC1 arm starts.
   *Review position:* gates and the G1b / G2b follow-up have run (2026-11-29); G3 next. G4 runs in parallel and blocks the UC1 arm.
6. Agencies: decide after confirming what they see and the data-sharing basis.
   *Review position:* yes, later.
7. Tell GRR the read dates (around June and September 2027 from a January start).
   *Review position:* yes, plus the earlier date for actions (around April 2027).
8. Hardship marker: we add "hardship mentioned" ourselves, the customer did not say it, and it can trigger a
   procedure. Keep it, or leave it to GRR / Compliance? *(Added after the review.)*
9. Display rules still missing: how old a reading may be and still show; what a tied value shows. *(Added after the
   review.)*
10. Collector spread (G1): pooled March-August, 30+ rows (69 card collectors). Answered 2026-11-29: only the pace
    of follow-up varies; promises and plans show little spread.
11. UC1's main goal for GRR: who pays (A) or context (B). GRR chooses; a UC1 group in the card test follows only if
    GRR chooses B. *(Added 2026-11-29.)*

## Data needs (assumed coming)

- `request_type` in UC1's customer export (row 4).
- A3 concluded-promise counts beside the Credibility state (row 7).
- DCORE actions, promise amounts and dates, concessions per account (G1, G2, E6). Handler id found:
  `dcore_prm_followup_outcomes.agent_id` (= `szuserid`, 99% filled on conversation rows); no DCORE-Genesys map yet.
- `settlement_type` code list from DCORE ops; plan actor and date (`rps_cur_header` `szproposedby`, `dtproposedon`).
- Agency placement (`szagencycode` empty) and a dispute case table (E5).
- Regular bureau salary (user idea, 2026-11-28): row 6 gains a data half from Ability's monthly income (internal +
  bureau), "Salary stopped (month)" / "Salary still paid" / "Not visible to the bank", beside the reason given. It
  uses the income trend, not the Ability state (Low is about level vs the instalment, not job loss). Side by side, no
  verdict; it never removes the hardship marker. Internal-only check so far: loans "lost job" 45% income stopped, 37%
  not visible; cards "still working" 56% continues, 22% stopped. Bureau data mainly shrinks "not visible"; it lags 1-2
  months (bulk pull months are inferred).
- Restructure data after 2026-05-31 (E5).
