# Pilot recovery sizing: summary (cc_60_180)

Typed from 7 photos of tmp_validation/pilot_recovery_sizing/summary.md (75 lines), VS Code, 2026-12-11. Branch feature/persona_refactor. Figures typed from photos.

PROD run of `pilot_recovery_sizing.py`, cards only (`rl_60_180` not run; cards are enough for sizing).
Full tables: `results_cc_60_180.md` / `.json`. Cohorts Jul and Aug 2026, 61-180 DPD, segments S2-S8.
Run date 2026-12-11. UAT-checked code; this is the first PROD evidence.

## Data checks

* 37,380 account-months, 23,105 accounts, 22,393 CIFs. Excluded: 184 deceased (S1), 125 not covered.
* Accounts per CIF is about 1; only 2.9% of CIFs have 2 or more in scope.
* `amt_3m` equals `paid_next` on every row (0 mismatches). No negative monthly amounts.
* M+3 is populated (mean 139, 92.6% zeros), so the earlier empty-M+3 issue is resolved.
* Outstanding <= 0 on 1,084 rows (2.9%): left out of the ratios, counted in `flags`.
* 3-month ratio above 1 on 141 rows: capped at 1 per account (outstanding is principal only).

## Recovery level

3-month portfolio recovery ratio (sum collected / sum outstanding) and CIF-level % paid:

| Group                  | 3m ratio | % paid |
|:-----------------------|---------:|-------:|
| Overall                |     2.6% |  15.8% |
| Green/Yellow (S2, S3)  |     7.1% |  40.5% |
| Orange (S4, S5)        |     2.9% |  17.0% |
| Red (S6, S7, S8)       |     1.0% |   5.8% |
| 61-90 DPD              |     3.8% |  23.2% |
| 91-120 DPD             |     3.0% |  17.8% |
| 121-150 DPD            |     2.0% |  11.6% |
| 151-180 DPD            |     0.9% |   4.5% |

* Recovery decays by month: overall ratio 1.10% (M+1), 0.86% (M+2), 0.67% (M+3).
* Monthly amounts correlate moderately (M+1/M+2 0.37, M+2/M+3 0.47, M+1/M+3 0.32, capped).

## Skew of the money

* Most account-months pay nothing: 82.8% have zero in the 3 months (Red 93.2%, Green/Yellow 57.5%).
* Few payers carry the money. Overall top-1 account holds 33% of the 3m amount, top-5 holds 68%.
* Red: top-5 holds 98% of the 3m amount. One M+1 payment is 200,000.
* Sizing therefore uses amounts capped at the CIF p99 (9,000). The ratio measure is uncapped.

## Holdback sizing

Overall pool, CIF level, two arms, 80% power, 5% two-sided. Pooled: 36,290 CIF-months, 18,145 per cohort month. Base: ratio 0.0263, capped mean 3m amount 467.5, % paid 15.8. Cells: customers held back (months of enrolment to randomise everyone).

| Effect to detect        | Holdback 10%  | Holdback 20%  | Holdback 30%   |
|:------------------------|--------------:|--------------:|---------------:|
| Capped 3m amount, +10%  |   8,046 (4.4) |   9,052 (2.5) |  10,345 (1.9)  |
| Capped 3m amount, +20%  |   2,012 (1.1) |   2,263 (0.6) |   2,587 (0.5)  |
| Recovery ratio, +10%    | 20,897 (11.5) | 23,509 (6.5)  |  26,867 (4.9)  |
| Recovery ratio, +20%    |   5,225 (2.9) |   5,878 (1.6) |   6,717 (1.2)  |
| Recovery ratio, +5%     | 83,587 (46.1) | 94,035 (25.9) | 107,468 (19.7) |
| % paid, +3 points       |   1,310 (0.7) |   1,495 (0.4) |   1,733 (0.3)  |
| % paid, +5 points       |     476 (0.3) |     548 (0.2) |     640 (0.1)  |

Reading:

* The ratio metric needs about 2.5 times the sample of the capped amount, because its variance is driven by the uncapped outliers.
* A +5% relative lift on the ratio is not feasible at any holdback share (20 to 46 months).
* A realistic design is a 20% holdback detecting a +10% lift: about 2.5 months of enrolment on the capped 3m amount, about 6.5 months on the ratio (9,052 and 23,509 customers held back).
* % paid is the cheapest to size but measures whether anyone paid, not how much was recovered.
* Enrolment months assume the holdback customers are new each month (no repeat customers).

## Open points

* Outstanding is principal only (`exposure_amt`); no total-outstanding column verified. Ratios may be overstated against a total-balance denominator.
* Waivers: `dcore_prm_rps_waivers` is plan-level with no waiver date, so no waiver share is shown.
* `rl_60_180` not run. Loan sizing is not covered here.
* The sizing assumes equal variance in both arms and no treatment effect on variance.
