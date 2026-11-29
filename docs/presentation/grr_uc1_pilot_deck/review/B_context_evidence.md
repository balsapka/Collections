# Part B evidence: UC1 as context for the next person

Internal, 2026-11-29. 61–180 only (180+: no UC1 role, REA:46). c/l = cards/loans. **Solid** = ≥ 5 points, interval
excludes 0, n ≥ 100, or a count on n ≥ 100; **directional** = right sign, small n or no interval. Associations, not
causes. UC1 read calls only to 16 July (LAT:40); reading quality (gate G4) is untested.

Keys, in `workplace_mirror/bundle_helpers/uc1/` (`uc1_…_summary.md`): EDA card_eda, GAT card_gates, LAT
latest_results, REA reach, RCK refresh_check_2026-08-31, INT full_interim (23 Nov run), FU signals_followup, CR
case_review; EXP `uc1_signal_export_datasets.md`; FUP `sonnet_uc1_card_followup_prompt.md`. In `docs/context/`: SYN
`results/uc1_card_workshop/00_synthesis.md` (OPS, P2 = papers 1, 2 there), KB `reference/uc1_data_kb.md`.

## 1. Signal inventory

Any reading 19.2%/18.2% of accounts, under 90 days 7.1%/8.2% (LAT:28). At the August month end 72% of readings rest
on evidence 91–180 days old, 0.2% on the last 30 days (RCK:132-134); 84% of card readings have no call date
(EDA:100-103). Age per signal: pending.

|Signal: what the customer said|Accounts c/l: any age · recent\*|Same at next call (≤ 30 d)|Checked against bank data|
|---|---|---|---|
|Reason: still working, lost job, less work or pay, more commitments|13.6%/13.1% (lost job 5.2%/5.8%, LAT:287-291) · ≈4.5%/5.6%|58%/63%|Agrees with bank income about half the time (§3)|
|Stated ability: can pay in full / part / not now|≈10%/10% · ≈2%/4%|65%/67%|Beside Ability (§3)|
|Intent: pay in full / part / later / did not offer|≈16%/15% · ≈5%/7%|48%/48% (UC1's count 64%, EDA:39)|Paying intent on 73% of DCORE promise days read (CR:55); "did not offer" never beside one (FU:61-62)|
|Period: after salary / weeks / months|≈10%/10% · ≈3%/4%|54%/61%|untested|
|Amount named|≈9%/9% · undated (EXP:54)|72%/72%|Within 10% of the logged promise: 29% c, 17% l (INT:639)|
|Date named|≈6%/7% · undated|79%/80%|Within 3 days of the logged date: 12% c (INT:639)|
|Plan named|≈2%/2% · undated|90%/93%|untested|
|Request (no type; sample: 61% relief, KB:281-283)|≈14%/13% · ≈5%/6%|67%/65%|Matching DCORE result in 90 days 36%/27%, text match (INT:652-655)|
|Dispute: bank or system error (incl. payment not shown, KB:160-164), scammed, other|≈4%/4% · ≈1%/2%|85%/87%|99.9% outside Credibility's dispute flag; 98.8% of card system-error disputes lack a DCORE code (INT:641-645)|
|Fraud suspicion|0 detections (KB:192-194)|–|left out|

Stability: EDA:73-75. \*≈ = my estimate: detection share by source (RCK:110-117) × the 07-31 source split
(LAT:240-257); it matches direct counts for reason (13.3% vs 13.6%) and dispute (21% of readers, EDA:45). Repayment
rows: reader share (INT:350; EDA:43) × 19.2%/18.2%. Ability, period and dispute come almost only from transcripts
(RCK:119-120), so are older (inference).

## 2. New to the next person, and room to act

**G2: is it new?**
- Of read calls on customers in 61–180 within 90 days, 94%/71% came before they reached it (GAT:107-109): solid.
  So the 61–180 collector most likely did not hear them (inference).
- Next conversation within 14 days: 67%/61%; where both handlers are known, another person 98% of the time (n 10,692
  / 1,992, GAT:113-116), about what random assignment gives (GAT:126-127): structural.
- Allocation is monthly by design. Card conversations still spread in the month (top handler 50%); loan ones stay
  with one person (GAT:80-83), but two in three loan readings come from a call on another or unknown product
  (EDA:127, 132-133). Directional.
- Already written? Partly, as remark text under other codes (CR:76; INT:327). Whether the card adds over recent
  remarks: untested.

**G1: room to act?**
- A promise is always one instalment (rule), but its size (median 4–5% of the outstanding, p10–p90 2–11%) and date
  (salary day 39–52%) vary (GAT:26-30, 89-91). Solid.
- Whether a promise follows a conversation varies by collector (spread 16 points, 17% of variance), on under 10
  collectors (GAT:93). Directional. Plans and waivers: not yet measurable (GAT:155-161).
- On the call, reading and action are one event: same-day promise after 63% of "can pay in full" vs 3% of "cannot
  pay now" calls (GAT:133). No reaction seen to survive a handover (GAT:140-148).

## 3. Relationships

|Relationship|Numbers|Label|
|---|---|---|
|Stated ability × intent|Overlap, not the same: V 0.38–0.45 c, 0.45–0.54 l; "can pay in full" with "pay in full" lift 3.1–3.5 (EDA:53-55, 61-68)|solid|
|Reason × any other field|Largely separate: largest V 0.23, with period (EDA:37)|solid|
|Stated ability × amount named|V 0.33–0.40 c; amount with plan named lift 2.8, n 226 (EDA:53-54, 64)|solid|
|Dispute × intent|Loans V 0.46 card view, 0.00 call view (EDA:55); a same-day promise follows 23–35% of dispute calls (n 13–88, GAT:137)|untested (views disagree)|
|Request × later outcome|Cards: cure −9.0 pp [−17.6, −0.5], waiver within 90 days +8.5 [+0.2, +16.9], 155 customers; 2 of 291 tests pass, chance gives 14 (EDA:44, 113-115)|directional|
|Reason × bank income|Agree about half: c 154/339 "still working" with income continuing, 185/395 "lost job" with income stopped or dropped; l 54/134, 97/195 (INT:556). "Still working, income stopped" pays −9.8 pp [−20.3, +2.1] (INT:530-534)|count solid; payment directional|
|Stated ability × Ability|Of 1,924 c / 358 l with one stated level: Unknown 42%/32%, says more than data shows 6%/8%, says less 6%/4%, consistent 46%/56% under our matrix (my arithmetic, EDA:91-98; SYN:232-234). Says able, Ability Low: loans +9.0 pp [2.0, 16.9], n 165; cards +3.0 [−0.6, 6.3] (LAT:178, 199); an older run disagrees, −25 on cards (INT:510-514)|counts solid; payment directional|
|Stated intent × Credibility|Cards "will pay" 3,052: 73% High or Moderate, 16% Low with promises, 11% no promise on record; "did not offer" 263: 40% High or Moderate (EDA:105-108). No payment order inside Credibility levels (AUC 0.48–0.60, LAT:80-87)|counts solid; payment none|
|Conversation × Locatability|Unreachable loans with a positive reading pay 25.5% vs 19.2% / 16.2% after other conversations: +6.3 pp [+2.6, +10.6]; cards +1.0 vs contact only; Locatability does not see 38%/61% of these conversations (REA:59-71)|loans solid; cards directional|

New to a collector or GRR today (my reading): the three said-against-data facts in §5, ideas 2 and 3.

## 4. Decision each signal could inform (internal hypothesis; never on a GRR slide)

|Signal|Decision (OPS:9-23; P2:14-21)|Do outcomes differ by value?|
|---|---|---|
|Reason|Offer type, hardship referral, plan length|Yes: still working vs lost job +6.2 pp [3.9, 8.3] c (+11.0 over three months), +7.6 [0.9, 14.6] l (LAT:67-72). Solid|
|Stated ability|Amount, plan|On the call only (GAT:133); later payment not ordered in Ability Unknown (LAT:53)|
|Intent|Follow-up timing, promise size|No inside Credibility; watch items AUC 0.61 / 0.66 (LAT:329, 438)|
|Period|Promise date, call day|Loans weeks vs months +10.1 pp [1.4, 18.8]; cards spans 0 (LAT:174). Directional|
|Amount, date, plan named|Promise amount, date, plan|Cards +4.2 pp [1.6, 6.8], one month end (LAT:176); plan too thin (EDA:43). Directional|
|Request|Raise it first; routing|Cure and waiver on cards (§3); payment no signal (LAT:183). Directional|
|Dispute|Opening; routing within the allocation|Payment no signal (LAT:182); closure not measurable (EDA:116-118)|
|Last conversation × Locatability|Channel; try again|Loans +6.3 pp among unreachable (REA:66). Solid|

## 5. Shortlist

1. **"Most calls UC1 reads predate 61–180, so its collector likely did not hear them."** 94%/71% of read calls on
   customers reaching 61–180 (GAT:107-109); a next conversation within 14 days after two in three card read calls,
   with another person 98% of the time (GAT:113). Solid counts; calls inside 61–180 wait on g2b.
2. **"What customers say fills gaps in bank data, and sometimes differs from it."** 42% of card customers who state
   their ability have Ability Unknown (EDA:94-98), as context, not ranking (LAT:53); stated reason and bank income
   agree about half the time (INT:556, 23 Nov); still working pays 6 points more than lost job (LAT:67). Solid.
3. **"Disputes customers raise on calls rarely appear in the bank's dispute records."** About one in five card readers
   named a dispute (870 of 4,161: EDA:24, 45); 99.9% sit outside Credibility's dispute flag and 98.8% lack a DCORE
   dispute code (INT:643-644). Fits GRR routing within the allocation (SYN:28-33). Count solid (23 Nov); reading
   quality and remark text unchecked.

Runner-up: unreachable but talking (REA:66-71).

## 6. Pending: the follow-up prompt (not yet run)

- s1 plan codes and waiver rule (FUP:36-49): G1 plan levers. h1 handler map (FUP:51-59): call handler beyond 28%/11%.
- g1b pooled collector spread with split-half reliability (FUP:61-80): is the promise spread real?
- g2b allocated collector, next handler and remarks inside 61–180 (FUP:82-100): idea 1 inside 61–180.
- e6b reaction with the map and plans (FUP:102-107).
- a1 reading age per signal and source (FUP:109-118): the age column.
- e4b full said-vs-data matrix by product and age (FUP:120-133): idea 2's shares (my arithmetic above).

Not covered: reading quality (G4), dispute-code and reason-income checks on the latest export (23 Nov run),
UC1 × Deterioration, the collector exercise (G3).
