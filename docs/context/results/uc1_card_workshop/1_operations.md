# Operations view: what the card must carry from UC1

Role: senior collections operations lead. [E] = evidence from repo files (sources at the end). [J] = my judgement.

## 1. The decisions on an account

**61-180** [J, except where marked]

| Decision | Who, when | What would change it | Source |
|---|---|---|---|
| Dial now or hold | Strategy rules, daily | Promise not yet due; callback asked; dispute open | DCORE promise; UC1 date, request, dispute |
| Time and day | Dialer, daily | Salary day | UC1 period "next salary" |
| Channel | Strategy, monthly | Reachable, abroad | UC2 Locatability |
| Queue (standard, hardship, disputes) | Team lead, daily | Dispute; lost job; restructure asked | UC1 dispute, reason, request |
| In-house or agency | Strategy, monthly | Segment payment rates | UC2 tier; UC1 small (~115 card accounts a month [E1]) |
| Recall from agency | Strategy, ad hoc | Dispute; restructure asked; customer re-engages | UC1 dispute, request, last conversation |
| Opening and tone | Collector, first seconds | Last stance; reason; dispute | UC1 |
| Offer type | Collector within limits, else team lead / GRR | Short-term or lasting problem; income; what was asked | UC2 Ability; UC1 reason, stated ability, request |
| Amount, plan length, promise date | Collector | Income vs instalment; amount, date, time the customer named | UC2 Ability; UC1 named details, period |
| Push or accommodate | Collector | Past promises held? Story matches data? | UC2 Credibility, Ability vs UC1 stated intent, ability |
| Escalate, route dispute, refer hardship | Collector | Dispute type; lost job; escalation asked | UC1 dispute, reason, request |
| Follow-up date | DCORE rule or collector | Promise date; salary day | UC1 date, period |
| Next step after a missed promise | Strategy rules | Path, record, reach, latest reason | UC2; UC1 reason, dispute |

**180+.** Fewer decisions: keep, place or sell (monthly), legal, settlement and discount (GRR authority). Contact is
rare: 3.3% / 4.5% reached since March, and UC1 read almost none [E1]. Contact itself goes with payment (5-14% vs
about 1%) [E1]. So UC1 matters only on the rare conversation: it tells the settlement desk what was asked, why, and
any amount named [J].

Most UC1 value sits in the call and in routing, not in allocation. That matches the finding that UC1 does not move the
tier [E1].

## 2. Where the gap is

The collector who took the call heard it. Others did not [J]:
- **The next collector.** On a dialer floor the next call usually goes to someone else. Calls with signals on one
  customer are a median 4 days apart [E2]. The next collector has seconds, not time for the remark history.
- **The other product's queue.** UC1 is per customer. In the promise review 24% of card and 68% of loan customers hold
  both [E3]. Queues are split by product (cards 31%, loans 7% of staged calls) [E4].
- **The agency.** It gets a placement file, not our call history.
- **Team leads and strategy.** They see codes, and codes do not carry the story.

What DCORE remarks already carry [E3, first 20 cases, my reading]: free text where agents write the commitment, often
under another code (FOLLOW UP, LEFT_MSG, SETTLEMENT, JOB LOST); the same remark copied to every account; a structured
promise field left empty. And only 29% / 30% of card / loan right-party contact days hold a real conversation; the
rest are payment postings, e-mails and labels [E5].

So the story exists, but as free text spread over accounts and codes. UC1's gain: a few fixed fields anyone can read
in seconds, and strategy can count (e.g. 1,202 card accounts gave lost or reduced employment [E1]).

## 3. How collectors use a card [J, weak outside evidence]

- **Time.** On outbound calls the screen appears as the call connects; the collector reads during the opening line,
  2-5 seconds. Vendors cite about 5 seconds of preview for simple lists, 30-45 for complex accounts [W].
- **Scan:** amount and DPD; any reason not to push (dispute, hardship); last contact and what was agreed; whether past
  promises held.
- **Ignore:** scores, confidence, long text, fields that never change, anything that does not change the first sentence.
- **Count:** four to six fields get used; past eight they stop reading.
- **Order:** what changes the opening first, then what changes the offer.
- **Wording:** one to three words. Dates as "14 Jul · 4 mo ago". A dash for "not said", never "Unknown" six times.
  No reading at all: collapse the block to one line.

## 4. The UC1 part of the card: six rows

Layout [J]: two columns, "Data shows" (UC2) and "Customer said" (UC1). Stated ability sits on Ability's line, stated
intent on Credibility's line, with a short tag. Agreement confirms; disagreement points at something to explore. The
tag judges neither the customer nor the next step.

| # | Row | Values | Shown / blank |
|---|---|---|---|
| 1 | Last conversation | "14 Jul · 4 mo ago" | With any reading; with none the block reads "No conversation read" |
| 2 | Raised | Dispute: payment not shown · Dispute: says scammed · Dispute: other · Asked for: restructure / settlement / waiver / deferral / escalation / callback | Blank if nothing; dispute first; "information" asks left out |
| 3 | Reason given | Has a job · Lost job · Income cut · More commitments | Blank if not stated |
| 4 | Says can pay (beside Ability) | In full · Part · Nothing + tag: same as data · more than data shows · less than data shows · data cannot tell | Blank if not stated. Full = High, Part = Moderate, Nothing = Low; Ability Unknown = "data cannot tell" |
| 5 | Says will pay (beside Credibility) | In full · Part · Later · Will not pay + tag: in line with record · record weaker · record stronger · no record | Blank if not stated. Weaker = will pay, Credibility Low; stronger = will not pay, High / Moderate; no record = no past promises |
| 6 | Customer named | Any of amount · date · next salary / weeks / months · plan, e.g. "AED 1,500 · 25 Jul · next salary" | Blank if nothing named |

Rules [J unless marked]:
- A row resting on an older call than row 1 shows its month: "Lost job (May)". At the August month end most values
  rest on calls 3-6 months old [E1].
- Row 6 merges today's "Payment period" and "Repayment details". The card goes from 15 rows to 14.
- Rows 2-3 serve routing and hardship, not prediction: disputes and requests show no payment signal [E6]. The reason
  is the one signal that separates payers (job vs lost it: cards +6.2, loans +7.6 points) [E1].
- "More than data shows" is not a warning: on loans, "says able while Ability Low" paid more (+9 points, n 165),
  perhaps money we cannot see [E6].
- Left out: confidence (almost all Low / Medium [E6]); UC1's own agree / disagree check (mostly abstains [E7]); fraud
  suspicion (0 detections [E2], and a harmful label in front of a collector); "changed since last call" (changes
  partly follow what the agent asked [E2]).

**Describe, not prescribe.** No row says "offer", "hold firm" or "refer". "Lost job" beside "Ability Low" lets the
collector think of hardship without being told to. It also helps show fair treatment of hardship [J].

## 5. What the pilot should also log [J]

Money net of discounts and waivers stays the outcome. Also log, in both groups, the actions the card should move:
offer-type mix, plan length, days to route a dispute, hardship referrals, agency recalls. If the card changes no
action, it cannot change money.

## Sources

E1 `docs/context/results/uc1_latest_findings_brief.md` · E2 `docs/context/reference/uc1_data_kb.md` §4.1, §5 ·
E3 `workplace_mirror/bundle_helpers/uc1/uc1_case_review_summary.md` §2, §5-6 · E4 `…/uc1/uc1_source_map_summary.md` ·
E5 `…/uc1/uc1_rpc_check_summary.md` §b · E6 `…/uc1/uc1_latest_results_summary.md` ideas 7-10 · E7 workshop brief ·
W vendor pages, not standards: [outsourceaccelerator.com](https://www.outsourceaccelerator.com/?p=49816),
[justcall.io](https://justcall.io/blog/best-preview-dialer-software.html)
