# UC1 findings: number source for the GRR deck (updated 2026-11-29)

The single source for UC1 numbers and framing in the deck. Deck: https://claude.ai/artifact/DY5FLA436G3EqPKUXFmVLE;
sources in `docs/presentation/grr_uc1_pilot_deck/` (slides in `project/slides/*.html`, plus pdf and pptx).
Detail behind every number, all in `workplace_mirror/bundle_helpers/uc1/` unless noted:
- `uc1_latest_results_summary.md` (logic doc §25);
- `uc1_reach_summary.md` (coverage ceiling, unreachable customers, tier; logic doc §26);
- `uc1_reach_details_summary.md`;
- `uc1_rpc_check_summary.md` (what counts as a conversation; upper bounds);
- `uc1_source_map_summary.md` (where calls come from and where they stop);
- `uc1_card_gates_summary.md` and `uc1_card_eda_summary.md` (card gates and EDA, 28 Nov);
- `docs/context/results/uc1_stated_block.md`.

## Position (29 Nov)

1. **Who pays (goal A):** the persona ranks who pays. The fifth of card accounts it puts first brought in 54% of
   three-month money. Every route for UC1 into the ranking adds at the margin: a fifth axis barely moves the order;
   call promises counted in Credibility change fewer than 3 in 1,000 accounts; stated ability does not order payers
   where Ability is Unknown. What holds is the reason (cards 17% vs 11%, loans 27% vs 20%) and about 115 card
   accounts a month in the non-workable pool.
2. **Reach:** UC1 has a reading for 19% / 18% of accounts and a recent one (under 90 days) for 7% / 8%. The upper
   bound is a conversation result or a transcript: 26% / 31% in 90 days, 46% / 51% over March-August. Reading every
   stored call lifts recent readings to at most 11% / 13%. UC1 intake stops at 16 July. Genesys calls run to 29
   September, PCA from 1 October.
3. **Context (goal B):** the card shows UC1's stated values beside the bank data, dated, with no tag and no
   confidence filter. On the call, a promise follows 63% of "can pay in full" and 3% of "cannot pay now" calls
   (cards). The next conversation comes within 14 days for 2 in 3 card customers and is with a different agent 98% of
   the time. 4 in 10 card customers who state their ability have no income the bank can see. About half of "lost job"
   customers show income stopped or dropped. 1 in 5 card customers UC1 read raised a dispute; almost none carry a
   DCORE dispute code.
4. **Allocation:** UC2 allocates. UC1 can route a case inside the allocation (a dispute, or what the customer says
   differs from the data -> senior collector); GRR owns that rule.
5. **GRR's choice:** UC1's main goal is ranking or context. The deck (v29) presents both; a UC1 group in the card
   test follows only if GRR chooses context.

## Rules

- **Collect changes, then the user decides.**
- **Never take UC1 numbers from the workshop doc** (`uc1_workshop_summary.md`): it shows old figures (891 / 334
  readings; cards stated ability 27% vs 7%).
- An AUC around 0.6 is not good enough to rank on: a watch item, not a candidate.
- Every UC1 signal is read with its call date.
- The deck describes and never suggests collection actions; the in-house / agency tier is the one proposal.
- GRR-facing text uses plain labels, not code field names or axis numbers.
- Axes (internal): A1 deterioration, A2 locatability, A3 credibility, A4 ability.
- "Pays" = pays at least the amount due in the next month. Figures are at the July month end (31 July 2026) unless
  a line says otherwise.
- Everything about UC1 is provisional: UC1 took in no calls after 16 July 2026 and has read only part of the calls
  before that.

## Numbers at a glance (60-180, July month end, share of accounts)

| | cards | loans |
|---|---|---|
| Accounts | 18,397 | 3,728 |
| A2 reachable | 22.0% | 28.5% |
| Right-party contact since March (reference row, not the bound) | 50.8% | 57.2% |
| Right-party contact, last 90 days (reference row) | 36.1% | 42.7% |
| Genesys store call in the last 90 days (what UC1 can read) | 10.5% | 13.3% |
| UC1 reading under 90 days old | 7.1% | 8.2% |
| UC1 reading, any age | 19.2% (3,528) | 18.2% (680) |
| Reachable accounts with a UC1 reading (any age / under 90 days) | 31.5% / 14.8% | 24.9% / 12.2% |
| Conversation result or transcript, last 90 days (the upper bound) | 26.2% | 30.6% |
| Same, March-August | 45.9% | 50.9% |
| UC1 has read, of customers who talked to us, March-August | 54.5% | 42.9% |
| 180+: right-party contact since March / UC1 reading | 3.3% / 0.1% | 4.5% / 0.3% |

The 19% is not "near full coverage". Most readers are not reachable (cards 1,275 of 3,528 are). Against the upper
bound (26% in 90 days), UC1's recent readings (7%) cover about a quarter. UC1 has read about half of card (54.5%) and
2 in 5 of loan (42.9%) customers who talked to us, March-August.

## Messages

1. **Coverage: reach grew about four times, mostly through agent remarks, but it is far from full.**
   - Readings: 19% / 18% of accounts (was 891 / 334 accounts); recent ones only 7% / 8%.
   - The upper bound is a conversation result or a transcript: 26% / 31% in 90 days, 46% / 51% March-August.
     Right-party contact (36% / 43% in 90 days) is a reference row only: just 29% / 30% of its days hold a
     conversation result.
2. **The Genesys store and UC1's intake are the limits.**
   - UC1 reads only store calls: 11% / 13% of accounts in 90 days.
   - UC1's intake stopped on 16 July; Genesys kept recording to 29 September, PCA from 1 October.
   - Remark-only readings almost all sit on a store call UC1 has not read yet.
   - Source map, one line each:
     - Raw Genesys is encrypted, not masked; the CIF comes from `contact_id` -> agreement.
     - 94,260 valid calls (28%) have no `contact_id` and never reach staging.
     - Staging is a full rebuild (last 12 Nov), to 29 Sep; UC1 metadata was refreshed 16 Nov but ends 16 July.
     - About 64,600 August-September calls are unread by UC1.
     - All staged calls are outbound; queues are collections (FRESHFLOW 56%, cards 31%, loans 7%, PREDUE 5%).
     - Of the 147,004 conversations UC1 took in: 48% no delinquent product, 24% no open product, 28% delinquent
       (mostly 1-30 days).
     - In the 61-180 base at the call's month end: only 1,013 cards / 936 loans; at any month end March-August 26,058
       cards (callers reach 61+ later).
     - 180+ is barely read (0.1-0.3% of customers).
     - UC1 tables carry the CIF only, no agreement: product attribution needs the agreement kept in `metadata`.
3. **No UC1 signal ranks customers.** The best in-state AUCs are 0.55-0.66; A3 alone reaches 0.70-0.79. UC1 changes
   neither the persona nor the tier.
4. **What holds: the delinquency reason, as context.**
   - Customers who still have a job pay more than those who lost it: cards 17% vs 11% (+6.2 points, +11 over three
     months), loans 27% vs 20% (+7.6).
   - The gap is larger with a recent call (cards +8.8).
   - Size: lost or reduced employment = 1,202 card accounts (AED 1.76m due) and 273 loan accounts (AED 1.17m due).
5. **Weaker on the larger sample: stated ability on cards.** Where ability is Unknown it does not order payers (AUC
   0.51-0.53, 3,014 accounts). The earlier 27% vs 7% was a small sample.
6. **A call and payment: two findings that must not be mixed up.**
   - Among reachable card customers, those with a UC1 reading pay 7-9 points less: calls go to harder cases.
   - Among customers we cannot reach, any conversation goes with payment: cards 12% pay vs 4% without.
   - What UC1 read adds on top of a conversation:
     - loans: yes, 26% vs 16-19% after other conversations (holds);
     - cards: little, 13% vs 12% after a logged contact (not enough).
7. **180+: no UC1 role for now.** Only 3-4% of 180+ customers were reached since March, and UC1 reads almost none.
   Customers with a recorded call pay 5-14% vs about 1%, but calls UC1 never read pay as well: it is the contact, not
   UC1.
8. **Recency.**
   - Show the call date with every signal. At the August month end most UC1 values rest on calls 3-6 months old.
   - The data does not support a strict 90-day cut on cards. Loans have too few accounts to tell.
   - Who goes dark depends on how recent the last contact was, not on what UC1 read.
9. **Tier.**
   - A positive UC1 reading does not move an agency account to in-house level (cards 13% pay vs about 36% in-house).
   - In the card non-workable pool, a recent positive reading finds about 115 accounts a month that pay like the
     agency tier: 8.6% vs 2-3% after other conversations. Loans point the same way, too few to confirm.
   - Tier figures are indicative: the tier shares moved after a persona rerun.
10. **Where UC1's value sits:**
    - the reason, as context for the collector;
    - a context card: last conversation, call date, stated values beside the data, agreement with the data;
    - the loan finding among unreachable customers;
    - the card non-workable-pool finding;
    - a pilot that measures the card.
    - **Routing role:** UC1 can route a case inside the allocation (dispute, or words differ from the data -> senior
      collector). GRR owns the rule; UC1 is not a segment key.
    - Watch items, not candidates: agent-remark intent on cards where no promise is on record (AUC 0.61); loan intent
      there over three months (AUC 0.66); cards "no positive statement" (4% pay, 120 accounts).
11. **Still no signal:** disputes, requests, "says able while ability is Low", "says unable while ability is High /
    Moderate", and going dark.

## Card findings (28 Nov, cards / loans 61-180)

- 94% of card and 71% of loan read calls predate 61-180. The next conversation is with a different agent 98% of the
  time where both are known (about what random assignment among ~200 agents gives).
- A promise is 1 instalment, median 4-5% of the outstanding.
- E5 (outcomes beyond payment): 2 of 291 comparisons pass, which is chance level.
- 66% of loan readings come from a call on another product.
- 84% of card readings have no call date.

## The deck (v29, 11 slides)

| # | id | Headline |
|---|---|---|
| 1 | cover | UC1 integration and pilot selection |
| 2 | card | One card per account, every month: what the customer does and what they said |
| 3 | uc1-who-pays | For who will pay, the persona does the work; UC1 adds at the margin |
| 4 | uc1-coverage | UC1 hears only customers who talk to us: about 1 in 4 in three months |
| 5 | uc1-goal | What is UC1 mainly for? The answer shapes what we build next |
| 6 | uc1-next-person | What customers say shapes the call, and the next person rarely heard it |
| 7 | uc1-beside-data | What customers say adds what the bank's data and records cannot see |
| 8 | pilot-options | Pilot selection options |
| 9 | pilot-card | The card test: a random group sees the card, and we compare what each group collects |
| 10 | tier | In-house / agency tier |
| 11 | next | To start on 4 January, we need five decisions and two pieces of data by 11 December |

Storyboard: `docs/presentation/grr_uc1_pilot_deck/review/E_storyboard.md`.

## Recent readings only (April and May month ends, all evidence under 90 days old)

| Signal | April end | May end | April + May, three months |
|---|---|---|---|
| Stated ability where A4 is Unknown, cards (AUC) | 0.508 (125) | 0.554 (518) | 0.501 (643) |
| Stated ability where A4 is Unknown, loans (AUC) | 0.652 (45) | 0.545 (100) | 0.561 (145) |
| Reason, has minus lost job, cards (points) | +6.4 | +9.2 | +11.0 [5.4, 16.5] |
| Reason, loans (points) | +14.2 | +3.1 | +9.2 [-4.0, 20.4] |
| Intent where no promise is on record, cards (AUC) | 0.469 | 0.499 | 0.492 |
| Intent where no promise is on record, loans (AUC) | 0.544 | 0.578 | 0.661 [0.587, 0.753] |

Recency does not rescue the weak signals; the reason holds best on the cleanest month end (May).

## Caveats to keep in mind

- **Associations, not effects of UC1.** Calls go to selected customers.
- **Tier results are indicative:** the tier shares moved after a persona rerun, and the tier what-if test did not work
  as built.
- **Outcomes are mostly next month.** Three-month money exists only for the April and May month ends until payments are
  refreshed past 31 August.
- **Sample sizes:** loans and the non-workable-pool results rest on 147-659 account-months.

