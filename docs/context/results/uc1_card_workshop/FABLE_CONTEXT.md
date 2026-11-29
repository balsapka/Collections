# Fable session: review and polish the GRR UC1 deck (2026-11-29)

Self-contained brief. The old workshop review pack that lived here is in git history (last version before this
rewrite: `29a6735`); the workshop results are in `00_synthesis.md` next to this file.

## 0. What I want from you

Review the 13-slide GRR deck and update it so it tells one clear, coherent story. **I am content with most of it.**
Make it the best version of itself, not a new deck: tighten the flow between slides, sharpen titles, cut words, fix
anything that confuses, contradicts or oversells, and improve visuals where a better layout says the same thing more
clearly. You have better design and logical judgement than the session that built it, so you have real freedom
within the limits in §4.

How to answer me: plain English, short sentences, no jargon I have not used. Lead with the result. Tables only for
real comparisons.

## 1. The setting

- We are the bank's data science team. **GRR** (Group Retail Risk, the collections business owner) is the audience.
- **UC2 = the persona:** every delinquent account (cards and loans, 61–180 and 180+ days past due) gets four states
  from bank data: Deterioration, Locatability (can we reach them), Credibility (promise record), Ability (income /
  capacity). It decides the allocation: the segment, and the in-house or agency tier.
- **UC1 = what customers say:** an LLM reads call transcripts and DCORE free-text remarks and extracts stated reason,
  ability, intent, requests, disputes, with a date. It is per customer (CIF), not per product. UC1 is our own team.
- **The deliverable:** a collector card in DCORE from 4 January: persona facts and UC1's lines side by side, with dates;
  no score, no suggested action. Plus a card test (a random group sees the card; compare money collected, net of
  discounts and waivers) and our one proposal: the in-house / agency tier per segment.
- **The meeting's job:** GRR chooses UC1's main goal (A: help rank who will pay, where UC1 adds only at the margin; or
  B: give the next person on the account context they did not hear), and agrees the decisions and data needed by
  11 December to start on 4 January.

## 2. The deck today (v36)

Live: https://claude.ai/artifact/DY5FLA436G3EqPKUXFmVLE (Slides artifact). Sources:
`docs/presentation/grr_uc1_pilot_deck/` (`project/deck.json` = order and sections, `project/deck.css` = shared style,
`project/slides/<id>.html` = one `<section>` per slide at 1920×1080, speaker notes in `<aside>`). PDF and pptx sit
beside them. The README there has the build notes.

| # | id | Title (short) | Role in the story |
|---|---|---|---|
| 1 | cover | UC1 integration and pilot selection | |
| 2 | card | One card per account, every month | The deliverable first |
| 3 | uc1-who-pays | For who will pay, the persona does the work; UC1 adds at the margin | Goal A evidence |
| 4 | uc1-coverage | About half talked to us since March; UC1 has a reading for 1 in 5 | Coverage today |
| 5 | uc1-goal | What is UC1 mainly for? | The choice (A or B) |
| 6 | uc1-next-person | What customers say matters on the call, today it stays in remarks | Goal B: why context matters |
| 7 | uc1-beside-data | What customers say adds what the bank's data cannot see | Goal B: what it adds |
| 8 | uc1-allocation | The persona and UC1 together, step by step through the allocation | How they work together |
| 9 | uc1-levers | In-house accounts: the levers are the open piece | The open question; the test reads it |
| 10 | pilot-options | Pilot options: the card test as the base, two tier tests optional | Pilot |
| 11 | pilot-card | The card test | Pilot design (+ UC1 group if goal B) |
| 12 | tier | The tier: in-house or agency per segment | Our one proposal |
| 13 | next | Five decisions and three pieces of data by 11 December | The ask |

Slides carry 116–202 words each (cover 33); the earlier review asked for fewer. The pilot slides (10–12) are the
ones GRR liked: parallel cards, label-value lines, one big number per tile. That is the house look.

## 3. Read first

1. All 13 slides rendered (see §6), then the HTML and notes.
2. `docs/presentation/grr_uc1_pilot_deck/review/`: `E_storyboard.md` (the decisions behind v29–v30),
   `F_redteam.md` and `C_deck_review.md` (critiques already acted on; do not reopen what was settled),
   `removed_v28/` (dropped slides).
3. Number sources, in this order: `workplace_mirror/bundle_helpers/uc1/uc1_card_followup_summary.md` (newest, 29 Nov),
   `docs/context/results/uc1_latest_findings_brief.md`, `uc1_card_gates_summary.md`, `uc1_card_eda_summary.md`,
   `uc1_reach_summary.md` (same folder), and `00_synthesis.md` here. Never take UC1 numbers from the workshop doc
   (`uc1_workshop_summary.md`, older figures).
4. The collector card doc https://claude.ai/artifact/G7azKojwrzePgVCELYbue8 (what GRR already saw on the card).

## 4. Limits (my decisions; do not re-litigate)

**Scope**
- Keep the 13-slide arc and the A / B choice. You may merge, reorder or split within it; dropping or adding more than
  one slide needs a line of reason in your report.
- Keep slide 4 (coverage) in its current form, with light rework only; I restored it on purpose.
- No new numbers without a source in §3. If a number looks wrong or conflicts, don't change it silently: list it for
  me.

**Framing for GRR**
- Help GRR think the allocation through, but never write "GRR decides" or similar on a slide.
- Never suggest collection actions for collectors (what to offer, say or do). The card shows facts with dates; the tier
  is our one proposal.
- UC1 text: latest findings only (no "no longer", "does not hold"), show its value, no dramatic negatives. Weak
  results (AUC around 0.6) are watch items, not candidates.
- UC1's confidence level is never a filter or a verdict (it is mostly LOW by UC1's own method).
- Do not show: the non-workable pool / "about 115 accounts", "130 loan accounts we cannot reach", the 98% different
  agent figure, the DPD-only baseline.
- No asks to the UC1 team (our own team) and no dependency on a payment refresh (also ours).
- Plain field names and labels, as GRR would see them in DCORE: no code fields, no axis codes (A1–A4), no slide or
  deck references, no "proposed" hedges on the card.
- Allocation in DCORE is monthly: one collector holds an account for the month.
- The coverage gap between "talked to us" and "transcripts" is a data-fix item for us, not a GRR message; don't make it
  alarming.

**Facts to keep straight** (29 Nov)
- UC1 read calls only up to 16 July; no reading is under 31 days old today.
- By the account's DPD bucket in the call's month, 8 in 10 card calls UC1 read came before 61–180 (loans 3 in 4).
  Inside 61–180 the next conversation is with the caller only 1–2% of the time.
- About 9 in 10 in-house accounts get no promise, plan or waiver in 90 days; collectors differ mainly in how soon
  they try again. GRR's in-house levers (settlement, restructure, time allowance, push-back) and when each applies are
  unknown: that is why slide 9 exists and why slide 13 asks for it.
- Plan codes in DCORE are not decoded yet (the code table is missing).

## 5. What to deliver

1. **Short review first, in chat** (before editing): the story in five lines as GRR would hear it; what breaks the
   flow; the three to six changes you will make and why. Then go ahead without waiting for me, unless a change hits a
   limit in §4.
2. **Edit the slides** in `project/slides/` (and `deck.json` if the order or sections change). Keep `deck.css` and the
   visual language; notes in `<aside>` must match the slide.
3. **Render and check every changed slide** (§6): nothing overflows, nothing overlaps, footers stay on one line,
   text is readable at a glance.
4. **Rebuild the PDF and pptx** (§6).
5. **Publish** to the same artifact. First `Artifact read` the live slides you will change: I edit the deck on the
   page, so merge my page edits into your files before publishing (never overwrite them). Publish with
   `url` = the live link, `root` = `/Users/vajdbal/Python/Collections/docs/presentation/grr_uc1_pilot_deck`, the
   changed files in `files` (a removed slide maps to `null`).
6. **Report:** the list of changed slides, each with one line on what changed (my work PowerPoint is a copy I update by
   hand), and any number you flagged. Update the version line in the deck README. Do not commit; I will ask.

## 6. Tools

- One slide: `DECK_SCRATCH=<scratch dir> docs/presentation/grr_uc1_pilot_deck/tools/shot.sh <id> [...]` →
  `<scratch>/one_<id>.png` (1920×1080).
- Whole deck: `DECK_SCRATCH=<scratch dir> docs/presentation/grr_uc1_pilot_deck/tools/build_all.sh` → screenshots
  `s01.png…`, the PDF and the pptx (`--shots-only` for screenshots only). Needs Google Chrome and Pillow.
- Look at the screenshots (downscale to about 960 px wide to save context); they are what GRR sees.
