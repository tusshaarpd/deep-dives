# Swiggy financial model: can the targets be met?

> **Working paper.** The [final report](05-report.md) takes precedence where wording differs.

**Part 4. Outside-in, public data only. Actuals to Q2 FY27 (July-September 2026). Written 30 December 2026. Not investment advice, and no view on the share price.**

INR crore unless stated. GOV is order value before discounts; NOV is after discounts. We never mix them in one ratio.
**Labels:** Reported = company figure. Derived = our arithmetic. Peer = from another company. Judgement = our estimate. Every forward number is a judgement built on `model/assumptions.csv`, where each line carries its basis.
Source codes [S..] are in the brief, [SW..], [EN], [ZP] in the fact base.

## The answer
1. **The base case misses both profit targets.** Group adjusted EBITDA is **-144** in Q4 FY28, not zero. Break-even comes in **Q2 FY29**, two quarters late. FY29 profit after tax (PAT) is **-353**; the first full year of profit is FY30.
2. **The other two targets hold.** Consumer GOV grows 23.7% in FY28 and 20.8% in FY29. Cash never falls below about 10,560.
3. **On today's course the group stays loss-making until Q2 FY31.** It burns about 3,070 in FY28.
4. **Instamart's costs below contribution decide the result.** They are 802 a quarter. The Q4 FY28 target needs them near **750** if everything else follows the base case: a cut, not a cap.
5. **The targets pull against each other.** Shrinking Instamart to its dense cities meets both profit targets but drops group growth to about 16%, below the 20% goal.
6. **At the same price multiple, a sale is ahead of going alone by about 2,100 on central numbers.** It stays ahead up to a multiple of about 0.81x NOV. The price range is far wider than that gap, so set dated triggers and prepare a partner route now.

### Scenarios
| | Base | Upside | Downside | Current course |
|---|---|---|---|---|
| Group adjusted EBITDA, Q4 FY28 | **-144** | +305 | -679 | -548 |
| Group break-even quarter | **Q2 FY29** | Q3 FY28 | Not by FY31 | Q2 FY31 |
| Instamart break-even quarter | Not by FY31 | Q1 FY30 | Not by FY31 | Not by FY31 |
| PAT, FY29 | **-353** | +2,182 | -3,559 | -2,623 |
| PAT, FY30 | +1,049 | +4,811 | -3,384 | -1,878 |
| Lowest cash, and when | 10,559, Q2 FY29 | 11,954, Q2 FY28 | 427, Q4 FY31 and falling | 4,184, Q4 FY31 |
| Runway from Q4 FY28 at FY28 burn | Not binding | Not binding | 2.7 years | 2.9 years |
| Consumer GOV growth, FY28 / FY29 | 23.7% / 20.8% | 31.3% / 27.1% | 17.1% / 14.1% | 28.1% / 23.5% |

| Target we set | Base | Upside | Downside | Current course |
|---|---|---|---|---|
| EBITDA break-even by Q4 FY28 | **Missed** | Met | Missed | Missed |
| Positive PAT, full-year FY29 | **Missed** | Met | Missed | Missed |
| GOV growth of 20%+ in FY28 and FY29 | Met | Met | Missed | Met |
| Existing cash is enough | Met | Met | Barely, to FY31 only | Met |

- Base growth slips below 20% after FY29: 19.1% in FY30 and 17.1% in FY31.
- **The upside is a stretch.** Instamart's contribution reaches 33 rupees an order by Q4 FY29 and 41 by Q4 FY31. Blinkit's best quarter is 30.
- **We did not tune inputs to reach the targets.** The misses are reported as they fall out.
- Swiggy's own aspiration is about 10,000 of adjusted EBITDA in FY31 [SW8]. Our base gives 3,250 and our upside 7,820.

**How the scenarios differ.** *Current course* repeats last year's pace on every driver. *Base* adds the initiatives in section 5 and credits about half of management's per-order gains by Q4 FY28. *Upside* credits most of them. *Downside* has weak growth, flat food margin, Instamart costs growing as they did last year, and half the maximum gig-worker levy.

## 1. Definitions and baseline
| Term | Swiggy's definition | Watch for |
|---|---|---|
| Contribution | Adjusted revenue less delivery, platform-funded discounts, Instamart fulfilment and other variable costs | Marketing outside discounts sits below it |
| Costs below contribution | Contribution less adjusted EBITDA. **Derived by us** | Swiggy does not publish the split. It says "a large part" is marketing (Q4 FY26 call) |
| Adjusted EBITDA | Before other income, share-based pay and exceptional items; **leases treated as rent** | Statutory EBITDA is higher by the lease rent (184 in Q2 FY27) |
| PAT | Everything | Includes returns on cash |

### Contribution cascade, Q2 FY27
| | Food | Instamart | Out-of-home | Supply chain | New bets | Group |
|---|---|---|---|---|---|---|
| GOV | 10,054 | 9,230 | 1,508 | - | - | 20,793 |
| Adjusted revenue | 2,619 | 1,306 | 155 | 3,690 | 138 | 7,909 |
| Variable cost | -1,848 | -1,400 | -91 | n/a | n/a | |
| **Contribution** | **771** | **-93** | **63** | n/a | n/a | |
| Costs below contribution | -430 | -802 | -55 | n/a | n/a | |
| **Adjusted EBITDA** | **341** | **-895** | **8** | **-51** | **-162** | **-760** |
| Contribution, % of GOV | 7.7% | -1.0% | 4.2% | | | |
| Adjusted EBITDA, % of GOV | 3.4% | -9.7% | 0.5% | | | |

Reported, except variable cost and costs below contribution (derived). FY24-FY26 and five quarters are in `model_baseline_cascade.csv`. All periods tie to reported group EBITDA within 0.01 and revenue within 0.01.

### Why the loss grew over the year (Q2 FY26 to Q2 FY27, derived)
| Step | Crore |
|---|---|
| **Q2 FY26 adjusted EBITDA** | **-695** |
| Food: more order value at last year's margin | +111 |
| Food: better contribution margin | +34 |
| Food: higher costs below contribution | -44 |
| Instamart: more orders at last year's loss per order | -53 |
| Instamart: better contribution per order | +141 |
| Instamart: higher costs below contribution | **-134** |
| Out-of-home +2, supply chain -5 | -3 |
| New bets | **-116** |
| **Q2 FY27 adjusted EBITDA** | **-760** |

Instamart's overhead and the bets consumed 250. That is almost all of the 286 earned by food growth, food margin and better Instamart orders.

**Not possible from public data:** customer acquisition cost, lifetime value and payback. Swiggy does not publish acquisition spend, cohorts or contribution per customer. We do not estimate them.

## 2. Instamart: is the break-even point credible?
**The two readings do not conflict. They answer different questions.**
- The fact base is right about the **level**. Blinkit broke even at 53,200 of annualised NOV and Rs 30.3 an order. Put Instamart at that exact point with today's basket and overhead: it earns 796 against costs of 802. That is break-even, within 6.
- The diagnostic is right about the **plan**. The level works only if overhead stops growing. At 60,000 NOV and Rs 30, contribution is 889, so overhead may rise just **10.9%** while NOV rises 127%.
- **Our verdict: the numbers support both.** The point is reachable. The missing piece is an overhead ceiling, and the date is later than our target.

### What contribution per order is needed? (today's basket of Rs 506, derived)
| How fast overhead grows for each 1% of NOV growth | At 45,000 NOV | At 53,200 | At 60,000 | At 75,000 |
|---|---|---|---|---|
| 0 (frozen) | 36 | 31 | **27** | 22 |
| 0.13 (what the plan implies) | 39 | 33 | **30** | 25 |
| 0.30 (our base; food delivery achieved 0.28) | 42 | 38 | **35** | 30 |
| 0.50 (Blinkit, last year) | 47 | 43 | **41** | 36 |
| 0.61 (Instamart, last year) | 50 | 47 | **45** | 41 |

Formula: overhead = 802 x (NOV / 6,594)^rate, divided by orders. Full grid with bigger baskets: `model_breakeven_surface.csv`.

### Is Blinkit a fair comparison? Five differences
| Difference | Effect | Direction |
|---|---|---|
| **Starting point.** Blinkit's worst quarter in this period was Rs -13 an order; its contribution never fell below Rs 20. Instamart is at -69 and -7 | Blinkit proves the destination, not the journey | Against Swiggy |
| **Basket.** Blinkit had 547 at break-even; Instamart has 506 | Rs 30 is 5.5% of NOV for Blinkit and 5.9% for Instamart. Blinkit has not passed 5.5% in nine quarters | Against Swiggy |
| **Warehouses.** Blinkit counts warehouse and transport cost inside quick commerce [EN]. Swiggy reports a separate supply chain segment that loses 51, about 31 after the Lynks sale | If all of that served Instamart, room for overhead growth falls from 10.9% to **6.8%**. This is an upper limit, since the split is not published | Against Swiggy |
| **Owned inventory.** Blinkit already had over half of that gain in its Rs 30. Swiggy's Rs 30 excludes a further 4-5 | At Rs 34.5, overhead may rise 27.5% | For Swiggy |
| **Orders.** Blinkit counts placed orders, Swiggy completed ones | Small; not adjusted | Slightly for Swiggy |

**One more caution.** On the way into break-even, Blinkit's overhead grew *faster* than NOV (1.1% for each 1%). It fell to 0.5 only afterwards. No peer has shown the 0.13 Swiggy's plan needs.

**A detail that matters:** at a basket of 550, the same plan (60,000 and Rs 30) leaves only 2% room. Bigger baskets mean fewer orders to carry the overhead, so Rs 30 is not a fixed target.

**Timing.** In our base case NOV passes 60,000 only in Q2 FY31. Instamart then still loses about 290 a quarter: contribution is about Rs 27 an order, the basket is bigger, and overhead has reached about 1,040.

### Test for the Q3 FY27 results (due around late January)
| GOV growth on the quarter | Margin gain needed for a smaller loss | Loss if margin improves 100 basis points |
|---|---|---|
| 8% | 72 bps | 867 |
| 10% | 88 bps | 883 |
| 11.5% | 100 bps | 895 (no change) |
| 13.4% | 115 bps | 911 |
| 15% | 127 bps | 924 |

Our base case has Instamart at -866 in Q3, in line with guidance.

## 3. Base case path
| | Q2 FY27 actual | Q4 FY27 | Q2 FY28 | **Q4 FY28** | Q2 FY29 | Q4 FY29 |
|---|---|---|---|---|---|---|
| Food adjusted EBITDA | 341 | 384 | 482 | **537** | 647 | 714 |
| Food margin, % of GOV | 3.4 | 3.6 | 4.1 | **4.3** | 4.7 | 4.9 |
| Instamart NOV, annualised | 26,377 | 29,687 | 34,008 | **37,751** | 42,456 | 46,315 |
| Instamart contribution per order, Rs | -7 | 1 | 8 | **16** | 20 | 23 |
| Instamart costs below contribution | 802 | 831 | 865 | **893** | 925 | 950 |
| Instamart adjusted EBITDA | -895 | -821 | -727 | **-606** | -534 | -453 |
| Out-of-home | 8 | 12 | 23 | **30** | 42 | 53 |
| Supply chain | -51 | -30 | -27 | **-25** | -23 | -20 |
| New bets | -162 | -160 | -120 | **-80** | -65 | -50 |
| **Group adjusted EBITDA** | **-760** | **-614** | **-370** | **-144** | **+68** | **+244** |
| PAT | -922 | -792 | -560 | **-340** | -135 | +40 |
| Closing cash | 13,662 | 12,279 | 11,284 | **10,771** | 10,559 | 10,785 |

- **The brief said Instamart may lose about 500 for the group to break even. We get 462.** In the base case it loses 606.
- FY30 and FY31 are a rough extension, not a forecast.

## 4. What the base case assumes
| Driver | Now | Base, Q4 FY28 | Basis |
|---|---|---|---|
| Food GOV growth a year | 17.7% | 18% | Low end of guidance (18-20%) |
| Food contribution margin | 7.7% | 8.2% | Derived: last year's +34 bps a year |
| Food costs below contribution, growth a year | 11.5% | 9% | Derived / judgement |
| Instamart stores | 1,240 | 1,330 | Judgement; December city exits included |
| Orders per store per day | 1,192 | 1,508 | Derived: last year's 16% a year |
| Instamart per-order gains: price reversal / ads / mix and own brands / inventory / busier stores | - | 4.5 / 5 / 5 / 3.5 / 5.2 | Company claims cut by us; management plans 10 from ads and 10 from mix |
| Overhead growth for each 1% of NOV growth | 0.61 | 0.30 | Food delivery precedent, 0.28 |
| New bets | -162 | -80 | Judgement: half the spend passes a gate |
| Tax | 0 | 0 | Derived: 21,141 of unused tax losses at March 2026 (FY26 annual report) |

- **Contribution per order improves Rs 23 in six quarters.** Last year it improved 11. Its best run was 28 in five quarters. So the base case already needs a faster pace than last year.
- The full list, with all four scenarios, is in `model/assumptions.csv`.

## 5. Initiatives and the bridge from -760
**What each initiative is worth in Q4 FY28.** Base = value lost if that one initiative is removed from the base case. Low = half delivered. High = upside setting.

| Initiative | Low | **Base** | High | FY29 PAT effect |
|---|---|---|---|---|
| Instamart overhead ceiling | 54 | **105** | 158 | 655 |
| Gates on new bets | 41 | **82** | 116 | 427 |
| Ads, take rate and price discipline | 31 | **63** | 152 | 275 |
| Own brands, mix and owned inventory | 29 | **58** | 130 | 267 |
| Food delivery growth and margin, beyond trend | 11 | **22** | 112 | 136 |
| Dineout | 7 | **14** | 39 | 88 |
| Supply chain, beyond the Lynks sale | 3 | **6** | 16 | 38 |
| Store density and network | 1 | **3** | 29 | 62 |
| Simple sum | 178 | **353** | 751 | |
| Overlap between them | | **+51** | | |
| **Total against current course** | | **404** | | |

- **The overlap is positive.** With several levers on at once they reinforce each other: an overhead cap is worth more when the same orders earn more.
- **Do not add the high column.** The upside case, which runs them all together, is the right total.
- **Density looks small here for a reason.** The base case opens fewer stores but does not close many, and public data does not show store-level losses. The bigger closure plan is the focus option in section 7. Fewer openings also save about 580 of cash by Q4 FY28.

### EBITDA bridge, Q2 FY27 to Q4 FY28 (chart-ready: `model_bridge_q4fy28.csv`)
| Step | Crore |
|---|---|
| **Q2 FY27 actual** | **-760** |
| Lynks sale, already done | +20 |
| Food delivery at last year's pace | +173 |
| Instamart at last year's pace | +10 |
| Out-of-home at last year's pace | +8 |
| New bets unchanged | 0 |
| **Current course, Q4 FY28** | **-548** |
| Instamart overhead ceiling | +125 |
| Gates on new bets | +82 |
| Ads, take rate and price discipline | +66 |
| Own brands, mix and owned inventory | +61 |
| Store density and network | +29 |
| Food delivery beyond trend | +22 |
| Dineout | +14 |
| Supply chain beyond Lynks | +6 |
| **Base case, Q4 FY28** | **-144** |

The bridge shares the overlap out fairly: each step is the initiative's average value over every possible order of adding them. So the steps differ a little from the table above, and they sum exactly.

**On its own momentum Instamart improves by only 10 in six quarters.** Better orders are eaten by overhead.

## 6. What decides the outcome
| Assumption (base) | Range tested | Q4 FY28 EBITDA | Break point for zero in Q4 FY28 | Break point for positive FY29 PAT |
|---|---|---|---|---|
| **1. Instamart contribution per order** (Rs 16) | -5 / +5 | -233 / -54 | **Rs 24** | +4.1 on every quarter |
| **2. Instamart overhead** (893; 0.30 growth rate) | 0.61 / 0.13 | -249 / -91 | **about 750, 7% below today** | growth rate of 0.11 or less |
| **3. New bets** (-80) | -162 / -46 | -226 / -110 | Not reachable by bets alone | About zero spend |
| **4. Food GOV growth** (18%) | -3 / +3 points | -195 / -91 | 26% a year | About 21% in FY28 |
| **5. Food contribution margin** (8.2%) | -0.3 / +0.3 points | -181 / -106 | 9.3% | 8.8% |
| Gig-worker levy not passed on (0) | 95 / 0 a quarter | -239 / -144 | - | - |

Smaller: store cost leverage, orders per store, food overhead. Net new stores barely move EBITDA in this model. Full table: `model_sensitivity.csv`.

**No single lever is enough. This is the shortest route to the Q4 FY28 target:**
| Change, added to the base case | Q4 FY28 EBITDA | Break-even | FY29 PAT |
|---|---|---|---|
| Base case | -144 | Q2 FY29 | -353 |
| Hold Instamart overhead at today's 802 | -53 | Q1 FY29 | **+192** |
| ... and cut bets to 46 a quarter | -19 | Q1 FY29 | +330 |
| ... and lift food margin to 4.5% | **+10** | **Q4 FY28** | +469 |
| ... and Rs 3 more contribution per order | +64 | Q4 FY28 | +727 |

- **Holding overhead flat is enough on its own to make FY29 profitable.** It is the most valuable single commitment Swiggy could publish.
- That assumes no orders are lost. The next test drops that assumption.
- The diagnostic asked for the overhead ceiling under different cases. With bets at 162 and food at 4.3% it is 666. With bets at 46 and food at 4.5% it is 811 (`model_overhead_ceiling.csv`).

### What if the overhead ceiling costs orders?
Management says a large part of this overhead is marketing, so holding it flat may slow growth. We hold overhead at 802, keep everything else at base, and cut the growth in orders per store in every quarter from Q4 FY27. The size of the slowdown is a judgement; no public data shows it.

| Overhead held at 802 | NOV against base, Q4 FY28 | Q4 FY28 EBITDA | FY29 PAT | GOV growth, FY29 | Go-alone value | Sale value, same plan |
|---|---|---|---|---|---|---|
| Base plan, for reference (893) | - | -144 | -353 | 20.8% | 5,572 | 7,716 |
| No orders lost | 0% | -53 | **+192** | 20.8% | 7,282 | 8,008 |
| 0.5 points a quarter slower | -2.4% | -68 | +77 | **19.6%** | 5,712 | 7,695 |
| 1 point slower | -4.7% | -83 | **-34** | 18.5% | 4,251 | 7,387 |
| 2 points slower | -9.3% | -112 | -246 | 16.5% | 1,626 | 6,789 |

- **The growth target breaks first, then FY29 profit.** A half-point slowdown already takes growth below 20%.
- **Profit still beats the base plan in every row.** Value does not: the gain is almost gone at half a point.
- **The ceiling narrows the sale's lead but does not remove it.** With no orders lost, the gap is about 730 on the same plan, because lower losses before closing help the seller too.
- Table: `model_growth_cost_test.csv`.

**The levy risk is real.** The labour code allows 1-2% of turnover, capped at 5% of payouts [SW22, RG1]. Five percent of last quarter's 1,895 delivery cost is about 95 a quarter. Swiggy expects no material impact, and the rate is not set. If it could not be passed on, it would add two-thirds to the base case shortfall.

## 7. Instamart options
**How we compared them.** Present value of Instamart's cash flows to FY31 plus an end value, at 15% a year (13-17%). The same multiple of annualised NOV is used for a sale in FY28 and for the end value in FY31.
- **Multiple: 0.45x, range 0.2x-0.9x (peer).** Dingdong-Meituan about 0.20x, DoorDash-Instacart about 0.40x, Zepto talks about 0.7-1.2x, Zomato-Blinkit about 0.92x of GOV. These are rough: bases, dates and countries differ.
- We assume signing in Q1 FY28 and closing at the end of Q4 FY28.

| Option | Value: low | **base** | high | Net cash to FY31 | Q4 FY28 group EBITDA | Group break-even | FY29 PAT |
|---|---|---|---|---|---|---|---|
| Go alone, base case | -3,400 | **5,600** | 23,600 | -13,200 | -144 | Q2 FY29 | -353 |
| Go alone, upside case | 3,600 | **16,100** | 40,900 | -5,800 | +305 | Q3 FY28 | +2,182 |
| Go alone, current course | -6,900 | **3,500** | 24,500 | -20,000 | -548 | Q2 FY31 | -2,623 |
| Slow down and focus | -2,600 | **4,000** | 17,200 | -9,500 | **+50** | **Q4 FY28** | **+500** |
| Merge with an equal partner | -1,300 | **7,500** | 24,300 | -8,600 | -144 | Q1 FY29 | +1,127 |
| Sell | 0 | **7,700** | 22,100 | +10,200 | -144 | Q1 FY29 | +2,891 |
| Close | -5,400 | **-4,600** | -3,900 | -4,900 | +402 | Q2 FY28 | +2,075 |

Net cash is Instamart only, including sale proceeds. Sale gains and accounting losses are left out of PAT.

**How to read it**
- **A sale is ahead of the base plan by about 2,100** (7,716 against 5,572) when both use 0.45x NOV. It stays ahead at any common multiple up to about **0.81x**.
- **That lead is not certain.** The two are equal if Instamart is worth 0.51x NOV in FY31 against 0.45x in a sale now. A business nearer to profit could earn that, but we cannot show that it would.
- **Go alone wins only if the upside shows up.** On the current course, selling wins unless the common multiple is above about 0.97x.
- **Focus buys the profit targets with growth.** It closes about 260 stores and cuts overhead 20%. Group GOV growth falls to about 16%. It fails the EBITDA target if the overhead cut is only 10% (-34).
- **Closing is worst** unless Instamart would fetch less than about 0.16x.
- **Selling removes nearly half of consumer GOV.** It also risks losing shared riders, membership and app traffic. We include 80 a quarter of stranded cost, fading over two years, but no lost food orders.

### Legal limits (public sources; needs legal advice)
| Limit | Effect |
|---|---|
| Foreign-owned platforms cannot hold inventory for Indian consumers [RG4] | A foreign-controlled buyer would lose the owned-inventory gain: about 63 a quarter at Q4 FY28 volumes in our base case |
| Swiggy's 49.5% cap on foreign ownership [SW16] | Limits a large foreign investor at the parent. A deal inside the Instamart subsidiary is more practical, but must keep it Indian-controlled |
| Competition review: [150-day clock](https://elplaw.in/leadership/the-revamped-indian-merger-control-regime/); deals above [INR 2,000 crore](https://barandbench.com/news/mca-notifies-2000-crore-deal-value-threshold-mergers-combinations) can need clearance | Allow 9-12 months. Dingdong-Meituan was still pending after nine |
| Share of three-player orders, Q4 FY26 (derived) | Instamart with Blinkit: 65%. With Zepto: 54%. Both would face serious review. A buyer with a small share would be easier |

We found **no public evidence** that any partner or buyer is in talks.

### Milestones and switch points
| Quarter | NOV, annualised: plan / trip | Contribution per order: plan / trip | Costs below contribution: plan / trip | Instamart EBITDA: plan / trip |
|---|---|---|---|---|
| Q3 FY27 | 29,200 / 26,900 | -3 / -3 | 827 / 843 | -866 / -891 |
| Q4 FY27 | 29,700 / 27,300 | 1 / 0 | 831 / 858 | -821 / -863 |
| Q2 FY28 | 34,000 / 31,300 | 8 / 6 | 865 / 924 | -727 / -820 |
| Q4 FY28 | 37,800 / 34,700 | 16 / 13 | 893 / 980 | -606 / -746 |

Trip = halfway between base case and current course; for NOV, 8% below plan (judgement).

1. **Now to May 2027:** go alone, publish an overhead ceiling of about 800, and prepare a partner file. Preparing costs little and keeps the option open.
2. **After Q4 FY27 results (May 2027):** if two of the four measures are tripped, switch to focus and open partner talks.
3. **After Q2 FY28 results (about October 2027):** if tripped in two straight quarters, run a merger or sale process. It would probably close in the second half of FY29.
4. **Each quarter of delay costs about 780-970 of Instamart cash in FY28** (base case, after capex). The four cases in the fact base suggest value falls when a seller waits too long.
5. **Double down** only if contribution passes Rs 15 an order by Q2 FY28 with overhead under 850. That is close to the upside path.

## 8. From adjusted EBITDA to profit
| Base case | Q2 FY27 actual | FY28 | FY29 | FY30 |
|---|---|---|---|---|
| Adjusted EBITDA | -760 | -1,242 | 457 | 1,862 |
| Lease rent added back | 184 | 811 | 899 | 1,010 |
| Share-based pay | -194 | -749 | -740 | -759 |
| Other income | 212 | 694 | 639 | 670 |
| Depreciation | -308 | -1,284 | -1,348 | -1,445 |
| Finance cost | -54 | -236 | -259 | -289 |
| Tax and other | -2 | 0 | 0 | 0 |
| **PAT** | **-922** | **-2,006** | **-353** | **1,049** |

- **The gap is about 810 in FY29.** So PAT needs roughly 200 a quarter of adjusted EBITDA, not zero.
- **Treasury income carries the result.** Without it FY29 PAT would be about -990. It falls as cash falls: we use a 6% return on opening cash (derived: 5.9% last quarter).
- **Tax is zero because of past losses.** But they expire between 2027 and 2034. Under the old tax regime, a [minimum tax of 14% of book profit](https://globaltaxnews.ey.com/news/2026-0351) could apply. That would cost about 147 in FY30 in the base case. The new regime may avoid it. This needs a tax adviser.
- **Trap: a paper profit.** Swiggy has 6,289 of deferred tax assets not yet on its books (FY26 annual report). Booking them could create a one-off "profit". It should not count as meeting the target.
- **Trap: revenue.** Owning inventory will add the full price of goods to revenue. It will look like very fast growth. Use NOV.

## 9. Cash
- Base case cash uses: capex of 115 a quarter plus 2.5 per net new store; working capital at 15 days of added NOV. Swiggy expects no significant extra working capital, so ours is more cautious.
- Total burn from now to the low point is about 3,100.
- **Cash does not force a decision before FY31.** That is a risk in itself: nothing except the board's own triggers will stop a slow loss.

## 10. Corrections to the earlier working papers
1. **Diagnostic, "break-even point too optimistic".** Reword: the point is reachable; the overhead plan behind it is missing.
2. **Fact base, "the target is credible".** Add three limits: Blinkit started almost at break-even, had a bigger basket, and counts warehouse cost inside the segment.
3. **Fact base, overhead of Rs 62 against Rs 23.** The true gap may be wider, because part of Swiggy's warehouse cost probably sits in the supply chain segment.
4. **Brief, "about 500" of allowed Instamart loss.** It is 462 on base assumptions.
5. **"Runway of 4.8 years".** Correct arithmetic, but it includes 254 a quarter of treasury income and unexplained other items.
6. **Food at 5% of GOV.** We agree with the diagnostic's timing: 4.3% in Q4 FY28 and about 5% in H1 FY30. But it needs overhead growth of 9% a year. At last year's 11.5%, the margin is 4.7% in Q4 FY29, not 4.9%.

## 11. Limits
- We hold cost inflation per order and the gain from bigger baskets equal and opposite. If wages rise faster, contribution is lower.
- New stores run at the average, so the drag from young stores is not shown. This flatters fast expansion.
- The split of Instamart's overhead is unknown. Whether 100-250 a quarter can be cut without losing orders is the largest open question.
- Option values rest mostly on the end multiple.
- The scenarios are not probabilities.

## 12. Checks and files
| Check | Result |
|---|---|
| Python model: segments to group, EBITDA to PAT, cash roll, both bridges | 67 of 67 pass |
| Excel workbook recalculated in Excel, including 60 matches to Python | 77 of 77 pass, no error cells |
| Q2 FY27 EBITDA-to-PAT walk against reported -922 | Within 0.5 (rounding in the source) |
| Live test: overhead rate changed to 0.13 in Excel | Same answer as Python (-91) |

| File | Use |
|---|---|
| `model/run_all.sh` | Rebuilds everything in about 20 seconds |
| `model/assumptions.csv`, `options.csv`, `peer_blinkit.csv` | All inputs, with basis and evidence |
| `model/engine.py`, `03_model.py`, `04_workbook.py`, `05_recalc.ps1` | Logic, outputs, workbook, optional Excel recalculation |
| `model/swiggy_model.xlsx` | About 5,700 live formulas. Change yellow cells. Sheets starting "Py" are fixed copies |
| `data/model_*.csv` | Chart-ready tables |

**Charts for the deck:** scenario paths (`model_quarterly.csv`), bridge (`model_bridge_q4fy28.csv`), break-even grid (`model_breakeven_surface.csv`), route to target (`model_what_would_hit.csv`), cost of the ceiling in growth (`model_growth_cost_test.csv`), tornado (`model_sensitivity.csv`), options (`model_options.csv`, `model_options_by_multiple.csv`), milestones (`model_milestones.csv`).
