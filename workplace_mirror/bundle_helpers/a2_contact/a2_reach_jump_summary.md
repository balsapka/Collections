# A2 reach jump: summary

Round 1 (`a2_reach_jump_snippet`, snippet 2026-12-01a) is back for cc_60_180 and rl_60_180
(`a2_reach_jump_<model_id>.md` / `.json`). Round 2 (`a2_reach_jump_ref_snippet`: result-code reference, events
by category, reachability under corrected rules) is
back for both and **confirms the cause**.

## Correction to the earlier reading

I said the jump was CC-only because rl_60_180 07-31 was 1,064 in both the 11-26 and 11-27 runs. That was
timing: the RL e2e rerun
finished after 11-27. The current RL output also doubled (07-31: 1,965, 52.7%, against 1,064, 28.5%). **Both
products moved, each when its own
e2e rerun finished.**

## Round 1 answers (current output, PROD)

| Q | cc_60_180 | rl_60_180 |
|---|---|---|
| Q1 older copy | none. `crx_<p>_a2_dcore_signals` is the reachability step of the same run, not an old copy (it equals the persisted state). `mode: overwrite`: no copy survives | same |
| Q2 Reachable per month end (now / 11-26 run) | 03-31 44.3%; 04-30 43.3% / 26.4%; 05-31 44.9% / 26.5%; 06-30 43.0% / 25.1%; 07-31 40.9% / 22.0%; 08-31 40.2%; 09-30 40.6%; 10-31 40.1% | 03-31 53.0%; 04-30 48.6% / 29.8%; 05-31 48.5% / 30.5%; 06-30 49.9% / 28.5%; 07-31 52.7% / 28.5%; 08-31 50.0%; 09-30 50.5%; 10-31 52.5% |
| Q3 data arrival | **ruled out.** 0 accounts with a contact row in the window loaded after 11-15; the state on rows loaded by 11-15 is identical to the full one (7,746 Reachable); every contact row loads 0-1 days after its event; source ends 11-25 | same (1,993 Reachable, 0 late) |
| Q4 deciding contact | **RINGING NO RESPONSE (outbound) decides 57.5% of Reachable accounts**; then E MAIL RECEIVED 6.0%, CUSTOMER MADE PAYMENT 5.5%, ACCOUNT PAID 5.2%, SETTLEMENT 3.9%, DOCUMENT AVAILABLE 3.7%; conversations (REFUSED TO PAY, REFUSE TO PAY, CUSTOMER WANTS SETTLEMENT) about 5.4% | same shape: RINGING NO RESPONSE 57.2% |
| Q5 data side | 19,276 accounts have one agreement, 1 has two: the map is not the cause | all 3,985 have one |
| Q5 code | no behaviour change on the A2 path since 11-15 (README point 4) | same |

## Round 2 answer (PROD, both models)

**Cause: the result category of RINGING NO RESPONSE changed from UNS to SUC when the DCORE staging was
rebuilt, and A2 counts any outbound
call with category SUC as a contact.**

- `col_mst_result` holds one row per result code and business unit (619 rows, 308 codes; 222 codes have
  several rows, 45 several
  categories). Code 323 RINGING NO RESPONSE: **ENBD = UNS (updated 2025-11-04)**, **EI = SUC (updated
  2026-11-02)**.
- `stg_dcore_mst_result` keeps one row per code by latest `dtupdtimestamp` and ignores the business unit. It
  kept the EI row (SUC). The ENBD row
  lost because EI was updated later. The reference table has no history, so every event since 2026-03 is
  recoded at once.
- In the events the name is SUC in every month from 2026-03 to 2026-11 (about 20-30k outbound rows a month,
  cc_60_180), never UNS. The
  failed-call names are otherwise UNS or INT. DOCUMENT AVAILABLE is SUC in all four business units.
- **VF (a failed-call name is never a contact) reproduces the deck.** cc_60_180 at 08-31: Reachable 21.0% /
  Unknown 11.5% / Non-Reachable 67.6%
  (deck 21.0 / 11.4 / 67.6). rl_60_180: Reachable 26.2% (deck 26.2%). At 07-31 VF gives cc 22.0%, the
  2026-11-26 run's 22.0%. V0 ties out to the
  persisted output with 0 mismatches in every month, both models.

| model, 08-31 | V0 today (R / U / NR) | VF | VS (SUC only through the right-party list) |
|---|---|---|---|
| cc_60_180 | 40.2 / 8.4 / 51.5 | **21.0 / 11.5 / 67.6** | 19.7 / 12.7 / 67.6 |
| rl_60_180 | 50.0 / 11.3 / 38.6 | **26.2 / 16.3 / 57.5** | 26.2 / 16.3 / 57.5 |

VF by month, cc_60_180: 03-31 27.9%, 04-30 26.4%, 05-31 26.5%, 06-30 25.1%, 07-31 22.0%, 08-31 21.0%, 09-30
21.2%, 10-31 21.2%. rl_60_180:
32.9%, 29.8%, 30.5%, 28.5%, 28.5%, 26.2%, 27.9%, 28.4%. At 08-31 cc: 3,110 of the 7,746 V0-Reachable become
Non-Reachable and 593 Unknown
(4,043 stay Reachable); rl: 752 and 198 (1,043 stay).

## Which share to show GRR

**Show the VF numbers (cc 21.0%, rl 26.2% at 08-31), not the current 40.1% / 50.0%.** The current number
counts "ringing, no response" as a
confirmed contact. The deck's numbers were right on this point. Caveat: VF still counts DOCUMENT AVAILABLE
(outbound, SUC in all business
units, 3.7% of Reachable at 08-31) as a contact; VS drops it (19.7%). That is a definition question for GRR,
not a data fault.

## Defect and decisions (R19: reported, not fixed; the fix is yours)

1. `stg_dcore_mst_result` dedups by `szresultcode` only. With rows per business unit the winner is whichever
   business unit was updated last, and
   it changes between rebuilds. Here EI (SUC) displaced ENBD (UNS). Other kept rows differ from ENBD too (e.g.
   code 158 LEFT_MSG: ENBD INT, kept
   EI UNS; 164, 165 the same), but only RINGING NO RESPONSE crosses into SUC. Whether ENBD is the right
   business unit for these accounts is to be
   confirmed with DCORE.
2. A2 rule: an outbound call with category SUC is a contact whatever the name (`signals._dcore_days`). A
   ringing result in SUC then overrides
   gone-dark. Options (your call): fix the reference dedup (ENBD only), and/or make A2 ignore SUC for
   failed-call names (VF).
3. After either change, A2 must be rerun (CC and RL; A3 reads the same events and the same category, so check
   it too), and the UC1 / GRR
   workbook numbers built on the doubled A2 (e.g. `a2_contact_basis`, `uc1_latest`, the GRR combination
   workbook) are to be redone.

## Earlier correction

I said the jump was CC-only because rl_60_180 07-31 was 1,064 in both the 11-26 and 11-27 runs. That was
timing: the RL e2e rerun finished
after 11-27. Both products moved, each when its own e2e rerun finished.

## Round 1 answers (current output, PROD)


| Q | cc_60_180 | rl_60_180 |
|---|---|---|
| Q1 older copy | none. `crx_<p>_a2_dcore_signals` is the reachability step of the same run, not an old copy (it equals the persisted state). `mode: overwrite`: no copy survives | same |
| Q2 Reachable per month end (now / 11-26 run) | 03-31 44.3%; 04-30 43.3% / 26.4%; 05-31 44.9% / 26.5%; 06-30 43.0% / 25.1%; 07-31 40.9% / 22.0%; 08-31 40.2%; 09-30 40.6%; 10-31 40.1% | 03-31 53.0%; 04-30 48.6% / 29.8%; 05-31 48.5% / 30.5%; 06-30 49.9% / 28.5%; 07-31 52.7% / 28.5%; 08-31 50.0%; 09-30 50.5%; 10-31 52.5% |
| Q3 data arrival | **ruled out.** 0 accounts with a contact row in the window loaded after 11-15; the state on rows loaded by 11-15 is identical to the full one (7,746 Reachable); every contact row loads 0-1 days after its event; source ends 11-25 | same (1,993 Reachable, 0 late) |
| Q4 deciding contact | **RINGING NO RESPONSE (outbound) decides 57.5% of Reachable accounts**; then E MAIL RECEIVED 6.0%, CUSTOMER MADE PAYMENT 5.5%, ACCOUNT PAID 5.2%, SETTLEMENT 3.9%, DOCUMENT AVAILABLE 3.7%; conversations (REFUSED TO PAY, REFUSE TO PAY, CUSTOMER WANTS SETTLEMENT) about 5.4% | same shape: RINGING NO RESPONSE 57.2% |
| Q5 data side | 19,276 accounts have one agreement, 1 has two: the map is not the cause | all 3,985 have one |
| Q5 code | no behaviour change on the A2 path since 11-15 (README point 4) | same |
