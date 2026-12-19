"""Charts for the pilot prep guide. Real pilot figures where we have them; the rest are
labelled illustrative simulations. Run: python make_charts.py (writes charts/*.png)."""
import pathlib
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.stats import norm

OUT = pathlib.Path(__file__).parent / "charts"
NAVY, BLUE, ORANGE, GREY, RED, GREEN = "#14325c", "#3b7dd8", "#e08a1e", "#9aa5b1", "#c0392b", "#2e8b57"
plt.rcParams.update({"font.size": 9, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.titlesize": 10, "axes.titleweight": "bold", "axes.titlecolor": NAVY,
                     "figure.dpi": 150})
rng = np.random.default_rng(7)
SE_CARDS, SE_LOANS = 1.8 / 2.8, 5.3 / 2.8   # standard error implied by the detectable change


def save(fig, name):
    fig.tight_layout()
    fig.savefig(OUT / name, bbox_inches="tight")
    plt.close(fig)


# 1. Before/after vs A/B (illustrative)
months = ["Sep", "Oct", "Nov", "Dec", "Jan", "Feb", "Mar"]
season = np.array([11.4, 11.2, 11.3, 11.1, 11.0, 9.6, 9.8])   # a dip in Feb-Mar (e.g. Ramadan)
persona = season.copy(); persona[4:] += [0.3, 1.8, 2.0]
fig, ax = plt.subplots(figsize=(6.2, 2.6))
ax.plot(months, season, "-o", color=GREY, label="Control (today's allocation)")
ax.plot(months[3:], persona[3:], "-o", color=BLUE, label="Persona group")
ax.axvline(3.5, color=NAVY, ls=":", lw=1); ax.text(3.55, 11.95, "launch", color=NAVY)
ax.annotate("before/after on the persona group alone:\nDec 11.1 % -> Mar 11.8 %, looks like +0.7",
            xy=(6, persona[6]), xytext=(0.0, 9.35), fontsize=8, color=BLUE,
            arrowprops=dict(arrowstyle="->", color=BLUE))
ax.annotate("", xy=(6.1, persona[6]), xytext=(6.1, season[6]), arrowprops=dict(arrowstyle="<->", color=GREEN))
ax.text(6.18, 10.7, "true effect\n+2.0", color=GREEN, fontsize=8)
ax.set_ylabel("Resolution rate, %"); ax.set_ylim(9.2, 12.4)
ax.set_title("Why we need a control group (illustrative)"); ax.legend(loc="upper left", frameon=False, fontsize=8)
save(fig, "c01_before_after.png")

# 2. Precision vs control share, fixed number of customers
share = np.linspace(0.05, 0.5, 200)
mult = np.sqrt(1 / share + 1 / (1 - share)) / np.sqrt(1 / 0.5 + 1 / 0.5)
fig, ax = plt.subplots(figsize=(6.2, 2.5))
ax.plot(share * 100, mult, color=NAVY)
for s in (0.1, 0.2, 0.5):
    m = np.sqrt(1 / s + 1 / (1 - s)) / 2
    ax.plot(s * 100, m, "o", color=ORANGE); ax.text(s * 100 + 1, m + 0.05, f"{s:.0%} control: x{m:.2f}", fontsize=8)
ax.set_xlabel("Share of customers in control, %"); ax.set_ylabel("Noise vs a 50/50 split")
ax.set_title("A smaller control costs precision slowly: 20 % is 25 % noisier than 50/50, 10 % is 67 % noisier")
save(fig, "c02_control_share.png")

# 3. Chance: distribution of the difference when nothing works (cards)
x = np.linspace(-3, 4, 400)
fig, ax = plt.subplots(figsize=(6.2, 2.6))
ax.plot(x, norm.pdf(x, 0, SE_CARDS), color=GREY)
ax.fill_between(x, norm.pdf(x, 0, SE_CARDS), where=np.abs(x) <= 1.96 * SE_CARDS, color=GREY, alpha=0.25)
ax.text(-2.9, 0.5, f"If the strategy does nothing,\nluck alone gives a difference\nwithin ±{1.96*SE_CARDS:.1f} pts in 95 % of pilots", fontsize=8, color="#555")
obs = 1.9
ax.axvline(obs, color=BLUE, lw=2); ax.text(obs + 0.08, 0.55, "our result\n+1.9 pts", color=BLUE, fontsize=8)
ax.plot([obs - 1.96 * SE_CARDS, obs + 1.96 * SE_CARDS], [0.04, 0.04], color=BLUE, lw=5, solid_capstyle="butt")
ax.text(obs - 1.96 * SE_CARDS, 0.08, "95 % range +0.6 to +3.2", color=BLUE, fontsize=8)
ax.set_yticks([]); ax.set_xlabel("Persona minus control, points (cards)")
ax.set_title("Chance and the 95 % range")
save(fig, "c03_chance.png")

# 4. Power curves
d = np.linspace(0, 10, 300)
fig, ax = plt.subplots(figsize=(6.2, 2.6))
for se, lab, col in ((SE_CARDS, "Cards", BLUE), (SE_LOANS, "Loans", ORANGE)):
    p = norm.cdf(d / se - 1.96) + norm.cdf(-d / se - 1.96)
    ax.plot(d, p * 100, color=col, label=lab)
    mde = 2.8 * se
    ax.plot([mde, mde], [0, 80], ":", color=col); ax.text(mde + 0.1, 5, f"+{mde:.1f}", color=col)
ax.axhline(80, color=GREY, ls="--", lw=1); ax.text(8.2, 82, "80 % power", color="#555", fontsize=8)
ax.set_xlabel("True uplift, points"); ax.set_ylabel("Chance the pilot shows it, %")
ax.set_title("Power: how likely the pilot is to catch an uplift of a given size"); ax.legend(frameon=False)
save(fig, "c04_power.png")

# 5. Multiple comparisons
k = np.arange(1, 21)
fig, ax = plt.subplots(figsize=(6.2, 2.3))
ax.plot(k, (1 - 0.95 ** k) * 100, "-o", ms=3, color=RED)
ax.plot(6, (1 - 0.95 ** 6) * 100, "o", color=NAVY); ax.text(6.4, 24, "6 splits: 26 % chance\nof at least one false alarm", fontsize=8)
ax.set_xlabel("Number of separate 5 % tests"); ax.set_ylabel("Chance of >= 1 false alarm, %")
ax.set_title("Testing many splits finds 'winners' by luck")
save(fig, "c05_multiple.png")

# 6. CUPED
n = 600
paid = rng.binomial(1, 0.3, n)
y = 0.08 + 0.40 * paid + rng.normal(0, 0.18, n)
theta = np.cov(paid, y)[0, 1] / np.var(paid, ddof=1)
yadj = y - theta * (paid - paid.mean())
fig, axs = plt.subplots(1, 2, figsize=(6.4, 2.6))
axs[0].hist(y, bins=40, color=GREY, alpha=0.7, label=f"raw, spread {y.std():.2f}")
axs[0].hist(yadj, bins=40, color=BLUE, alpha=0.6, label=f"adjusted, spread {yadj.std():.2f}")
axs[0].set_title("CUPED narrows each customer's result"); axs[0].legend(frameon=False, fontsize=7); axs[0].set_yticks([])
axs[0].set_xlabel("Customer result (illustrative)")
rho = np.linspace(0, 0.9, 200)
axs[1].plot(rho, 1 / (1 - rho ** 2), color=NAVY)
axs[1].plot(0.71, 2, "o", color=ORANGE); axs[1].text(0.2, 2.3, "rho 0.71: like doubling\nthe customers", fontsize=8)
axs[1].set_xlabel("Correlation of history with result (rho)"); axs[1].set_ylabel("Worth x customers")
axs[1].set_title("Gain = 1 / (1 - rho^2)")
save(fig, "c06_cuped.png")

# 7. Bootstrap
base = rng.normal(1.9, SE_CARDS, 1000)
lo, hi = np.percentile(base, [2.5, 97.5])
fig, ax = plt.subplots(figsize=(6.2, 2.4))
ax.hist(base, bins=45, color=BLUE, alpha=0.75)
for v in (lo, hi):
    ax.axvline(v, color=NAVY, ls="--")
ax.text(lo, ax.get_ylim()[1] * 0.9, f" 2.5 %: {lo:+.1f}", color=NAVY, fontsize=8)
ax.text(hi, ax.get_ylim()[1] * 0.9, f" 97.5 %: {hi:+.1f}", color=NAVY, fontsize=8)
ax.set_yticks([]); ax.set_xlabel("Uplift in each of 1,000 re-picked copies, points (illustrative)")
ax.set_title("Bootstrap: the middle 95 % of 1,000 re-picked uplifts is the range")
save(fig, "c07_bootstrap.png")

# 8. Clustering (real A/A width ratios)
fig, ax = plt.subplots(figsize=(6.2, 2.3))
lab = ["Cards", "Loans"]; cust = [1.03, 0.92]; month = [0.91, 0.78]
xx = np.arange(2)
ax.bar(xx - 0.18, cust, 0.36, color=BLUE, label="Whole customers re-picked (our method)")
ax.bar(xx + 0.18, month, 0.36, color=GREY, label="Months re-picked one by one")
ax.axhline(1, color=NAVY, ls="--", lw=1); ax.text(1.45, 1.01, "honest = 1", fontsize=8, color=NAVY)
for i in range(2):
    ax.text(i - 0.18, cust[i] + 0.02, f"{cust[i]:.2f}", ha="center", fontsize=8)
    ax.text(i + 0.18, month[i] + 0.02, f"{month[i]:.2f}", ha="center", fontsize=8)
ax.set_xticks(xx, lab); ax.set_ylim(0, 1.25); ax.set_ylabel("Range width / true spread")
ax.set_title("A/A test (PROD): treating months as independent makes the range too narrow")
ax.legend(frameon=False, fontsize=7, loc="lower right")
save(fig, "c08_clustering.png")

# 9. A/A forest
runs = 100
est = rng.normal(0, SE_CARDS, runs)
fig, ax = plt.subplots(figsize=(6.2, 3.0))
for i, e in enumerate(est):
    l, h = e - 1.96 * SE_CARDS, e + 1.96 * SE_CARDS
    bad = l > 0 or h < 0
    ax.plot([l, h], [i, i], color=RED if bad else GREY, lw=2 if bad else 1)
ax.axvline(0, color=NAVY, lw=1)
nbad = int(np.sum(np.abs(est) > 1.96 * SE_CARDS))
ax.set_yticks([]); ax.set_xlabel("95 % range of the uplift in each A/A run, points")
ax.set_title(f"A/A test: true uplift is 0; {nbad} of {runs} ranges miss zero (should be about 5) - illustrative")
save(fig, "c09_aa.png")

# 10. Balance limit vs draw size
nn = np.logspace(np.log10(300), np.log10(25000), 300)
lim = np.maximum(0.1, 2.6 * np.sqrt(1 / (0.8 * nn) + 1 / (0.2 * nn)))
fig, ax = plt.subplots(figsize=(6.2, 2.5))
ax.plot(nn, lim, color=NAVY)
for n_, lab_ in ((16975, "cards launch"), (4500, "cards monthly"), (3403, "loans launch"), (820, "loans monthly")):
    l_ = max(0.1, 2.6 * np.sqrt(1 / (0.8 * n_) + 1 / (0.2 * n_)))
    ax.plot(n_, l_, "o", color=ORANGE); ax.text(n_ * 1.07, l_ + 0.008, f"{lab_}: {l_:.2f}", fontsize=8)
ax.set_xscale("log"); ax.set_xlabel("Customers in the draw"); ax.set_ylabel("Balance limit (SMD)")
ax.set_title("The balance limit: 0.1, or 2.6 x the luck gap for small draws")
save(fig, "c10_balance_limit.png")

# 11. Money skew (illustrative) and one big payer
n = 3400
payers = rng.random(n) < 0.17
amt = np.where(payers, rng.lognormal(7.4, 1.2, n), 0.0)
fig, axs = plt.subplots(1, 2, figsize=(6.4, 2.5))
axs[0].hist(amt[amt > 0], bins=np.logspace(1, 5.5, 40), color=BLUE)
axs[0].set_xscale("log"); axs[0].axvline(9000, color=RED, ls="--"); axs[0].text(9500, axs[0].get_ylim()[1] * 0.8, "cap\n9,000", color=RED, fontsize=8)
axs[0].set_xlabel("AED paid in 3 months (payers only)"); axs[0].set_yticks([])
axs[0].set_title("83 % pay nothing; payers vary hugely")
axs[1].bar(["detectable\nchange", "one AED 200k\npayer, uncapped", "same payer,\ncapped"], [73, 200000 / 3400, (9000 - 0) / 3400],
           color=[GREY, RED, GREEN])
for i, v in enumerate([73, 200000 / 3400, 9000 / 3400]):
    axs[1].text(i, v + 2, f"{v:.0f}", ha="center", fontsize=8)
axs[1].set_ylabel("AED per customer\n(control of 3,400)"); axs[1].set_title("Why the cap")
save(fig, "c11_money.png")

# 12. Effort band (real cards figures)
mk = [0, 1, 2, 3]
exp_ = [1, 0.85, 0.70, 0.52]; lo_ = [1, 0.56, 0.44, 0.32]; hi_ = [1, 1.10, 0.92, 0.69]
fig, ax = plt.subplots(figsize=(6.2, 2.5))
ax.fill_between(mk, lo_, hi_, color=GREY, alpha=0.3, label="normal range (23 past start dates)")
ax.plot(mk, exp_, "--", color=NAVY, label="expected path")
ax.plot(mk, [1, 0.82, 0.66, 0.50], "-o", color=GREEN, label="control as expected")
ax.plot(mk, [1, 0.62, 0.40, 0.26], "-o", color=RED, label="control falls outside: uplift = maximum")
ax.set_xticks(mk, ["before launch", "month 1", "month 2", "month 3"])
ax.set_ylabel("Attempts vs own level")
ax.set_title("Control effort check, cards (range from PROD history; two example lines)")
ax.legend(frameon=False, fontsize=7, loc="lower left")
save(fig, "c12_effort.png")
print("done")
