# Workplace prompt (Opus, UAT): bring the pilot methodology in line with the reviewed spec

Paste everything below the line into a workplace Opus session on the branch that holds the pilot methodology
(`pilot_methodology_grr` source + the validation snippets behind it).

---

## Goal

The persona pilot methodology for GRR (`pilot_methodology_grr.pdf`, cards and loans 61-180, run of 16 Dec 2026) was
reviewed. Bring it, its source and the pilot context docs in line with the reviewed spec, refresh the figures the
changes touch, and send back a short summary. The spec and review are in GitHub `balsapka/Collections`, branch
`feature/persona_redesign`:

- `docs/context/results/pilot_design.md`: the target spec (wording, structure, audience: GRR and the data team);
- `docs/context/results/pilot_methodology_review.md`: findings H1-L11 with reasons;
- `docs/context/results/pilot_team_responses.md`: answers to Sam's and Kris's points.

Read all three first. The spec wins on design; our code and PROD figures win on facts. Where a fact below contradicts
the spec, change the spec text to the fact and list it in the summary.

## Decisions already made (do not reopen)

1. **Read each customer once**, at the first month end after their own draw; pool the monthly intakes (cards Jan, Feb,
   Mar; loans Feb, Mar, Apr). Customers who leave 61-180 stay in the comparison. Second read: the launch group 3 months
   after the draw. No pooled monthly-frame read.
2. **Adjustment variables taken at the draw only** (resolved last month, paid in the draw month, principal + tier,
   stabilised, UC1 reading on file, cell). Never a month-T value for a carried-over customer.
3. **Exits at T+1:** closed after full payment or settlement = resolved; written off, legal, worse bucket = not
   resolved. Show the share resolved through restructure or settlement by group.
4. **Money guard:** money collected per customer, launch group, 3 months after the draw, capped at AED 9,000 per
   customer, net of waivers / discounts where DCORE records them with a date (else gross, and say so). Guard met when
   the 95 % range of the difference is not wholly below zero.
5. **Cells** = product x persona x handling (standard / request / dispute) x DPD band, lead account.
6. **Balance check** gates on two kinds of characteristic: what predicts resolution today, and what the strategy uses
   to choose the action (a characteristic with no effect under today's handling can matter under the new one; request
   / dispute are the clear case, left out only because the backtest showed no difference under BAU). Set = current 9
   + team change vs today (persona team vs DCORE team at the draw) + number of accounts at 61-180 (1 / 2+) + UC1
   reading on file; persona, handling and band are exact through the cells. The ~100 design-study features go in a
   launch balance table, no re-draw. Adjustment fitted with group x covariate terms (separately per group). Limit
   per comparison = max(0.1, 2.6 x standard error of the gap). Loans check over the whole loans group, card-drawn
   customers included.
7. **Exclusions before the draw:** deceased, loans in legal, running restructure / settlement plan at the month end.
8. **Subgroups** (persona, request / dispute handling, team change, cards band) use the labels at the draw.
9. **Monthly checks** add: delivery (share of each group placed as intended, team / agency, DCORE), accounts per
   collector and per agency by group, UC1 reading volume by group. Monthly reads are tracking; the decision is taken at
   the planned read.
10. Main measure stays principal-weighted resolution; loans results framed as direction at three intakes.

## Facts to confirm from the code and data (report each: confirmed / differs + number)

- F1 How the current "3 months" column, the A/A validation and the adjustment were built: monthly frame or entry
  cohort; covariates per month or at the draw.
- F2 How closed, settled, written-off, legal and restructured accounts are coded at T+1 today.
- F3 Request and dispute: definition, source, share by persona (cards, loans), overlap, and whether GRR's strategy names
  their handling.
- F4 A running restructure / settlement plan flag at the month end: source and share (cards, loans).
- F5 Waiver / discount data with a date usable for the money guard.
- F6 Share of customers whose persona team differs from their DCORE team at the draw, by persona (Oct 2026).
- F7 First-code-word pass rate for monthly intakes (cards ~4,500, loans ~900) under 0.1 and under the new limit.
- F8 Share of customers with 2+ accounts at 61-180 once loans join (card + loan, loan + loan).

## PROD run (one snippet, both model_ids)

Extend the existing validation snippet in a temp tracked folder (`tmp_validation/pilot_spec_update/`). Rules: data only
through `catalog.load`, `model_id` from `params:model_id` (the user switches `globals_dev.yml` between `cc_60_180` and
`rl_60_180`), aggregates only in the results file, model_id in the file name, no pipeline or catalog changes. It
outputs:

- F2-F8 numbers;
- A/A validation (200 splits per product) on the new read (decisions 1-2, 6), for the pooled three intakes and the
  launch group at 3 months: average uplift, false-signal rate, range / spread ratio;
- smallest detectable uplift, adjusted: launch month, three intakes (overall, persona, cards band), loans six intakes,
  loans account-weighted; and for the money guard;
- first-code-word pass rates (F7) and the October draw's largest gaps under the new check;
- the launch balance table over the ~100 design-study features (largest gaps only in the summary).

The user runs it in PROD and commits the results; then analyse in UAT.

## Update the documents

- The methodology source + PDF: rewrite to match `pilot_design.md`, with the refreshed figures replacing the old ones
  (no "was X, now Y"; only current numbers). Keep the tone: plain English, short sentences, business summary first,
  technical detail after, proposed defaults rather than questions to GRR, no collection actions suggested, no internal
  terms (pipelines, snippets, model_ids). Export `.md` + `.pdf`.
- Pilot context docs (TASKS.md Q3 and any pilot notes): record the decisions above and the F-results; remove what they
  replace.
- Do not touch persona pipeline code.

## Send back

`tmp_validation/pilot_spec_update/summary.md`, at most 60 lines: F1-F8 verdict + number each; the A/A table; the
detectable-uplift table; every place the spec text was changed to fit a fact; list of files changed. The user pastes it
back.
