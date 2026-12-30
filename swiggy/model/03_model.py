"""Baseline, break-even, scenarios, initiatives, sensitivities, options. Run: python -I 03_model.py <data_dir>
Logic: engine.py. Numbers: assumptions.csv, options.csv, peer_blinkit.csv and the reported data. INR crore."""
import sys, os, csv, math, copy, itertools
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from engine import *
D = sys.argv[1]
A, META = load_assumptions(os.path.join(H, 'assumptions.csv')); a, V, L = load_actuals(D)
CHK = []
def chk(name, x, y, tol=0.01): CHK.append((name, x, y, x - y, 'pass' if abs(x - y) <= tol else 'FAIL'))
def out(name, head, rows):
    with open(os.path.join(D, name + '.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f); w.writerow(head); [w.writerow([round(x, 4) if isinstance(x, float) else x for x in r]) for r in rows]
    print('\n##', name); print(' | '.join(map(str, head)))
    for r in rows[:70]: print(' | '.join(f'{x:.1f}' if isinstance(x, float) and abs(x) > 2 else f'{x:.3f}' if isinstance(x, float) else str(x) for x in r))
T = 'Q4FY28'
R = {s: run(A[s], a) for s in SCN}
g = lambda s, m, p: V.get((s, m, p))

# 1 baseline cascade
rows = []
for p in ['FY24', 'FY25', 'FY26', 'Q2FY26', 'Q3FY26', 'Q4FY26', 'Q1FY27', 'Q2FY27']:
    tot = rev = 0
    for s in ['food_delivery', 'quick_commerce', 'out_of_home', 'supply_chain', 'platform_innovations']:
        e = g(s, 'adjusted_ebitda', p); c = g(s, 'contribution', p); gov = g(s, 'gov', p)
        r = g(s, 'revenue' if s == 'supply_chain' else 'adjusted_revenue', p); tot += e; rev += r
        rows.append([p, s, gov or '', g(s, 'nov', p) or '', r, r - c if c is not None else '', c if c is not None else '', c - e if c is not None else '', e, c / gov * 100 if gov else '', e / gov * 100 if gov else ''])
    rows.append([p, 'group', '', '', rev, '', '', '', tot, '', ''])
    chk(f'segments = reported group EBITDA {p}', tot, g('platform', 'consolidated_adjusted_ebitda', p), 1)
    chk(f'segments = reported group adjusted revenue {p}', rev, g('platform', 'consolidated_adjusted_revenue', p), 1.1)
out('model_baseline_cascade', 'period segment gov nov adjusted_revenue variable_cost contribution costs_below_contribution adj_ebitda contribution_pct_gov ebitda_pct_gov'.split(), rows)
chk('Q2 FY27 EBITDA to PAT', a['ebitda'] + a['rent'] - a['sbp'] + a['oi'] - a['dep'] - a['fin'] - a['assoc'], a['pat'], 1)

# year-on-year bridge by driver
o0, o1 = L['quick_commerce', 'orders', 'Q2FY26'], a['orders']; q0 = 'Q2FY26'
u0, u1 = g('quick_commerce', 'contribution', q0) * 10 / o0, a['cpo']; ov0 = g('quick_commerce', 'contribution', q0) - g('quick_commerce', 'adjusted_ebitda', q0)
G0, G1 = g('food_delivery', 'gov', q0), a['fgov'][START]; m0, m1 = g('food_delivery', 'contribution', q0) / G0, a['food_c'] / G1
fo0 = g('food_delivery', 'contribution', q0) - g('food_delivery', 'adjusted_ebitda', q0)
B = [['Q2 FY26 adjusted EBITDA', g('platform', 'consolidated_adjusted_ebitda', q0)], ['Food: more order value at last year\'s margin', (G1 - G0) * m0], ['Food: better contribution margin', (m1 - m0) * G1],
     ['Food: higher costs below contribution', fo0 - a['food_oh']], ['Instamart: more orders at last year\'s loss per order', (o1 - o0) * u0 / 10], ['Instamart: better contribution per order', (u1 - u0) * o1 / 10],
     ['Instamart: higher costs below contribution', ov0 - a['im_oh']], ['Out-of-home', a['ooh_e'] - g('out_of_home', 'adjusted_ebitda', q0)], ['Supply chain', a['scd'] - g('supply_chain', 'adjusted_ebitda', q0)],
     ['New bets', a['bets'] - g('platform_innovations', 'adjusted_ebitda', q0)]]
chk('year-on-year bridge ends at Q2 FY27', sum(x[1] for x in B), a['ebitda'], .5); B.append(['Q2 FY27 adjusted EBITDA', a['ebitda']])
out('model_bridge_yoy', ['step', 'inr_cr'], B)

# 2 break-even: surface and peer on like terms
rows = []
for basket in (a['naov'], 528, 580):
    for nov in (a['nov'] * 4, 38000, 45000, 53200, 60000, 75000, 100000):
        for e in (0, .13, .30, .50, .61, 1.0):
            od = nov / 4 / basket * 10; oh = a['im_oh'] * (nov / 4 / a['nov']) ** e
            rows.append([basket, nov, e, od, oh, oh * 10 / od, oh * 10 / od / basket * 100])
out('model_breakeven_surface', 'net_basket annualised_nov overhead_elasticity orders_mn_qtr overhead_qtr contribution_per_order_needed as_pct_nov'.split(), rows)
rows = []
def be(label, nov, cpo, basket, oh=a['im_oh']):
    od = nov / 4 / basket * 10; c = od * cpo / 10
    rows.append([label, nov, basket, cpo, cpo / basket * 100, od, c, oh, c - oh, (c / oh - 1) * 100])
bk = {r['period']: {k: float(v) for k, v in r.items() if k not in ('period', 'source')} for r in csv.DictReader(open(os.path.join(H, 'peer_blinkit.csv')))}
for r in bk.values(): r['orders'] = r['contribution'] * 10 / r['contribution_per_order']; r['oh'] = r['contribution'] - r['adj_ebitda']; r['basket'] = r['nov'] * 10 / r['orders']
b = bk['Q3FY26']
be('Blinkit at break-even, Q3 FY26', b['nov'] * 4, b['contribution_per_order'], b['basket'], b['oh'])
be("Instamart at Blinkit's point, today's basket and overhead", b['nov'] * 4, b['contribution_per_order'], a['naov'])
be("Swiggy's plan, today's basket and overhead", 60000, 30, a['naov'])
be("Swiggy's plan at a 550 basket", 60000, 30, 550)
be("Swiggy's plan with supply chain loss (31) counted as Blinkit does", 60000, 30, a['naov'], a['im_oh'] + 31)
be("Swiggy's plan plus Rs 4.5 from owned inventory", 60000, 34.5, a['naov'])
be("Swiggy's plan plus owned inventory, supply chain counted", 60000, 34.5, a['naov'], a['im_oh'] + 31)
out('model_breakeven_peer', 'case annualised_nov net_basket contribution_per_order contribution_pct_nov orders_mn contribution overhead result room_for_overhead_pct'.split(), rows)
P = list(bk); rows = []
for p in P:
    r = bk[p]; rows.append(['Blinkit', p, r['nov'] * 4, r['basket'], r['contribution_per_order'], r['contribution'] / r['nov'] * 100, r['oh'], r['oh'] * 10 / r['orders'], r['adj_ebitda'], r['adj_ebitda'] * 10 / r['orders']])
for p in P:
    n = g('quick_commerce', 'nov', p); c = g('quick_commerce', 'contribution', p); e = g('quick_commerce', 'adjusted_ebitda', p)
    od = L.get(('quick_commerce', 'orders', p)) or g('quick_commerce', 'gov', p) * 10 / (L.get(('quick_commerce', 'aov_gov', p)) or {'Q3FY25': 533.796}[p])
    rows.append(['Instamart', p, n * 4, n * 10 / od, c * 10 / od, c / n * 100, c - e, (c - e) * 10 / od, e, e * 10 / od])
out('model_peer_paths', 'company period annualised_nov net_basket contribution_per_order contribution_pct_nov overhead overhead_per_order adj_ebitda ebitda_per_order'.split(), rows)
el = lambda p, q: math.log(bk[q]['oh'] / bk[p]['oh']) / math.log(bk[q]['nov'] / bk[p]['nov'])
out('model_overhead_elasticity', ['who', 'window', 'elasticity'], [['Blinkit', 'Q2FY25-Q3FY26 (into break-even)', el('Q2FY25', 'Q3FY26')], ['Blinkit', 'Q3FY26-Q2FY27 (after break-even)', el('Q3FY26', 'Q2FY27')], ['Blinkit', 'Q2FY26-Q2FY27', el('Q2FY26', 'Q2FY27')],
    ['Instamart', 'Q2FY26-Q2FY27', math.log(a['im_oh'] / ov0) / math.log(a['nov'] / g('quick_commerce', 'nov', q0))], ['Instamart', 'plan: 60,000 NOV at Rs 30', math.log(60000 / 4 / a['naov'] * 30 / a['im_oh']) / math.log(15000 / a['nov'])]])
g0 = -a['im_e'] / a['im_gov']
out('model_q3_guidance', ['gov_growth_pct', 'bps_needed_for_smaller_loss', 'loss_if_100bps_better'], [[x, g0 * (1 - 1 / (1 + x / 100)) * 1e4, a['im_gov'] * (1 + x / 100) * (g0 - .01)] for x in (5, 8, 10, 11.5, 12, 13.4, 15, 16.7)])

# 3 scenarios
rows, ann, summ = [], [], []
for s in SCN:
    r = R[s]
    for k in r: rows.append([s, k] + [r[k][q] for q in QS])
    for y in (28, 29, 30, 31):
        gy = sum(r['b2c_gov'][q] for q in QS if q[4:] == str(y))
        prevg = sum(r['b2c_gov'][q] for q in QS if q[4:] == str(y - 1)) + (sum(a[k][q] for k in ('fgov', 'ogov', 'igov') for q in ('Q1FY27', 'Q2FY27')) if y == 28 else 0)
        ann.append([s, f'FY{y}', gy, (gy / prevg - 1) * 100] + [fy(r, k, y) for k in ('food_ebitda', 'im_ebitda', 'ooh_ebitda', 'scd_ebitda', 'bets_ebitda', 'gig_cost', 'group_ebitda', 'rent_added_back', 'share_based_pay', 'other_income', 'depreciation', 'finance_cost', 'one_offs', 'pat', 'net_cash_flow', 'closing_cash')])
        z = ann[-1]; chk(f'{s} FY{y} segments = group', sum(z[4:10]), z[10]); chk(f'{s} FY{y} EBITDA walk = PAT', sum(z[10:17]) + fy(r, 'tax', y), z[17])
    chk(f'{s} opening cash + flows = closing cash', a['cash'] + sum(r['net_cash_flow'].values()), r['closing_cash'][QS[-1]])
    lo = min(QS, key=lambda q: r['closing_cash'][q]); burn = -sum(r['net_cash_flow'][q] for q in QS[-4:]); b28 = -sum(r['net_cash_flow'][q] for q in QS[2:6])
    gg = {z[1]: z[3] for z in ann if z[0] == s}
    summ.append([s, r['group_ebitda'][T], breakeven(r), breakeven(r, 'im_ebitda'), fy(r, 'pat', 29), fy(r, 'pat', 30), r['closing_cash'][lo], lo, b28, r['closing_cash'][T] / (b28 / 4) / 4 if b28 > 0 else 'cash positive', gg['FY28'], gg['FY29'], min(gg.values()),
        'yes' if r['group_ebitda'][T] >= 0 else 'no', 'yes' if fy(r, 'pat', 29) > 0 else 'no', 'yes' if min(gg['FY28'], gg['FY29']) >= 20 else 'no', 'yes' if r['closing_cash'][lo] > 3000 else 'thin' if r['closing_cash'][lo] > 0 else 'no'])
out('model_quarterly', ['scenario', 'line'] + QS, rows)
out('model_annual', 'scenario year consumer_gov gov_growth_pct food instamart out_of_home supply_chain bets gig_cost group_ebitda rent_added_back share_based_pay other_income depreciation finance_cost one_offs pat net_cash_flow closing_cash'.split(), ann)
out('model_scenarios', 'scenario ebitda_Q4FY28 group_breakeven instamart_breakeven pat_FY29 pat_FY30 cash_low cash_low_quarter burn_FY28 runway_years_from_Q4FY28 gov_growth_FY28 gov_growth_FY29 lowest_gov_growth_to_FY31 target_ebitda target_pat target_growth target_cash'.split(), summ)

# 4 initiatives: exact split of the current-course to base gap, order-independent (average over all orders)
INIT = {'Instamart overhead ceiling': ['im_oh_e', 'im_oh_cut'], 'Ads, take rate and price discipline': ['im_ads', 'im_rev'], 'Own brands, mix and owned inventory': ['im_mix', 'im_inv'],
        'Store density and network': ['im_adds', 'im_ospd_g', 'im_naov_g'], 'Food delivery growth and margin': ['food_g', 'food_cm', 'food_oh_g'], 'Gates on new bets': ['bets'],
        'Dineout': ['ooh_g', 'ooh_cm', 'ooh_oh_g'], 'Supply chain (beyond the Lynks sale)': ['scd']}
N = list(INIT)
def mix(on, src='base'):
    P = copy.deepcopy(A['current'])
    for i in on:
        for d in INIT[i]: P[d] = A[src][d]
    return P
for d in ('sbp', 'yield', 'capex_store', 'capex_base', 'wc_pct', 'rent_infl', 'dep_life', 'tax_rate', 'oneoff', 'gig', 'im_store_s'):   # not initiatives; must not move the EBITDA bridge
    if d in ('gig', 'im_store_s'): chk(f'{d} same in current and base', *(sum(A[s][d].values()) for s in ('current', 'base')))
val = lambda P, q=T: run(P, a)['group_ebitda'][q]
def shapley(q):
    v = {frozenset(c): val(mix(c), q) for n in range(9) for c in itertools.combinations(N, n)}
    f = math.factorial
    return {i: sum(f(len(S)) * f(7 - len(S)) / f(8) * (v[S | {i}] - v[S]) for S in v if i not in S) for i in N}, v
sh, v = shapley(T); full = R['base']['group_ebitda'][T]
half = lambda d: {k: (A['current'][d][k] + A['base'][d][k]) / 2 for k in A['base'][d]}
rows = []
for i in N:
    off = val(mix([x for x in N if x != i])); lo = copy.deepcopy(A['base']); hi = copy.deepcopy(A['base'])
    for d in INIT[i]: lo[d] = half(d); hi[d] = A['upside'][d]
    p29 = fy(R['base'], 'pat', 29); of = copy.deepcopy(A['base'])
    for d in INIT[i]: of[d] = A['current'][d]
    rows.append([i, ' + '.join(INIT[i]), val(lo) - off, full - off, val(hi) - off, sh[i], (full - off) * 4, p29 - fy(run(of, a), 'pat', 29), sum(R['base']['net_cash_flow'][q] for q in QS[:6]) - sum(run(of, a)['net_cash_flow'][q] for q in QS[:6])])
s1 = sum(r[3] for r in rows); rows.append(['Sum', '', sum(r[2] for r in rows), s1, sum(r[4] for r in rows), sum(r[5] for r in rows), s1 * 4, '', '']); rows.append(['Overlap removed', '', '', full - R['current']['group_ebitda'][T] - s1, '', 0.0, '', '', ''])
out('model_initiatives', 'initiative drivers low_Q4FY28 base_Q4FY28 high_Q4FY28 share_in_bridge_Q4FY28 base_run_rate_year pat_FY29_effect cash_to_Q4FY28_effect'.split(), rows)
c = R['current']; B = [['Q2 FY27 actual', a['ebitda'], 'start'], ['Lynks sale (already done)', -31 - a['scd'], 'current course'], ['Food delivery at the last-year pace', c['food_ebitda'][T] - a['food_e'], 'current course'],
    ['Instamart at the last-year pace', c['im_ebitda'][T] - a['im_e'], 'current course'], ['Out-of-home at the last-year pace', c['ooh_ebitda'][T] - a['ooh_e'], 'current course'], ['New bets unchanged', c['bets_ebitda'][T] - a['bets'], 'current course'], ['Current course, Q4 FY28', c['group_ebitda'][T], 'subtotal']]
chk('bridge: start + drift = current course', sum(x[1] for x in B[:6]), c['group_ebitda'][T], .1)
B += [[i, sh[i], 'initiative'] for i in N] + [['Base case, Q4 FY28', full, 'end'], ['Shortfall to the break-even target', min(full, 0.0), 'gap']]
chk('bridge: current course + initiatives = base', c['group_ebitda'][T] + sum(sh.values()), full)
out('model_bridge_q4fy28', ['step', 'inr_cr', 'type'], B)

# 5 sensitivities
def shift(d, dv=None, setv=None, keys=None, src='base', mul=None):
    P = copy.deepcopy(A[src])
    for k in P[d]:
        if keys and k not in keys: continue
        P[d][k] = setv if setv is not None else P[d][k] + dv
    return P
SENS = [('Instamart overhead growth per 1% NOV growth', .61, .13, 0.30, lambda x: shift('im_oh_e', setv=x), 'elasticity'), ('Instamart contribution per order, all periods', -5, 5, 0, lambda x: shift('im_rev', dv=x), 'Rs change'),
        ('Instamart orders per store growth a quarter', -1, 1, 0, lambda x: shift('im_ospd_g', dv=x / 100), 'points change'), ('Food contribution margin', -.3, .3, 0, lambda x: shift('food_cm', dv=x), 'points of GOV change'),
        ('Food GOV growth a year', -3, 3, 0, lambda x: shift('food_g', dv=x / 100), 'points change'), ('Food overhead growth a year', 3, -3, 0, lambda x: shift('food_oh_g', dv=x / 100), 'points change'),
        ('New bets from Q4 FY28, INR crore a quarter', -162.4, -46, -80, lambda x: shift('bets', dv=x + 80, keys=[T, 'Q4FY29', 'Q4FY31']), 'level'), ('Gig-worker cost not passed on from FY28', 95, 0, 0, lambda x: shift('gig', setv=x, keys=['FY28', 'FY29', 'FY30', 'FY31']), 'INR crore a quarter'),
        ('Store cost that falls with throughput', 15, 35, 25, lambda x: shift('im_store_s', setv=x), 'Rs per order'),
        ('Net new stores a quarter', -20, 20, 0, lambda x: shift('im_adds', dv=x), 'stores change'), ('Share-based pay a quarter', 40, -40, 0, lambda x: shift('sbp', dv=x), 'INR crore change'), ('Return on cash', -1, 1, 0, lambda x: shift('yield', dv=x), 'points change')]
f1 = lambda P: run(P, a)['group_ebitda'][T]; f2 = lambda P: fy(run(P, a), 'pat', 29)
def solve(fn, mk, lo, hi):
    ylo, yhi = fn(mk(lo)), fn(mk(hi))
    if ylo * yhi > 0: return 'none in range tested'
    for _ in range(50):
        m = (lo + hi) / 2; y = fn(mk(m))
        if (y > 0) == (yhi > 0): hi = m
        else: lo = m
    return (lo + hi) / 2
RNG = {'elasticity': (-3, 1), 'Rs change': (-20, 40), 'points of GOV change': (-3, 5), 'level': (-300, 200), 'Rs per order': (0, 80), 'stores change': (-60, 200)}
rows = []
for n, lo, hi, base, mk, u in SENS:
    rng = RNG.get(u, (-500, 300) if 'crore' in u else (-8, 12))
    x = [f(mk(z)) for f in (f1, f2) for z in (lo, hi)]
    rows.append([n, u, base, lo, hi, x[0], x[1], abs(x[1] - x[0]), solve(f1, mk, *rng) if abs(x[0] - x[1]) > .01 else 'no effect', x[2], x[3], abs(x[3] - x[2]), solve(f2, mk, *rng)])
rows.sort(key=lambda r: -r[7])
out('model_sensitivity', 'assumption unit base worse better ebitda_Q4FY28_worse ebitda_Q4FY28_better swing_Q4FY28 break_point_Q4FY28 pat_FY29_worse pat_FY29_better swing_pat_FY29 break_point_pat_FY29'.split(), rows)
r = R['base']; rows = []
for cp in (10, 13, round(r['im_contribution_per_order'][T], 1), 20, 25, 28, 30):
    for bets in (-162.4, -80, -46):
        for f in (4.27, 4.5):
            other = r['food_gov'][T] * f / 100 + r['ooh_ebitda'][T] + r['scd_ebitda'][T] + bets
            ceil = r['im_orders_mn'][T] * cp / 10 + other
            rows.append([cp, bets, f, other, ceil, (ceil / a['im_oh'] - 1) * 100])
out('model_overhead_ceiling', 'contribution_per_order bets food_margin_pct rest_of_group_ebitda instamart_overhead_ceiling_Q4FY28 vs_today_pct'.split(), rows)
rows = [[cp, e, f1({**shift('im_rev', dv=cp - r['im_contribution_per_order'][T]), 'im_oh_e': {'all': e}})] for cp in (10, 15, 20, 25, 30) for e in (0, .13, .3, .5, .61)]
out('model_grid_contribution_overhead', ['contribution_per_order_Q4FY28', 'overhead_elasticity', 'group_ebitda_Q4FY28'], rows)

def combo(oh_flat, bets46, dcpo, food45=False):
    P = shift('im_rev', dv=dcpo)
    if oh_flat: P['im_oh_e'] = {'all': 0.0}
    if bets46: P['bets'] = A['upside']['bets']
    if food45: P['food_cm'] = {k: x + .23 for k, x in P['food_cm'].items()}
    x = run(P, a); return [x['im_overhead'][T], x['im_contribution_per_order'][T], x['bets_ebitda'][T], x['food_ebitda'][T] / x['food_gov'][T] * 100, x['group_ebitda'][T], breakeven(x), fy(x, 'pat', 29)]
rows = [[n] + combo(*z) for n, z in [('Base case', (0, 0, 0)), ('Overhead held flat at today', (1, 0, 0)), ('Bets cut to 46', (0, 1, 0)), ('Food margin 4.5%', (0, 0, 0, True)), ('Overhead flat + bets 46', (1, 1, 0)), ('Overhead flat + bets 46 + food 4.5%', (1, 1, 0, True)), ('Overhead flat + bets 46 + food 4.5% + Rs 3 an order', (1, 1, 3, True))]]
out('model_what_would_hit', 'case instamart_overhead contribution_per_order bets food_margin_pct group_ebitda_Q4FY28 group_breakeven pat_FY29'.split(), rows)

# 6 options
OP = {r['id']: r for r in csv.DictReader(open(os.path.join(H, 'options.csv')))}
def option(name, case, plan='base'):
    o = lambda k: float(OP[k][case]); r = R[plan]; w = (1 + o('disc') / 100) ** .25; ci = QS.index(OP['close'][case]); si = QS.index(OP['shut'][case])
    df = [w ** -(i + .5) for i in range(18)]; dfe = lambda i: w ** -(i + 1)
    cf = [r['im_cash_flow'][q] for q in QS]; nov = [r['im_nov'][q] * 4 for q in QS]; m = o('mult')
    strand = lambda i, c: -o('strand') * max(0, 1 - (i - c - 1) / 8) if i > c else 0.0
    own = [(-r['depreciation'][q] - a['dep'] * A[plan]['rou_share']['all'] * r['rent_added_back'][q] / a['rent']) * A[plan]['im_capex_share']['all'] for q in QS]
    if name == 'hold': fl, ev, keep = cf, (17, m * nov[17]), [1.0] * 18
    if name == 'merge':
        k = o('stake') / 100; syn = [r['im_overhead'][q] * o('synergy') / 100 * min(1, max(0, (i - ci) / 4)) for i, q in enumerate(QS)]
        fl = [x if i <= ci else k * (x + syn[i]) for i, x in enumerate(cf)]; fl[ci] -= o('integration'); ev = (17, k * m * nov[17]); keep = [1.0 if i <= ci else 0.0 for i in range(18)]
    if name == 'sell': fl = [x if i <= ci else strand(i, ci) for i, x in enumerate(cf)]; ev = (ci, m * nov[ci] * (1 - o('deal_cost') / 100)); keep = [1.0 if i <= ci else 0.0 for i in range(18)]
    if name == 'close': fl = [x if i <= si else strand(i, si) for i, x in enumerate(cf)]; fl[si] -= o('exit_cost'); ev = (si, 0.0); keep = [1.0 if i <= si else 0.0 for i in range(18)]
    npv = sum(x * d for x, d in zip(fl, df)) + ev[1] * dfe(ev[0])
    if name == 'merge': npv += (1 - k) * m * nov[ci] * dfe(ci)   # value received for the share given up, at the same multiple
    e = [r['group_ebitda'][q] - (1 - keep[i]) * r['im_ebitda'][q] + (0 if keep[i] else {'sell': strand(i, ci), 'close': strand(i, si), 'merge': 0.0}.get(name, 0.0)) for i, q in enumerate(QS)]
    be_ = breakeven({'x': dict(zip(QS, e))}, 'x')
    proceeds = ev[1] if name == 'sell' else 0.0; cum = 0.0; pat = {}
    for i, q in enumerate(QS):
        extra = cum * A[plan]['yield']['all'] / 400
        pat[q] = r['pat'][q] + e[i] - r['group_ebitda'][q] + (1 - keep[i]) * own[i] + extra + (k * (r['im_ebitda'][q] + syn[i] - own[i]) if name == 'merge' and not keep[i] else 0)
        cum += fl[i] - cf[i] + (proceeds if i == ci and name == 'sell' else 0) + extra
    return dict(npv=npv, cash=sum(fl) + proceeds, need=min(itertools.accumulate(fl)), be=be_, pat29=sum(pat[q] for q in QS if q[4:] == '29'), e28=e[QS.index(T)])
rows = []
for lab, nm, pl in [('Go alone (base case)', 'hold', 'base'), ('Go alone (upside case)', 'hold', 'upside'), ('Go alone (current course)', 'hold', 'current'), ('Slow down and focus', 'hold', 'focus'), ('Merge with an equal partner', 'merge', 'base'), ('Sell', 'sell', 'base'), ('Close', 'close', 'base')]:
    x = {c: option(nm, c, pl) for c in ('low', 'base', 'high')}; z = x['base']
    rows.append([lab, x['low']['npv'], z['npv'], x['high']['npv'], z['need'], z['cash'], z['e28'], z['be'], z['pat29']])
out('model_options', 'option npv_low npv_base npv_high instamart_cash_need_to_FY31 net_cash_to_FY31_incl_proceeds group_ebitda_Q4FY28 group_breakeven group_pat_FY29'.split(), rows)
def at(name, plan, m): 
    keep = OP['mult']['base']; OP['mult']['base'] = m; x = option(name, 'base', plan)['npv']; OP['mult']['base'] = keep; return x
rows = [[m] + [at(n, p, m) for n, p in (('hold', 'base'), ('hold', 'focus'), ('merge', 'base'), ('sell', 'base'), ('close', 'base'))] for m in (.1, .2, .3, .4, .45, .5, .6, .7, .9, 1.2)]
out('model_options_by_multiple', 'nov_multiple go_alone focus merge sell close'.split(), rows)
def cross(x, y):
    d = lambda m: at(*x, m) - at(*y, m); d0, d1 = d(0), d(1); return -d0 / (d1 - d0)
out('model_options_breakeven_multiple', ['comparison', 'multiple_where_equal'], [['Go alone (base) = sell', cross(('hold', 'base'), ('sell', 'base'))], ['Go alone (current course) = sell on current course', cross(('hold', 'current'), ('sell', 'current'))], ['Focus = go alone (base)', cross(('hold', 'focus'), ('hold', 'base'))],
    ['End multiple FY31 at which go alone (base) equals selling at the base multiple', (at('sell', 'base', float(OP['mult']['base'])) - at('hold', 'base', 0)) / (at('hold', 'base', 1) - at('hold', 'base', 0))],
    ['End multiple FY31 at which focus equals selling at the base multiple', (at('sell', 'base', float(OP['mult']['base'])) - at('hold', 'focus', 0)) / (at('hold', 'focus', 1) - at('hold', 'focus', 0))],
    ['Go alone (base) = close', cross(('hold', 'base'), ('close', 'base'))], ['Focus = sell', cross(('hold', 'focus'), ('sell', 'base'))]])
FC = []
for cut in (0, 10, 20, 30):
    P = shift('im_oh_cut', setv=cut, src='focus'); x = run(P, a); FC.append([cut, x['im_ebitda'][T], x['group_ebitda'][T], breakeven(x), fy(x, 'pat', 29)])
out('model_focus_test', 'overhead_cut_pct instamart_ebitda_Q4FY28 group_ebitda_Q4FY28 group_breakeven pat_FY29'.split(), FC)
rows = []
for q in ('Q3FY27', 'Q4FY27', 'Q2FY28', 'Q4FY28', 'Q2FY29', 'Q4FY29'):
    b_, c_ = R['base'], R['current']; mid = lambda k: (b_[k][q] + c_[k][q]) / 2
    rows.append([q, b_['im_nov'][q] * 4, b_['im_nov'][q] * 4 * .92, b_['im_contribution_per_order'][q], mid('im_contribution_per_order'), b_['im_overhead'][q], mid('im_overhead'), b_['im_ebitda'][q], mid('im_ebitda'), b_['group_ebitda'][q], mid('group_ebitda')])
out('model_milestones', 'quarter nov_plan nov_trip contribution_per_order_plan contribution_per_order_trip overhead_plan overhead_trip im_ebitda_plan im_ebitda_trip group_ebitda_plan group_ebitda_trip'.split(), rows)
# 7 tax tests
rows = [[s, y, fy(R[s], 'pat', y), max(fy(R[s], 'pat', y), 0) * .14, fy(R[s], 'pat', y) - max(fy(R[s], 'pat', y), 0) * .14] for s in ('base', 'upside', 'focus') for y in (29, 30, 31)]
out('model_min_tax_test', 'scenario fy pat minimum_tax_14pct pat_after'.split(), rows)
# 8 growth-cost test: what if holding Instamart overhead flat costs orders?
def growth_cost(cut, flat=True):
    """Overhead growth zero; orders-per-store growth cut by `cut` points in every quarter from Q4 FY27."""
    P = shift('im_ospd_g', dv=-cut / 100, keys=['Q4FY27', 'FY28', 'FY29', 'FY30', 'FY31'])
    if flat: P['im_oh_e'] = {'all': 0.0}
    x = run(P, a); A['test'], R['test'] = P, x; gov = lambda y: sum(x['b2c_gov'][q] for q in QS if q[4:] == str(y))
    val3 = [option('hold', c, 'test')['npv'] for c in ('low', 'base', 'high')]; sell = option('sell', 'base', 'test')['npv']
    del A['test'], R['test']
    return [x['im_overhead'][T], x['im_nov'][T] * 4, (x['im_nov'][T] / R['base']['im_nov'][T] - 1) * 100, x['group_ebitda'][T], breakeven(x), fy(x, 'pat', 29), (gov(29) / gov(28) - 1) * 100] + val3 + [sell, sell - val3[1]]
rows = [['Base plan (reference)', 0.0] + growth_cost(0, False)] + [[n, float(c)] + growth_cost(c) for n, c in (('Overhead flat, no orders lost', 0), ('Overhead flat, orders per store 0.5 points a quarter slower', .5), ('Overhead flat, 1 point slower', 1), ('Overhead flat, 2 points slower', 2))]
out('model_growth_cost_test', 'case orders_per_store_growth_cut_points instamart_overhead_Q4FY28 annualised_nov_Q4FY28 nov_vs_base_pct group_ebitda_Q4FY28 group_breakeven pat_FY29 gov_growth_FY29 go_alone_value_low go_alone_value_base go_alone_value_high sell_value_same_plan sell_minus_go_alone'.split(), rows)
assert abs(rows[1][5] - f1(shift('im_oh_e', setv=0.0))) < .01 and abs(rows[0][10] - option('hold', 'base')['npv']) < .01   # ties to the target-path and options tables
out('model_checks', ['check', 'model', 'reference', 'difference', 'result'], CHK)
print(f"\n{sum(x[4] == 'pass' for x in CHK)} of {len(CHK)} model checks pass")
