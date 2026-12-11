# Persona pilot: design

*Draft, December 2026 · credit cards 61-180 days past due · loans follow the same design*

## The question

Do customers allocated by the new segments pay more than customers allocated as today (by days past due)?

## How customers are chosen

- **Who:** every customer with a card 61-180 days past due at the month end. Deceased customers stay as today.
- **Two groups:** each customer is assigned once, by random draw, in their first pilot month:
    - **80% shared:** worked by their segment's strategy;
    - **20% held back:** worked exactly as today.
- **Same mix in both groups:** the draw is done separately within each segment × days-past-due band, so every band
  has exactly 20% held back.
- **Fixed for the pilot:** customers keep their group, also if they leave 61-180 and come back. All of a customer's
  accounts are in the same group.
- **Flagged before the draw:** customers whose segment sends them to the team that already works them today (in-house
  or agency, read from DCORE at the month end). The main result is read on the others, the ones whose team changes,
  because only they can show a difference.
- **Size:** about 18,100 customers at launch, then about 4,250 new customers a month. That is about 3,600 held back at
  launch and about 5,300 after the three monthly intakes.

## What we measure

| | Measure |
|---|---|
| **Main result** | Money collected per customer in the 3 months after entry. Each customer's total is capped at AED 9,000, so a few large settlements cannot decide the result |
| **Check** | Share of customers who paid |
| **Monthly view** | Recovery ratio: money collected ÷ balance outstanding |
| **By strategy** | Route by reachability, agency and dedicated agency, each compared on its own |

Route by reachability should **collect more**. The agency strategies free collector time, so the test there is that
recovery **does not drop** by more than an agreed margin.

## What it can show

Smallest lift the pilot can reliably detect, with 20% held back:

| | Today | Launch only | All three intakes |
|---|---:|---:|---:|
| Money collected (capped), all customers | AED 468 | +16% | +13% |
| Share who paid, all customers | 15.8% | +1.9 points | +1.6 points |
| Share who paid, route by reachability | 27% | | +3.0 points |
| Agency: largest drop the test can rule out | 6.7% | | 1.6 points |
| Dedicated agency: largest drop the test can rule out | 6.5% | | 1.9 points |

- A lift of 3-5 points in the share who paid is visible from the launch customers alone.
- If only half the customers change action, the detectable lift on them is about 1.4 times these figures.
- With 10% held back instead of 20%, the figures are about a third larger.
- The recovery ratio is reported every month but is not the test: a few large payments swing it too much.

## Timeline

- **Launch:** scored on the December month end, allocation from January. Three monthly intakes (December, January and
  February month ends).
- **First read (launch customers):** once March payments are in.
- **Main read:** once May payments are in, three months after the last intake.

## Rules that keep the result clean

1. The segment rules are frozen for the pilot.
2. The collector does not see which group a customer is in. There are no manual moves between groups.
3. Legal, hardship, complaint and fraud handling stay the same in both groups.
4. Every customer is followed for 3 months wherever they go: cured, past 180 or written off.
5. Each month we check that every customer received their intended allocation. Without this, a null result cannot
   be read.
6. We track attempts per customer in each group. If time freed by agency moves goes to held-back customers, today's
   approach looks better than it is.
7. Any other change in the same months (for example a collector card) is applied the same way to both groups.
8. The plan is fixed before launch: main result, cap, duration and comparisons. The result is read by group as
   drawn.

Because both groups run in the same months, seasonal effects such as Ramadan (about 8 February to 9 March 2027)
affect both groups equally. Held-back customers get today's treatment, so nobody is treated worse than now.

## Why the draw uses only segment and days past due

- **A random draw already balances every feature**, including what we cannot measure. Splitting the draw by more
  features adds no protection against bias, only some precision.
- **Segment and days past due are two of the strongest drivers of payment.** The share who paid runs from 5% to 41%
  across segments and from 23% to 4.5% across days-past-due bands. They are also how GRR will read the results.
- **Other features would make the groups too small.** Each added feature doubles or triples the number of groups.
  Recency of the last call, product holdings, tenure, current account balance and nationality are instead used to
  check that both groups match and to adjust the result. This gives the same precision without splitting.
- **Some features cannot be used to draw.** Call-transcript signals and bureau data are missing for most customers.
  Nationality must never drive allocation. The collection group after the draw is part of what is being tested.

| Concern | Answer |
|---|---|
| Base rates differ a lot between groups | Every segment and days-past-due band has exactly 20% held back, so both groups have the same mix. |
| Collection group, call signals or nationality could bias the result | They do not decide who is held back; the draw does. We check both groups match on them and adjust for them. |
| Recent call information may change the effect | Agreed. Customers with and without a recent call are compared as a planned subgroup. |
| One sample per persona | The draw is already done within each segment. Per persona, most groups would hold only a handful of customers. |
| Chance imbalance | Negligible overall at this size. In the smallest segments it is possible, so segment results are shown as figures, not tests. |
| Pilot finds nothing because it was built wrong | The guards are reading the result where the action changes and checking the allocation was applied. More draw features would not help. |

## To agree before launch

1. **Main result:** capped money collected (proposed). The recovery ratio is the monthly view.
2. **Holdback:** 20% for three monthly intakes (proposed).
3. **What changes:** allocation only, or allocation plus the segment's offers and discounts. If offers are included,
   money is shown together with the discounts given.
4. **Agency margin:** how large a drop is acceptable. The test can rule out about 1.6-1.9 points in the share who paid.
   Money for agency strategies is shown before and after agency fees.
5. **Running agency placements and stabilized plans:** stay on them in both groups until they end (proposed).
6. **Today's team per account:** in-house or agency from DCORE at each month end, to flag whose team changes.
7. **Stop rule:** the pilot can be stopped at the first read only if the shared group pays clearly less.

*Figures: July-August 2026, cards 61-180, GRR's current segments. The final segments will move them slightly; the
design does not depend on the exact segment list.*
