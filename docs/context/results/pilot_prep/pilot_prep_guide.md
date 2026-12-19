# Persona pilot: prep guide

*For you, before presenting the pilot. Walks through every part of the pilot spec: what each piece does, the maths
behind it, and why it is there. Charts marked "illustrative" use made-up data to show an idea; all other figures come
from the July-October 2026 PROD runs.*

## 0. The pilot in one minute

We want to know whether allocating customers by persona resolves more delinquent balance than today's allocation by
DPD bucket. We split eligible customers at random: 80 % get the persona strategy, 20 % (the control group) stay on
today's allocation. Because the split is random, the two groups are alike in every way except the strategy, so any
difference in their resolution rate beyond what luck explains is caused by the strategy. We read the monthly
resolution rate of both groups, pool the decision months (cards February and March), and pass the strategy if the
uplift is clearly above zero and money collected is not clearly lower.

Everything else in the spec makes that comparison fair (exclusions, balance check, one group per customer), more
precise (stratified draw, CUPED), or honest about luck (95 % range, bootstrap, A/A test).

## 1. Why we need a control group at all

The question is always: what would have happened to these customers **without** the new strategy? We can never see
that directly for the same customers, so we need a stand-in. The obvious stand-ins are misleading:

- **Before vs after** ("December 11.1 %, March 11.8 %"): everything else also changed between December and March:
  Ramadan, salary timing, the mix of customers arriving, staffing, the economy.
- **Last year** (March 2026 vs March 2027): a different book, different teams, different conditions.
- **Customers who happened to get the new treatment**: they were chosen for a reason, which also affects how they pay.

A control group drawn at random from the same customers, at the same time, lives through exactly the same months.
Anything that hits both groups (Ramadan, a dialler outage) cancels out in the difference.

![](charts/c01_before_after.png)

In this made-up example both groups dip in February and March. Before/after on the persona group alone shows +0.7
points and hides most of the effect; the gap to the control group shows the true +2.0.

## 2. Why random, and what "random" guarantees

If collectors or analysts chose who goes into the persona group, they might (without meaning to) pick customers who
look more promising, and the persona group would win for the wrong reason. A random draw removes every such reason,
including ones we cannot measure (a customer's mood, a family event). Formally:

<p class="formula">expected (persona average − control average) = true effect of the strategy</p>

"Expected" means on average over all the ways the draw could have come out. Any single draw can be a little lucky or
unlucky, which is why we also need the 95 % range (section 9).

**How we draw.** Within each cell, customers are put in a random order built from a SHA-256 hash of their CIF and a
code word, and every fifth customer goes to control. Anyone with the code word can rebuild the split and check it,
and nobody can steer who lands where. The list of code words is fixed before launch.

## 3. Who is in, and why some are left out

Left out at the draw: deceased customers, loans in legal, and customers on a running settlement plan (status L or S).
Together 5-9 % of card and 6-7 % of loan customers.

The reason is **dilution**. The pilot measures the average effect over everyone in it. If part of the book cannot be
changed by any allocation, the measured effect shrinks:

<p class="formula">measured uplift = (share of customers the strategy can affect) × (uplift on those customers)</p>

Example: if the strategy adds 2.0 points for workable customers and 10 % of the book is a settlement plan that pays on
its own schedule anyway, the pilot sees 0.9 × 2.0 = 1.8 points. Leaving those customers out keeps the signal clean.
Plans with status B behave like no plan (they resolve 11-25 %, close to everyone else), so we read them as broken and
keep them in. Cards in legal at 61-180 were 0-2 customers a month, so only loans in legal are listed.

Past 180 DPD both groups get today's handling until the 180+ pilot starts. Customers who agree a plan **after** the
draw stay in: that can be the strategy working.

## 4. The draw cells: why we draw within yield persona × DPD band

Each product has 16 cells: 4 yield personas (High, Medium, Low, Zero) × 4 DPD bands (61-90, 91-120, 121-150, 151-180).
We draw 1 in 5 for control inside each cell separately (a *stratified* draw).

The cells matter because they are the strongest drivers of resolution. Cards resolve at 26.7 % in High Yield and 4.9 %
in Zero Yield. With a plain random draw over all cards, an unlucky draw could put about 1 point more High Yield customers in
control than in the persona group (typical luck is 0.7 points); that alone would move the comparison by about 0.15
points, a tenth of what the pilot can detect. Drawing inside each cell makes the mix identical by construction, for free.

This answers a common objection ("you stratify on the persona, which is part of the intervention"). The persona is
measured on both groups before the draw, like age or balance. Stratifying on it does not test personas; it only stops
luck from giving one group a better mix. The decision is still one overall result per product.

## 5. Why 80 / 20

The precision of a difference between two groups depends on both group sizes:

<p class="formula">noise of the difference ∝ √( 1/n_persona + 1/n_control )</p>

With the total fixed, 50/50 is the most precise split. But every control customer is a customer the new strategy does
not reach for three months, so the business wants control small. The cost of a smaller control grows slowly at
first and then quickly:

![](charts/c02_control_share.png)

20 % is a common compromise: 80 % of customers get the strategy, at 25 % more noise than a 50/50 split. 10 % would be
67 % noisier.

## 6. Monthly draws, fixed groups, and what exactly we test

- **Launch draw** (cards 31 December): everyone eligible is split.
- **Monthly draws**: each month end, customers eligible for the first time (mostly new arrivals at 61-90) are split
  the same way. Without them the 61-90 band would empty out as launch customers roll on.
- **Groups are fixed.** A customer's first draw sets their group for the whole pilot and for all products. Nobody
  switches.
- **The persona group follows the latest persona each month.** So we test the **policy** "allocate by persona,
  updated monthly", exactly as it would run after rollout, not one fixed action.

**One group per customer across products.** Collectors work customers, not accounts. If a customer's card were in
control and their loan in the persona group, the treatments would leak into each other. So cards are drawn first and
a loan customer already drawn through a card keeps that group. This is common: 36 % of loan customers had a card at
61-180 in the same month, and 34 % of loan customers in the pilot take their group from a card draw. It does not bias
anything, because the card draw was itself random (every card cell puts 20 % in control).

## 7. The balance check

Even a random draw can be unlucky. Before each draw goes live we compare the two groups on the items that matter:
persona parts, request and dispute flags, resolved and paid in the month before the draw, open promise, collector
group, and information on file (transcripts, remarks, accounts, missing persona parts).

For each item we compute the **standardised mean difference (SMD)**: the gap between the group averages in units of
how much customers usually differ:

<p class="formula">SMD = (average_persona − average_control) / √( (sd_persona² + sd_control²) / 2 )</p>

Example: 30.0 % of persona customers paid last month vs 31.5 % of control. The spread of a yes/no item with 30 % yes is
√(0.3 × 0.7) = 0.46, so SMD = 0.015 / 0.46 = 0.03: well balanced. The usual rule of thumb is SMD under 0.1.

**Why the limit grows for small draws.** Pure luck produces an SMD of typical size √(1/n_persona + 1/n_control). For
the cards launch (17,000 customers) that is 0.02; for a monthly loans draw of 820 it is 0.09, so 0.1 would fail almost
every time. The limit is therefore:

<p class="formula">limit = max( 0.1 , 2.6 × √(1/n_persona + 1/n_control) )</p>

![](charts/c10_balance_limit.png)

With the factor 2.6, about 4 in 5 honest random draws pass at the first try (PROD: cards 80-100 %, loans
82-84 %) while unlucky ones are caught. A failed draw is redone with the next code word from the fixed list. In
0.5-2 % of test draws no code word passed, because customers who already had a group from their other product broke
the limit; then the best of 200 is used and reported. Re-drawing until balanced is called *rerandomisation*; it is
still random, just with the worst-luck splits removed. Removing them slightly shrinks the real luck, so our range is,
if anything, a little conservative.

## 8. The main measure: monthly resolution rate of each group's book

**The book.** Each month, a group's book is its accounts at 61-180 at the start of the month.

**Resolved.** By the month end the account did not roll to a worse bucket (staying in the same bucket counts, since
it takes a payment), or (loans) it was closed by payment, settled or restructured. Rolling worse, past 180, write-off
and legal count as not resolved. Written-off, legal and closed accounts leave the book for good.

**Principal-weighted.** Each account counts by its principal, because the business cares about balance, not account
counts:

<p class="formula">rate(group, month) = Σ principal of resolved accounts / Σ principal of all accounts in the book</p>

Tiny example: a book of three accounts of AED 10k, 20k and 70k. The 10k and 20k accounts stay in their bucket, the 70k
rolls worse. Account count says 2 of 3 = 67 %; principal-weighted says 30k / 100k = 30 %.

**Decision months.** Cards: February and March pooled (sum of resolved principal over both months / sum of book
principal). January is shown but not used: the file goes live only around 10-12 January, so January is a part month.
Loans: February to April.

**Why the books differ between groups, and why that is right.** After launch, each group's book holds whoever its own
allocation left at 61-180. That is the point: we compare two ways of running the same kind of book. A customer the
persona strategy cured is simply no longer in the persona book.

**One month or several?** Customers in the decision months have had one, two or three months of the strategy, as in
real life after rollout. The pooled rate is the effect of the policy as it would run. Monthly rows show how it builds
up.

## 9. Chance, standard error and the 95 % range

Even if the strategy did nothing, the two groups would differ a little by luck. The **standard error (SE)** is the
typical size of that luck. For a rate it is roughly:

<p class="formula">SE ≈ √( p × (1 − p) × (1/n_persona + 1/n_control) )</p>

For cards, p = 11.2 % and 16,975 launch customers (13,580 persona, 3,395 control):

<p class="formula">SE ≈ √( 0.112 × 0.888 × (1/13,580 + 1/3,395) ) = 0.0061 = 0.6 points</p>

The **95 % range** is the result ± 1.96 SE. It is built so that, over many repeated pilots, 95 % of such ranges
contain the true difference; if it excludes zero, luck alone is an unlikely explanation. 1.96 comes from the normal
curve: 95 % of its area lies within 1.96 standard errors of the centre.

![](charts/c03_chance.png)

If we see +1.9 points with SE 0.64 (the SE the simulation implies, 1.8 / 2.8), the range is +0.6 to +3.2. It lies wholly above zero, so luck alone is a very
unlikely explanation: the strategy passes. If the range were −0.4 to +2.2, we could not rule out zero: no clear result
(not proof that it fails).

The pilot computes the range with a bootstrap (section 13), not this formula, because the real measure is
principal-weighted, pooled over months and adjusted with CUPED. The formula is the quick mental check.

## 10. Power and the smallest detectable change

**Power** is the chance that the pilot shows an uplift that really exists. A pilot with low power usually ends "no
clear result" even when the strategy works. The convention is to size a test so that:

- **5 % significance**: if the strategy does nothing, at most a 5 % chance of a false alarm (the 1.96 above);
- **80 % power**: if the uplift is at least the detectable change, an 80 % chance of seeing it.

<p class="formula">smallest detectable change = (1.96 + 0.84) × SE = 2.8 × SE</p>

0.84 is the point of the normal curve with 80 % of the area below it. Cards: 2.8 × 0.6 ≈ +1.7 points by the formula;
the full simulation, which also counts principal weights, several months per customer and CUPED, gives **+1.8 points**.
Loans: the formula gives +4.7, the simulation **+5.3 points**, because the loan book is about a fifth of the size.

![](charts/c04_power.png)

Read the chart like this: if the strategy truly adds +1.0 point on cards, the pilot has only about a 1 in 3 chance of
showing it; at +1.8 the chance is 80 %; above +2.5 it is almost certain.

**Relative to today** is the detectable change divided by today's rate: cards 1.8 / 11.2 = 16 %. The colours in the
spec show how big an effect each row needs: under 20 % realistic, 20-40 % needs a large effect, over 40 % unlikely to
show. Smaller groups need larger effects, because SE grows as 1 / √n: a quarter of the customers doubles the SE.

**How length helps.** More months bring more customers. Doubling the customers cuts the detectable change by about
30 % (1 / √2).

## 11. Subgroups and the multiple-comparisons trap

The spec also lists detectable changes for bands and yield levels. Testing each of them at 5 % multiplies the chance
of a false alarm somewhere:

<p class="formula">chance of at least one false alarm in k tests = 1 − 0.95^k   (6 tests: 26 %)</p>

![](charts/c05_multiple.png)

The classic fix (Bonferroni) tests each at 5 % / k, which needs much larger samples. Our rule avoids the trap
instead: **the decision is one test per product** (cards and loans each decide their own rollout). Band, yield, one
vs both products, and rich vs sparse information are reported as **estimates with a range, not tests**. The subgroup
detectable changes in section 4 of the spec are planning guides: they say how big an effect would have to be to show
in that split on its own.

## 12. CUPED: removing predictable noise

Much of the luck in the result is predictable from before the draw: a customer who paid last month is far more
likely to resolve this month, whatever the strategy. CUPED takes out the part of each customer's result that their
history predicts, so what remains is less noisy.

<p class="formula">y_adjusted = y − θ × (x − average x of all drawn customers)</p>

- **y** is the customer's result, **x** their history at the draw, **θ** how strongly history predicts the result
  (a regression on both groups together; for one item θ = covariance(x, y) / variance(x)).
- History items: resolved and paid in the month before the draw, principal tier, UC1 reading on file, draw month and
  cell.

**Worked example (from the spec).** x = 1 if the customer resolved last month, else 0; 30 % have x = 1; θ = 0.4.
Customers who resolved last month get 0.4 × (1 − 0.3) = 0.28 taken off; the others get 0.4 × 0.3 = 0.12 added. A
customer who paid last month no longer counts as a head start for whichever group happened to get more of them.

**How much it helps.** If history and result have correlation ρ, CUPED leaves 1 − ρ² of the noise variance:

<p class="formula">variance after CUPED = variance before × (1 − ρ²)     worth = 1 / (1 − ρ²) times the customers</p>

![](charts/c06_cuped.png)

On the earlier card backtest it gained about as much as doubling the customers (which corresponds to ρ ≈ 0.7).

**Why it cannot bias the result.** x is fixed before the draw and the draw is random, so on average both groups have
the same x. Subtracting θ × (x − average) therefore takes nothing away from the true difference on average; it only
corrects the chance gap in history of this particular draw. That is why x may only contain things known **before**
the draw: anything the strategy can change (a later bucket, a later persona, who is still in the book) would let the
adjustment remove part of the real effect. If history predicts little, CUPED removes little; it does not bias the
estimate.

**Rate measures.** Our result is a ratio (resolved principal / book principal), not a per-customer number. CUPED is
applied to each customer's contribution to the ratio:

<p class="formula">L = (N − R × D) / average D</p>

N is the customer's resolved principal, D their book principal (both summed over the decision months), R the overall
rate. The difference of the average L between groups equals the difference of the two rates (to a very close
approximation), and L is an ordinary per-customer number that CUPED can adjust.

**Why the new information items are not in CUPED.** CUPED only gains through correlation with the result. Items like
transcript counts are not expected to predict resolution much, so they would add little; they belong in the balance check and
the readout splits.

## 13. The bootstrap, and why we re-pick whole customers

The formula in section 9 does not fit our real measure (principal-weighted, pooled, CUPED-adjusted). The bootstrap
gets the range by brute force:

1. From the drawn customers, pick the same number again at random, with repeats allowed (some appear twice, some not
   at all), within each draw, cell and group.
2. Recompute the whole result, CUPED included, on that copy.
3. Repeat 1,000 times. The middle 95 % of the 1,000 uplifts is the range.

![](charts/c07_bootstrap.png)

Why this works: the spread between re-picked copies mimics the spread between different pilots we could have run.

**Whole customers, not months.** A customer's months are linked: one who did not pay in February often does not pay
in March. Re-picking months one by one treats them as independent information and pretends we have more evidence
than we do. The A/A test in PROD shows the effect:

![](charts/c08_clustering.png)

With whole customers the range is about as wide as the real luck (1.0 = honest). Month by month it is 9-22 % too
narrow, and loans would give false alarms 14.5 % of the time instead of 5 %.

## 14. The A/A test: checking the whole method

An A/A test runs the entire method on history where both groups got the same treatment, so the true uplift is
exactly zero. A sound method should find "no difference" about 95 % of the time. We ran it 200 times per product on
July-October 2026, with the real draw, balance check, CUPED and bootstrap.

![](charts/c09_aa.png)

| | Average uplift (should be about 0) | Runs whose range excludes zero (about 5 %) | Range width / true spread (about 1) |
|:--|--:|--:|--:|
| Cards | 0.00 pts | 5.0 % | 1.03 |
| Loans | +0.06 pts | 9.0 % | 0.92 |

Cards are spot on. For loans the range came out 8 % too narrow and gave false alarms 9 % of the time. The cause is
not established (small loans cells are a likely reason), and 200 runs carry some luck themselves (about ± 1.5 points
on a 5 % rate), so the fix below is a precaution set before launch.

**The fix.** The loans resolution range is stretched around its centre by 1 / 0.92 = 1.09. Example: a range of +1.0
to +5.0 (centre +3.0, ± 2.0) becomes ± 2.18, so +0.8 to +5.2. It is fair because:

- the factor comes from data where we know the truth (zero), not from the pilot result;
- it is fixed before launch and applies whatever the pilot shows;
- it makes passing harder, never easier: it should bring false alarms back towards 5 %;
- the estimate itself and the groups are untouched.

The loans range is not in the spec's example table; it appears in the real loans readout.

## 15. The money guard

The strategy should resolve more balance without collecting less money. Money per customer of the launch group over
the 3 months after the draw, cash paid on the accounts that were at 61-180 at the draw, waivers neither added nor
deducted.

**Why a cap.** Payments are extremely skewed: 83 % of card customers pay nothing in 3 months, and a few pay very
large amounts.

![](charts/c11_money.png)

One uncapped AED 200,000 payment in a control group of 3,400 moves the control average by AED 59, almost the whole
detectable change (AED 73). Capping each customer's 3-month total (AED 9,000 cards, AED 37,000 loans; this binds on
about 1 % of customers) stops a single payer from deciding the result. This is called *winsorising*.

**Why "not wholly negative" and not "above zero".** Money is a guard, not the goal. The strategy passes the guard
unless the whole 95 % range is below zero, i.e. unless we are confident it collects less. Only the launch group has
3 months of payments by the decision, so the guard uses the launch group.

## 16. Checks while the pilot runs

**Spillover.** The same collectors work both groups within a fixed day. The persona strategy could take time from
control customers (control does worse than it would today, the uplift looks too big) or free time for them by moving
accounts elsewhere (control does better, the uplift looks too small). Statisticians call the requirement that one
group's treatment does not affect the other's outcome *no interference*.

**Control effort check.** Each month we compare contact attempts per control account with its own level in the three
months before launch. Effort falls naturally as accounts age, so we compare with the path that random 20 % sets of
61-180 accounts followed after 23 earlier month ends (cards; 22 for loans). The spread across those start dates is
the normal range; it already contains seasonal and staffing swings.

![](charts/c12_effort.png)

If control effort falls below the range, part of the uplift may come from lost effort, so the uplift is reported as a
**maximum** ("at most +1.9"). If it rises above, as a **minimum** ("at least +1.9"). The result still stands; it just
gets a direction. Contacts swing too much to judge, so they are shown for information.

**Strategy followed.** The share of accounts handled as their group's instructions say. A low share explains a small
uplift; the result still stands, since it measures the policy as actually run.

## 17. Reading the readout

| | Persona strategy | Control | Difference | CUPED difference | 95 % range |
|:--|--:|--:|--:|--:|:--|
| January (part month) | 11.6 % | 11.3 % | +0.3 pts | +0.2 pts | |
| February | 12.9 % | 11.1 % | +1.8 pts | +1.7 pts | |
| March | 13.3 % | 11.3 % | +2.0 pts | +1.9 pts | |
| **February + March (decision)** | **13.1 %** | **11.2 %** | **+1.9 pts** | **+1.8 pts** | **+0.5 to +3.1** |
| Money per customer, launch group | AED 399 | AED 389 | +AED 10 | +AED 8 | −43 to +59 |

*(Illustrative values, from the spec.)* Read the bold row: CUPED uplift +1.8 points, range wholly above zero:
resolution passes. Money: range −43 to +59 includes zero and is not wholly negative: the guard passes. The plain
difference beside it is a sanity check (CUPED should not move it much).

| Resolution range | Money range | Verdict |
|:--|:--|:--|
| Wholly above zero | Not wholly below zero | Pass |
| Includes zero | Any | Does not pass: no clear result (running longer would add customers) |
| Wholly above zero | Wholly below zero | Does not pass: resolves more but collects less |
| Wholly below zero | Any | The strategy does worse than today |

## 18. Honest limits

- **91-180 at launch.** These customers switch strategy midway; after rollout they would have it from 61, so the
  pilot may understate the effect there.
- **Shared collectors.** After rollout no control group shares the collectors' time, so the real gain can differ a
  little from the pilot's.
- **Second product.** A customer's other product can reach 61-180 later partly because of the first product's
  strategy, so results are also shown without these late entries.
- **Plan codes.** DCORE plan statuses are not decoded; B is read as broken from how those customers behave.
- **Loans are small.** Loans will show a direction more than a firm result unless the effect is large or the pilot
  runs longer.
- **Ramadan** (about 8 February to 9 March 2027) falls in the decision months. It affects both groups alike, so it
  does not bias the comparison, though a slower month may shrink the effect.

## 19. Questions you may get

**Why not give everyone the new strategy and compare with last year?** Last year had a different book, teams and
conditions; we could not tell the strategy apart from everything else that changed (section 1).

**Why hold back 20 % of customers from a better strategy?** Without a comparison group we cannot prove it is better.
20 % for a few months is the cost of knowing; 80 % get it from day one (section 5).

**Why not decide after the first month?** January is a part month and the effect builds up. Also, looking every
month and stopping at the first good-looking result raises false alarms well above 5 %; the decision point is fixed
in advance, and monthly rows are for information.

**The groups look different on X. Is the pilot broken?** Every draw is checked on all key items before it goes live
and redone if any gap exceeds the limit (section 7). Small differences remain by chance; CUPED corrects the ones in
history.

**Why are today's rates lower than in the earlier backtest?** The pilot leaves out customers the strategy cannot
change (mainly cards on a running settlement plan, who resolve often), and loans count write-offs and legal as not
resolved.

**What does "+1.8 points detectable" mean?** It is the smallest uplift the pilot can reliably show: 16 % of today's
11.2 %. A real effect smaller than that may well end as "no clear result"; a longer pilot would lower the bar.

**Why can't you tell us which persona works best?** The pilot is sized for one overall answer per product. Splits are
shown with their ranges; most are too small to be conclusive, and testing many splits finds false winners (section 11).

**Why not a model of month-to-month transitions (Markov / transition regression)?** The random comparison already
gives the answer without model assumptions. A transition model can show where the flows change (fewer 61-90 → 91-120
rolls, more cures) and project the longer-run effect; it can be added as information.

**Why not segment customers by their worst DPD across products?** Each product has its own persona and strategy, so
each account is measured in its own product. The group is already one per customer. A worst-DPD split at the draw can
be shown as information.

**What if collectors favour the persona group?** The control effort check catches it, and the uplift is then reported
as a maximum (section 16).

**What if the effect differs for customers with little data (few transcripts, missing persona parts)?** Those items
are in the balance check, so both groups have the same mix, and the readout shows rich vs sparse information as a
split.

**Is CUPED massaging the numbers?** It uses only pre-draw history, adjusts both groups the same way, and on average
changes nothing; it narrows the range. The plain difference is always shown beside it (section 12).

**How long should the pilot run?** Long enough for the strategy to act and for enough customers to arrive. Each
doubling of customers cuts the detectable change by about 30 %. This is the business's call, and the design extends
naturally: monthly draws simply continue.

## 20. Glossary

| Term | Meaning |
|:--|:--|
| A/B test | Random split into a group that gets the change and a control group that does not |
| A/A test | The whole method run where both groups got the same treatment; checks it finds no difference |
| Book | A group's accounts at 61-180 at the start of a month |
| Bootstrap | Re-picking customers at random with repeats, 1,000 times, to see how much the result varies by luck |
| Cell / stratum | Product × yield persona × DPD band; the draw happens inside each |
| CUPED | Subtracting the part of each result that pre-draw history predicts, to reduce noise |
| Detectable change | The uplift the pilot has an 80 % chance of showing at 5 % significance |
| Dilution | An effect averaged over customers it cannot reach looks smaller |
| False alarm | Concluding the strategy works when it does not; held at 5 % |
| Inherited customer | A loan customer whose group was set by an earlier card draw |
| Power | The chance of showing an effect that is really there |
| Rerandomisation | Redoing a draw that fails the balance check |
| SMD | Standardised mean difference: the gap between groups in units of customer spread |
| Standard error | The typical size of the luck in a result |
| Spillover / interference | One group's treatment affecting the other group's results |
| Winsorising | Capping extreme values so a few cannot decide an average |
| 95 % range | A range that, over repeated pilots, contains the true difference 95 % of the time |
