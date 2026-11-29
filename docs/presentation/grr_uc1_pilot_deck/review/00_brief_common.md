# Common brief for the UC1 deck restructure (read this first)

## Who and what

- We are the data science team for a Middle East retail bank's Group Retail Risk (GRR): collections at 61–180 days
  past due (and 180+).
- **UC2 = the persona.** Four axes, shown to GRR by display name only: Deterioration (how the account got here),
  Locatability (can we reach them), Credibility (do they keep promises), Ability (can they pay, from bank data;
  Unknown = no data). Combined they give personas; personas group into segments with an in-house / agency tier.
  UC2 drives allocation.
- **UC1 = an LLM reading collection calls** (Genesys transcripts 6 Mar–29 Sep; PCA from 1 Oct, no overlap) and DCORE
  agent remarks. Per customer (CIF) it gives stated signals: delinquency reason, stated ability, stated intent,
  payment period, repayment details named (amount / date), disputes, relief / reschedule requests, and more.
- Our own team builds both UC1 and UC2. **UC1 must work and be sold together with UC2.**
- What we hand GRR: a collector card in DCORE every month (persona + UC1 lines), a card test from 4 January, and the
  in-house / agency tier as our one proposal. GRR decisions are due by 11 December.

## The user's new direction for the deck (2026-11-29)

- **A)** If GRR's question is "who will pay" (repayment probability, ranking, allocation), we have nearly exhausted
  what UC1 can add: it adds at the margin. The first part of the current deck shows this. GRR has to decide what its
  main goal with UC1 is.
- **B)** If GRR wants UC1 to give extra context, show how we can help with all the UC1 signals we generate: which
  signals might influence a collector's decision, what the signals look like, and which relationships between signals
  give new insight.
- Sell UC1 together with UC2. A few key ideas, clean and easy to understand, little text per slide, like the
  pilot-selection slides. The user dislikes the new slides 13–15: too much text, not coherent, not concise.

## Hard rules for GRR-facing text

- Plain English and short sentences. Use display labels; no code names and no axis numbers A1–A4 (the numbering
  changed).
- Never suggest collection actions (no "call more", no "offer a plan"). The card is context; what to do stays GRR's
  decision. The in-house / agency tier is the one proposal.
- No match / mismatch verdict tags. Stated values sit beside the bank data.
- UC1: latest findings only. No "no longer" and no dramatic negatives; show the value.
- Weak in-state AUCs (~0.6) are watch items, not results.
- UC1's own confidence (mostly LOW) is never a filter or a verdict.
- Read UC1 signals with their age (call date against the scoring date).
- No asks to the UC1 team (it is our team), and no dependency on a payment refresh.
- Never cite a DPD-only baseline. No 60+ model exists today.
- UC2 allocates. UC1 is not a segment key, but GRR may route a case within the allocation on UC1: a dispute, or the
  customer saying something the data does not show, can go to a senior collector.
- DCORE allocation is monthly: one collector holds an account for the month by design. This is not a finding.
- Deck numbers come from `docs/context/results/uc1_latest_findings_brief.md` and the latest result summaries, never
  from `uc1_workshop_summary.md` (older figures).

## Where things are

- **Deck:** `docs/presentation/grr_uc1_pilot_deck/`. Slide text and speaker notes are extracted in
  `review/00_deck_text.md`; the PDF is `grr_uc1_pilot_deck.pdf` (15 pages); slide HTML is in `project/slides/`.
- **UC1 results:**
  - `workplace_mirror/bundle_helpers/uc1/*_summary.md` (each carries its date).
  - Logic doc `docs/context/results/uc1_stated_block.md` (§13–§26 = UC1 results in time order).
  - `docs/context/results/uc1_latest_findings_brief.md`.
- **Card workshop:** `docs/context/results/uc1_card_workshop/` (`00_synthesis.md`, papers 1–5, `FABLE_CONTEXT.md`).
- **Persona evidence:**
  - `docs/presentation/grr_persona_deck/content_pack.md`.
  - A3 results in `workplace_mirror/bundle_helpers/a3_final/a3_results_run2_summary.md`.
- **Privacy:** aggregates only. Never put ids or transcript text in outputs.

## Output rules

- Write your full report to the file named in your task, under `docs/presentation/grr_uc1_pilot_deck/review/`.
  Return only a short summary, within the word limit in your task.
- Cite file:line for every number. Prefer the latest source; when sources disagree, say so.
- Do not edit any other file.
