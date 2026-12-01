# B34 compare summary: persona states before and after the DCORE result-code fix

Run: 2026-12-01, `crx_cc_b34_compare` and `crx_rl_b34_compare` for each `model_id`
(`cc_60_180`, `cc_180_plus`, `rl_60_180`, `rl_180_plus`). Check code: `crx_persona/b34_check.py`.

## 1. The fix and the other axes behaved as intended

- **Reference:** the rebuilt `dcore_stg_mst_result` has 308 rows and 308 codes (equal) in all four runs.
  78 codes have no ENBD row.
- **Changed codes:** the same 20 codes change category in every run. The effect is concentrated in
  four codes:
  - 323 Ringing No Response, SUC -> UNS.
  - 164 UNCONTACTABLE, UNS -> INT.
  - 158 LEFT_MSG, UNS -> INT.
  - 165 WRONG NUMBER, UNS -> INT.
- **Rows:** old, new and both row counts are identical in every month for every model, so the rebuild
  changed no row counts.
- **Other axes:** A1, A3 and det changed in no rows in any month. At 2026-08-31 the other-axes check
  shows no changes, and location_state shows no changes either.
- **A2:** all the movement is in reachability (reachable -> non_reachable or unknown).

Outbound / all events since 2026-03-01 for the four main codes:

| Code | cc_60_180 | cc_180_plus | rl_60_180 | rl_180_plus |
|---|---|---|---|---|
| 323 Ringing No Response | 225,669 / 228,557 | 259,353 / 266,567 | 53,147 / 53,712 | 45,957 / 46,852 |
| 164 UNCONTACTABLE | 177,558 / 182,067 | 193,642 / 216,319 | 50,939 / 51,781 | 42,482 / 48,033 |
| 158 LEFT_MSG | 38,742 / 45,399 | 35,049 / 41,222 | 11,049 / 13,755 | 7,789 / 10,183 |
| 165 WRONG NUMBER | 12,949 / 13,205 | 34,750 / 36,605 | 1,890 / 1,926 | 7,467 / 8,058 |

## 2. Reachable % at 2026-08-31 (old -> new, against the GRR deck)

| Model | Old | New | Deck | A2 rows changed |
|---|---|---|---|---|
| cc_60_180 | 40.2 | 20.2 | 21.0 | 3,830 / 38,506 (9.9%) |
| cc_180_plus | 17.1 | 3.8 | 3.7 | 43,401 / 634,881 (6.8%) |
| rl_60_180 | 50.0 | 25.5 | 26.2 | 967 / 3,985 (24.3%) |
| rl_180_plus | 18.7 | 4.9 | 4.8 | 7,636 / 55,371 (13.8%) |

- The 180+ models match the deck within 0.1 points at 2026-08-31.
- For the 60-180 models, the new figure is 0.5-1.0 points below the deck from 2026-05 to 2026-10.
  March and April are above the deck:

| Month | cc_60_180 new / deck | rl_60_180 new / deck |
|---|---|---|
| 2026-03 | 30.2 / 27.9 (+2.3) | 38.5 / 32.9 (+5.6) |
| 2026-04 | 27.9 / 26.4 (+1.5) | 32.2 / 29.8 (+2.4) |
| 2026-05 | 25.8 / 26.5 (-0.7) | 29.9 / 30.5 (-0.6) |
| 2026-06 | 24.4 / 25.1 (-0.7) | 27.9 / 28.5 (-0.6) |
| 2026-07 | 21.4 / 22.0 (-0.6) | 28.0 / 28.5 (-0.5) |
| 2026-08 | 20.2 / 21.0 (-0.8) | 25.5 / 26.2 (-0.7) |
| 2026-09 | 20.5 / 21.2 (-0.7) | 27.2 / 27.9 (-0.7) |
| 2026-10 | 20.3 / 21.2 (-0.9) | 27.4 / 28.4 (-1.0) |

Reachability crosstab at 2026-08-31 (old | new, rows):

| old \| new | cc_60_180 | cc_180_plus | rl_60_180 | rl_180_plus |
|---|---|---|---|---|
| non_reachable \| non_reachable | 9,928 | 10,980 | 1,540 | 1,599 |
| reachable \| non_reachable | 3,152 | 8,922 | 757 | 1,539 |
| reachable \| reachable | 3,904 | 11,389 | 1,018 | 2,666 |
| reachable \| unknown | 690 | 34,129 | 218 | 6,134 |
| unknown \| reachable | 1 | 667 | 0 | 66 |
| unknown \| unknown | 1,617 | 252,576 | 452 | 43,367 |

## 3. Open item: `rl_180_plus` is not consistent over time

The new Reachable % for `rl_180_plus` jumps in 2025-09, which `cc_180_plus` does not show.

| Months | New Reachable % | Old Reachable % |
|---|---|---|
| 2025-01 to 2025-08 | 4.8 to 6.6 | 13.5 to 17.2 |
| 2025-09 to 2026-02 | 19.2 to 22.2 | 16.8 to 18.3 |
| 2026-03 to 2026-07 | 12.2 down to 8.4 | 18.1 to 19.5 |
| 2026-08 to 2026-09 | 4.9 and 5.1 | 18.7 and 18.3 |

- For 2025-09 to 2026-02 the new figure is above the old one, so the fix does not explain it.
- The A2 changed-row count also jumps, from 6,602 in 2025-08 to 11,616 in 2025-09, and stays at
  9,000-13,800 until 2026-07.
- Only the 2026-08 value is checked against the deck. The other months have no deck value, so the
  correct level for them is not known.
- Possible causes are a change in the source data or an effect of the A2 rebuild specific to this model.
  There is no evidence for either yet. The earlier run for this model hit an empty
  `crx_rl_a2_dcore_signals` folder, which may be related.
- Next step: compare the DCORE follow-up volumes for `rl_180_plus` from 2025-09 to 2026-07.

## 4. Other notes

- `cc_180_plus` has only 324,135 rows in 2026-10-31, about half the usual ~635k. That count is the same
  old and new, so it comes from the source data.
- `rl_180_plus` has no 2026-10 month, while the other three run to 2026-10.
- The `rl_60_180` run logged a metastore connection warning, but it completed.
