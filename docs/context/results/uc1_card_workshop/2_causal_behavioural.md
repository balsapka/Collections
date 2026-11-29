# Paper 2: causal and behavioural view

Tags: **[E]** our files · **[L]** published work · **[J]** my judgement.

## 1. Low predictive power is not low decision value

- A card row earns its place if the **best action differs by its value**. That is a treatment-effect question. AUC answers another one: who pays under today's actions. [J]
- Our tests saw outcomes after the collector who heard the call had already reacted. They cannot show what a different action would have done. [E]
- A strong predictor can have little decision value: High Credibility customers pay anyway. A weak predictor can matter a lot: of two customers with the same odds, one pays after a plan, the other after a firm ask. Averaged, the signal shows nothing. [J]
- In a large card debt-relief experiment, write-downs improved outcomes; immediate payment cuts did not. The type of concession matters. [L]

Hypotheses, all [J]:

| Signal value | Action that may work better | Measure |
|---|---|---|
| Lost / reduced employment | Longer plan, small first instalment (vs push for full) | 90-day net cash, kept instalments, complaints |
| Has employment, increased obligations | Firm ask, short date | Promise kept, cure |
| Payment period = salary cycle | Promise date on salary day + reminder | First promise kept |
| Intent = with delay / partial | Accept a small dated part payment now | Payment within 14 days |
| Request restructure / settlement | Next collector raises it first | Uptake, discount given, net cash |
| Dispute (system problem, scammed) | Route to dispute first, pause pressure | Time to resolve, later payment |

There are also "sleeping dogs": pushing lost-job customers harder may make them go dark or complain. [J]

## 2. How the card changes collectors

Evidence:
- A bail tool's lenient recommendation below a cut-off raised lenient decisions by 50%. Labels move choices directly. [L]
- Shown risk scores pull people's own estimates toward them. Most judges who overrode a bail algorithm did worse than it; about 1 in 10 did better. [L]
- Doctors override 46-96% of drug alerts. [L]
- UC1 misread 8 of 20 sampled promise cases (past payments, the agent's words, impossible dates). [E]

Risks and fixes [J]:
- **Anchoring on the stated amount.** "AED 500" becomes the target even when the customer can pay more. Write "Customer named AED 500 by 15 Aug (call 12 Jul)", never "Expected" or "Agreed".
- **Labelling.** "Credibility: Low" invites a harsher tone and fewer plan offers; payment falls and seems to prove the label. On the collector card, describe behaviour: "Promises kept: 1 of 4".
- **Confirmation bias.** "Lost employment" can end probing, or make hardship too easy to claim. Show date and source (call or remark).
- **Over-trust.** Machine output looks certain. Use the customer's voice ("Customer said …"). No confidence field (almost never HIGH [E]).
- **Alert fatigue.** 15 rows already. No flags that fire often; fixed order; blank = "Not said".
- **Self-fulfilling segments.** Segments shown as weak get less effort, pay less, and next year's back-test looks like proof. Only a lasting random holdout breaks this.

Leave out: fraud suspicion (0 detections, heavy harm if wrong), UC1's Agree / Disagree check (mostly abstains; reads as a verdict on honesty), and any "verify" or "inconsistent" flag (verify flag showed no signal [E]).

## 3. Stated vs observed

When the sources agree, the collector would likely act the same way without the card. When they disagree, the default action is unclear, so information can move it most. Show both values side by side, never a "mismatch" flag that implies lying. [J]

| Stated ability | Data Ability | Plausible meaning | Hypothesis to test |
|---|---|---|---|
| Able | High / Moderate | Consistent | Little new |
| Able | Low | Money we can't see (salary elsewhere, family) or over-promising. Loans paid +9 pp, n 165 [E] | A nearer date or larger first payment |
| Unable | High / Moderate | Other debts, cash already committed, or won't pay. No payment signal yet [E] | Plan vs firm ask; highest fairness risk if our data is stale |
| Unable | Low | Real hardship likely | Plan / deferral beats pushing |
| Any | Unknown | The only view of ability; did not rank payers (AUC 0.51-0.53) [E] | Steers offer type together with reason |

| Stated intent | Credibility | Plausible meaning | Hypothesis to test |
|---|---|---|---|
| Pay | High | Will pay anyway | Lighter touch saves effort |
| Pay | Low | Classic broken promises | Short date, small first payment, reminder (remark intent is a watch item, AUC 0.61 [E]) |
| No payment | High | Something changed | Ask why; hardship route |
| No payment | Low | Escalation candidate | Check for a dispute first |

Test first [J]: says unable + data able; intends to pay + Low credibility; says able + data Low (loans).

## 4. Pilot: measuring the value of the information

**Arms [J].** Three: no card (today's DCORE), persona only, persona + UC1 block. The planned two-arm test shows whether the card pays, not whether UC1 adds anything. A full 2×2 adds a "UC1 only" card nobody would ship.

**Unit.** Randomise by **CIF**, not account: UC1 is per customer, and 18% of card accounts have another product overdue [E]. Stratify by segment, tier and DPD bucket. One collector works both arms and may carry what cards teach them to control accounts, pulling the effect toward zero. Randomising collectors needs many of them; teams give too few groups. So cluster errors by collector and log each collector's card share. With 30+ collectors, randomise their card share (30% vs 70%) to measure the spillover. [J]

**Where it should matter most.** Pre-specify accounts whose current collector did not take the last call (reassigned, agency, new month). [J]

**Mechanism before money.** If actions don't change, money can't. Log per contact: card opened (user, time), offer type (PTP, plan, settlement, waiver, restructure, escalation, dispute route), promise amount and date, discount, channel, attempts, complaints. Tests: lost-job customers get plans more often with UC1; salary-cycle promises land nearer salary day; disputes route faster; promise amounts bunch on the stated amount (anchoring).

**Outcomes.** Primary: net cash (paid minus discounts and waivers) per CIF over 90 days, on everyone randomised. Don't analyse only contacted accounts: the card may change who gets called. Guardrails: complaints, hardship cases, total discounts.

**Power (rough) [J].** n per arm ≈ 16·p(1−p)/d². At a 20% payment rate, a 2-point change needs ~6,400 per arm, a 1-point change ~25,600. Cards 61-180 are ~18,400 accounts a month [E]: three arms detect about 2-3 points per cohort; loans (~3,700) only large effects. Money is skewed: a 5% lift with CV 4 needs ~100,000 per arm. So cap extreme values, adjust for past payments and persona, run 3+ monthly cohorts, and read payment rate and mechanism first. Only worked accounts are treated: if a third are worked, the measured effect is a third of the real one.

**Pre-register** hypotheses, outcome, window, subgroups (reason, the three cells, reassigned), analysis, guardrails. Freeze the wording. Run 3+ months so novelty and learning both show.

**What a null means.**
- Actions moved, money didn't: the information changes choices, but they don't pay, or the gain is too small to see.
- Actions didn't move: collectors ignored the card. A design or adoption problem, not proof UC1 is useless.
- A flat average can hide opposite effects (plans help lost-job customers; an anchored amount costs money).
- A wide interval is not zero. It says nothing about GRR using UC1 in strategy (routing, programme sizing).

Sources: Dobbie & Song, AER 2020; Albright, Kentucky bail recommendations; NBER w31747; COMPAS anchoring (ACM Queue 3363293); Poly et al. 2020, JMIR Med Inform. Repo: `uc1_stated_block.md` §20-§25, `uc1_latest_findings_brief.md`.
