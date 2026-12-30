"""Reconcile and diagnose. Run after 01: python -I 02_diagnose.py <data_dir>
Reads kpi_tidy.csv (workbook) and letter_data.csv (hand-copied from letters). Writes the chart CSVs. INR crore unless named."""
import sys, csv, os, math
D = sys.argv[1]
V, SRC = {}, {}
for r in csv.DictReader(open(os.path.join(D, 'kpi_tidy.csv'), encoding='utf-8')):
    k = (r['segment'], r['metric'], r['period'])
    V[k] = float(r['value_inr_cr'] or r['value'])
L = {(r['segment'], r['metric'], r['period']): float(r['value'])
     for r in csv.DictReader(open(os.path.join(D, 'letter_data.csv'), encoding='utf-8'))}
Q = [f'Q{q}FY{y}' for y in (24, 25, 26, 27) for q in (1, 2, 3, 4)][:14]
FY = ['FY22', 'FY23', 'FY24', 'FY25', 'FY26']
SEG = ['food_delivery', 'quick_commerce', 'out_of_home', 'supply_chain', 'platform_innovations']
g = lambda s, m, p, d=None: V.get((s, m, p), d)
eb = lambda s, p: g(s, 'adjusted_ebitda', p, 0.0)
grp = lambda p: g('platform', 'consolidated_adjusted_ebitda', p)
rev = lambda s, p: g(s, 'revenue' if s == 'supply_chain' else 'adjusted_revenue', p, 0.0)
qof = lambda fy: [f'Q{i}{fy}' for i in (1, 2, 3, 4)]
DAYS = {}
for p in Q:
    q, y = int(p[1]), 2000 + int(p[4:])
    DAYS[p] = {1: 91, 2: 92, 3: 92, 4: 91 if y % 4 == 0 else 90}[q]

def out(name, head, rows):
    with open(os.path.join(D, name), 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f); w.writerow(head)
        for r in rows: w.writerow([round(x, 5) if isinstance(x, float) else x for x in r])
def show(t, head, rows, nd=2):
    print('\n##', t); print(' | '.join(map(str, head)))
    for r in rows: print(' | '.join(f'{x:.{nd}f}' if isinstance(x, float) else str(x) for x in r))

# ---------- 1 reconciliation ----------
R = []
def chk(test, p, calc, rep, tol):
    if calc is None or rep is None: return
    d = calc - rep; R.append([test, p, calc, rep, d, abs(d) / abs(rep) * 100 if rep else 0.0, 'ok' if abs(d) <= tol else 'DIFF'])
B2C = SEG[:3]
for p in Q + FY:
    chk('segment adj EBITDA sum = group', p, sum(eb(s, p) for s in SEG), grp(p), 1)
    chk('segment adj revenue sum = group', p, sum(rev(s, p) for s in SEG), g('platform', 'consolidated_adjusted_revenue', p), 1)
    chk('B2C GOV sum', p, sum(g(s, 'gov', p, 0.0) for s in B2C), g('platform', 'b2c_gov', p), 1)
    chk('B2C adj EBITDA sum', p, sum(eb(s, p) for s in B2C), g('platform', 'b2c_adjusted_ebitda', p), 1)
    for s in B2C:
        if g(s, 'gov', p): 
            chk(f'{s} contribution margin', p, g(s, 'contribution', p) / g(s, 'gov', p) * 1e4, g(s, 'contribution_margin_pct_gov', p) * 1e4, 1)
            chk(f'{s} EBITDA margin', p, eb(s, p) / g(s, 'gov', p) * 1e4, (g(s, 'adjusted_ebitda_pct_gov', p) or 0) * 1e4, 1)
for fy in FY[2:]:
    for (s, m) in sorted({(k[0], k[1]) for k in V if k[1] in ('gov', 'nov', 'adjusted_revenue', 'revenue', 'contribution', 'adjusted_ebitda') and k[0] in SEG}):
        if all(g(s, m, q) is not None for q in qof(fy)): chk(f'4 quarters = year: {s} {m}', fy, sum(g(s, m, q) for q in qof(fy)), g(s, m, fy), 1.5)
    chk('4 quarters = year: group adj EBITDA', fy, sum(grp(q) for q in qof(fy)), grp(fy), 1.5)
AP = ['FY24', 'FY25', 'FY26'] + Q[4:]
r_ = lambda m, p: g('recon_ebitda', m, p, 0.0)
for p in AP:
    tot = sum(r_(m, p) for m in ('profit_for_the_period_year', 'add_tax_expense', 'add_finance_costs', 'add_depreciation_and_amortisation_expense', 'less_other_income',
              'add_share_based_payments', 'add_exceptional_items', 'add_share_in_net_loss_of_an_associate', 'less_rental_expenses_pertaining_to_ind_as_116_leases'))
    chk('PAT to adj EBITDA walk adds up', p, tot, r_('adjusted_ebitda', p), 2)
    chk('appendix adj EBITDA = segment sheet', p, r_('adjusted_ebitda', p), grp(p), 1)
    chk('appendix adj revenue = segment sheet', p, g('recon_revenue', 'adjusted_revenue', p), g('platform', 'consolidated_adjusted_revenue', p), 1)
    c = lambda m: g('cash_walk', m, p, 0.0)
    burn = sum(c(m) for m in ('adjusted_ebitda', 'add_treasury_income_realised', 'less_capital_expenditure_incurred', 'less_loan_movement', 'add_other_items'))
    chk('cash burn walk adds up', p, burn, c('cash_surplus'), 2)
    chk('closing cash walk adds up', p, c('cash_surplus') + c('add_decrease_in_working_capital') + c('add_net_proceeds_from_capital_raises') + c('add_divestment') + c('add_opening_cash_balance'), c('consolidated_closing_cash_balance'), 2)
for m in ('advertising_promotion', 'delivery_related', 'employee_expense'):
    chk(f'letters: 4 quarters = year {m}', 'FY26', sum(L['group', m, q] for q in qof('FY26')), L['group', m, 'FY26'], 1.5)
for p in FY[2:]:
    chk('orders: food + instamart + out-of-home = B2C', p, g('food_delivery', 'total_orders', p) + g('quick_commerce', 'total_orders', p) + g('out_of_home', 'total_transactions', p), g('platform', 'b2c_total_orders', p), .1)
for p in ('Q1FY27', 'Q2FY27'):
    chk('hand-read segment results = workbook segment result', p, sum(L[x, 'segment_result_pre_lease_rent', p] for x in SEG), r_('swiggy_consolidated_segment_results', p), 1)
for p in ['FY26']:
    chk('letter Instamart orders = annual', p, sum(L['quick_commerce', 'orders', q] for q in qof(p)), g('quick_commerce', 'total_orders', p), .3)
out('reconciliation.csv', 'test period calculated reported difference diff_pct status'.split(), R)
bad = [r for r in R if r[-1] == 'DIFF']
print(len(R), 'checks,', len(bad), 'outside tolerance'); show('exceptions', ['test', 'period', 'calc', 'rep', 'diff', 'diff%', 'st'], bad)

# ---------- 2 segment view and bridges ----------
rows = [[p, 'annual' if p in FY else 'quarter'] + [eb(s, p) for s in SEG] + [grp(p), grp(p) - eb('quick_commerce', p)] for p in FY + Q]
h = ['period', 'basis'] + SEG + ['group', 'group_ex_instamart']; out('segment_ebitda.csv', h, rows); show('segment adj EBITDA', h, rows, 0)
B = []
for a, b in (('FY24', 'FY26'), ('FY24', 'FY25'), ('FY25', 'FY26'), ('Q4FY25', 'Q2FY27'), ('Q1FY26', 'Q2FY27'), ('Q2FY26', 'Q2FY27'), ('Q1FY27', 'Q2FY27'), ('Q2FY25', 'Q2FY27')):
    for s in SEG:
        dc = (g(s, 'contribution', b) - g(s, 'contribution', a)) if g(s, 'contribution', a) is not None else ''
        d = eb(s, b) - eb(s, a)
        B.append([f'{a} to {b}', s, d, dc, (d - dc) if dc != '' else ''])
    B.append([f'{a} to {b}', 'group', grp(b) - grp(a), '', ''])
h = ['bridge', 'segment', 'change_adj_ebitda', 'of_which_contribution', 'of_which_costs_below_contribution']
out('ebitda_bridges.csv', h, B); show('bridges', h, B, 0)

# ---------- 3 Instamart unit economics ----------
qc = 'quick_commerce'; O = {}
for p in Q:
    if (qc, 'orders', p) in L: O[p] = L[qc, 'orders', p]
    elif (qc, 'aov_gov', p) in L: O[p] = g(qc, 'gov', p) * 10 / L[qc, 'aov_gov', p]
O['Q1FY24'] = g(qc, 'total_orders', 'FY24') - sum(O[f'Q{i}FY24'] for i in (2, 3, 4))
O['Q3FY25'] = g(qc, 'total_orders', 'FY25') - sum(O[f'Q{i}FY25'] for i in (1, 2, 4))
for p in FY: O[p] = g(qc, 'total_orders', p)
U = {}
for p in FY + Q:
    o = O[p]; f = lambda x: x * 10 / o      # Rs crore / million orders x 10 = Rs per order
    G, N, A, C, X = (g(qc, m, p) for m in ('gov', 'nov', 'adjusted_revenue', 'contribution', 'adjusted_ebitda'))
    U[p] = dict(orders_mn=o, aov_gov=f(G), naov=f(N), adj_rev=f(A), var_cost=f(A - C), contribution=f(C), below_cost=f(C - X), adj_ebitda=f(X),
                take_nov=A / N * 100, take_gov=A / G * 100, below_cost_cr=C - X, below_pct_nov=(C - X) / N * 100, cm_gov=C / G * 100, cm_nov=C / N * 100,
                ebitda_nov=X / N * 100, var_nov=(A - C) / N * 100, discount_gov=(1 - N / G) * 100,
                stores=g(qc, 'active_dark_stores', p), ospd=g(qc, 'orders_dark_store_day', p) or '', freq=o / g(qc, 'average_monthly_transacting_users', p) / (12 if p in FY else 3),
                orders_sqft_day=(o * 1e6 / DAYS[p] / (sum(g(qc, 'active_dark_store_area', x) for x in ([Q[Q.index(p)-1], p] if Q.index(p) else [p])) / (2 if Q.index(p) else 1) * 1e6)) if p in Q else '',
                sqft_per_store=(g(qc, 'active_dark_store_area', p) * 1e6 / g(qc, 'active_dark_stores', p)) if p in Q else '')
h = ['period'] + list(U['FY26']); rows = [[p] + list(U[p].values()) for p in FY + Q]
out('instamart_unit_economics.csv', h, rows); show('Instamart unit economics', h, rows, 1)
O_src = {p: 'letter (reported)' if (qc, 'orders', p) in L else 'derived' for p in Q}

# contribution per order change: basket v take rate v variable cost (average-weights split)
W = []
for a, b in (('Q4FY25', 'Q1FY27'), ('Q4FY25', 'Q2FY27'), ('Q2FY25', 'Q2FY27'), ('Q2FY26', 'Q2FY27'), ('Q1FY27', 'Q2FY27'), ('FY24', 'FY26')):
    x, y = U[a], U[b]
    bas = (y['naov'] - x['naov']) * (x['take_nov'] + y['take_nov']) / 200; tk = (y['take_nov'] - x['take_nov']) / 100 * (x['naov'] + y['naov']) / 2
    W.append([f'{a} to {b}', y['contribution'] - x['contribution'], bas, tk, -(y['var_cost'] - x['var_cost'])])
h = ['bridge', 'change_contribution_per_order', 'basket_effect', 'take_rate_effect', 'variable_cost_effect']
out('instamart_per_order_bridge.csv', h, W); show('Instamart per order bridge', h, W, 1)
I = []
for a, b in (('Q1FY27', 'Q2FY27'), ('Q2FY26', 'Q2FY27'), ('FY25', 'FY26'), ('FY24', 'FY25')):
    dO = O[b] - O[a]; dc = g(qc, 'contribution', b) - g(qc, 'contribution', a); de = eb(qc, b) - eb(qc, a)
    I.append([f'{a} to {b}', dO, dc, dc - de, de, dc * 10 / dO, de * 10 / dO])
h = ['bridge', 'extra_orders_mn', 'change_contribution', 'change_costs_below', 'change_adj_ebitda', 'contribution_per_extra_order', 'ebitda_per_extra_order']
out('instamart_incremental.csv', h, I); show('incremental economics', h, I, 1)

# ---------- 4 overhead elasticity and break-even ----------
E = []
def el(s, base, a, b):
    ov = lambda p: g(s, 'contribution', p) - eb(s, p); x = math.log(g(s, base, b) / g(s, base, a)); y = math.log(ov(b) / ov(a))
    E.append([s, base.upper(), f'{a} to {b}', ov(a), ov(b), (ov(b) / ov(a) - 1) * 100, (g(s, base, b) / g(s, base, a) - 1) * 100, y / x])
for a, b in (('FY24', 'FY25'), ('FY25', 'FY26'), ('Q2FY25', 'Q2FY26'), ('Q3FY25', 'Q3FY26'), ('Q4FY25', 'Q4FY26'), ('Q1FY26', 'Q1FY27'), ('Q2FY26', 'Q2FY27'), ('Q4FY25', 'Q2FY27'), ('Q2FY25', 'Q2FY27')): el(qc, 'nov', a, b)
for a, b in (('FY23', 'FY24'), ('FY24', 'FY25'), ('FY25', 'FY26'), ('FY24', 'FY26'), ('Q2FY26', 'Q2FY27')): el('food_delivery', 'gov', a, b)
h = ['segment', 'scale_base', 'window', 'costs_below_start', 'costs_below_end', 'cost_growth_pct', 'scale_growth_pct', 'elasticity']
out('overhead_elasticity.csv', h, E); show('costs below contribution: growth v scale', h, E, 2)

p = 'Q2FY27'; T = 15000.0; N = g(qc, 'nov', p); F = U[p]['below_cost_cr']; mult = T / N
K = []
for basket in (U[p]['naov'], 550.0, 600.0):
    o_t = T * 10 / basket
    for e in (0.0, 0.125, 0.28, 0.40, 0.61, 1.0):
        cost = F * mult ** e; K.append([basket, o_t / 10, e, cost, (cost / F - 1) * 100, cost * 10 / o_t])
    for c in (30.0, 34.5):
        pool = c * o_t / 10; K.append([basket, o_t / 10, math.log(pool / F) / math.log(mult), pool, (pool / F - 1) * 100, c])
h = ['net_basket', 'orders_crore_qtr', 'overhead_elasticity', 'costs_below_qtr', 'growth_vs_Q2FY27_pct', 'contribution_per_order_needed']
out('instamart_breakeven_test.csv', h, K); show(f'break-even at 60,000 NOV (x{mult:.3f})', h, K, 2)
print('quarters to 15,000/qtr NOV at 13.4%, 10%, 7.75%(34.8% pa):', [round(math.log(mult) / math.log(1 + x), 1) for x in (.1336, .10, 1.348 ** .25 - 1)])
print('5-6% margin per order on GOV basis at 708:', .05 * U[p]['aov_gov'], .06 * U[p]['aov_gov'], ' on NOV at 506:', .05 * U[p]['naov'], .06 * U[p]['naov'], '; 30 as % GOV', 30 / U[p]['aov_gov'] * 100, '% NOV', 30 / U[p]['naov'] * 100)
print('take rate on NOV needed for +20 revenue per order at today basket:', (U[p]['adj_rev'] + 20) / U[p]['naov'] * 100, 'vs', U[p]['take_nov'], 'max seen', max((U[q]['take_nov'], q) for q in Q))
opd = T * 10 / U[p]['naov'] * 1e6 / 91.25
print('orders/day at target', opd, 'per store if 1,240 stores', opd / 1240, 'stores at 1192/1600/2000:', [opd / x for x in (1192.45, 1600, 2000)])

# Q3 FY27 guidance consistency: margin improves 100bps
G = []
m0 = eb(qc, p) / g(qc, 'gov', p); m1 = m0 + .01
for gr in (.05, .10, .1149, .134, .167):
    G.append([gr * 100, g(qc, 'gov', p) * (1 + gr), m1 * 100, g(qc, 'gov', p) * (1 + gr) * m1, eb(qc, p)])
out('q3_guidance_test.csv', ['gov_growth_pct', 'gov', 'margin_pct_gov', 'implied_loss', 'q2_loss'], G); show('Q3 guidance test', ['growth', 'gov', 'margin', 'loss', 'q2'], G, 1); print('growth at which loss is flat', (m0 / m1 - 1) * 100)

T8 = [[k, U['Q2FY25'][k], U['Q2FY27'][k], U['Q2FY27'][k] - U['Q2FY25'][k], U['Q2FY27'][k] / U['Q2FY25'][k]] for k in ('orders_mn', 'stores', 'ospd', 'orders_sqft_day', 'sqft_per_store', 'naov', 'adj_rev', 'var_cost', 'contribution', 'below_cost', 'adj_ebitda', 'below_cost_cr', 'ebitda_nov', 'take_nov')]
T8.append(['nov_cr', g(qc, 'nov', 'Q2FY25'), g(qc, 'nov', 'Q2FY27'), g(qc, 'nov', 'Q2FY27') - g(qc, 'nov', 'Q2FY25'), g(qc, 'nov', 'Q2FY27') / g(qc, 'nov', 'Q2FY25')])
h = ['metric', 'Q2FY25', 'Q2FY27', 'change', 'multiple']; out('instamart_two_year_test.csv', h, T8); show('same quarter two years apart', h, T8, 3)
SR = []
for basket in (U[p]['naov'], 600.0):
    o = T * 10 / basket * 1e6 / 91.25
    for t in ('no new stores', 1192.45, 1600.0, 2000.0):
        SR.append([basket, T * 10 / basket, o, o / 1240 if t == 'no new stores' else t, 1240 if t == 'no new stores' else o / t])
h = ['net_basket', 'orders_mn_qtr', 'orders_per_day', 'orders_per_store_day', 'stores_needed']; out('instamart_stores_needed.csv', h, SR); show('stores needed at 60,000 NOV', h, SR, 0)
for q in Q: print(q, 'orders/sqft/day', round(U[q]['orders_sqft_day'], 3), 'freq', round(U[q]['freq'], 2), O_src[q])

# ---------- 5 throughput v margin ----------
def corr(x, y):
    n = len(x); mx, my = sum(x) / n, sum(y) / n
    return sum((a - mx) * (b - my) for a, b in zip(x, y)) / math.sqrt(sum((a - mx) ** 2 for a in x) * sum((b - my) ** 2 for b in y))
C = []
for lab, xk in (('orders per store per day', 'ospd'), ('net basket', 'naov'), ('orders per sq ft per day', 'orders_sqft_day')):
    for yl, yk in (('contribution % NOV', 'cm_nov'), ('variable cost per order', 'var_cost'), ('variable cost % NOV', 'var_nov')):
        x = [U[q][xk] for q in Q]; y = [U[q][yk] for q in Q]; d = lambda v: [b - a for a, b in zip(v, v[1:])]
        C.append([lab, yl, corr(x, y), corr(d(x), d(y)), len(Q)])
h = ['driver', 'outcome', 'r_levels', 'r_quarterly_changes', 'n']; out('density_correlation.csv', h, C); show('correlations', h, C, 2)

# ---------- 6 food delivery, dineout, bets ----------
fd = 'food_delivery'; Fd = []
for p in FY + Q:
    G_ = g(fd, 'gov', p); A = g(fd, 'adjusted_revenue', p); Cn = g(fd, 'contribution', p); X = eb(fd, p); u = g(fd, 'average_monthly_transacting_users', p); o = g(fd, 'total_orders', p)
    Fd.append([p, G_, (g(fd, 'gov_yoy', p) or 0) * 100, A / G_ * 100, (A - Cn) / G_ * 100, Cn / G_ * 100, (Cn - X) / G_ * 100, X / G_ * 100, Cn - X, X, u, o or '', o / u / 12 if o else '', G_ * 10 / u / (12 if p in FY else 3)])
h = ['period', 'gov', 'gov_yoy_pct', 'take_rate_pct', 'variable_cost_pct', 'contribution_pct', 'costs_below_pct', 'adj_ebitda_pct', 'costs_below_cr', 'adj_ebitda_cr', 'mtu_mn', 'orders_mn', 'orders_per_user_month', 'gov_per_user_month_inr']
out('food_delivery.csv', h, Fd); show('food delivery', h, Fd, 2)
h1 = g(fd, 'gov', 'Q1FY27') + g(fd, 'gov', 'Q2FY27'); h2p = g(fd, 'gov', 'Q3FY26') + g(fd, 'gov', 'Q4FY26')
print('FD H1 growth', h1 / (g(fd, 'gov', 'Q1FY26') + g(fd, 'gov', 'Q2FY26')) - 1, 'H2 growth needed for 18/20%:', [(g(fd, 'gov', 'FY26') * (1 + x) - h1) / h2p - 1 for x in (.18, .20)])
nf = lambda q: L['platform', 'b2c_orders', q] - L[qc, 'orders', q]
print('food+dineout orders (rounded) YoY Q2FY27', nf('Q2FY27') / nf('Q2FY26') - 1, 'Q1FY27', nf('Q1FY27') / nf('Q1FY26') - 1, 'per food MTU growth', g(fd, 'average_monthly_transacting_users', 'Q2FY27') / g(fd, 'average_monthly_transacting_users', 'Q2FY26') - 1)
for gr, m in ((.18, .045), (.18, .034 + .0058 * 1.5), (.15, .045), (.15, .04), (.18, .05)):
    print('FD Q4FY28 (6 quarters on)', gr, round(m * 100, 2), g(fd, 'gov', 'Q2FY27') * (1 + gr) ** 1.5 * m)
S = []
for p in FY + Q:
    og = g('out_of_home', 'gov', p)
    S.append([p, og or '', (rev('out_of_home', p) / og * 100) if og else '', (g('out_of_home', 'contribution', p) / og * 100) if og else '', ((g('out_of_home', 'contribution', p) - eb('out_of_home', p)) / og * 100) if og else '', (eb('out_of_home', p) / og * 100) if og else '', eb('out_of_home', p),
              rev('supply_chain', p), eb('supply_chain', p), eb('supply_chain', p) / rev('supply_chain', p) * 100, rev('platform_innovations', p), eb('platform_innovations', p), -eb('platform_innovations', p) / rev('platform_innovations', p)])
h = ['period', 'ooh_gov', 'ooh_take_pct', 'ooh_contribution_pct', 'ooh_costs_below_pct', 'ooh_ebitda_pct', 'ooh_ebitda', 'scd_revenue', 'scd_ebitda', 'scd_margin_pct', 'pi_revenue', 'pi_ebitda', 'pi_loss_per_rupee_revenue']
out('other_segments.csv', h, S); show('other segments', h, S, 2)

# ---------- 7 PAT bridge, cash ----------
P = []
for p in AP:
    P.append([p, r_('adjusted_ebitda', p), -r_('less_rental_expenses_pertaining_to_ind_as_116_leases', p), -r_('add_share_based_payments', p), -r_('less_other_income', p), -r_('add_depreciation_and_amortisation_expense', p), -r_('add_finance_costs', p), -r_('add_exceptional_items', p) - r_('add_share_in_net_loss_of_an_associate', p) - r_('add_tax_expense', p), r_('profit_for_the_period_year', p)])
    P[-1].append(P[-1][-1] - P[-1][1])
h = ['period', 'adj_ebitda', 'lease_rent_added_back', 'share_based_pay', 'other_income', 'depreciation', 'finance_cost', 'exceptional_associate_tax', 'pat', 'gap_pat_minus_ebitda']
out('ebitda_to_pat.csv', h, P); show('EBITDA to PAT', h, P, 0)
Cc = []
for p in AP:
    c = lambda m: g('cash_walk', m, p, 0.0)
    core = c('adjusted_ebitda') + c('less_capital_expenditure_incurred') + c('less_loan_movement')
    Cc.append([p, c('adjusted_ebitda'), c('less_capital_expenditure_incurred'), c('add_treasury_income_realised'), c('less_loan_movement'), c('add_other_items'), c('cash_surplus'), c('add_decrease_in_working_capital'), c('add_net_proceeds_from_capital_raises') + c('add_divestment'), c('consolidated_closing_cash_balance'), core])
h = ['period', 'adj_ebitda', 'capex', 'treasury_income', 'loans', 'other_items', 'cash_burn', 'working_capital', 'capital_raised_and_divestment', 'closing_cash', 'burn_before_treasury_and_other']
out('cash.csv', h, Cc); show('cash', h, Cc, 0)
cash = Cc[-1][9]; l4 = Cc[-4:]
for lab, b in (('Q2 burn', 708), ('last 4 quarters avg burn', -sum(r[6] for r in l4) / 4), ('LTM burn + working capital', -sum(r[6] + r[7] for r in l4) / 4), ('before treasury & other', -Cc[-1][10]), ('stress 1,200', 1200), ('stress 1,500', 1500)):
    print('runway', lab, round(b), 'quarters', round(cash / b, 1), 'years', round(cash / b / 4, 1))
M = [[q, L['group', 'advertising_promotion', q], L['group', 'advertising_promotion', q] / g('platform', 'b2c_gov', q) * 100, L['group', 'delivery_related', q], L['group', 'employee_expense', q] - r_('add_share_based_payments', q), sum(U[q]['below_cost_cr'] for _ in (1,)), (g(fd, 'contribution', q) - eb(fd, q))] for q in Q[7:]]
h = ['period', 'advertising_promotion', 'advertising_pct_b2c_gov', 'delivery_related', 'employee_cost_ex_share_pay', 'instamart_costs_below_contribution', 'food_costs_below_contribution']
out('group_cost_lines.csv', h, M); show('group cost lines', h, M, 1)
for p in ('Q1FY27', 'Q2FY27'): print('lease rent by segment', p, {s: L[s, 'segment_result_pre_lease_rent', p] - eb(s, p) for s in SEG})
