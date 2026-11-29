# Conduct and governance view of the collector card

Role: retail credit risk and conduct, GCC. Tags: **[E]** = repo files. **[R]** = regulation or standard found on the web (some via secondary summaries; check the text before quoting it). **[J]** = my judgement.

## Bottom line
- Most fields are safe if the card shows **who said what, and when**, never a verdict on the customer. Verdict-shaped fields ("Low credibility", "refuses", "says X but data shows Y", "inconsistent", "suspected fraud") get renamed or stay off.
- Hardship reasons are the most useful field and the most dangerous one. Show a neutral marker that points to GRR's hardship path, never health detail.
- Agencies get a smaller card. UC1 fields need validation and a model-inventory entry before anyone sees them.

## Rules and facts that apply
- CBUAE Consumer Protection Standards 5.2.5: data may go to an authorised collection agent. Agencies are held to the bank's standards. Collection communications are kept at least 5 years after settlement or write-off **[R, secondary]**.
- SAMA collection rules: reschedule when the customer's circumstances change (within 30 days of documents). The bank stays responsible for outsourced collectors **[R]**.
- AAOIFI Shari'ah Standard 3: late-payment charges go to charity, not income. They target solvent debtors who delay, not those unable to pay **[R]**.
- CBUAE AI guidance note (Feb 2026): AI inventory, fairness, explainability, human oversight scaled to risk, and the customer can ask for wrong data to be corrected **[R, secondary]**.
- UC1: no ground truth, and the validation plan has not run. 17 of 20 early extractions had failures (agent speech taken as the customer's, inference instead of extraction). Model Risk has not been consulted **[E, uc1_data_kb §10]**. Confidence shows how clearly one level wins, not accuracy **[E, export doc]**. UC1's Agree/Disagree check mostly abstains and partly reads our own Ability axis **[E, kb §7]**. "Says unable while data says able" showed nothing **[E, brief]**.

## Red / amber / green per field
G = show as is. A = show with the wording rule. R = keep off.

| Field | In-house | Agency | Rule / reason |
|---|---|---|---|
| Account ID, DPD bucket, Deterioration, Last call date | G | G | Facts. |
| CIF ID | G | A | The agency needs only the placed account. |
| Islamic contract type (new) | G | G | Tells the collector which treatments apply [J]. |
| Locatability | G | A | Agency: reachable yes/no only. "Abroad" invites pressure on family or travel threats [J]. |
| Credibility | A | R | "Low" reads as "dishonest" and includes customers never asked (No promise = 0 points [E]). Rename to "Promise record: Kept / Partly kept / Not kept or none". |
| Ability | A | R | Rename to "Income seen by the bank". Unknown = "Not visible to the bank", not hidden money. |
| Stated ability | A | R | "Customer said: can pay part (call 12 Jul)". 43% of capacity detections are low confidence [E]. |
| Delinquency reason | A | R | As said, with date. Job loss or reduced income also sets the hardship marker. |
| Medical, bereavement, safety (UC1 draft schema [E]) | R (detail) | R | Marker only. |
| Hardship marker (new) | G | G | "Hardship mentioned (date). See [GRR procedure]". |
| Stated intent | A | R | Show `no_payment` as "Did not offer to pay", never "refuses". Intent shifts with what the agent asked [E, kb §5]. |
| Payment period | G | G | "Pays around salary" / weeks / months. |
| Offer: customer's amount, date, plan | A | R | "Mentioned on the call, not a promise". Text is unchecked, with redaction tokens [E]. Only a DCORE PTP is a promise. |
| Offer made by the bank (DCORE) | G | G | A fact. A model-suggested offer is R (it prescribes). |
| Ask (request type) | G | A | "Asked about: reschedule / settlement / waiver / deferral / escalation". Agency: "Asked for an arrangement". Escalation = complaint route. |
| Dispute | G (type) | G (Yes only) | Everyone sees it, so no one presses on a contested amount. "Scam victim" stays in-house. |
| Situation (composite) | A | R | Fixed labels from reason + stated ability. Never free LLM text. |
| Stated vs data: ability | A | R | Two lines side by side, no match/clash verdict. |
| Stated vs data: intent vs promise record | R | R | Reads as "says one thing, does another", i.e. lying. The promise record is already shown. |
| Consistency over calls | A | R | "Changed since previous call (date)" with both values. Never "Inconsistent". |
| UC1 confidence (High/Medium/Low) | R | R | Not accuracy. Show source + date instead (call / agent note). |
| Fraudulent customer | R | R | UC1's unvalidated suspicion, 0 detections. |
| Transcript text, notes, quotes | R | R | Personal content. `notes` is "not for use" [E]. |
| Tier | G | none | Internal allocation. |

## Vulnerability as a positive duty
- One neutral marker: "Hardship mentioned (call date)". Triggers: job loss and reduced income now, plus medical, bereavement and end-of-service once UC1 adds those levels [E, draft schema].
- The marker names GRR's procedure (e.g. "Hardship review") but picks no treatment. The card still describes, and the duty is met: GRR defines the paths, every collector, including the next one, knows [J].
- Pilot check: compare marked accounts across the two groups (complaints, hardship reviews opened, contacts per week). More pressure on hardship accounts is a conduct failure, even if collections rise [J].

## Islamic products: what the card must not imply
- Late charges are not money owed to the bank. If shown, label them "charity charge" [R SS3].
- On Murabaha or Tawarruq, "restructure" must not read as "more time for more profit": the debt cannot grow for time [R/J]. Write "asked to reschedule".
- Settlement: "asked about early settlement". Any rebate is GRR's and the Shari'ah board's call.
- Ijarah: never imply that repossessing the asset can be used as a lever [J].
- A real inability matters under SS3 too, so the reason field must never become a pressure tool [R/J].

## Governance
- **Field approval:** GRR owns the fields. Compliance, the Shari'ah board (Islamic labels), Data Protection and Model Risk sign off. One versioned field dictionary; every change re-approved [J].
- **Model risk:** list UC1 in the AI/model inventory. Before go-live, each UC1 field shown passes a human-labelled check (e.g. 200 calls per field, Arabic and English, both products), with ≥ 90% precision for sensitive levels (job loss, no payment, dispute) [J]. Check level shares for drift every month.
- **Correction route:** a DCORE remark code "UC1 reading wrong". If the customer says "I never said that", remove the reading [R AI note, J].
- **Audit trail:** keep each monthly card exactly as loaded (version, values, pilot group), with the collection records for ≥ 5 years after settlement [R, secondary]. Log views if DCORE can.
- **Customer vs product:** UC1 is per customer, the card per account [E]. Label UC1 rows "From calls with the customer (any product)". Show the disputed product where known, else "product not known".
- **Retention:** card tables hold labels only, never transcript text or health detail. Data stays onshore [R, secondary; J].

## Design rules
1. Say who said it and when: "Customer said … (call 12 Jul)" or "Agent note …".
2. No verdict words: refuses, lying, inconsistent, low credibility, suspected fraud, mismatch.
3. Stated beside observed, with no agreement flag.
4. Hardship is a door, not a lever: a marker plus GRR's procedure name.
5. Mentioned is not promised.
6. Agencies get the minimum card.
7. Shari'ah board approves the wording on Islamic accounts.
8. No UC1 field without validation, an inventory entry and a correction route.
9. Freeze and keep what was shown.
10. The pilot also measures conduct (complaints, hardship reviews, contact intensity).

Sources: [CBUAE CPS summary](https://lylawyers.com/debt-collection-regulations-in-the-uae/) · [SAMA rules](https://www.sama.gov.sa/en-US/LawsRegulations/ConsumerProtectionRules/Debt%20Collection%20Regulations%20and%20Procedures%20for%20Individual%20Customers.pdf) · [AAOIFI SS3](https://cis.aaoifi.com/ar/standards/ss-3-procrastinating-debtor/) · [CBUAE AI note summary](https://www.pinsentmasons.com/out-law/news/uae-central-bank-responsible-ai-guidance-financial-sector)
