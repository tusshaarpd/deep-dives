"""Draw every chart in the report from the CSVs. Usage: python 06_charts.py ../data ../charts"""
import csv, sys, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

D, O = sys.argv[1], sys.argv[2]
os.makedirs(O, exist_ok=True)
INK, MUTE, GRID = "#191919", "#666666", "#e4e4e4"
BLUE, ORANGE, AQUA, GREY = "#257de0", "#f47230", "#00b894", "#a9a9a9"
YELLOW = "#f2a600"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11, "text.color": INK, "axes.labelcolor": MUTE,
                     "xtick.color": MUTE, "ytick.color": MUTE, "axes.edgecolor": GRID, "axes.spines.top": False,
                     "axes.spines.right": False, "axes.spines.left": False, "ytick.major.size": 0, "xtick.major.size": 0})

def rows(name):
    with open(os.path.join(D, name + ".csv"), encoding="utf-8") as f:
        return list(csv.DictReader(f))

def q(p):                       # Q2FY27 -> Q2 FY27
    return p.replace("FY", " FY") if p.startswith("Q") else p

def num(v, plus=True):
    v = round(v)
    return ("+" if v > 0 and plus else "-" if v < 0 else "") + f"{abs(v):,}"

def frame(title, sub, src, size=(11, 6.2), n=1, **kw):
    fig, ax = plt.subplots(1, n, figsize=size, **kw)
    fig.subplots_adjust(top=0.80, bottom=0.14, left=0.07, right=0.97)
    fig.text(0.03, 0.955, title, fontsize=15.5, fontweight="bold", va="top")
    fig.text(0.03, 0.885, sub, fontsize=11, color=MUTE, va="top")
    fig.text(0.03, 0.02, src, fontsize=8.5, color=MUTE)
    return fig, ax

def save(fig, name):
    fig.savefig(os.path.join(O, name + ".png"), dpi=160, facecolor="white"); plt.close(fig)

def grid(ax, axis="y"):
    ax.grid(axis=axis, color=GRID, lw=0.8); ax.set_axisbelow(True)

SRC = "Source: Swiggy KPI workbook, Q2 FY27. "
IND = "Independent analysis of public data. Not investment advice."

# 1 Instamart against everything else
r = [x for x in rows("segment_ebitda") if x["basis"] == "quarter"]
fig, ax = frame("One business is the loss: everything except Instamart\nhas made money since Q2 FY25", "",
                SRC + "'Everything else' is derived. " + IND)
fig.text(0.03, 0.845, "Adjusted EBITDA by quarter, ₹ crore", fontsize=11, color=MUTE, va="top")
fig.subplots_adjust(top=0.76)
X = range(len(r)); im = [float(x["quick_commerce"]) for x in r]; ex = [float(x["group_ex_instamart"]) for x in r]
ax.bar([i - .2 for i in X], im, .37, color=ORANGE, label="Instamart")
ax.bar([i + .2 for i in X], ex, .37, color=BLUE, label="Everything else")
ax.axhline(0, color=MUTE, lw=1); grid(ax)
ax.set_xticks(list(X), [q(x["period"]).replace(" ", "\n") for x in r])
ax.set_ylim(-1050, 330); i = len(r) - 1
ax.text(i - .2, im[i] - 22, num(im[i]), ha="center", va="top", fontweight="bold"); ax.text(i + .2, ex[i] + 18, num(ex[i]), ha="center", fontweight="bold")
ax.legend(frameon=False, loc="lower left", ncols=2); save(fig, "01_instamart_vs_rest")

# waterfall helper
def fall(ax, items, fs=10):      # (label, value, kind) kind: total or step
    run = 0; lo = hi = 0
    for i, (l, v, k) in enumerate(items):
        if k == "total":
            b, h, c = 0, v, GREY; run = v
        else:
            b, h, c = run, v, BLUE if v >= 0 else ORANGE; run += v
        ax.bar(i, h, .66, bottom=b, color=c)
        a, z = min(b, b + h), max(b, b + h); lo, hi = min(lo, a), max(hi, z)
        items[i] = (l, v, k, a, z)
    pad = (hi - lo) * .015
    for i, (l, v, k, a, z) in enumerate(items):
        up = v >= 0 and k == "step"
        ax.text(i, z + pad if up else a - pad, num(v, k == "step"), ha="center", va="bottom" if up else "top", fontsize=fs, fontweight="bold")
    ax.set_ylim(lo - (hi - lo) * .1, hi + (hi - lo) * .07); ax.axhline(0, color=MUTE, lw=1); grid(ax)
    ax.set_xticks(range(len(items)), [x[0] for x in items], fontsize=fs - .5)

NAMES = {"quick_commerce": "Instamart", "platform_innovations": "New\nbets", "supply_chain": "Supply\nchain", "out_of_home": "Dineout,\nevents", "food_delivery": "Food\ndelivery"}
seg = {x["period"]: x for x in rows("segment_ebitda")}
fig, axs = frame("Instamart set the size of the loss; new bets made this year worse", "Change in group adjusted EBITDA, ₹ crore. Blue = helped, orange = hurt",
                 SRC + "Changes are derived. " + IND, size=(12.5, 6.2), n=2)
for ax, (a, b) in zip(axs, (("FY24", "FY26"), ("Q2FY26", "Q2FY27"))):
    it = [(q(a), float(seg[a]["group"]), "total")]
    it += [(NAMES[k], float(seg[b][k]) - float(seg[a][k]), "step") for k in NAMES]
    it += [(q(b), float(seg[b]["group"]), "total")]
    fall(ax, it); ax.set_title(f"{q(a)} to {q(b)}", loc="left", fontsize=12, color=INK)
save(fig, "02_loss_bridges")

# 3 two-year test
t = {x["metric"]: x for x in rows("instamart_two_year_test")}
fig, axs = frame("Order value grew 2.3 times and overhead 2.7 times,\nso each order now loses more", "", SRC + "Overhead is derived: contribution less adjusted EBITDA. " + IND, size=(11.5, 6.2), n=3)
fig.subplots_adjust(top=0.70, wspace=.25)
fig.text(0.03, 0.845, "Instamart, Q2 FY25 against Q2 FY27", fontsize=11, color=MUTE, va="top")
for ax, (k, l) in zip(axs, (("nov_cr", "Order value after discounts\n₹ crore a quarter"), ("below_cost_cr", "Overhead\n₹ crore a quarter"), ("adj_ebitda", "Loss per order\n₹"))):
    v = [abs(float(t[k]["Q2FY25"])), abs(float(t[k]["Q2FY27"]))]
    ax.bar([0, 1], v, .55, color=[GREY, ORANGE]); ax.set_xticks([0, 1], ["Q2 FY25", "Q2 FY27"]); ax.set_yticks([]); ax.set_ylim(0, v[1] * 1.2)
    for i in (0, 1): ax.text(i, v[i] + v[1] * .02, f"{v[i]:,.0f}", ha="center", fontweight="bold", fontsize=13)
    ax.set_title(f"{l}\n{v[1] / v[0]:.1f} times", loc="left", fontsize=11.5)
save(fig, "03_two_year_test")

# 4 scenarios
m = [x for x in rows("model_quarterly") if "group" in x["line"] and "ebitda" in x["line"]]
line = sorted({x["line"] for x in m})[0]
Q = [k for k in m[0] if k.startswith("Q")]
fig, ax = frame("The base plan breaks even two quarters late;\ntoday's course takes until FY31", "", "Our estimates, not Swiggy guidance. Q2 FY27 is reported. " + IND)
fig.text(0.03, 0.845, "Group adjusted EBITDA by quarter, ₹ crore", fontsize=11, color=MUTE, va="top"); fig.subplots_adjust(top=0.76, right=0.86)
start = float(seg["Q2FY27"]["group"]); ends = []
for s, l, c in (("upside", "Upside", AQUA), ("base", "Base plan", BLUE), ("current", "Today's course", ORANGE), ("downside", "Downside", YELLOW)):
    x = next(z for z in m if z["scenario"] == s and z["line"] == line); y = [start] + [float(x[k]) for k in Q]
    ax.plot(range(len(y)), y, color=c, lw=3 if s == "base" else 2, label=l); ax.text(len(y) - .8, y[-1], l, va="center", fontweight="bold" if s == "base" else None)
    if s == "base":
        i = Q.index("Q4FY28") + 1; ax.plot(i, y[i], "o", ms=9, color=c, mec="white", mew=2); ax.annotate(num(y[i]), (i, y[i]), (i + .25, y[i] - 230), fontweight="bold")
i = Q.index("Q4FY28") + 1; ax.axvline(i, color=MUTE, lw=1, ls=(0, (4, 3))); ax.text(i - .15, ax.get_ylim()[1] * .93, "Our target date:\nQ4 FY28", ha="right", va="top", color=MUTE)
ax.axhline(0, color=INK, lw=1); grid(ax); lab = ["Q2FY27"] + Q
ax.set_xticks(range(0, len(lab), 2), [q(z).replace(" ", "\n") for z in lab[::2]]); save(fig, "04_scenarios")

# 5 what it takes
w = {x["case"]: float(x["group_ebitda_Q4FY28"]) for x in rows("model_what_would_hit")}
seq = [("Base plan", "Base case"), ("Hold Instamart\noverhead at 802", "Overhead held flat at today"), ("Also cut new bets\nto 46 a quarter", "Overhead flat + bets 46"), ("Also lift food margin\nto 4.5% (now 3.4%)", "Overhead flat + bets 46 + food 4.5%")]
fig, ax = frame("Three things must go right together, and even then\nonly 10 crore is spare", "", "Our estimates, assuming no orders are lost. " + IND)
fig.text(0.03, 0.845, "Group adjusted EBITDA in Q4 FY28, ₹ crore. Each step is added to the one before", fontsize=11, color=MUTE, va="top"); fig.subplots_adjust(top=0.76)
v = [w[k] for _, k in seq]
ax.bar(range(4), v, .55, color=[GREY, BLUE, BLUE, BLUE]); ax.axhline(0, color=INK, lw=1); grid(ax); ax.set_ylim(-170, 40)
for i, a in enumerate(v): ax.text(i, a + (3 if a > 0 else -3), num(a), ha="center", va="bottom" if a > 0 else "top", fontweight="bold", fontsize=13)
ax.set_xticks(range(4), [l for l, _ in seq]); ax.tick_params(axis="x", pad=8); save(fig, "05_what_it_takes")

# 6 break-even contribution
b = [x for x in rows("instamart_breakeven_test") if x["net_basket"].startswith("506")]
g = lambda e: float(next(x for x in b if x["overhead_elasticity"] == e)["contribution_per_order_needed"])
bl = float(next(x for x in rows("model_breakeven_surface") if x["annualised_nov"] == "60000" and x["overhead_elasticity"] == "0.5")["contribution_per_order_needed"])
it = [("Not at all", g("0.0")), ("As Swiggy's plan implies", g("0.12565")), ("As food delivery did, FY24-FY26", g("0.28")), ("As Blinkit's did last year", bl), ("As Instamart's did last year", g("0.61"))]
fig, ax = frame("Thirty rupees an order is enough only if overhead stays almost flat", "Contribution Instamart needs per order to break even at ₹60,000 crore of yearly order value, by how fast overhead grows", "Derived from Swiggy and Eternal disclosures. Instamart earned -₹7 an order in Q2 FY27. " + IND, size=(11, 5.6))
fig.subplots_adjust(left=.27); y = range(len(it))[::-1]
ax.barh(list(y), [a for _, a in it], .55, color=[GREY, BLUE, GREY, GREY, ORANGE]); ax.set_yticks(list(y), [l for l, _ in it], color=INK); ax.set_xticks([])
for k, (_, a) in zip(y, it): ax.text(a + .6, k, f"₹{a:.0f}", va="center", fontweight="bold", fontsize=13)
save(fig, "06_breakeven_per_order")

# 7 options
o = {x["option"]: x for x in rows("model_options")}
O7 = [("Today's course", "Go alone (current course)", "Yes"), ("Go alone (base plan)", "Go alone (base case)", "Yes"), ("Slow down and focus", "Slow down and focus", "No"), ("Merge, equal partner", "Merge with an equal partner", "No"), ("Sell", "Sell", "No"), ("Close", "Close", "No")]
fig, ax = frame("No option delivers profit on time, 20% growth and the best value together", "What each future for Instamart means against our targets, ₹ crore", "Our estimates. Value = present value of Instamart's cash flows plus an end value, at 0.2-0.9 times order value. Not a valuation of Swiggy. " + IND, size=(13, 6.2))
fig.subplots_adjust(left=.54, top=.74, bottom=.12); n = len(O7)
for k, (l, key, gr) in enumerate(O7):
    y = n - 1 - k; x = o[key]; e, p = float(x["group_ebitda_Q4FY28"]), float(x["group_pat_FY29"]); a, c, z = (float(x["npv_" + s]) for s in ("low", "base", "high"))
    ax.plot([a, z], [y, y], color="#b6d5f8", lw=9, solid_capstyle="round"); ax.plot(c, y, "o", ms=11, color=BLUE, mec="white", mew=2); ax.text(c, y + .27, num(round(c, -2), False), ha="center", fontweight="bold")
    T = ax.get_yaxis_transform()
    ax.text(-1.12, y, l, transform=T, va="center", fontweight="bold")
    for px, txt, ok in ((-.60, num(e), e >= 0), (-.36, num(p), p >= 0), (-.13, gr, gr == "Yes")):
        ax.text(px, y, ("✓ " if ok else "✗ ") + txt, transform=T, va="center", ha="center", color=INK, fontweight="bold" if ok else None,
                bbox=dict(boxstyle="round,pad=.35", fc="#dff3e2" if ok else "#fbe6dc", ec="none"))
for px, h in ((-.60, "Q4 FY28\nadj. EBITDA"), (-.36, "FY29 profit\nafter tax"), (-.13, "20%+\ngrowth"), (.5, "Value of the option: low, central, high")):
    ax.text(px, n - .35, h, transform=ax.get_yaxis_transform(), ha="center", va="bottom", color=MUTE)
ax.set_yticks([]); ax.set_ylim(-.5, n - .4); ax.axvline(0, color=MUTE, lw=1); grid(ax, "x"); ax.xaxis.set_major_formatter(lambda v, _: f"{v:,.0f}"); save(fig, "07_options")

# 8 bridge
B = rows("model_bridge_q4fy28"); st = {x["step"]: float(x["inr_cr"]) for x in B}
drift = sum(float(x["inr_cr"]) for x in B if x["type"] == "current course")
f = lambda s: next(v for k, v in st.items() if k.startswith(s))
it = [("Q2 FY27\nactual", f("Q2 FY27"), "total"), ("Already\nunder way", drift, "step"), ("Today's\ncourse", f("Current course"), "total")]
it += [(l, f(k), "step") for l, k in (("Overhead\nceiling", "Instamart overhead"), ("Gates on\nbets", "Gates"), ("Ads and\npricing", "Ads"), ("Own brands,\nstock", "Own brands"), ("Store\ndensity", "Store density"), ("Food\ndelivery", "Food delivery growth"), ("Dineout", "Dineout"), ("Supply\nchain", "Supply chain (beyond"))]
it += [("Q4 FY28\nbase plan", f("Base case"), "total")]
fig, ax = frame("Eight initiatives close 404 of the gap and still leave 144", "Group adjusted EBITDA, ₹ crore a quarter", "Our estimates, not Swiggy guidance. " + IND, size=(13, 6.2)); fall(ax, it); save(fig, "08_bridge")

# 9 tests
M = {x["quarter"]: x for x in rows("model_milestones")}
fig, ax = frame("Two dated tests decide Instamart's future: May 2027 and October 2027", "If two of the four measures are worse than the trip level, change course", "Our estimates. Order value is after discounts, annualised. " + IND, size=(12, 5.4))
ax.axis("off"); ax.set_xlim(0, 12); ax.set_ylim(0, 6.4)
for x0, h in ((3.9, "TEST 1: May 2027\n(results for Q4 FY27)"), (8.1, "TEST 2: October 2027\n(results for Q2 FY28)")):
    ax.text(x0 + 1.7, 6.35, h, ha="center", va="top", fontweight="bold"); ax.text(x0 + .7, 5.15, "Plan", ha="center", color=MUTE); ax.text(x0 + 2.7, 5.15, "Trip level", ha="center", color=MUTE)
def show(k, v): return f"₹{v:.1f}".replace("₹-", "-₹") if k == "contribution_per_order" else num(v, False)
for i, (k, l, s) in enumerate((("nov", "Order value, ₹ crore a year", "below"), ("contribution_per_order", "Contribution per order", "below"), ("overhead", "Overhead, ₹ crore a quarter", "above"), ("im_ebitda", "Instamart adj. EBITDA, ₹ crore", "below"))):
    y = 4.35 - i * 1.15; ax.axhline(y + .55, color=GRID, lw=1); ax.text(0, y, l, va="center")
    for x0, qq in ((3.9, "Q4FY27"), (8.1, "Q2FY28")):
        ax.text(x0 + .7, y, show(k, float(M[qq][k + "_plan"])), ha="center", va="center", fontsize=13, fontweight="bold")
        ax.text(x0 + 2.7, y, s + " " + show(k, float(M[qq][k + "_trip"])), ha="center", va="center", fontsize=13, fontweight="bold", bbox=dict(boxstyle="round,pad=.35", fc="#fbe6dc", ec="none"))
save(fig, "09_tests"); print("charts written:", len(os.listdir(O)), "| scenario line:", line)
