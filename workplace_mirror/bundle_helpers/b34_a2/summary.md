**What this bundle does.** Brings A2 reachability back to the figures in the GRR persona deck (cards 61–180 Reachable 21.0%, loans 26.2% at 2026-08-31), with two fixes. **Apply on top of bundles 25–33, their cleanups and the persona e2e master.**

- **Why.** `col_mst_result` has one row per result code and business unit. `stg_dcore_mst_result` kept one row per code by latest `dtupdtimestamp` only. Code 323 RINGING NO RESPONSE is UNS for ENBD and SUC for EI (EI updated 2026-11-02). After the staging rebuild, EI's SUC won. A2 counts any outbound SUC call as a contact, so unanswered ringing calls made customers reachable: 57% of Reachable accounts, cc 40% / rl 50% instead of 21% / 26%. The reach-jump check reproduced the deck exactly once failed calls are not counted as contacts.
- **Fix 1, staging** (`nodes/staging/dcore/stg_dcore_mst_result.py`): still one row per `szresultcode`. It now takes the latest `edp_load_date`, then the business unit in order ENBD, EI, KSA, EGYPT (others last), then the latest `dtupdtimestamp`. Codes with no ENBD row keep their EI / KSA / EGYPT row, so no category goes missing. The file is replaced whole: the old `dedup_latest` call goes, and `utils/dedup.py` is untouched.
- **Fix 2, A2 guard** (`crx_persona/a2_locatability/signals.py`): a failed-call result (`_dcore_codes.FAILED_CALL`) is never a contact, whatever its category. This keeps A2 safe from future reference changes.
- **Who else is affected.** `dcore_prm_followup_outcomes` takes `result_category` from the reference. Readers downstream: `int_dcore_contact` (SUC / UNS / PTP counts), the location feature, and A1–A3 through the follow-up. A1 and A3 read result names only, so they should not move. The check shows it.
- **Temporary check:** `crx_persona/b34_check.py`, `catalog_tmp_b34_check.yml` (2 entries) and 4 registry lines. The snapshot copies all four axes' states before the rerun. The compare prints:
  - the codes whose category changed and their events;
  - per month: rows and changed states, plus the Reachable share old / new / expected;
  - the 08-31 crosstabs.

Tested in the mirror:
- Staging spec `checks/dcore_mst_result_spec.py` (6/6): ENBD beats a later EI update, the no-ENBD fallback order, latest snapshot first, one row per code.
- A2 spec `checks/a2_engine_spec.py` (37/37), including a new case: ringing calls tagged SUC stay failed. It fails without the guard.
- Check module run on toy data.
- Smoke at baseline plus the two temp entries.
- black, ruff and pylint clean on the touched files.
