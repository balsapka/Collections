# D. Check of 00_synthesis.md and uc1_latest_findings_brief.md (2026-11-29)

Paths: S = `docs/context/results/uc1_card_workshop/00_synthesis.md`, B = `docs/context/results/uc1_latest_findings_brief.md`,
F = `uc1_card_workshop/FABLE_CONTEXT.md`, P = `uc1_full_run_plan.md`. Summaries are in `workplace_mirror/bundle_helpers/uc1/`:
RPC = `uc1_rpc_check_summary.md`, MAP = `uc1_source_map_summary.md`, GATES = `uc1_card_gates_summary.md`,
EDA = `uc1_card_eda_summary.md`, DET = `uc1_reach_details_summary.md`.

## 1. Fix list

### B (the deck's number source)

| Line | Problem | Fix | Source | Sev |
|---|---|---|---|---|
| 35-36, 43-44, 49-51 | Right-party contact (RPC) is shown as the ceiling ("most a conversation-based signal could reach"; "conversation ceiling 36%"). Only 29-30% of RPC days hold a conversation | Add a row "Conversation result or transcript": 90 d 26.2 / 30.6%, Mar-Aug 45.9 / 50.9% (unclear kept). Keep RPC as a reference row, not the bound. Rewrite message 1 and the "about a fifth" line against 26% (UC1 recent 7.1 = about 27% of it) | RPC:17-19, 67-74; deck v19-v20 | High |
| 53-54, 120-121 | "Store holds a call for about a third of contacted customers" is the wrong line. Same text sits in the slide-6 suggestion | Delete. Use: UC1 has read about half of card (54.5%) and 2 in 5 of loan (42.9%) customers who talked to us, Mar-Aug | RPC:79-85; logic doc 701 repeats it | High |
| 97-141 | The slide-by-slide check covers the old 10-slide deck. The deck now has 15 slides, with slides 4-6, 11 and 13-15 rebuilt (v10-v28) | Delete or mark "superseded 2026-11-26". Replace with the deck's current slide list | CLAUDE.local deck notes | High |
| 118-122 | Asks to the UC1 team ("what we need from the UC1 team") | Remove. UC1 is our team and the deck dropped these asks | CLAUDE.local, deck v10 | High |
| 5-9, 3 | Header: "for 27 Nov", "not committed". Detail list omits the newest sources | Re-date. Add RPC, MAP, DET, GATES, EDA to the detail list | n/a | Medium |
| missing | No card, gate or EDA results. Missing: G2 98%, 94% of readings predate 61+, promise = 1 instalment (~5% of due), E5 (2 of 291 pass), loans name another product 66%, 84% of readings undated | Add a short "Card findings (28 Nov)" block | GATES:b; EDA:b, e, f | Medium |
| missing | No source-map facts: UC1 intake ends 16 Jul; store runs to 29 Aug, Genesys 29 Sep, PCA from 1 Oct; ~64,600 Aug-Sep calls unread; 94,260 calls lost without contact_id; UC1 holds 1,013 cc / 936 rl calls at their month end in the 61-180 base | Add one line each in messages 1-2 | MAP:20-43, 74-78 | Medium |
| 57-58, 86-93 | No routing role. UC1 "changes neither persona nor tier" and the value list omits routing and agreement | Add: UC1 can route inside the allocation (dispute, or words differ from data). Add agreement beside the data | S:28-33 | Medium |
| 94 | "UC1 confidence" listed as a tested signal that has no signal. Confidence is never a filter or verdict | Delete "UC1 confidence" from the list | S:34, P:101 | Medium |
| 64 | "What no longer holds" breaks the framing rule | Reword to "stated ability on cards: weaker on the larger sample" | memory uc1-stakeholder-framing | Low |
| 24-28 | Axis numbers A1-A4 | Fine here. Use names in anything GRR sees | | Low |

### S (workshop synthesis)

| Line | Problem | Fix | Source | Sev |
|---|---|---|---|---|
| 187, 245-246 | "G2 passes": the next handler is new 98% of the time. But allocation is monthly by design, so a new collector at 61+ is expected. 94% / 71% of read calls predate 61-180 | Reword: "98% is by design, not a result. G2 is open until the rerun on calls made inside 61-180 with the allocated collector" | GATES:b; user rule; S:190-193 | High |
| 251-252, 137, 233 | "Cards dialer, loans owner" and "owner or dialer" gate wording. Allocation is monthly. Top-handler share 50% on cards is unexplained, not a dialer | Drop the dialer / owner framing. Say contamination follows the allocated collector. Keep the follow-up prompt g2b as the check | GATES:b; memory dcore-allocation-monthly | Medium |
| 18-19 | "Whether a different agent takes them is a hypothesis for G2" is answered | Replace with the result and its caveat (as above) | GATES:b | Medium |
| 34 | Broken sentence "**Leave out:**  (UC1's own method..." has lost the word "UC1 confidence" | "UC1 confidence (UC1's own method...)" | S:307, 321 | Medium |
| 250 | "Row 2 names the product... Row 3 needs a date" use the pre-reorder row numbers. Row 3 is now DPD bucket | Row 5 (last conversation) names the product; row 6 (reason) needs a date | S:46-55 | Medium |
| 242 | "Display rule 9" (the list is not numbered) | "The reading-age display rule (decision 9)" | S:276 | Low |
| 285 | Review position 5 "G1 and G2 run now" | Gates have run. Replace with "G1b / G2b follow-up, then G3". Positions 8-10 are missing | S:254-262 | Medium |
| 9-11 | Frame is only "value in what it tells the person". No statement of the user's 29 Nov split: (A) who pays, ranking, allocation: UC1 adds at the margin; (B) context | Add a two-line opening with A and B. Add a decision: GRR chooses the main goal for UC1 | B:57-58; user 2026-11-29 | Medium |
| 152-156 | Power bullet is hard to read: the ceiling is stated after "Money alone is out of reach". Numbers fine (26% = the 90-day conversation-or-transcript upper bound) | Reorder: ceiling first, then today's ~435 per arm | RPC:67 | Low |
| 65 | "Not visible to the bank" for Ability Unknown. Deck slide 14 now uses a different wording | Check against the deck. The user decides | CLAUDE.local v28 | Low |

### F and P

| File:line | Problem | Fix | Sev |
|---|---|---|---|
| F:146 | "UC1 stays out of allocation." Contradicts the user's routing rule | Copy S:28-33 | High |
| F:7-16, 138, 287, 345 | Status is pre-run: gates "to write", G2 a hypothesis, "G1 and G2 run now" | Update with GATES / EDA results or mark the file superseded by S "Gate and EDA results" | Medium |
| F:233 | "owner or dialer" gate wording | As S:137 | Low |
| P:30-32 | Coverage "cards 10-13%" and "sample" figures predate the export | Add pointer to B table and RPC; label as sample | Low |
| P:44-51 | Uses the old axis numbers (A1 = ability) | Add a note: new numbering A1 = deterioration, A4 = ability | Low |

Totals: 9 high-or-medium items in B, 8 in S, 2 in F; high = 6 (B 4, S 1, F 1).

## 2. Duplication

- **Card design, gates, power, timing, display rules:** S:41-180 and F:150-290 repeat each other almost word for word.
- **Review positions and the "Changes from" lists:** S:279-331 and F:281-300 repeat each other.
- **Numbers:** coverage and RPC figures sit in B (table), F:338-341 and the logic doc §26. They disagree on the "upper bound".
- **"What UC1 does not do":** B messages 3, 10-11 and S points 3-7 say the same thing in two voices.

## 3. Current position (both documents should say this)

1. **Who pays (A):** UC1 adds little beyond UC2. Best in-state AUCs are 0.55-0.66; Credibility alone is 0.70-0.79. Only the reason holds as context (cards 17% vs 11%, loans 27% vs 20%).
2. **Reach is limited by data intake:** UC1 holds a reading for 19% / 18% of accounts and a recent one for 7% / 8%. The upper bound is a conversation result or transcript: 46% / 51% Mar-Aug, 26% / 31% in 90 days. UC1 intake stops at 16 Jul; calls run to 29 Sep and the 94,260 calls without a contact_id are lost.
3. **Context (B):** the card shows UC1 stated values beside bank data, dated, with no tag and no confidence filter. UC2 allocates. UC1 can route inside the allocation (dispute, or words differ from data); GRR owns the rule.
4. **Gates:** G2 and E6 cannot be called yet because allocation is monthly by design. G1 partly passes: a promise is one instalment, ~5% of due. EDA drops and merges nothing. The follow-up run and G3 decide.
5. **Test and timing:** three arms (no card, persona, persona + UC1), subgroups fixed at load, actions primary, money secondary. Reads: April 2027 (actions), June 2027 (money), September 2027 (month-6 balance). Avoid Ramadan (about 8 Feb-9 Mar 2027).

## 4. Shortening 00_synthesis.md (331 lines → about 160)

- Cut "Changes from the critic round" and "Changes from the Fable review" (S:305-331, 27 lines). They are history.
- Fold "Review positions" (S:279-287) into "Decisions for the user" as one column.
- Fold "What the workshop agreed" (14-39) into 8 lines. Points 3, 4 and 7 are repeated by Pilot and Agreement sections.
- Cut the EDA plan table (110-127, keep the counting rule). Move the full rules to paper 3.
- Shrink "Gate and EDA results" (181-262, 80 lines) to a 20-line table of verdict + key number per gate. The detail lives in GATES and EDA.
- Shrink Pilot design (129-180): keep the gate table and the 6 design rules. Move power, gaming and logging to paper 2 / 5.
- Move "Data needs" (289-303) to a list in the plan P.
- Keep: the card table, display rules, agreement matrices, decisions 1-10, the null-result paragraph.
