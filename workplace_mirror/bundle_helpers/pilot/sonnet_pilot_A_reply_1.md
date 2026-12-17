# Reply to part A: K1, E1 and K3 after the cc run

Let the rl run finish (keep its output for K3), then make the changes below and rerun cc, then rl. Write
`summary_part_a.md` only after that rerun. The spec text changed in two places (quoted at the end); update
`pilot_design/pilot_methodology_grr.md` to match and rebuild its html / pdf.

## K1: the rule caught promises to pay

The datasets payment credibility reads hold two kinds of plan: promise-to-pay plans (`dcore_int_ptp` + instalments)
and settlement plans (`dcore_int_settlement` + instalments); A3 treats both as promises. A promise to pay is normal
collection work and stays in the pilot (that is why "open promise" outside the exclusion became 0). Change:

- Running plan = a settlement plan only (`dcore_int_settlement` and its instalments), not cancelled by A3's own
  cancelled logic, with at least one instalment due after the draw month end, on any of the customer's accounts.
  Promise-to-pay plans never exclude.
- Rerun K1 and add one table per product and month end: customers excluded under the new rule, by plan status
  (B / L / S / C) x settlement type (PRA and the others), with count, resolution rate and share that paid anything in
  the month ending on the draw date. Also the old rule (status L) on the same split. Do not restrict by status or type
  yet: I decide from this table.
- Confirm that "open promise" now has customers outside the exclusion, per month end.

## E1: replace the effort benchmark

The outside accounts are not comparable (mostly "unknown" class, 135 in 61-180) and the drop you see is ageing of the
same accounts, which they cannot remove. New check, no outside accounts:

- History: every month end that has 3 months of DCORE effort before it and 3 after, back as far as `cc_spine` /
  the loan spine and DCORE allow (aim for 12 or more; say how many and why if fewer). Use the spine's 61-180 accounts
  and DCORE effort only; no persona run is needed. Apply the pilot exclusions as far as the history allows (say
  which).
- At each date, 50 pretend control sets: a random 20 % within each 30-day DPD band. For months 1, 2, 3 after:
  effort per account-month (attempts, contacts) divided by the same accounts' own level in the 3 months before.
  Per month k: expected path = mean over dates; normal band = 2.5th and 97.5th percentiles of the per-date averages
  (the date-to-date swing, which carries ageing, seasonal and staffing swings).
- In the pilot readout: the control group's ratio at month k against the band for month k. Below the band: uplift
  reported as a maximum; above: as a minimum. Show the persona group's ratio beside it for information.
- Remove the outside-account adjustment and its table.

## K3: card side

- Open cards fall from 40.9k (Jul) to 29.4k (Oct). Compare per month end with the count of open cards in `cc_spine`
  (latest record on or before the month end). If `prm_contract` misses cards, use the source that holds them all for
  "any open card" and say which.
- Keep "latest record on or before the month end" for card tables.

## Spec text now

Section 1: "customers on a running settlement or restructure plan: a DCORE settlement plan (promises to pay do not
count) on any of their accounts, not cancelled and with an instalment still due (shares being rechecked)."

Section 3: "Control worked as today: contact attempts and contacts per control account, against its own level in the
three months before launch, compared with the path random sets of 61-180 accounts followed after earlier month ends
(this includes normal ageing and seasonal swings). If control effort falls outside that normal range, the uplift is
reported as a maximum; if it rises outside it, as a minimum."
