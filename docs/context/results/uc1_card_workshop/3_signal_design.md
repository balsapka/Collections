# Paper 3: Signal design, from UC1 signals to card fields

Role: data scientist, derived features. [E] = evidence from the repo files; [J] = my judgement.

## 1. The signals and how they relate

- **Intent is the hub.** Of calls with a capacity reading, 99% also have intent; repayment details 99%; reason 96%.
  Repayment details only run when intent, capacity, period or a request fired, so part of this is built in [E].
- **Capacity is the shakiest.** 43% of capacity detections are low confidence, intent 8%. "Cannot pay" is 9% of
  capacity readings, "won't pay" 2% of intent [E]. Refusal almost never shows.
- **Period and date overlap by design** ("salary in 3 weeks" gives two periods). Disputes are 88% bank or system problem [E].
- **Requests split into relief and service:** restructure, settlement, waiver, deferral 61%; information 34%. The
  customer export has `request` as detected only, no type [E].
- **Unstable across calls.** Between consecutive calls (median 4 days apart) capacity and intent stay the same in only
  62-64%, partly because of what the agent asked [E]. Remark intent matches the transcript on 36-39% of days [E].
- **Dead weight:** fraud (0 detections), UC1 confidence (HIGH for under 10 accounts), supporting_data (mostly abstains;
  one check reads our own Ability state, so it is circular) [E].
- **What separates payers:** only the reason (still working vs lost job: cards +6.2 pp, loans +7.6 pp). "Says can pay in
  full while Ability Low" pays more on loans (+9.0 pp, n 165), not on cards [E].

[J] Three families: **why** (reason, capacity), **what they will do** (intent, period, amount, date, plan), **what they
want from us** (dispute, request). Capacity and intent probably overlap; the level crosstab is not in the files (E1).

## 2. Proposed card fields: six rows replace today's seven UC1 rows

Common rules [J]:
- **Timing.** All fields as of the card's month end: UC1 `estimated_value` with `snapshot_date` = month end, persona
  states at the same month end. F1 gives the call date next to everything.
- **Never heard vs not said.** No UC1 reading: F1 says "No conversation read", F2-F6 show a dash. Talked, but a signal
  is `not-detected`: that part says "Not said".
- **Ties** (`a|b`): the more cautious level (as in bundle 31); F1 says "mixed". Confidence, supporting_data, fraud: not shown.

**F1 Conversations** (replaces "Last call"). Inputs: transcript days naming intent or capacity in the 180 days before
the month end (`proposer_level_observations`), last call date. Display: "3 calls, last 12 Jul (19 days) · same story" /
"· changed: pays in full → pays later" / "· mixed" / "· one call". Same story = every call day names the same intent
(in full / part or later / won't pay) and capacity; changed = earliest and latest differ; mixed = two levels on one
day, or a tie. Transcripts only (remarks are agent paraphrase).

**F2 Customer's situation** (merges reason and stated ability). Display: "Lost job · can pay part". Reason: Still
working / Lost job / Less work or pay / More commitments / Reason not said. Capacity: can pay in full / can pay part /
cannot pay now / ability not said. Reason first: the one signal that separates payers [E]. I reject reason × capacity ×
period [J]: 80 labels, and period is about when, not why.

**F3 Customer's offer** (merges stated intent, period, repayment details). Display: "Pays part · after salary · AED
2,000 · by 25 Sep (passed) · plan mentioned". Intent keeps four values (pays in full / part / later / won't pay):
"less" and "later" ask different things of the collector [J]. Period: after salary / within weeks / months or longer.
Amount and date: latest transcript value, else remark value, shown only if it parses (the export warns of free text) [E]. "(passed)" = date before the month end.

**F4 Raised by the customer** (dispute + request). Display: "Dispute: bank or system error · Asked to restructure".
Dispute: bank or system error / says scammed / disputes the debt. Request: restructure / defer / settle / waiver /
escalate / information / call back; relief first, at most two. "Nothing raised" when neither is said. Neither separates
payers [E]; both stay because the next handler must answer them and dispute handling is a regulatory duty [J].

**F5 Stated vs data: ability** (stated capacity vs persona Ability).

| Says | High | Moderate | Low | Unknown |
|---|---|---|---|---|
| can pay in full | Matches | Matches | Says more than data shows | Data can't see income |
| can pay part | Matches | Matches | Matches | Data can't see income |
| cannot pay now | Says less than data shows | Says less than data shows | Matches | Data can't see income |
| not said | Not said | Not said | Not said | Not said |

Clashes are only the two extreme cells, the definitions already tested [E]. A match counts too: "cannot pay · Low" is
consistent hardship, which matters for fair treatment [J].

**F6 Stated vs record: promises** (stated intent vs Credibility and A3's promise history).

| Says | High or Moderate | Low, promises on record | No promise on record |
|---|---|---|---|
| pays (full, part, later) | Matches | Said they'd pay; earlier promises not met | Said they'd pay; no promise on record |
| won't pay | Says won't pay; record is good | Matches | Matches |
| not said | Not said | Not said | Not said |

"No promise on record" describes; it does not claim a missed log. The user closed that question on 2026-11-24 (agents
leave out promises they don't trust) [E]; the cell holds both cases [J].

## 3. A persona axis? No [J]

- UC1 does not rank inside persona states (AUC 0.5-0.6; Credibility 0.70-0.79) [E]. An axis that moves no allocation
  only thins the card test's cells.
- A reading exists only after the bank calls, and calls go to harder card customers (-7 to -9 pp among reachable) [E].
  Allocation would depend on the bank's own calls: a loop.
- About 37% of readings change between calls days apart [E]: too unstable for a monthly segment key.
- UC1 is per customer, the persona per account; 18% of card accounts have another product overdue [E].
- Revisit only the reason, as a strategy split, if the card test shows money moves on it.

## 4. EDA plan on the full data

Unit: customer-month with persona states. Every test within product, standardised for persona segment and DPD bucket.
A difference counts at ≥ 5 pp with n ≥ 100 per cell (logic doc §14).

| # | Question | Output | Decision rule |
|---|---|---|---|
| E1 | Do capacity and intent (reason and capacity) say the same thing? | Level crosstabs; Cramér's V heatmap, all pairs | V ≥ 0.5 and one level predicts the other ≥ 80%: drop capacity from F2, keep it in F5. V < 0.3: keep both |
| E2 | Which combinations are unexpected? | Lift of level pairs (observed / expected) | Lift ≥ 2: name it in F2 ("still working · cannot pay") |
| E3 | How stable is each signal? | Call → next call transitions by gap (≤ 7, 8-30, 31-90 days), around script launches | > 40% change within 30 days: show only with F1's marker. Changes cluster on launches: drop "changed" |
| E4 | How do stated and observed line up? | Stated ability × Ability; intent × Credibility × promise history; reason × Ability, × Deterioration; at card and call month | Clash cell < 3% of readings: merge into "Matches". Keep the timing whose cells differ more in E5 (tie: card month) |
| E5 | Do values differ beyond payment? | Per value: contact in 30 days; promise made, kept; request granted in 60 days by type; dispute closed, days to close; roll / stay / cure; agency placement; discounts and waivers given | No difference on any outcome in either product: merge into the neighbour value. Exempt: lost job, cannot pay, dispute (duty of care) |
| E6 | Do collectors already act differently by signal? | Next DCORE actions in 14 days by value (promise, plan, settlement, waiver, escalation, follow-up gap, placement): agent on the call vs next handler | First agent differs, next handler does not: lost at handover, keep (the card's case). Both differ: already travels via DCORE, lower priority |
| E7 | Is consistency worth showing? | E5 outcomes: same / changed up / down / mixed / one call | No difference: drop the marker from F1 |
| E8 | Does each check add over its parts? | E5 outcomes, F5 / F6 cells vs stated level alone and persona state alone | Clash adds nothing over the stated level: drop the check |
| E9 | Does a customer-level reading fit each account? | Multi-product customers: offer and request by product of the call (`contact_id` agreement) | Mismatch > 20%: F3 / F4 name the product |

## 5. For the user to decide

- F4 needs `request_type` in the customer export (not planned on 2026-11-23); without it: "Asked for something".
- F6 needs A3's promise history (any promise in the window) beside the Credibility state.
- E5 needs restructure data after 2026-05-31; E6 needs DCORE handler ids.
