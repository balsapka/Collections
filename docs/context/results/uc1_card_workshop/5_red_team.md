# Red team: the collector card and the card test

Marks: **[E]** = evidence from the repo files; **[J]** = my judgement.

## The case against

The plan needs a long chain: a collector talks to the customer, reads the card, finds something new, has room to
act, acts differently, and the customer pays more, net of concessions. Every link leaks.

- Observed data: UC1 adds little beyond the persona (in-state AUC 0.55-0.66 vs Credibility 0.70-0.79) [E].
  "Value through changed actions" is untested.
- The planned test cannot isolate it. It tests the whole card (persona + tier + UC1). It covers only "accounts our
  own teams work", and the same collectors work both arms (pilot deck, card test slide) [E].
- Rough chain [J]: 40% of accounts talked to in 3 months × half see something new × a third have room and change
  the action × 10 points more payment ≈ **0.6 points**. The test can see about 2 points on all card accounts, and
  10 points on the 530 per group with a recent reading [E].
- Likely result: a null that cannot tell "UC1 is useless" from "nobody read it" or "nobody could act".

## Risks: likelihood · cheap detection · design change

1. **No room to act (scripts, limits, Islamic rules).** Likely high [J]. Scripts already steer calls: the UC1 team
   says capacity and intent move between calls partly because of what agents were told to ask (KB §5) [E].
   Islamic loans have fewer levers [J]. *Detect:* one month of DCORE actions;
   within product × bucket, how often does a collector pick a non-default action (plan, settlement, waiver,
   deferral, escalation), and how much does the concession % vary? *Change:* if choice is rare, test the card where
   choices exist: the strategy team and routing, not the call.

2. **Collectors don't read the card.** Likely high [J]. *Detect:* DCORE view logs if
   they exist; else a weekly 5-question check on 10 random accounts. *Change:* put the 3-4 UC1 points in the account
   header collectors already use, not a separate tab.

3. **Nothing new: the same collector heard it, and it is in the remarks.** Likely high in-house [J]. UC1 reads the
   collectors' own DCORE remarks [E]. For intent, remark-only readings rank as well as transcripts (the difference
   is reversed) [E]. *Detect:* Genesys metadata has `agent_id`
   (~183 agents) [E]: share of next contacts made by a different agent from the last read call; plus 50 accounts,
   card vs the last 3 remarks. *Change:* pre-specify handovers (new agent, bucket move, recall from agency) as the
   key subgroup.

4. **Agencies lack access.** Certain under the current design [E]. Yet the people who did not hear the call are
   mostly at agencies. In the illustrative tier, 54% of card accounts sit in agency and 29% in the non-workable
   pool [E]. *Change:* add an agency arm: card fields in the placement file for a random half of placed accounts.

5. **Contamination.** Likely medium-high [J]. Collectors learn "lost job → offer plan" and apply it to no-card
   accounts. The deck already calls the result a lower bound [E]. *Detect:* compare the no-card arm with the same
   segments in the months before the pilot. *Change:* randomise by team or queue if there are 20 or more; else keep
   customer randomisation and report a lower bound.

6. **Too small to detect.** Likely high (see the chain) [J]. The 2-point figure is for the share that pays. The
   primary measure is money, which is skewed and noisier [J]. *Change:* make the primary outcome the **action**
   (plan offered, concession given, routing, callback set). Keep
   money as secondary and as a guardrail. Adjust for persona states to cut variance: Credibility ranks payers well
   [E].

7. **Over-trust or gaming of LLM output.** Likely medium [J]. UC1 confidence is almost never HIGH [E], but
   "Intent: pay in full" on a screen reads as fact. Collectors can write remarks to shape the card. *Detect:* intent wording per remark by arm, before vs after the start; monthly QA of 50 cards against
   transcripts. *Change:* show the call date and source on every value; stop and review if remark wording drifts in
   the card arm.

8. **Noisy stated-vs-data clashes.** Likely high [E]. The UC1 team checked "lost employment" against salary: Agree
   290, Disagree 496, Abstain 439. 21-38% of verdicts change on re-reading. One check reads our own
   Ability (KB §7) [E]. "Says able, data Low" paid more on loans (+9.0 points [2.0, 16.9], n 165), less clearly on
   cards (+3.0 [-0.6, 6.3]). "Says unable, data able" showed nothing [E]. *Detect:* how often the flag flips between two month ends while the persona state stays
   the same. *Change:* no computed "Agree / Clash" label. Show both values side by side and let the collector
   judge. Mark a difference only when the statement repeats across 2+ calls and Ability is not Unknown.

9. **Hawthorne and novelty.** Likely medium [J]. The no-card arm sees an empty card, so collectors know the arm.
   *Detect:* effect by month; a fading effect is novelty. *Change:* give the control arm a card too (see 10).

10. **The persona drives the effect, not UC1.** Likely high [J]. The persona and tier are new to collectors too.
    Any gain gets credited to "the card". *Change:* three arms: no card · persona-only card · persona + UC1 card.
    Or, among accounts with a reading, randomise only the UC1 rows.

11. **Higher cure, lower net money.** Likely medium [J]. "Lost employment" or "Request: settlement" invites
    concessions. A settlement books cash inside 3 months and forgives the rest outside the window. *Change:* define
    net = cash collected − value forgiven; add balance left at month 6. Track concession rate and average
    concession % by arm as guardrails, plus complaints (fair treatment).

12. **Seasonality, strategy and version changes.** The random control removes most of it [J]. Left: Ramadan falls inside the Feb-Apr readouts [J]; a GRR campaign can change discretion mid-test [J]; tier
    shares moved after one persona rerun [E]; UC1 already has two output formats [E]. *Change:* freeze card logic
    and the UC1 version for the pilot; log strategy changes; read out by month.

13. **Customer-level UC1 on product-level accounts.** Likely medium [E]. UC1 is per customer; 18% of card accounts
    have another product overdue [E]. "Pays on the 25th" may be about the loan. *Change:* show which product the call was about. The call's agreement gives the
    product for 61-83% of multi-product calls [E]; else show "not known".

## What would have to be true

Collectors have real choices, read the card, find something new in it, and change actions in a way that raises
net money. And the test separates UC1 from the persona.

## Check these three first

1. **Discretion exists.** Cheapest check: one DCORE query. Within product × bucket, find the share of accounts with
   a collector-chosen action and the spread of concession %. Under about 20% → move the test to routing and the
   strategy team.
2. **The card is new to whoever reads it.** Cheapest check: one Genesys metadata query (is the next contact by a
   different `agent_id`?) plus a 50-account comparison of card vs remarks. Mostly the same agent and already in
   the remarks → focus on handovers and agencies.
3. **The card changes decisions.** Cheapest check: a two-week vignette. 10-15 collectors, 40 past accounts, shown
   with and without the UC1 rows; record the planned action. Under 10% of actions change → the money test will be
   null. Changes mostly toward concessions → set up the guardrails first.
