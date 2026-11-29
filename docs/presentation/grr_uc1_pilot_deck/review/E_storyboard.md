# Storyboard: UC1 deck restructure (v29, 11 slides) — final decisions, 2026-11-29

Built from the reviews A (prediction evidence), B (context evidence), C (deck critique) and D (synthesis check), with
the key numbers re-checked at source. On-slide text below is final unless the red-team changes it. Keep it short: at
most about 70 words on a content slide, about 110 on a pilot slide (card mock and footers not counted).

## The story in four ideas

1. **One card per account:** the persona (what the customer does) and UC1 (what they said), side by side.
2. **Goal A, who will pay:** the persona does the work. Every route for UC1 into the ranking adds at the margin, and
   UC1 can only hear the customers who talk to us.
3. **GRR chooses UC1's main goal:** ranking, or context on the card.
4. **Goal B, context:** what customers say shapes the call, but the next person rarely heard it. UC1 adds what the
   bank's data and records cannot see. The card test can measure it, with a UC1 group if GRR chooses B.

## Order (deck.json)

| # | id | status | section |
|---|---|---|---|
| 1 | cover | edit | s1 The collector card |
| 2 | card | rewrite (card mock from uc1-next-card) | s1 |
| 3 | uc1-who-pays | new | s2 Goal A: who will pay |
| 4 | uc1-coverage | rewrite | s2 |
| 5 | uc1-goal | new | s3 The choice, and goal B: context |
| 6 | uc1-next-person | new | s3 |
| 7 | uc1-beside-data | new | s3 |
| 8 | pilot-options | trim | s4 Pilot selection |
| 9 | pilot-card | merge (UC1 group from uc1-next-test) | s4 |
| 10 | tier | trim | s4 |
| 11 | next | update | s4 |

**Dropped:**
- p2-explode and p2-top: persona background GRR already saw; they used axis numbers.
- uc1-results: replaced by 3.
- uc1-options: settled.
- uc1-tier: one line now sits in 3.
- uc1-next-idea, uc1-next-card, uc1-next-test: replaced by 2, 6, 7 and 9.

## Visual system (copy from the existing slides; do not invent a new look)

- **Section shell:**
  - 1920×1080 `<section id=... data-transition="fade">`, inline styles, `padding:104px 72px 150px`, flex column.
  - Font `'Plus Jakarta Sans', Arial, sans-serif`.
- **Colours:**
  - Navy #072447; blue #2765FF.
  - Tile grey #F3F3F1; borders #E6E6E3 and #B9BCC4.
  - Secondary text #4C515A, tertiary #9295A0.
  - On navy: text #FFFFFF, secondary #C9D2E3, label #8FAFFF.
- **Text styles:**
  - Eyebrow: 24px, uppercase, letter-spacing 3px, blue, 600.
  - Title (h2): 52px, 600, line-height 1.1, max-width 1640px.
  - Body: 22px, line-height 1.4.
  - Tile heading: 26–28px, 600.
  - Big number: 60px, 600, blue.
- **Footer:** `position:absolute;left:72px;bottom:64px;width:1776px;font-size:22px;color:#4C515A`.
- **Page tab:** copy the `data-pg` div from any slide and set its number to the new slide number.
- **Speaker notes:** one `<aside>` at the end of the section, plain prose, at most about 120 words.
- **Pattern sources:**
  - flows, principle bars and stat tiles: `uc1-next-idea.html`;
  - group flow: `pilot-card.html`;
  - three columns: `pilot-options.html`;
  - card mock: `uc1-next-card.html`;
  - bars: `uc1-results.html` and `tier.html`.

---

## 1 · cover (edit)

- Keep the layout.
- Title: "UC1 integration and pilot selection" (unchanged).
- Subtitle: "What UC1 is for, the collector card, and how we test it from January".
- Date line: "Group Retail Risk · Group AI, Data & Analytics · December 2026".

## 2 · card (rewrite)

- **Eyebrow:** "The deliverable".
- **Title:** "One card per account, every month: what the customer does and what they said".
- **Left:** the card mock from `uc1-next-card.html`, unchanged (header, rows, persona strip, dashed items).
- **Right column:** three accent-bar items, each a heading plus one line:
  1. "Persona, from bank data" / "Every account, every month"
  2. "UC1, from calls and remarks" / "With the call date; about 1 in 5 accounts have one"
  3. "No score, no suggested action" / "What to do stays GRR's decision"
- **Footer:** "Illustrative account and values · dashed: shown only if GRR agrees".
- **Notes:** This is what we hand over: a card for every account, every month, in DCORE. At the top is anything the customer raised and when we last spoke. Below, the persona's view from bank data sits on the same line as what the customer told us. The persona states at the bottom drive allocation. UC1 lines fill after a call or an agent remark: about 1 in 5 accounts today, each with its date. The card gives no score and no suggested action; what to do stays GRR's decision. Dashed items show only if GRR agrees, and the hardship marker only with Compliance.

## 3 · uc1-who-pays (new)

- **Eyebrow:** "Goal A · who will pay".
- **Title:** "For who will pay, the persona does the work; UC1 adds at the margin".
- **Left (navy panel, ~620px):**
  - label "The persona";
  - big number "54%";
  - text "of three-month collections came from the fifth of card accounts the persona ranks first".
- **Right:** header "UC1 on top of the persona, tested three ways", then three rows of label → result. Use grey label-value lines like slide 8's Shows / Size; no ticks or crosses.
  - "As a fifth part of the persona" → "Barely changes who comes first"
  - "Promises from calls counted in Credibility" → "Fewer than 3 in 1,000 accounts change"
  - "Stated ability where Ability is Unknown" → "Does not order who pays"
- **Bottom strip (blue left bar, two short items side by side):**
  - "The reason customers give" with a mini comparison "Still working 17% · Lost job 11% pay" (loans 27% · 20%);
  - "About 115 card accounts a month" with "in the non-workable pool pay like the agency tier after a positive conversation".
  - Lead-in label above both: "Where UC1 adds".
- **Footer:** "61–180 · pay = at least the amount due next month, April–July month ends · persona: unseen months, January–May 2026 cohorts".
- **Notes:** Goal A is who will pay. The persona already ranks it: the fifth of card accounts it puts first brought in more than half the money collected over three months. We tested every way UC1 could improve that order. As a fifth part of the persona it barely changes who comes first. Counting promises from calls in Credibility changes fewer than 3 in 1,000 accounts. Stated ability, where bank data cannot see income, does not order who pays. Two things hold. The reason: customers who say they still work pay more often than those who lost their job, 17 against 11 percent on cards and 27 against 20 on loans. And in the non-workable pool, about 115 card accounts a month pay like the agency tier after a positive conversation.
- **Sources:**
  - 54%: `docs/presentation/grr_persona_deck/content_pack.md:678`.
  - +0.001 / +0.005: `uc1_uc2_validation_summary.md:174-181`.
  - 0.2 / 2.5 per 1,000: `uc1_full_interim_summary.md:380-409`.
  - 0.525: `uc1_latest_results_summary.md:53`.
  - Reason: `uc1_latest_results_summary.md:287-295`.
  - 115 / +6.4: `uc1_reach_details_summary.md:62-67`, `uc1_reach_summary.md:93-97`.

## 4 · uc1-coverage (rewrite)

- **Eyebrow:** "Goal A · why at the margin".
- **Title:** "UC1 hears only customers who talk to us: about 1 in 4 in three months".
- **Left (~1150px):** a three-step funnel for the last 90 days to 31 July, cards and loans side by side as paired horizontal bars, numbers at the bar ends:
  - "Talked to us": 26% / 31%
  - "Call recorded": 11% / 13%
  - "UC1 reading": 7% / 8%
- **Right:** two stat tiles.
  - "11% / 13%": "at most, if UC1 read every recorded call".
  - "1 in 5": "accounts have a UC1 reading from any time since March".
- **Bottom line (blue left bar):** "Reading more calls puts UC1 on more cards; for everyone else the persona does the ranking."
- **Footer:** "61–180 accounts · last 90 days to 31 July · talked to us = a conversation result in DCORE or a call transcript · calls recorded in Genesys to 29 September, PCA from 1 October".
- **Notes:** Why UC1 stays at the margin for ranking: it can only hear customers who talk to us. In the three months to the end of July, about a quarter of card accounts and three in ten loan accounts had a conversation with us. About one in ten had a recorded call, and UC1 had a recent reading for 7 and 8 percent. Even if UC1 read every recorded call, recent readings would reach about 11 and 13 percent. Over March to August, about one in five accounts have a reading. Reading more calls puts UC1 on more cards. It does not reach the customers who do not talk to us, and the persona ranks those.
- **Sources:**
  - Funnel: `uc1_rpc_check_summary.md:68-73`.
  - Cap: `uc1_reach_summary.md:32-33`.
  - 1 in 5: `uc1_latest_results_summary.md:28`, `uc1_rpc_check_summary.md:73`.

## 5 · uc1-goal (new)

- **Eyebrow:** "The choice for GRR".
- **Title:** "What is UC1 mainly for? The answer shapes what we build next".
- **Body:** two large columns with a small grey "or" between them.
  - **Left (grey tile):**
    - label "A";
    - heading "Who will pay";
    - sub "Ranking and allocation";
    - line "The persona ranks every account; UC1 adds at the margin.";
    - "Then" line "UC1 stays a small input; we keep tracking the reason and the 115 accounts."
  - **Right (navy tile):**
    - label "B";
    - heading "What the next person should know";
    - sub "Context on the card";
    - line "Why the customer fell behind and what they said, beside the bank data, with its date.";
    - "Then" line "We measure what it changes for collectors, inside the card test."
- **Footer:** "GRR decides by 11 December · either way the persona allocates and the card starts on 4 January".
- **Notes:** So the question for GRR is what UC1 is mainly for. If it is who will pay, the persona already does that for every account, and UC1 stays a small input: we keep tracking the reason and the accounts in the non-workable pool. If it is context for whoever works the account next, UC1 brings something the persona cannot: why the customer fell behind and what they said, beside what the bank data shows, with its date. Then we measure what that context changes for collectors, inside the card test. Either way the persona allocates, and the card starts on 4 January. The next two slides show what UC1 can give as context.

## 6 · uc1-next-person (new)

- **Eyebrow:** "Goal B · context".
- **Title:** "What customers say shapes the call, and the next person rarely heard it".
- **Body:** three stat tiles in a row, big number plus one line each.
  - "63% vs 3%": "of calls end with a promise that day when the customer says they can pay in full, against 'cannot pay now'".
  - "2 in 3": "card customers talk to us again within 14 days of a call UC1 read".
  - "98%": "of those next conversations are with a different agent".
- **Below:** a three-step flow in boxes with arrows, as in `uc1-next-idea.html` but one line per box:
  - "The customer tells one agent" →
  - "It sits in free-text remarks" →
  - (navy) "The card carries it to whoever works the account next".
- **Footer:** "Cards, calls March–July · promise logged that day by the agent on the call, where the agent is known (about 950 calls) · different agent: where both are known".
- **Notes:** Goal B starts from how calls work today. On the call, what the customer says shapes what happens: when they say they can pay in full, the agent logs a promise that day in 63 percent of calls; when they say they cannot pay now, in 3 percent. The next conversation comes within 14 days for two in three card customers, and 98 percent of the time it is with a different agent. Most calls UC1 read also came before the account reached 61 to 180. So what the customer said sits in free-text remarks. The card can carry the main points to whoever works the account next.
- **Sources:** `uc1_card_gates_summary.md:39-44` (63.2% / 2.6%), `:113` (67%, 98.3%), `:107-109` (94%).

## 7 · uc1-beside-data (new)

- **Eyebrow:** "Goal B · what UC1 adds".
- **Title:** "What customers say adds what the bank's data and records cannot see".
- **Body:** three tiles in a row, each with a small label, a big number and one or two lines.
  - "Fills a gap" / "4 in 10": "card customers who tell us what they can pay have no income the bank can see".
  - "Meets the data" / "About half": "of customers who say they lost their job show income stopped or dropped in bank data".
  - "Not on record" / "1 in 5": "card customers UC1 read raised a problem with the bank, mostly a system error or a payment not showing; almost none carry a dispute code in DCORE".
- **Bottom line (blue left bar):** "On the card these sit side by side, with their date. GRR can route such cases, for example disputes, to a senior collector."
- **Footer:** "61–180 · customers UC1 read · income and dispute codes from an earlier, smaller extract · the call-quality team checks the readings before the card shows them".
- **Notes:** What UC1 adds that the bank cannot see on its own. First, gaps: for four in ten card customers who tell us what they can pay, the bank sees no income, so Ability is Unknown and the customer's words are the only view. Second, how what they say meets the data: of customers who say they lost their job, about half show their income stopped or dropped in bank data; for the rest the bank sees no income or sees it continue. Third, what records miss: one in five card customers UC1 read raised a problem with the bank, mostly a system error or a payment not showing, and almost none of these carry a dispute code in DCORE. On the card these sit side by side, each with its date. GRR can choose to route such cases, for example disputes, to a senior collector. Before the card shows them, the call-quality team checks that UC1 read them right.
- **Sources:**
  - 817 of 1,924: `uc1_card_eda_summary.md:88-98`.
  - Lost job with income stopped or dropped, 185 / 395 cards and 97 / 195 loans: `uc1_full_interim_summary.md:551`.
  - 870 of 4,161 disputes: `uc1_card_eda_summary.md:22, 45`.
  - System error 582 of 665; 98.8% with no DCORE code: `uc1_full_interim_summary.md:641-645`.

## 8 · pilot-options (trim)

- Keep the three columns and the title. Cut to about 110 words.
- Each column keeps its label (Base / Option), name, one-line description, "Shows" and "Size". Sizes:
  - "about 7,500 card accounts per group";
  - "about 2,300 per group: rules out a 3-point drop";
  - "about 1,100 per group: shows a 5-point rise".
- Column 3's description: "A random half of the 180+ accounts with a positive signal (12% of 180+) gets an in-house attempt."
- Drop the "Not testing tiers yet?" box; its point moves into the footer.
- **Footer:** "Not testing tiers yet? The tier stays a field on the card and in the segment report · points = percentage points in the share of accounts that pay".
- Notes: trim to at most 120 words, same content.

## 9 · pilot-card (merge)

- **Title:** "The card test: a random group sees the card, and we compare what each group collects" (unchanged).
- **Flow (keep):**
  - Left box: "61–180 accounts our own teams work" / "Split at random by customer, within product, tier and DPD bucket".
  - Middle, three stacked group boxes:
    - "Card group · DCORE shows the card (half of accounts, or 20%)";
    - "No-card group · worked exactly as today";
    - a **dashed blue** box: "UC1 group, if GRR chooses B · the card with UC1's lines, once reading quality is checked".
  - Right navy box, "What we compare":
    - "Card against no card · money per account in 3 months, net of discounts and waivers";
    - "UC1 group against card group · what collectors do differently".
- **Tiles (two):**
  - "7,500" / "card accounts per group: a 2-point difference in the share that pays would show";
  - "20%" / "on the card instead of half: about 3 points would still show".
- **Footer:** "Collectors decide in every group · a customer keeps their group for the whole pilot · readouts monthly from February, first full readout late April · a UC1 group changes the agreed test: GRR decides".
- **Notes (at most 120 words):** the card test as before. If GRR chooses goal B, a third group sees the card with UC1's lines, starting once the call-quality team has checked the readings, and we compare what collectors do in that group with the card group. GRR's existing dispute and hardship processes stay the same in every group.

## 10 · tier (trim)

- Keep the structure: three steps, bars, two side stats.
- Cut words to about 110:
  - shorten step texts;
  - keep "17% / 54% / 29%" and "48% / 46% / 6%" and their labels;
  - keep "11 call days" and "1.2%".
- **Footer:** "Cards 61–180 · shares from tiers set per persona (per segment, in-house is also 17% of accounts) · illustrative cut-offs · unseen months, Jan–May 2026 · call days: Aug 2026".
- Notes: trim to at most 120 words.

## 11 · next (update)

- **Title:** "To start on 4 January, we need five decisions and two pieces of data by 11 December".
- **GRR decides:**
  1. "UC1's main goal: who will pay, or context on the card, and with it a UC1 group in the card test"
  2. "The card's fields in DCORE" (drop "or UC1's collection action": the card has no suggested action)
  3. "The card test: half or 20% of accounts, the measure and the bar"
  4. "The tier: show it, test it, or leave it for later; and the cut-offs"
  5. "The DCORE load: format and monthly date; and the segment report"
- **Data we need (keep both):**
  1. "From DCORE: each account's placement (in-house or agency) and the discounts and waivers given"
  2. "Cost per call day and the agency rate card, or a proxy agreed with finance"
- **Timeline (keep, shorter):**
  - "Now – 11 Dec: agree the card, the measures and the data"
  - "By 11 Dec: 30 Nov month end scored"
  - "11 – 20 Dec: selection and a dry run of the DCORE load"
  - "4 Jan: the card goes live in DCORE"
  - "Feb – Apr: monthly readouts; first full readout late April"
- Notes: at most 120 words.

---

## Red-team decisions (final, 2026-11-29)

These decisions apply on top of the text above. The slides carry the final wording.

**Must-fix, all taken:**
1. **Reading age.**
   - Slide 2: "about 1 in 5 accounts had one at 31 July".
   - Slide 4 footer: "UC1 has read calls to 16 July so far".
2. **Slide 4 bar label:** "Call transcript", not "Call recorded". We chose this over the longer "Transcript linked to the account".
3. **Slide 4 bottom line:** "…; the persona ranks every account either way."
4. **Slide 6:**
   - Title: "What customers say matters on the call, and most of it was said before 61–180". The old "shapes" was causal.
   - The 98% tile (about what random assignment gives) and the 2-in-3 tile (it clashed with slide 4) are dropped.
   - The 94% tile (loans 71%) is added.
5. **Slide 5, what A gives:**
   - A: "UC1's lines join every card once checked".
   - B: "A UC1 group in the card test sees the lines first".
   - Slide 9 UC1 box: "Only this group's card shows UC1's lines at first".
6. **Slide 9 footer:** with a UC1 group, three groups of about 5,000, compared where a reading exists.
7. **Compliance:**
   - Slide 9: "Compliance reviews the design".
   - Slide 11 timeline: "Compliance reviews the test".

**Should-fix:**
- **Taken:**
  - Slide 3:
    - "Orders who pays only weakly".
    - "Changes Credibility for fewer than 5 in 1,000 accounts". This covers both 2.5 state changes and 4.6 level changes on loans.
    - The loan finding is added: 130 a month, 26% against 16–19%.
    - "with a positive UC1 reading".
    - Notes say "the main routes, on the calls UC1 has read so far".
  - Slide 7 tile endings: "their words are the only view"; "for most of the rest the bank sees no income".
  - Routing "alongside the dispute process".
  - "We propose the call-quality team checks the readings".
  - Decision 2 adds who sees the card and who checks UC1's readings.
  - Slide 2 footer: the hardship marker needs Compliance.
  - "Beside the data" and "positive persona signal".
  - The money caveat goes into slide 9's notes only.
- **Kept against the critique:**
  - "Where UC1 adds" stays as the label, not "What holds".
  - Slide 4's 11% / 13% tile stays, reworded "the most UC1 can reach in 90 days, even reading every transcript". It is the ceiling message GRR would otherwise have to infer.
  - "Not on record" stays.

**Own fix:** slide 3's 115 accounts now read "8.6% pay, against 2–3% in the rest of the pool". "Pay like the agency tier" compared them with one agency subgroup (C4, 5.4%) while slide 8 quotes the agency tier at 17%.

**Citations corrected:** funnel `uc1_rpc_check_summary.md:72-74`; reason × income `uc1_full_interim_summary.md:556`.

## v30 (2026-11-29, user)

- New slide 8 `uc1-allocation`: four allocation steps, each with what the persona and UC1 give and an evidence chip. The pilot slides are now 9–12.
- "GRR decides" wording removed throughout. We help GRR think the allocation through without saying so.
- Slide 4 drops the "Call transcript" bar. Its gap against "talked to us" read as Genesys losing calls. Tile 1 is now the ceiling: 26% / 31% if every conversation were recorded, linked and read.
