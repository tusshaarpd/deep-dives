# Swiggy diagnostic: where the money is made and lost

> **Working paper.** Some figures and wording here were refined later. The [final report](05-report.md#14-method-limits-and-corrections) lists the corrections and takes precedence.

**Part 2. Outside-in, public data only. As of Q2 FY27 (July-September 2026). Written 30 December 2026.**

INR crore unless stated. **Reported** = Swiggy's figure. **Derived** = our arithmetic on reported figures. **ESTIMATE** = our judgement. GOV is order value at list price before discounts; NOV is after discounts. The two are never mixed in one ratio.
"Costs below contribution" is always derived: contribution less adjusted EBITDA. Swiggy does not publish what is in it.
Sources: [S1] Q2 FY27 letter and results; [S2] KPI workbook; [S3] Q2 FY27 call; [S4] Q1 FY27 letter; [S6] Q2 FY25 letter; [S9] Q4 FY26 letter. Links are in the brief. Peers and market are in 02-fact-base.md.

## The answer
1. Swiggy has one engine and one hole: in Q2 FY27 everything except Instamart made +136 of adjusted EBITDA, and Instamart lost 895.
2. Instamart's problem has moved. From FY24 to FY26 its loss grew by 2,203, and **86% of that (1,904) came from costs below contribution**, not from losing more on each delivery.
3. Scale alone has not fixed it. Between Q2 FY25 and Q2 FY27, NOV grew 2.30x. Costs below contribution grew 2.74x and the loss per order went from 53 to 69 rupees.
4. Management's plan needs a near-identical 2.28x step, but with those costs up only about 11%.
5. Food delivery is healthy but its gains are being spent: over the last six reported quarters it added 150 a quarter, and new bets absorbed 111.

## 1. Data and reconciliation
| File | Content | Quality |
|---|---|---|
| KPI workbook [S2] | 1,217 values: 14 quarters, FY22-FY26, five segments, EBITDA-to-loss and cash walks | Good. Six blank "-" cells for FY22 out-of-home skipped |
| Letters [S1, S4, S6, S9] | Orders, cities, cost lines, guidance; 61 values copied by hand with source | Orders before Q4 FY25 are derived from rounded basket values |
| Results note 4 [S1] | Segment result before lease rent | Scanned table, read by hand; sums to the reported total |

**Result: the segments add up to the group.** 316 checks run, 312 pass. In all 19 periods, segment adjusted EBITDA and adjusted revenue sum to the group within 1 crore. Quarters sum to years. Both the loss-to-EBITDA walk and the cash walk add up within 2 crore.

The four exceptions are rounding, none above 2.1 basis points or 1 crore:
- Contribution margin: Instamart FY22 (1.0 bp), out-of-home FY23 (2.1 bp) and FY24 (1.8 bp). Annual contribution is published to two decimals in INR billion.
- Q2 FY25 adjusted revenue: 3,871.7 in the appendix, 3,872.7 in the main sheet.

**Things a reader should know**
- Q1 FY27 platform users were restated from 27.5 to 26.2 million and frequency from 3.87 to 3.92 [S2, S4]. Use the workbook.
- Orders per store per day were restated to active store-days. The Q2 FY25 letter shows 1,210; the workbook shows 1,260. Use the workbook only.
- On the Q2 call management called about 1,200 orders per store per day "the best we have ever seen" [S3]. Its own data shows 1,260 in Q2 FY25 and 1,236 in Q3 FY25.

## 2. Where the money is made and lost

### Adjusted EBITDA bridges (derived from S2)
| Change | FY24 to FY26 | Q1 FY26 to Q2 FY27 (last six reported quarters) | Q2 FY26 to Q2 FY27 (same season) |
|---|---|---|---|
| Food delivery | +1,048 | +150 | +101 |
| Instamart | -2,203 | +1 | -46 |
| Out-of-home | +202 | +3 | +2 |
| Supply chain | -5 | +11 | -5 |
| Platform innovations | -78 | -111 | **-116** |
| **Group** | **-1,036** | **+53** | **-64** |

- **Instamart explains the level of the loss. New bets explain why it got worse this year.** The year-on-year decline in bets (116) is 1.8 times the group's decline (64).
- **Instamart's quarterly loss has not moved in six reported quarters** (-896 to -895). Contribution improved by 167; costs below contribution rose by 166.
- Measured from Q4 FY25 instead, the group is 28 worse: food +129, Instamart -56, bets -126.

### Instamart per order (INR; derived, orders reported from Q4 FY25)
| | Q2 FY25 | Q4 FY25 | Q2 FY26 | Q1 FY27 | Q2 FY27 |
|---|---|---|---|---|---|
| Orders (million) | 67.8 | 88.6 | 100.8 | 114.5 | 130.3 |
| Net basket (NOV) | 423 | 400 | 485 | 508 | 506 |
| Adjusted revenue | 76 | 83 | 103 | 108 | 100 |
| Variable cost | 85 | 112 | 121 | 109 | 107 |
| **Contribution** | **-10** | **-29** | **-18** | **-1** | **-7** |
| Costs below contribution | 43 | 65 | 66 | 67 | 62 |
| **Adjusted EBITDA** | **-53** | **-95** | **-84** | **-68** | **-69** |
| Take rate on NOV | 17.9% | 20.7% | 21.2% | 21.2% | 19.8% |
| Costs below contribution, total | 293 | 580 | 668 | 762 | 802 |
| Stores (exit) | 609 | 1,021 | 1,102 | 1,171 | 1,240 |
| Orders per store per day (reported) | 1,260 | 1,190 | 1,025 | 1,089 | 1,192 |
| Orders per sq ft per day | 0.41 | 0.31 | 0.25 | 0.26 | 0.28 |

What this shows:
- **Two years and twice the network later, the unit is worse.** Orders are 1.9x, stores 2.0x. Contribution per order is 2.5 rupees better, and overhead per order is 18 rupees worse. Q2 FY25 was Instamart's best quarter before the build-out, so this is a demanding comparison, but it is the same season.
- **The last growth push lost money at the margin.** From Q1 to Q2 FY27, 15.8 million extra orders came with 78 less contribution: about -49 rupees per extra order, or -74 after costs below contribution.
- **Management's three-way split of that dip** [S1]: 100 bps of deliberate price investment, 40 bps of mix, offset by 60 bps of efficiency. We cannot verify the split.
- **Over a full year the picture is better.** Contribution rose 88 on 29.5 million more orders. Overhead took back 134.

### Food delivery
| % of GOV | FY24 | FY25 | FY26 | Q2 FY26 | Q2 FY27 |
|---|---|---|---|---|---|
| GOV growth, year on year | 14.9 | 16.5 | 20.2 | 18.8 | 17.7 |
| Take rate | 24.6 | 25.2 | 25.6 | 25.8 | 26.1 |
| Variable cost | 18.9 | 18.2 | 18.1 | 18.5 | 18.4 |
| Contribution | 5.7 | 7.1 | 7.5 | 7.3 | 7.7 |
| Costs below contribution | 5.9 | 5.1 | 4.6 | 4.5 | 4.3 |
| **Adjusted EBITDA** | **-0.2** | **2.0** | **2.9** | **2.8** | **3.4** |

- **It is the proof that overhead can be held.** From FY24 to FY26 GOV grew 40% and costs below contribution grew 10%.
- **Margin gains are slowing:** +125 bps in the year to Q2 FY26, +58 bps in the year to Q2 FY27. Contribution margin (7.7%) is about where it was in Q4 FY25 (7.8%).
- **Growth is running under guidance.** H1 FY27 GOV grew 17.5% against 18-20%. Reaching 18% for the year needs 18.4% in H2; 20% needs 22.3%. Management says September grew over 20% [S1].
- **More users, ordering less each.** Orders per user per month fell from 3.78 (FY24) to 3.41 (FY26). Food plus dine-out orders grew about 12% in Q2 while food users grew 15%.

### The smaller segments
- **Out-of-home (Dineout).** +8 in Q2 FY27, 0.5% of GOV. **Its 5% EBITDA target is above the highest contribution margin it has ever reported (4.8%).** So overhead leverage alone cannot get there. At today's overhead (3.7% of GOV) it needs a contribution margin of about 8.7%. It is 4.2% now, down from 4.8% two quarters ago.
- **Platform innovations (mostly Toing now).** Lost 162 on 138 of revenue. The loss per rupee of revenue fell from 4.6 (Q4 FY26) to 1.9 to 1.2, so efficiency is improving while the total grows. H1 loss of 294 already exceeds all of FY26 (197).
- **Supply chain.** Lost 51, of which 44 is lease rent. Management expects about 20 a quarter of improvement after the Lynks sale [S1]. The 500 consideration is Udaan-parent preference shares, not cash.

### From adjusted EBITDA to loss after tax (reported)
| | FY24 | FY25 | FY26 | Q2 FY26 | Q2 FY27 |
|---|---|---|---|---|---|
| Adjusted EBITDA | -1,836 | -1,911 | -2,871 | -695 | -760 |
| Lease rent added back | 224 | 299 | 607 | 150 | 184 |
| Share-based pay | -596 | -1,173 | -966 | -253 | -194 |
| Other income | 387 | 396 | 508 | 59 | 212 |
| Depreciation | -421 | -612 | -1,217 | -304 | -308 |
| Finance cost | -71 | -101 | -200 | -48 | -54 |
| Exceptional, associate | -37 | -14 | -14 | -1 | -2 |
| **Loss after tax** | **-2,350** | **-3,117** | **-4,154** | **-1,092** | **-922** |

- The gap narrowed from 397 to 162 a quarter in a year. **153 of that 235 came from other income**, probably returns on newly raised cash; 59 came from lower share-based pay.
- So part of the smaller headline loss is financial, not operational. Without other income, the gap is about 374.
- **Q2 FY27 loss after tax improved by 170 while adjusted EBITDA got 64 worse.** Use adjusted EBITDA to judge the business.

### Cash and runway
| Quarterly burn used | Crore | Runway |
|---|---|---|
| Q2 FY27 reported burn | 708 | 4.8 years |
| Last four quarters, including working capital | 818 | 4.2 years |
| Q2 FY27 before treasury income and "other items" | 962 | 3.6 years |
| Stress case | 1,200 | 2.8 years |

Derived: 13,662 of cash at 30 September 2026 divided by burn, held flat. Not a forecast.
- "Other items" added 167, 121 and 123 in the last three quarters, after averaging about -17 in the three before. The letters do not explain it.
- Cash came from outside: 9,931 of equity and 2,399 from the Rapido stake, both in H2 FY26. The business itself burned 2,912 in the last four quarters.
- **Watch working capital.** Trade receivables rose from 2,895 to 5,124 in a year (+77%, against revenue +36%). Trade payables rose from 1,885 to 3,558 [S1]. The two offset each other, so the cash walk shows almost nothing.

## 3. Hypothesis tests
| # | Hypothesis | Verdict | Number that decides it |
|---|---|---|---|
| 1 | Instamart break-even point is too optimistic | **Supported, not proven** | Costs below contribution may grow only 11% while NOV grows 128%. Last time NOV grew 130%, they grew 174% |
| 2 | Density beats footprint | **Undecided** | Orders per sq ft are 31% below the pre-expansion level, but orders per store explain little of margin (r = 0.30, 14 quarters) |
| 3 | Revenue per order, not delivery cost, is the main lever | **Weakened** | Last year's gain of 10.8 rupees per order: cost +13.5, revenue -2.7 |
| 4 | Food can reach 5% with 18%+ growth | **Partly supported** | At last year's pace (+58 bps) it reaches 5% in H1 FY30 and about 4.3% in Q4 FY28 |
| 5 | Bets need gates, not a ban | **Supported on size; Toing itself undecided** | Bets worsened by 116 a year on year; the group by 64 |
| 6 | Time, not cash, is the constraint | **Supported, with a caveat** | 4.8 years of cash at reported burn; 3.6 before treasury income and other items |
| 7 | Partner or sell if milestones are missed | **Undecided here** | Three of three dated targets from 2024 missed, but contribution improved 22 rupees per order from its low |

### H1. Is the break-even plan too optimistic?
**The plan** [S1, S4]: 60,000 of annualised NOV and 30 rupees of contribution per order.
**The test (derived).** At today's 506 basket that is 29.6 crore orders and 889 of contribution a quarter. Costs below contribution are already 802.

| How fast costs below contribution grow relative to NOV | Contribution needed per order |
|---|---|
| Flat | 27 |
| **0.13: what 30 rupees implies** | **30** |
| 0.28: food delivery, FY24-FY26 | 34 |
| 0.61: Instamart, last year | 45 |
| 1.0 or more: Instamart FY24-FY26 (1.12 and 1.19) | 62+ |

More evidence for the hypothesis:
- **The unit still has 37 rupees to climb**, from -7 to +30. The best run so far was 28 over five quarters, and 23 of that came from a bigger basket. The basket has been flat for four quarters (504-513).
- **The next step relies on take rate.** Adding 20 rupees of revenue at today's basket means 23.8% of NOV, against 19.8% now and a best ever of 21.2%.
- **Few places earn it today.** In Q4 FY26 the most mature city was at about 3% of GOV [S9], roughly 21 rupees on a 700 GOV basket. A quarter of stores made 3-5% in Q1 FY27 [S4].
- **It needs stores.** With no new stores, 60,000 NOV means about 2,620 orders per store per day. Swiggy starts planning a new store near 2,000 [S3].
- **The margin statement mixes bases.** Management equates 5-6% contribution margin with about 30 rupees. That holds on NOV (25-30 rupees). On GOV, the base it reports margin on, 5-6% would be 35-43 rupees.

**Evidence against it, which matters:**
- The ratio is falling: 1.5 in the year to Q2 FY26, 1.0 to Q3, then 0.4-0.6 in the last three year-on-year readings. Within those three it has edged up (0.44, 0.55, 0.61).
- Owning inventory could add 4-5 rupees per order on top of the 30 [S4]. At 34.5 rupees, allowed cost growth is 28% (ratio 0.30), about what food delivery achieved.
- Food delivery cut these costs 12% in FY24 while growing 15%. It can be done inside Swiggy.
- **So the plan is possible, but only with a cost discipline Instamart has never shown.** Swiggy publishes no overhead target. That is the gap to close.

**Timing (derived):** 60,000 NOV is 6.6 quarters away at last quarter's 13.4% growth, 8.6 at 10%, 11 at last year's pace. The earliest is about Q1 FY29, after our Q4 FY28 group target.

**Next test, Q3 FY27.** Management guides to double-digit NOV growth, about 100 bps better margin and losses past their peak [S1]. If GOV grows more than 11.5%, a 100 bps gain still leaves the loss above 895. At 13.4% it is 911. All three hold together only in a narrow window.

### H2. Density or footprint?
- **For:** stores went from 609 to 1,021 in two quarters, and cities from 54 in Q2 FY25 to 129 by Q4 FY26. Orders per store per day fell from 1,260 to 985, and variable cost per order rose from 85 to 121 rupees by Q1 FY26. Orders per sq ft track variable cost per order closely (r = -0.91; -0.73 on quarterly changes).
- **Against:** orders per store per day barely track contribution margin (r = 0.30, 0.16 on changes). Q3 FY24 and Q3 FY26 had the same throughput (about 1,040) but margins of -6.8% and -2.5% of GOV. Basket and take rate did that work.
- **Caveat:** 14 points, and basket, store size, discounts and competition all moved together. This is association, not proof.
- **Undecided** because the test needs city margins, which Swiggy does not publish. Five of its top seven cities had positive contribution in Q1 FY27 [S4], up from three in Q2 FY25 [S6]. That is slow progress even in the densest markets.

### H3. Is revenue per order the main lever?
| Window | Change in contribution per order | Basket | Take rate on NOV | Variable cost |
|---|---|---|---|---|
| FY24 to FY26 | +8.6 | +14.2 | +21.8 | -27.4 |
| Q4 FY25 (low) to Q2 FY27 | +22.1 | +21.6 | -4.1 | +4.6 |
| Q2 FY26 to Q2 FY27 | +10.8 | +4.3 | -7.0 | **+13.5** |
| Q1 to Q2 FY27 | -5.8 | -0.4 | -6.9 | +1.5 |

- The answer depends on the window. From the low point revenue led, but **through basket size, not better monetisation**.
- In the last year cost did all the work, and revenue went backwards.
- From FY24 to FY26, three quarters of the added revenue per order was absorbed by higher variable cost.
- **Restated for the next stage:** the take rate is the unproven lever, and variable cost is the lever that is working now. Two-thirds of management's plan rests on the unproven one.

### H4. Can food delivery carry the group?
- At 18% growth, Q4 FY28 food EBITDA is about 550 at last year's pace of margin gain, or 580 at the brief's 4.5%.
- **ESTIMATE of what Instamart may lose in that quarter for the group to break even** (Dineout +8, supply chain -31 after Lynks): 365 if bets stay at 162; 481 if bets return to 46; 511 if food also reaches 4.5%. **The brief's "about 500" therefore needs capped bets as well.**
- **Open risk:** September's 20%+ growth may be flattered by festival timing. An analyst raised a festive timing difference for this quarter on the call [S3]. Check October-December before relying on it.

### H5. Bets
- Returning bets to their Q2 FY26 level is worth 116 a quarter. That is 15% of the group loss: useful, not sufficient.
- **For Toing:** two of three new users are new or long dormant, users of both apps order about 25% more, and repeat-user economics are positive in the earliest cities [S1]. These are management claims without figures behind them.
- **Against:** core food growth slowed from 22.6% to about 17.5% in the two quarters when Toing scaled. Management admits "inter-play" between them [S1]. Timing is suggestive, not proof; Q1 also had supply disruptions [S4].
- **Rough size (ESTIMATE):** at a food-like take rate of 22-26%, 138 of revenue implies 530-630 of GOV a quarter. The segment's loss, which includes other pilots, would then be roughly 26-31% of GOV.

### H6 and H7
- **H6:** cash is not the near-term limit, but growth and runway use the same money. A burn of 1,200 cuts runway to 2.8 years, about the time last year's growth pace needs to reach 60,000 NOV.
- **H7:** own data cannot price a partner or a sale. It does supply a trigger. The record is poor on dates (group EBITDA, Instamart contribution, Instamart EBITDA: all missed). The reset contribution goal was touched in May 2026, though that quarter still closed at -0.2%. Instamart also has a new CEO since 3 August 2026 [S1], which argues for a short, dated window rather than an immediate exit.

## 4. Root causes
| Symptom | Root cause | Strength of evidence |
|---|---|---|
| Instamart loses about 900 a quarter | **1. Overhead has grown like a variable cost.** Costs below contribution went from 293 to 802 a quarter in two years with no published ceiling | Strong on size. The make-up is not disclosed |
| Variable cost per order jumped 42% in three quarters | **2. The network was built ahead of demand.** Floor space doubled between Q2 FY25 and Q4 FY25, and orders per sq ft are still 31% lower | Strong on timing; management agrees it burdened margins [S9]. Bigger baskets and rivals also played a part |
| Revenue per order fell 7 rupees last quarter | **3. Monetisation is weak, so growth is bought.** Take rate on NOV is no higher than six quarters ago | Medium. Fees, discounts, ads and mix are not split |
| Group loss widened though food improved | **4. No visible capital gate.** Food's gains flow into bets before Instamart's loss falls | Strong on arithmetic; internal rules unknown |
| Break-even dates keep slipping | **5. Targets cover volume and contribution, not overhead.** The largest cost block has no public target | Judgement, consistent with the numbers |

**Correlation, not cause**
- Group advertising rose from 2,712 to 4,207 in FY26 (+1,495). Instamart's costs below contribution rose by 1,225. Marketing is the likely driver, but Swiggy does not split advertising by segment.
- Fewer unprofitable users and better margins moved together from Q4 FY25. So did bigger baskets, higher store use and changed fees.
- Food users up and orders per user down may be new, lighter users joining, not existing users leaving.

## 5. Charts that tell the story
| # | Chart | Message | CSV in `data/` |
|---|---|---|---|
| 1 | Columns by quarter: Instamart against everything else | Everything except Instamart has been profitable since Q2 FY25; one business is the loss | `segment_ebitda.csv` |
| 2 | Two waterfalls: FY24-FY26 and Q2 FY26-Q2 FY27 | Instamart set the level of the loss; new bets made this year worse | `ebitda_bridges.csv` |
| 3 | Paired bars, Q2 FY25 and Q2 FY27 | NOV grew 2.3x, overhead 2.7x, and the loss per order rose | `instamart_two_year_test.csv` |
| 4 | Lines: contribution and costs below contribution per order | The delivery is nearly fixed; the overhead is not | `instamart_unit_economics.csv` |
| 5 | Bars: rupees per order needed at each overhead growth rate | 30 rupees works only if overhead stays almost flat | `instamart_breakeven_test.csv` |
| 6 | Stacked bridge by window | Since the Q4 FY25 low, basket did the early work and cost the recent work; take rate went backwards | `instamart_per_order_bridge.csv` |
| 7 | Stores (columns) and orders per sq ft (line) | Space doubled before demand did, and density has not recovered | `instamart_unit_economics.csv` |
| 8 | Food margin by layer, FY22 to Q2 FY27 | From -7.6% to 3.4%: food shows overhead can be held | `food_delivery.csv` |
| 9 | EBITDA-to-loss bridge, Q2 FY26 and Q2 FY27 | The headline loss shrank because of other income and lower share-based pay, not operations | `ebitda_to_pat.csv` |
| 10 | Closing cash and quarterly burn | Nearly five years of cash at reported burn, but it was raised, not earned | `cash.csv` |

Backups: `instamart_stores_needed.csv`, `q3_guidance_test.csv`, `other_segments.csv`, `overhead_elasticity.csv`, `density_correlation.csv`, `instamart_incremental.csv`, `group_cost_lines.csv`.

## 6. What public data cannot answer
1. What sits in Instamart's costs below contribution: marketing, people, technology or shared cost. **This is the most valuable missing number.**
2. City and store-tier margins, so whether leaving small cities helps or hurts.
3. Instamart revenue split: commission, ads, fees, own brands, platform discounts.
4. Toing's orders, repeat rate and overlap, separate from other pilots.
5. How shared costs are allocated. If food carries some Instamart cost, or the reverse, the picture shifts.
6. Quarterly food delivery orders, and margins on the 99-Store and Bolt.
7. What "other items" in the cash walk are, and why receivables grew twice as fast as revenue.

## 7. Questions passed to the financial model
1. Build the break-even surface with **overhead growth as its own axis**, beside NOV and contribution per order. Test 27, 30, 34.5, 45.
2. What overhead ceiling, in crore a quarter, makes Q4 FY28 group break-even work?
3. Run group cases with food at 4.3% and 4.5%, and bets at 162 and 46.
4. Model other income falling as cash falls, for the FY29 profit target.
5. Test Q3 FY27 guidance: which GOV growth and margin pairs reduce the absolute loss?

## Method and reproduction
- `model/run_all.sh` rebuilds every CSV in seconds from the workbook in `inputs/filings/`. `01_extract.py` keeps the source sheet and cell for each value; `02_diagnose.py` reconciles and analyses. `data/diagnose_log.txt` holds the full output.
- `data/letter_data.csv` is hand-copied from the letters, with source noted on each row.
- The basket and take-rate split uses average weights. The cost ratio is growth in costs below contribution against growth in scale, both in logs.
- Orders per sq ft uses average opening and closing floor area, so it is approximate in fast-expansion quarters.

DIAGNOSTIC: COMPLETE
