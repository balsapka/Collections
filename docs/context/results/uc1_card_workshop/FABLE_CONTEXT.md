Superseded 2026-11-28: gate and EDA results and the current decisions are in 00_synthesis.md. Kept as the review pack.

# Context pack: UC1 on the collector card (for a Fable review session)

Self-contained. Everything a fresh session needs is in this file. Written 2026-11-28.

## 0. What I want from you

**Status 2026-11-28:** review done (positions in §7); prompts written:
`workplace_mirror/bundle_helpers/uc1/sonnet_uc1_card_gates_prompt.md` (sources check, G1, G2, E6) and
`sonnet_uc1_card_eda_prompt.md` (E1 + E2, E3, E4, E5, E9). Not yet run.

1. **Review** the workshop synthesis in §6. Check its logic, the card, the agreement design, the EDA plan and the pilot
   design. Say what is wrong, missing or overbuilt. Propose a position on each of the seven open decisions (§7), with
   one line of reason each. I decide.
2. **Write the workplace Sonnet prompt(s)** that run the data work the synthesis needs now: gates G1 and G2, and the
   EDA questions that existing data can answer (E1, E3, E4, E5, E6, E9). Follow the house rules in §8 exactly. My
   suggestion: one prompt for G1 + G2 + E6 (all built on DCORE actions and who handled the account) and one for the UC1
   EDA (E1, E3, E4, E5, E9). Merge or split if you have a better reason.
3. Keep missing data out of it: coverage, staleness and extraction lag will be fixed (more UC1 signals are coming). The
   prompts must run on today's data and rerun unchanged when the new signals land.

How to answer me: plain English, short sentences, no jargon I have not used. Lead with the answer. Tables only for
real comparisons.

## 1. The setting

- A Middle East retail bank, Group Retail Risk (GRR). We are the data science team building a customer profile
  ("persona") for delinquent customers at 61-180 days past due (DPD) and 180+.
- Products: credit cards and retail loans, some Islamic (Murabaha, Tawarruq, Ijarah). At 180+ cards are blocked and
  behaviour data is thin.
- Four models (`model_id`): `cc_60_180`, `rl_60_180`, `cc_180_plus`, `rl_180_plus`. Size at the July 2026 month end,
  61-180: 18,397 card and 3,728 loan accounts.
- Collectors work accounts in DCORE (the collections system), in-house or through external agencies. They call, take
  promises to pay (PTP), offer plans, settlements, waivers or reschedules within limits, escalate and route disputes.
  **GRR owns the strategy and every collection action.**

## 2. UC2: the persona (observed data, covers every account)

Four axes per account and month end. Display names and values:
- **Deterioration** (the DPD path): Stabilized · Slow roller · Repeat delinquent · Seasoned straight roller ·
  Early-life straight roller · Early Payment Default · Unknown.
- **Locatability**: one field, e.g. "In Country – Reachable" (in country / abroad × reachable / non-reachable /
  unknown), from DCORE contact results and travel signals. Signed off by GRR.
- **Credibility**: High · Moderate · Low, from promise history (points: Kept 3, Partly kept 2, Promised 1, No promise
  0; no "Broken" level). Signed off by GRR. Strong ranker of who pays (state AUC 0.70-0.79 across the four models).
  "Low" also covers customers never asked for a promise.
- **Ability**: High · Moderate · Low · Unknown, from income, salary and balances against the instalment, using only
  windows ending at the observation date. Unknown is large (~34% have no current account with us, ~50% never had a
  salary credit with us).
- **Tier** (in-house vs agency per segment) is the one proposal we bring to GRR.

**Axis numbering.** New documents: A1 = Deterioration, A2 = Locatability, A3 = Credibility, A4 = Ability. **The code
still uses the old numbers**: A1 = ability (`a1_*`), A2 = locatability, A3 = credibility, A4 = deterioration (engine
`_dpd_journey`). Prompts that touch code or datasets must use the code names and say so.

Pipeline: Kedro + PySpark, package `crx_persona`, keyed on (`account_id`, `observation_date`), month-end dates.
Master output per model: `crx_persona.master` (all signals + persona states), run by the registry pipeline
`<model_id>.persona_e2e`. Axis outputs: `crx_cc_persona`, `crx_rl_persona`. A3 promise events:
`crx_<p>_a3_promise_events` (`<p>` = cc / rl). The UC1 stated block (bundle 26/31): `uc1_stated/` with
datasets `crx_cc_uc1_stated` / `crx_rl_uc1_stated` (A5 stated ability, A6 stated intent with the raw level in `a6_intent_level`,
dispute / relief flags), outside the persona key.

## 3. UC1: what customers say

An internal team ("UC1", part of our own team) uses an LLM to extract signals from collection call transcripts
(Genesys) and from collectors' written remarks in DCORE. Per customer (CIF), not per product.

Signals and levels:
- `delinquency_reason`: has_employment, lost_employment, increased_obligations, reduced_employment (+ others later,
  e.g. medical, bereavement)
- `payment_capacity`: none / partial / full
- `payment_intent`: payback_full / partial / with_delay / no_payment
- `payment_period`: salary_cycle_dependent / weeks / months_or_longer
- `repayment_specifics`: three slots, amount mentioned, date specific, plan structure mentioned
- `request`: information, restructure, settlement, waiver, deferral, escalation, callback (the customer export
  carries "detected" only, no type yet)
- `dispute`: system_problem, customer_scammed, other
- `fraudulent_customer` (UC1 suspects the customer; 0 detections)

Official dataset `crx_uc1_customer_signal_export` (UC1 table `customer_signal_export`, overwritten in full each run):
one row per `cif_id` × `signal` as of `snapshot_date` (10 rows per customer with any observation). Columns:
`estimated_value` (most likely current level; transcript, remark and bank evidence, 60-day half-life; ties joined by
`|`), `confidence` (HIGH / MEDIUM / LOW; how clearly one level wins, not accuracy), `latest_value` (last transcript),
`agent_remark_value` (last remark), `average_value` / `average_count`, `historic_consistency` (Agree / Disagree / N/A
vs the previous observation), `supporting_data` (UC1's own Agree / Disagree check against bank data; mostly abstains).
`not-detected` = looked for, not found; `N/A` = does not apply. Other UC1 tables in the catalog: `crx_uc1_metadata`
(1 row per conversation, `conversationstart`, no team or queue column), `crx_uc1_extracted_signals`,
`crx_uc1_signal_level_conflicts`, `crx_uc1_proposer_level_observations` (not in the mirror catalog: check it exists), `crx_uc1_simple_signal_aggregation`. The UC1
index carries `agent_id` (agent email, ~183 agents) per conversation.

Transcript sources: Genesys `stg_genesys_transcripts` (2026-03-06 .. 09-29, all outbound collections queues) and PCA
`stg_pca_transcripts` (from 2026-10-01, no overlap). UC1 had read calls only to 2026-07-16. A Genesys call links to a
CIF through its `contact_id` agreement (`col_trn_agreement`); 28% of Genesys calls have no account link.

What the data says (observational, under today's strategy):
- UC1 adds little to ranking who pays: AUC inside a persona state ~0.5-0.6 vs Credibility 0.70-0.79. Only the
  delinquency reason separates payers (still working vs lost job: cards +6.2 pp, loans +7.6 pp).
- "Says able while Ability Low" paid more on loans (+9 pp, n 165; cards +3.0, not clear); "says unable while Ability
  High / Moderate" showed nothing. Disputes and requests show no payment signal.
- Readings change between calls a few days apart in ~37% of cases (partly what the agent asked). Capacity is the
  shakiest signal (43% low confidence). A case review of 20 loan calls with an unlogged promise found 6 clear and 2 borderline misreads (a selected set, one reader: not a precision figure). Most customer-level values are LOW confidence; confidence is UC1's own method and is not used to judge or filter a value (user, 2026-11-28).
- At 180+ almost nobody is read (0.1-0.3% of customers).
- The collector who took a call heard it and acted on it, so today's outcomes already include that reaction.

## 4. What GRR has been shown and agreed

- **The collector card** is the January deliverable: each account's persona (UC2) and UC1 stated layer, loaded into
  DCORE monthly, visible to anyone with DCORE access (collectors, strategy team), plus a segment report for GRR.
- **The card describes**: no score, no suggested action. GRR pushed back when we gave direction. We never suggest
  collection actions in GRR text (hold firm, flexibility, settlement, offers).
- **Current agreed card** (15 rows, plain labels): Account ID, CIF ID, DPD bucket, Deterioration, Locatability,
  Credibility, Ability, Last call, Stated ability, Delinquency reason, Stated intent, Payment period, Repayment details
  (Amount · Date · Plan), Dispute, Tier. (To confirm: our notes say the card doc was not yet presented to GRR.)
- **Card test**: a random group of accounts gets no card; collectors decide in both groups; outcome = money collected
  net of discounts and waivers. Segments, not full personas, are the unit for values and tiers.
- Stakeholder text rules: plain display names, no code field names; UC1 framed by its value (no "no longer", no
  dramatic negatives); no asks to the UC1 team in GRR material.

## 5. The reframe (user, 2026-11-27)

1. UC1 may be the wrong thing to judge on prediction. Its value may lie in what extra detail it gives the collector
   that changes their choices (allowance, push back, plan, routing), and so the outcome. Our tests could never estimate
   how payment changes when actions change.
2. UC2 drives allocation. UC1 stays separate, condensed into a few meaningful card data points that the pilot can test.
3. Agreement **and** disagreement between what the customer says (stated ability, stated intent) and what the data
   shows (Ability, Credibility) are signals too.
4. The UC1 team did a lot of EDA (correlations, co-occurrence, insights beyond repayment). We should do our own EDA and
   condense it into the card data points.
5. Ignore missing data for this design.

A five-agent workshop (operations, causal and behavioural, signal design, conduct and governance, red team) wrote
papers; a synthesis was built and then revised after a critic round. §6 is that synthesis.

## 6. The workshop synthesis (2026-11-27, after the critic round)

### What the workshop agreed
1. **Judge UC1 on decision value, not ranking.** A row earns its place if the best action differs by its value.
2. **The value sits with people who did not hear the call:** the next collector (calls on one customer are a median
   4 days apart; whether a different agent takes them is a hypothesis for G2), the other product's queue (18% of card
   accounts have another product overdue), the agency, team leads and strategy. Today the story exists only as free
   text spread over remarks and codes.
3. **Not a persona axis.** UC1 does not rank inside persona states. A reading exists only after the bank calls, so
   allocation would feed on its own calls. Readings are unstable. UC1 is per customer, the persona per account. The
   reason may come back later as a strategy split if the pilot shows money moves on it.
4. **Two channels.** The card serves the call and dispute / hardship routing inside GRR's existing processes. The
   segment report serves strategy (how many customers lost their job per segment, dispute volume, how often stated and
   observed differ). UC1 is not a segment key. UC1 can still route a case inside the persona allocation: a dispute, or a customer whose words differ from the data, may warrant a senior collector instead of a junior one. GRR owns the routing rule.
5. **Leave out:**  (UC1's own method; most stated values are LOW, so it is neither shown nor used to filter,
   split or judge a value: user, 2026-11-28), fraud suspicion, `supporting_data`, transcript text, a "changed since last call"
   marker, and verdict words (refuses, won't pay, inconsistent, mismatch) everywhere, internal text included.
6. **"Mentioned" is not "promised".** A value from an older call than the last shows its month.
7. **The planned two-arm card test cannot isolate UC1.** It tests persona and UC1 together.

### Proposed card (in-house), 15 rows → 12
What the customer said sits on the same line as the data it relates to. No tag: agreement shows by position. Each
half of a line is 1-3 words. Dates only, no counters (the card is loaded monthly).

| # | Row | Example | Source |
|---|---|---|---|
| 1-3 | Account ID · CIF ID · DPD bucket | unchanged | |
| 4 | Raised by the customer | Dispute: bank or system error · Asked to reschedule | UC1 dispute + request type |
| 5 | Last conversation | 12 Jul · card | UC1 + call metadata (product where known, else "any product") |
| 6 | Reason given | Lost job · hardship mentioned | UC1 reason |
| 7 | Credibility │ customer said | Moderate · 1 kept, 1 partly, 2 not │ Pay part, later | Credibility + concluded promises │ UC1 intent |
| 8 | Ability (bank data) │ customer said | Low │ Can pay in full | Ability │ UC1 capacity |
| 9 | Mentioned, not promised | AED 2,000 · 25 Sep · after salary · plan | UC1 repayment details + period |
| 10-12 | Deterioration · Locatability · Tier | unchanged, at the bottom (they drive allocation, not the call) | UC2 |

Display rules: "Raised" first (a dispute changes the opening and is the conduct risk). Intent: Pay in full / Pay part
/ Pay later / Did not offer to pay. Reason: Still working / Lost job / Less work or pay / More commitments; lost job,
less work or pay (later medical, bereavement) add "hardship mentioned"; medical and bereavement show only the marker;
GRR may attach its hardship procedure's name, we choose no treatment. Promise count: concluded promises only, beside
the GRR-signed Credibility state. Ability Unknown shows "Not visible to the bank". No reading: rows 4-6 and 9 collapse
to "No conversation read"; rows 7-8 show the data half only; inside the block a dash means "not said". Islamic
accounts: "asked to reschedule", "asked about early settlement"; the Shari'ah board approves that wording.

Agencies usually work from a placement file, not DCORE. If GRR wants UC1 there: a few columns (dispute yes / no,
hardship mentioned, payment period, ask type plan / settlement / reschedule, last conversation with the bank), no
promise record, ability or stated values. First confirm what agencies see, the data-sharing basis, and that GRR's
dispute and hardship rules cover placed accounts. Agency calls are not in Genesys.

### Agreement and disagreement
Both carry information: "cannot pay" with Ability Low = consistent hardship; "can pay in full" with Ability Low =
money the bank cannot see, or over-promising; "cannot pay" with Ability High = something changed, or debts elsewhere;
"will pay" with no promise on record vs with promises not kept = different situations.

Two computed fields, data layer only:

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

Both feed the segment report, the pilot subgroups and the EDA. On the card: side by side, no tag. The ability tag may
be tested in the vignette (G3). The promises tag never goes on the card: it reads as a verdict on honesty.

### EDA plan (full data)
Unit: customer-month with persona states, within product, adjusted for segment and DPD bucket. A difference counts at ≥ 5 pp with n ≥ 100 per cell and a 95% interval that excludes 0. "Same" needs the interval
inside ±5 pp. Anything else is "too thin", never "no difference" (at 100 per cell a 5 pp gap has a ±13 pp interval).
UC1's own EDA is the reference (`docs/context/reference/uc1_data_kb.md` §4.3, §5, §7: co-occurrence, 61.5% / 63.6%
same between consecutive calls, their stated-vs-data check). E2 comes free with E1's crosstabs.

| # | Question | Decision it feeds |
|---|---|---|
| E1 | Do capacity and intent (and reason and capacity) say the same thing? (level crosstabs, Cramér's V) | Strong overlap: one leaves the card, stays in the data |
| E2 | Which level pairs are unexpected (lift ≥ 2)? | Segment report only |
| E3 | How stable is each signal between calls (gaps ≤ 7, 8-30, 31-90 days), and around script launches? | Unstable fields show their month or leave the card |
| E4 | How do stated and observed line up, at the card's month and at the call's month? | Cell sizes for pilot subgroups; rare cells stay side by side, never relabelled |
| E5 | Do values differ on outcomes other than payment: next contact in 30 days, promise made / kept, request granted in 60 days, dispute closed and days to close, roll / stay / cure, agency placement, discounts and waivers? | Same everywhere: merge into the neighbour value; too thin: keep. Lost job, cannot pay and dispute stay (duty of care) |
| E6 | Do collectors already act differently by signal (next DCORE actions in 14 days: promise, plan, settlement, waiver, escalation, follow-up gap, placement), agent on the call vs next handler? | Only the first agent reacts: lost at handover, the card's case. Both react: already travels, lower priority |
| E8 | Does each computed field add over its two parts? | Adds nothing: drop it from the segment report |
| E9 | Does a customer-level reading fit each account (multi-product customers, product of the call via the `contact_id` agreement)? | Mismatch over 20%: name the product on the card |

### Pilot
Gates, in this order:

| Gate | Check | If it fails |
|---|---|---|
| G4 Reading quality (first) | QA team that already scores calls labels the value the card would show (UC1's customer-level value at load, not one call's extraction) against the customer's recent calls, Arabic and English: precision ≥ 90% and a recall check on lost job and dispute. Thresholds are our judgement | The field stays off the card |
| G1 Room to act | DCORE, within product × bucket: spread of promise amount (% of due), promise date distance and follow-up gap by collector; share of plans, settlements, waivers, escalations, and who chose them | Little spread: UC1's case rests on the segment report and dispute / hardship routing |
| G2 Is it new? | First: do accounts have an owner, or does the dialer hand each call to whoever is free (the "current owner" subgroup and the collector split depend on it). Share of next contacts by a different agent than the last read call; other-product queue; 50 accounts, card vs last 3 remarks | Mostly the same agent and already in remarks: focus on handovers |
| G3 Vignette | 10-15 collectors, 40 past accounts, ~5 seconds per case, counterbalanced versions (with / without UC1 rows; ability tag vs none); record the planned action | Under 10% of actions change: the money test will be null. Shifts mostly to concessions: guardrails first. Harsher on hardship: fix the wording |

Design:
- Three arms: no card · persona card · persona + UC1 card. Randomise by CIF, stratify by segment, tier and DPD bucket,
  cluster errors by collector. Option: persona arm from 4 Jan, UC1 arm once G4 passes.
- Subgroups fixed at the monthly load (reading present at load; current owner is not the last caller at load;
  agreement cells and reason values at load), never from what happens during the pilot.
- Primary outcome: actions for UC1 vs persona (offer mix, plan length, promise amount and date, concession %, days to
  route a dispute, hardship referrals, follow-up gap, promise amounts bunching on the stated amount), measured on everyone randomised (share with a promise, not the mean among those who promised), two or three primary actions named in advance; money for card vs
  no card.
- Money: net = cash collected − value forgiven, plus balance left at month 6, per CIF over 90 days, on everyone
  randomised. Islamic late charges go to charity: out of both cash and value forgiven.
- Power (rough): card vs no card ~2-3 points of payment rate per monthly card cohort; UC1 vs persona on accounts with a
  reading at load (~26% of card accounts talk to us in 90 days, ~1,600 per arm per cohort) ~4 points per cohort, ~2.5-3 over three cohorts;
  action shares near 20% detectable at ~2-3 points. Loans: large effects only. Money alone is out of reach. This is the ceiling (UC1 reads every conversation): readings under 90 days are 7.1% of card accounts today, ~435 per arm,
  8-9 points. Monthly cohorts are mostly the same customers, so three cohorts gain less than stated.
- Bias toward null, stated up front: the same collectors work every arm (contamination; with 30+ collectors, randomise
  each collector's card share 30% vs 70%); only worked accounts can be affected (dilution). Results are a lower bound.
- Guardrails enforced: stop thresholds set in advance (complaints, contact pressure on hardship accounts, hardship
  referrals); Compliance can halt an arm; dispute routing and hardship handling unchanged in every arm.
- Gaming check (remark wording by arm, before vs after start). Freeze card logic, UC1 version and wording. Read by
  month (novelty; Ramadan 2027 is about 8 Feb to 9 Mar). DCORE logs no views of a field on the main screen; ask DCORE IT early.
- Timing: from a January start, a first read around June 2027, the month-6 balance around September 2027. Actions need no 90-day wait and can be read around April 2027.
- The signal → action hypotheses stay in the pre-registration only, never on the card or in GRR text.

What a null means: actions unchanged = adoption or design problem, not proof UC1 is useless; actions changed but money
did not = the new choices do not pay, or the gain is too small to see.

Governance: UC1 in the AI inventory (whether formal model standards apply is Model Risk's call); a DCORE remark code to
flag a wrong reading; Data Protection checks that customers are told calls are read by AI and can correct a reading;
name the bank's home regulator before any rule is quoted (the conduct paper mixed CBUAE and SAMA, partly from
secondary summaries).

## 7. Open decisions (the user decides)

1. Card: stated beside data with no tag. Ability tag tested in G3 only; promises tag never on the card.
2. Labels: Credibility stays, with the concluded-promise count beside it; Ability shown as "Ability (bank data)",
   Unknown as "Not visible to the bank". Touches the agreed layout and labels GRR signed off.
3. Card test: three arms, randomised by CIF, subgroups fixed at load; persona arm from 4 Jan, UC1 arm after G4.
4. Primary outcome: actions for UC1 vs persona, money for card vs no card (GRR agreed money only).
5. Gates: G4 first, then G1-G3, before the UC1 arm starts.
6. Agencies: decide after confirming what they see and the data-sharing basis.
7. Tell GRR the read dates (around June and September 2027 from a January start).
8. Hardship marker: we add "hardship mentioned" ourselves, the customer did not say it, and it can trigger a procedure.
   Keep it, or leave it to GRR / Compliance?
9. Display rules still missing: how old a reading may be and still show; what a tied value shows.

**Review positions (Fable, 2026-11-28; the user decides)**

1. Yes.
2. Yes; the promise counts come from the Credibility engine so the two never disagree.
3. Yes, with a minimum number of readings at load, and re-randomise the persona arm when the UC1 arm joins.
4. Yes, with two or three primary actions named in advance.
5. G1 and G2 run now (data only; prompts written 2026-11-28); G4 runs in parallel and blocks the UC1 arm; G3 after G1 and G2.
6. Yes, later.
7. Yes, plus the earlier date for actions (around April 2027).

Data needs (assumed coming): `request` type in the customer export; A3 concluded-promise counts beside the Credibility
state; DCORE actions, promise amounts and dates, concessions per account, handler id per contact; restructure data
after 2026-05-31.

## 8. Workplace house rules for Sonnet prompts

**Setup.** The workplace repo (`retail.collections.risk_profiling`) runs Kedro + PySpark. The workplace assistant is
Sonnet 5.5. **UAT** has the code but no data: Sonnet writes code there and pushes. **PROD** has the data: the user pulls,
runs, and commits an aggregates-only results file. Then Sonnet analyses it in UAT and writes a short summary the user
pastes back. The workplace can only read `.md` files from our mirror repo, so a prompt is a `.md` the user copies.

**How a prompt is written.** Goal, decisions already made (do not reopen), tie-outs, hard rules, exact deliverables.
Not a step-by-step script. Batch related asks into one bigger job. Open with one line on what to paste and which
model_ids to run (cc_60_180 first).

**Hard rules (put them in every prompt):**
- Loading: `catalog.load` only. Never `spark.read` or file paths. Reuse existing temp snippets where they already give
  what is needed (`tmp_validation/uc1_reach/`: frame `uc1_reach_frame`, RPC and transcript-store loaders;
  `tmp_validation/uc1_refresh/`: Genesys store to CIF; `tmp_validation/uc1_rpc_check/`).
- Catalog: temporary entries only, explicit ones, in a temp catalog file (existing: `conf/base/catalog/catalog_tmp_uc1_full.yml`).
  The workplace Kedro does not resolve dataset-factory patterns (`"{name}__x"` fell back to MemoryDataset). No pipeline,
  other catalog or registry change.
- `model_id` = `catalog.load("params:model_id")`, never hardcoded, no override argument, and in every output file name.
  Switching model is done by the user in `globals_dev.yml`.
- Aggregates only in results files and summaries: no account, CIF, agreement, conversation or agent ids or names; no
  transcript, remark or note text; cells under 10 shown as "<10".
- A part that fails records its error and the rest still runs.
- One new tracked folder per job, e.g. `tmp_validation/uc1_card_gates/`; commit only that folder.
- Tie-outs printed first; report any mismatch at the top of the summary; never adjust numbers to match.
- Summary under ~150 lines, verdict first, key numbers per question.

**Data facts and traps:**
- Persona base: `crx_persona.master` per model_id (run by `<model_id>.persona_e2e`); outputs go to 2026-08-31 for
  every model and further only where rerun. Month-end observation dates.
- `cc_spine`, `dcore_observation_spine` and `prm_contract` still carry mid-month billing dates in PROD: never join them
  on the date (on-or-before, or `last_day` first).
- DCORE (Spark session GMT, catalog documents no time zone): `dcore_prm_followup_outcomes` (`action_ts`, `result_ts`,
  `updated_at`), `dcore_int_ptp`, `dcore_int_settlement`, `prm_dcore_account_agreements` (account, agreement, CIF);
  raw through `icustomerseqno`: `col_his_followup` + `col_mst_result`, `col_trn_agreement`, `col_mst_customer`,
  `ptp_trn_promiseheader` / `ptp_trn_promisedetail`, `rps_cur_header` / `rps_cur_schedule` (reschedules). Which field
  holds the collector / user on a DCORE action is not known to us: the prompt must ask Sonnet to find it and name it.
- Right-party contact (RPC) = a DCORE event with a code in `CALL_CODES` (OC / CB / IC) and a result in
  `RIGHT_PARTY_CONTACT` (`crx_persona/_dcore_codes.py`). Only ~29-30% of RPC days are real conversations (the rest are
  payment postings, e-mails, labels).
- UC1: `crx_uc1_customer_signal_export` (read at `snapshot_date` = the month end), `crx_uc1_metadata`,
  `crx_uc1_extracted_signals`, `crx_uc1_signal_level_conflicts`, `crx_uc1_proposer_level_observations` (not in the mirror catalog: check it exists); agent per call
  = `agent_id` in the UC1 index (agent email). Genesys `stg_genesys_transcripts`, PCA `stg_pca_transcripts`.
- Multi-product customers: product of a call via its `contact_id` agreement (known for 61-83% of multi-product calls).
- Tie-outs available (July month end, 61-180, cards / loans): accounts 18,397 / 3,728; UC1 reading any age 19.2% /
  18.2% (3,528 / 680); reading under 90 days 7.1% / 8.2%; RPC in the last 90 days 36.1% / 42.7%; Genesys transcript in
  90 days 10.5% / 13.3%.

## 9. What the prompts should deliver (my outline; improve it)

Written 2026-11-28, see the two prompt files named in §0. Against the outline: prompt A opens with a sources check
(handler field, which levers DCORE holds, owner or dialer), because concessions, placement and the handler field are not
confirmed; prompt B adds E2, uses the counting rule of §6, reads values with their age band, and does not use UC1
confidence. Both rerun unchanged after a UC1 refresh.
