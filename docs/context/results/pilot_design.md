# Persona pilot: testing framework

*Draft, December 2026 · credit cards 61-180 days past due · loans follow the same design*

## The question

Do customers worked by the new segment strategy pay more than customers worked as today?

## Design

- **Who:** every customer with a card 61-180 days past due at the month end. Deceased customers stay as today.
- **Two groups, by random draw:**
    - **80% shared:** worked by their segment's strategy;
    - **20% held back:** worked exactly as today.
- **Same mix in both groups:** the draw is done within each segment and days-past-due band, so every band has 20%
  held back.
- **Once per customer:** customers are drawn in their first pilot month and keep their group. All of a customer's
  accounts are in the same group.
- **Monthly intake:** new customers entering 61-180 are drawn the same way each month.

The framework does not depend on the exact segments or strategies. It works for whatever GRR finalises.

## What we measure

- **Main result:** money collected per customer in the 3 months after entry. Each customer's total is capped at AED
  9,000, so a few large settlements cannot decide the result.
- **Also shown:** the share of customers who paid, and the monthly recovery ratio (money collected ÷ balance
  outstanding).
- **By segment and strategy:** the same figures, shown for information, not as separate tests.

## What it can show

With about 18,100 customers at launch and about 4,250 new customers a month, three monthly intakes hold back about
5,300 customers.

| | Today | Smallest lift we can detect |
|---|---:|---:|
| Money collected per customer (capped) | AED 468 | +13% |
| Share of customers who paid | 15.8% | +1.6 points |

A lift of 3-5 points in the share who paid is visible from the launch month alone.

## Keeping the result clean

- Each draw is checked on the key drivers of payment (past payments, balance, reachability) before it is applied.
  If the two groups do not match within a limit set in advance, the draw is redone.
- Nobody changes groups during the pilot, and collectors do not see which group a customer is in.
- Each month we check that customers got the allocation of their group.
- Anything else that changes in the same months applies to both groups alike.
- Both groups run in the same months, so seasonal effects such as Ramadan affect both equally.
- Held-back customers get today's treatment, so nobody is treated worse than now.

## Why the draw uses only segment and days past due

- **A random draw balances every feature**, including the ones we cannot measure. Adding more features to the draw does
  not protect against bias; it only adds precision.
- **Segment and days past due are among the strongest drivers of payment.** The share who paid runs from 5% to 41% across segments and from
  23% to 4.5% across days-past-due bands.
- **Other features are used to check, not to draw.** Recency of the last call, product holdings, tenure, current
  account balance and nationality are used to confirm that both groups match, and to sharpen the result. Each one
  added to the draw would split the groups into ever smaller pieces.

| Concern | Answer |
|---|---|
| Payment rates differ a lot between groups of customers | Every segment and days-past-due band has 20% held back, so both groups have the same mix. |
| Collection group, call signals or nationality could bias the result | The draw decides who is held back, not these features. We check that both groups match on them. |
| Recent call information may change the effect | Customers with and without a recent call are compared within the result. |
| One sample per persona | The draw is already done within each segment. Per persona, most groups would be too small. |

## Proposed setup

- 20% held back, three monthly intakes. The first launch-month read comes once March payments are in, and the main
  read once May payments are in.
- Customers already on a running plan or agency placement stay on it in both groups.

*Figures: July-August 2026, cards 61-180, GRR's current segments. The final segments will move them slightly.*
