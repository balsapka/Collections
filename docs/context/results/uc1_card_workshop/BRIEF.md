# Workshop brief: what UC1 (and UC2) should tell the collector

## The setting
- A Middle East retail bank, Group Retail Risk (GRR) department. Collections on credit cards and retail loans
  (some Islamic products: Murabaha, Tawarruq, Ijarah). Two delinquency ranges: 61-180 days past due (DPD)
  and 180+ (cards blocked, little behaviour left).
- Collectors work accounts in DCORE (the collections system). Accounts are either worked in-house or placed
  with an external agency. Collectors make calls, take promises to pay (PTP), offer plans, settlements,
  waivers or restructures within limits, escalate, route disputes. GRR owns the strategy and every action.

## UC2: the persona (observed data, covers everyone)
Four axes per account and month end:
- **Deterioration**: the DPD path. Stabilized · Slow roller · Repeat delinquent · Seasoned straight roller ·
  Early-life straight roller · Early Payment Default · Unknown.
- **Locatability**: one field, e.g. "In Country – Reachable" (in country / abroad × reachable / non-reachable /
  unknown), from contact results and travel signals.
- **Credibility**: High · Moderate · Low, from promise history (Kept 3, Partly kept 2, Promised 1, No promise 0
  points). Strong ranker of who pays (AUC 0.70-0.79).
- **Ability**: High · Moderate · Low · Unknown, from income, salary and account balances vs the instalment.
  Unknown is large (many customers have no current account or salary with the bank).
- A **tier** (in-house vs agency) per segment is the one proposal the data team brings to GRR.

## UC1: what customers say (LLM extraction from call transcripts and agent remarks)
Per customer (not per product), a combined estimate per signal, with confidence, built from Genesys call
transcripts and the collector's written remarks in DCORE:
- delinquency_reason: has_employment, lost_employment, increased_obligations, reduced_employment (+ others)
- payment_capacity: none / partial / full
- payment_intent: payback_full / partial / with_delay / no_payment
- payment_period: salary_cycle_dependent / weeks / months_or_longer
- repayment_specifics: amount, date, plan named by the customer
- request_type: information, restructure, settlement, waiver, deferral, escalation, callback
- dispute: system_problem, customer_scammed, other
- fraudulent_customer (UC1 suspects the customer; 0 detections so far)
- supporting_data: UC1's own Agree / Disagree check of a statement against bank data (few checks, mostly abstains)
- historic_consistency: does the estimate match the customer's previous one
Signals co-occur a lot (capacity & intent, intent & repayment specifics, reason & intent).
Repayment specifics and period change often within one call (27.6% / 12.6% of calls hold several levels).

## What we found so far
- Tests were all observational: outcomes under **today's** collection strategy. As predictors of who pays,
  UC1 signals add little beyond the persona (AUC inside a persona state ~0.5-0.6; Credibility alone 0.70-0.79).
  The delinquency reason is the one signal that separates payers. "Says able while data says Ability Low" paid
  more on loans (+9 pp, n 165) — perhaps money the bank cannot see — and "says unable while data says able"
  showed nothing.
- The collector who took the call already heard what was said and acted on it, so today's outcomes already
  include the agent's reaction. What a card adds is information for people who did **not** hear the call
  (the next collector, the agency, the strategy team), and a structured view at scale.

## The user's reframe (the problem for this workshop)
1. UC1 may be the wrong thing to judge on prediction. Its value may lie in what extra detail it gives the
   collector that changes their choices (e.g. allowance, push back, plan, routing), and so the outcome.
   Our tests could never estimate how payment changes when actions change.
2. UC2 drives the initial allocation (who works the account). UC1 stays separate, but its many signals are
   reduced to **a few meaningful data points** for the collector card (extra axes? something else?), which
   the pilot can test.
3. Agreement **and** disagreement between what the customer says (UC1: stated ability, stated intent) and
   what the data shows (UC2: Ability, Credibility) are signals too.
4. The UC1 team did a lot of EDA (correlations, co-occurrence, insights beyond repayment). We should do our own
   EDA and condense it into the few card data points.
5. **Ignore missing data**: coverage, staleness and extraction lag will be fixed (more signals are coming).
   Design for the case where most contacted customers have a reading.

## Fixed constraints
- The card **describes**: no score, no suggested action. GRR pushed back on being told what to do. Collectors
  decide. Neutral, plain labels (no code field names).
- The card is loaded into DCORE monthly, visible to collectors and the strategy team.
- Card test already planned: a random group of accounts gets no card; collectors decide in both groups;
  outcome = money collected net of discounts and waivers. Unit for values = segments, not full personas.
- Current agreed card (15 rows): Account ID, CIF ID, DPD bucket, Deterioration, Locatability, Credibility,
  Ability, Last call, Stated ability, Delinquency reason, Stated intent, Payment period, Repayment details
  (Amount · Date · Plan), Dispute, Tier.
- Fair treatment of customers in hardship is a regulatory duty (Gulf central banks). Islamic products limit
  penalty charges and how a debt can be restructured.

## Useful files (read only the parts you need; repo root /Users/vajdbal/Python/Collections)
- `docs/context/reference/uc1_data_kb.md` — UC1 data knowledge base (§4 signals, §5 time, §6 aggregation, §7 corroboration)
- `workplace_mirror/bundle_helpers/uc1/uc1_signal_export_datasets.md` — the UC1 export fields
- `docs/context/results/uc1_stated_block.md` — our UC1 logic doc (long; §14 integration options, §18-§26 results)
- `docs/context/results/uc1_latest_findings_brief.md` — latest UC1 findings
- `workplace_mirror/bundle_helpers/uc1/uc1_latest_results_summary.md` — latest UC1 result tables

## Output rules for every workshop paper
- Write your paper to the path your prompt gives, max ~1,200 words, plain English, short sentences.
- Concrete over abstract: name fields, values, decisions, tests.
- Mark what is evidence (from the files) vs your judgement.
- No bank, team or person names in any web search.
- Return a 5-line summary of your paper as your final message.
