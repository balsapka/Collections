# Part A evidence: UC1 as a predictor of who pays, next to the persona

2026-11-29. Latest result wins. "Pays" = pays at least the amount due next month (LR:10) unless marked "3 m".
"Ranking" = AUC (0.5 = chance). Points = percentage points. 61–180, cards / loans, unless stated.

Source keys (`U` = `workplace_mirror/bundle_helpers/uc1/`): LR `U/uc1_latest_results_summary.md` · RS
`U/uc1_reach_summary.md` · RD `U/uc1_reach_details_summary.md` · RP `U/uc1_reach_results_pack.md` · RC
`U/uc1_rpc_check_summary.md` · SM `U/uc1_source_map_summary.md` · RF `U/uc1_refresh_check_2026-08-31_summary.md` ·
IN `U/uc1_full_interim_summary.md` · FU `U/uc1_signals_followup_summary.md` · VA `U/uc1_uc2_validation_summary.md` ·
GS `U/uc1_card_gates_summary.md` · B31 `workplace_mirror/bundle_helpers/b31_uc1/b31_results_summary.md` · LD
`docs/context/results/uc1_stated_block.md` · CP `docs/presentation/grr_persona_deck/content_pack.md` · A3
`workplace_mirror/bundle_helpers/a3_final/a3_results_run2_summary.md` · FC
`docs/context/results/uc1_card_workshop/FABLE_CONTEXT.md` · DT `review/00_deck_text.md`.

## Bottom line

The persona ranks who pays. Every route for UC1 into the ranking has been tested; each adds at the margin. Three
findings hold: the delinquency reason (as context), unreachable loan customers with a positive reading, and about 115
card accounts a month in the non-workable pool. About 1 in 4 card and 3 in 10 loan accounts talk to us in a quarter,
so reading every call cannot move the ranking much.

## 1. What the persona already does

- A fifth of card accounts, picked in advance by persona, brought in about half (54%) of the money collected in
  3 months (CP:60, CP:678). Persona ranking on unseen months, 3 m: 0.83 cards / 0.77 loans (CP:671).
- Credibility alone, 3 m: High pays 55% vs Low 6% (cards), 65% vs 19% (loans); ranking 0.77 / 0.70 (A3:129-137,
  A3:175, A3:186). Next month, the horizon of the UC1 tests: High 38.5% vs Low 3.5% (cards); ranking 0.76 / 0.67
  (VA:198-203, IN:386, IN:406).
- 46 reachable, credible personas: 11% of the card balance, 37% of the money (CP:395-403).

Persona-deck figures (Jan–May cohorts). Do not reuse CP's DPD-bucket comparisons (rule).

## 2. Every prediction test of UC1

Holds = ≥ 5 points with the interval clear of zero. Date 2026-11-26 unless shown.

| Test | Sample (cards / loans) | Effect | Verdict |
|---|---|---|---|
| **Fifth axis** (stated level splits each state) | all rows, Mar–Jul | ranking +0.001 / +0.005; +0.00–0.02 among readers (VA:174-181); full-run projection ≤ +0.01 / +0.02 (LD:318) | no signal (11-19). 4 in 5 accounts have no reading (LR:28); no persona had 100 covered account-months on the 11-23 export (LD:436) |
| **Into Credibility**: call promises as promise events | 65,940 / 12,999 account-months | 0.2 / 2.5 state changes per 1,000; ranking +0.0000 / +0.0005 (IN:380-409) | no signal (11-23); 11-20 said ~4 per 1,000 (FU:141, FU:245) |
| **Into Ability**: stated ability fills Unknown | 3,014 / 541 | 0.525 [0.496, 0.560] / 0.535 (LR:53-55) | no signal; overturns 0.613 on n 314 (B31:236) |
| "Promise said, not logged" | – | matching artefact; UC1 over-reads promises (LD:572-581, LD:607-614) | closed (11-24); overturns loans 60.6% vs 28.0% (B31:353-354) |
| **Beside: reason** (has job − lost job) | 2,353 / 2,151 · 449 / 627 | cards 17% vs 11% (+6.2 [3.9, 8.3]), recent call +8.8, 3 m +11.0; loans 27% vs 20% (+7.6 [0.9, 14.6]) (LR:287-295, LR:432) | **holds**, as context; loans overturns +20.6 (B31:314-316) |
| Beside: intent, no promise on record | 1,637 / 784 | 0.531 / 0.542; loans 3 m 0.661 [0.587, 0.753] (n 258); card agent-remark intent 0.607 (n 367) (LR:80, LR:329, LR:438) | cards no signal; loans 3 m and remark intent watch; overturns loans 0.61 (IN:735) |
| Beside: payment period (weeks vs months) | loans 547 / 117 | cards +3.4 [−1.1, 7.5]; loans +10.1 [1.4, 18.8] (LR:174) | watch (loans) |
| Beside: amount or date named; disputes; requests | July end; pooled | named cards +4.2 [1.6, 6.8], July only; disputes cards +1.2, loans +5.0, intervals span zero; requests ≈ 0 (LR:176, LR:182-183) | named watch; rest no signal |
| Beside: says able while Ability Low | 165 loans | loans +9.0 [2.0, 16.9], they pay more; cards +3.0 (LR:178) | no signal as a flag; overturns −25 (IN:735) |
| Reading vs none, inside reachable | 3,426 / 883 | cards −9.0; loans +0.2 (LR:92-97) | selection: calls go to harder cases; overturns "a conversation is a good sign" (LD:308, LD:475-478) |
| **Beside: unreachable**, positive reading vs other conversations | 2,408 / 659 account-months | cards 12.9% vs 11.9% logged contact / 7.9% unread transcript (+4.9 [2.9, 7.1]); loans 25.5% vs 16.2% / 19.2% (+6.3 [2.6, 10.6], +AED 547) (RD:48-53) | cards watch; loans **holds**, ~130 a month (RS:68) |
| **Beside: 180+** | 565 read / 326 unread calls (cards) | recorded call 5–14% vs 1.1–1.3%; read and unread alike (LR:151-156) | the call is the signal, not UC1 |
| Going dark; in-house with a recent negative reading | cards; 548 cards | +0.6 / +0.3 / −1.1 (RS:53-57); −5.5 [−9.7, −1.1], money no different (RS:100-101) | no signal; watch |
| **Tier: agency + positive reading** | 1,861 cards | 13.0% vs ~36% in-house; 3 m money AED 1,010 vs cut 1,031; loans 4,220 vs 4,790 (RS:89-92, RP:217) | no lift to in-house |
| **Tier: non-workable pool** | 454 / 147 | cards 8.6% vs 2.2–3.2% (+6.4 [3.8, 9.8], +AED 200), ~115 a month; loans +4.3 [−2.3, 11.6] (RD:62-67, RS:93-97) | cards **holds**; loans watch |

## 3. The ceiling

| Share of accounts, cards / loans (RC:69-74) | Mar–Aug | 90 days to 31 Jul |
|---|---|---|
| Right-party contact entry in DCORE | 50.8 / 57.2 | 36.1 / 42.7 |
| Talked to us (conversation result or transcript) | 45.9 / 50.9 | 26.2 / 30.6 |
| Genesys transcript | 32.7 / 32.4 | 10.5 / 13.3 |
| UC1 reading | 22.3 / 19.6 | 7.1 / 8.2 |

UC1 has processed 4,242 of 34,062 stored card calls and 1,662 of 6,615 loan calls, 12% / 25% (RF:55-59).

Why reading every call moves the ranking little:
- **Who talks, and what is recorded.** Only 29–30% of right-party days hold a conversation (RC:17-19). 28% of Genesys
  calls have no account link (SM:16-19). At 180+, 3.3% / 4.5% had any right-party contact since March (RP:437, RP:524).
- **What UC1 reads.** Nothing after 16 July (RD:16-19); none of the 64,610 Aug–Sep Genesys or 51,109 PCA calls
  (RC:107-108). The unread recent pool is small: 61–180 Genesys calls after 16 July 3,158 / 1,028 (RF:61), PCA to
  11 Nov 1,248 / 248 (RC:98); persona-linked Genesys calls fell from 7,730 (March) to 1,117 (September) on cards
  (RC:44-46).
- **The 90-day cap.** Reading every stored call lifts recent readings to at most 10.5% / 13.3% (RS:32, RP:72);
  recording and reading every conversation, to 26% / 31% (RC:72).
- **The persona already holds the contact.** "A conversation is a good sign" is reachability; inside reachable, card
  readers pay 9 points less (LR:92-97). At 180+ unread calls pay as well as read ones (LR:156).
- **What is said separates weakly inside states:** stated ability 0.525, intent 0.53–0.54 (LR:53, LR:80); even the
  reason orders readers at about 0.55 / 0.57 before the persona (my calculation from LR:287-291, an upper end). A
  0.00–0.02 gain over at most 26–31% of accounts is ≤ +0.01 / +0.02 overall (LD:318), next to 0.83 / 0.77.
- **Outcomes already include the reaction of the collector who took the call** (FC:102): what the card changes for
  the next person is Part B and the card test.

## 4. Still untested

| Item | Honest size |
|---|---|
| Rest of the stored calls (full re-read) | ~29,800 card / ~4,950 loan calls (RF:57-59); any-age coverage at most 33% / 32% (RC:73). When readings grew 4×, the reason held and stated ability fell (LR:164-166, LR:211); unread calls pay less (VA:222-225) |
| Aug–Sep Genesys + PCA | ~4,400 card / ~1,300 loan calls (RF:61, RC:98): freshness for the card, not ranking |
| Loan intent at 3 months (June, July month ends) | the one ranking candidate: 0.661 on n 258; at most 224 accounts, AED 0.86m due (LR:142-145) |
| Longer horizons | cards reason +6.2 next month, +11.0 at 3 months (LR:432): context, not ranking |
| Non-workable pool: cards on 3-month money, loans at n ≥ 400 | ~115 card accounts a month; loans n 147 (RS:124-125) |
| 180+ | contact 3–4%, UC1 0.1–0.3% (RP:437-438, RP:524-525) |
| Product link (UC1 is per customer) | 18% of card and up to 67% of loan accounts share a customer with another overdue product (SM:91-93) |

**Is "we have nearly exhausted our options" fair?** Yes for ranking: four routes, two readings (UC1's export and its
dated estimates), four month ends, both products and 180+ give one answer, and the ceiling bounds what more data can
add. No if heard as "UC1 is done" or "the data is used up": most stored calls are unread and the loan recheck is
pending. Those change the card's coverage and freshness, not who comes first.

**Suggested wording:** "We have tested every way UC1 could add to the ranking. The persona ranks who pays; UC1 adds
at the margin. Its strength is the why: the reason and the customer's own words, with the call date. Reading more
calls puts that on more cards."

## 5. Candidate messages for Part A

1. **The persona already ranks who will pay, for every account, every month** (12 words)
   - A fifth of card accounts brought in half the money collected in three months (CP:60, CP:678).
   - High credibility pays 55%, Low 6% (cards, three months) (A3:129-131).
2. **UC1 explains why customers fell behind; on who pays, it adds at the margin** (13 words)
   - Still employed: 17% pay next month; lost the job: 11% (loans 27% vs 20%) (LR:287-290).
   - About 1 in 4 card and 3 in 10 loan accounts talked to us in the last 90 days (RC:72).
   - Promises from calls change the Credibility band of fewer than 3 in 1,000 accounts (IN:380-409).
3. **The decision: is UC1 mainly for ranking, or for context on the card?** (13 words)
   - Ranking: the persona covers every account; UC1 has a recent reading for 1 in 14 (LR:28).
   - Context: each reading gives the reason, the stance and the call date; 1 in 5 accounts have one (LR:28).
   - The card test from 4 January can measure what that context adds (DT:53).

## 6. Conflicts with the current deck

| Slide | Deck says | Latest source |
|---|---|---|
| 7 + notes (DT:41-43) | promises "change at most 4 in 1,000 accounts" | 0.2 / 2.5 state changes per 1,000 account-months (IN:380-409); "4" is the earlier loan level count (FU:141). Say "fewer than 3 in 1,000" |
| 8 + notes (DT:47-49) | 180+ positive signal "about 1 in 5 pays", rest "under 3%" | next month 8.1% vs 0.1% cards, 10.0% vs 0.1% loans (RP:507-508, RP:588-589); the persona deck names no measure (CP:62). Label it |
| 6 notes (DT:37) | 180+ calls "are worth reading" | read and unread calls pay alike (LR:151-156) |
| 5 right (DT:29) | "61–180 calls, March–August" | the counts are March–September (RF:55-59) |
| 5 right (DT:29) | processed 12% / 25% | ledger measure; the conflicts table, "a better proxy … (not proof)", gives about 31% / 40% (my calculation from RF:57, RF:60; RF:64-65). Name the measure |
| 10 (DT:59) | tier 17 / 54 / 29% of accounts, 48 / 46 / 6% of money | after the persona rerun 15.4 / 55.1 / 29.5% and 46.6 / 47.9 / 5.5% (RS:87-88); close, the footer explains |
| 11 (DT:65) | cards "13% against 12%" | that is against a logged contact; against an unread transcript +4.9 (RD:48-53) |

Consistent: slide 4 (1 in 5, 1 in 14, 54% Unknown, 18%), slide 5 left table, slide 6 bars and 180+ range, slide 11,
slide 13's 98% and 2 in 3 (GS:33-35). Not checked: pilot sizing (slides 8–9) and the agency tier's 17%.
