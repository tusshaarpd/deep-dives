"""Driver model. Logic only: every number comes from assumptions.csv or from reported data. INR crore."""
import csv, os
QS = [f'Q{q}FY{y}' for y in (27, 28, 29, 30, 31) for q in (1, 2, 3, 4)][2:]
DAYS = {q: ({1: 91, 2: 92, 3: 92, 4: 91 if q.endswith('28') else 90}[int(q[1])]) for q in QS}
SCN = ['base', 'upside', 'downside', 'current', 'focus']
START = 'Q2FY27'

def prev(q, n=1):
    i = (int(q[4:]) * 4 + int(q[1]) - 1) - n
    return f'Q{i % 4 + 1}FY{i // 4}'
def dist(a, b):
    f = lambda q: int(q[4:]) * 4 + int(q[1])
    return f(b) - f(a)

def load_assumptions(path):
    A, meta, last = {}, [], {}
    for r in csv.DictReader(open(path, encoding='utf-8')):
        r['label'] = last[r['id']] = r['label'] or last.get(r['id'], '')
        meta.append(r)
        for s in SCN: A.setdefault(s, {}).setdefault(r['id'], {})[r['applies']] = float(r[s])
    return A, meta

def load_actuals(D):
    V = {}
    for r in csv.DictReader(open(os.path.join(D, 'kpi_tidy.csv'), encoding='utf-8')):
        V[r['segment'], r['metric'], r['period']] = float(r['value_inr_cr'] or r['value'])
    L = {(r['segment'], r['metric'], r['period']): float(r['value'])
         for r in csv.DictReader(open(os.path.join(D, 'letter_data.csv'), encoding='utf-8'))}
    p, g = START, lambda s, m, q=START: V[s, m, q]
    a = dict(orders=L['quick_commerce', 'orders', p], nov=g('quick_commerce', 'nov'), im_gov=g('quick_commerce', 'gov'),
             stores=g('quick_commerce', 'active_dark_stores'), stores0=g('quick_commerce', 'active_dark_stores', 'Q1FY27'),
             ospd=g('quick_commerce', 'orders_dark_store_day'), im_c=g('quick_commerce', 'contribution'), im_e=g('quick_commerce', 'adjusted_ebitda'),
             food_c=g('food_delivery', 'contribution'), food_e=g('food_delivery', 'adjusted_ebitda'),
             ooh_c=g('out_of_home', 'contribution'), ooh_e=g('out_of_home', 'adjusted_ebitda'),
             scd=g('supply_chain', 'adjusted_ebitda'), bets=g('platform_innovations', 'adjusted_ebitda'),
             ebitda=g('platform', 'consolidated_adjusted_ebitda'), cash=g('cash_walk', 'consolidated_closing_cash_balance'),
             capex=-g('cash_walk', 'less_capital_expenditure_incurred'), rent=-g('recon_ebitda', 'less_rental_expenses_pertaining_to_ind_as_116_leases'),
             sbp=g('recon_ebitda', 'add_share_based_payments'), dep=g('recon_ebitda', 'add_depreciation_and_amortisation_expense'),
             fin=g('recon_ebitda', 'add_finance_costs'), oi=-g('recon_ebitda', 'less_other_income'), assoc=g('recon_ebitda', 'add_share_in_net_loss_of_an_associate'),
             pat=g('recon_ebitda', 'profit_for_the_period_year'))
    a['fgov'] = {q: g('food_delivery', 'gov', q) for q in ('Q3FY26', 'Q4FY26', 'Q1FY27', 'Q2FY27')}
    a['ogov'] = {q: g('out_of_home', 'gov', q) for q in a['fgov']}
    a['igov'] = {q: g('quick_commerce', 'gov', q) for q in a['fgov']}
    a['food_oh'], a['ooh_oh'], a['im_oh'] = a['food_c'] - a['food_e'], a['ooh_c'] - a['ooh_e'], a['im_c'] - a['im_e']
    a['naov'], a['cpo'] = a['nov'] * 10 / a['orders'], a['im_c'] * 10 / a['orders']
    a['cal'] = a['orders'] * 1e6 / (92 * a['ospd'] * (a['stores'] + a['stores0']) / 2)   # effective / simple-average stores
    return a, V, L

def step(d, q):
    """Growth-type driver: exact quarter first, then FY27H2 or fiscal year, then all."""
    for k in (q, 'FY27H2' if q[4:] == '27' else 'FY' + q[4:], 'all'):
        if k in d: return d[k]
    raise KeyError(q)
def ramp(d, q, start):
    """Level-type driver: straight line between dated anchor points, from the Q2 FY27 actual."""
    pts = [(START, start)] + sorted(d.items(), key=lambda kv: dist(START, kv[0]))
    for (a, x), (b, y) in zip(pts, pts[1:]):
        if dist(q, b) >= 0: return x + (y - x) * dist(a, q) / dist(a, b)
    return pts[-1][1]

def run(P, a):
    """P: {driver: {applies: value}}. Returns {line: {quarter: value}}."""
    R = {}
    def put(k, q, v): R.setdefault(k, {})[q] = v; return v
    st, os_, na, foh, ooh = a['stores'], a['ospd'], a['naov'], a['food_oh'], a['ooh_oh']
    cash, nov_p, own_dep, capex_p, rent_ix = a['cash'], a['nov'], a['dep'] * (1 - P['rou_share']['all']), a['capex'], 1.0
    fg, og, ig = dict(a['fgov']), dict(a['ogov']), dict(a['igov'])
    for q in QS:
        S = lambda k: step(P[k], q)
        fg[q] = put('food_gov', q, fg[prev(q, 4)] * (1 + S('food_g')))
        cm = put('food_cm', q, ramp(P['food_cm'], q, a['food_c'] / a['fgov'][START] * 100))
        put('food_contribution', q, fg[q] * cm / 100)
        foh = put('food_overhead', q, foh * (1 + S('food_oh_g')) ** .25)
        fe = put('food_ebitda', q, R['food_contribution'][q] - foh)
        og[q] = put('ooh_gov', q, og[prev(q, 4)] * (1 + S('ooh_g')))
        put('ooh_contribution', q, og[q] * ramp(P['ooh_cm'], q, a['ooh_c'] / a['ogov'][START] * 100) / 100)
        ooh = put('ooh_overhead', q, ooh * (1 + S('ooh_oh_g')) ** .25)
        oe = put('ooh_ebitda', q, R['ooh_contribution'][q] - ooh)
        st0, st = st, put('im_stores', q, st + S('im_adds'))
        os_ = put('im_orders_per_store_day', q, os_ * (1 + S('im_ospd_g')))
        na = put('im_net_basket', q, na * (1 + S('im_naov_g')))
        orders = put('im_orders_mn', q, (st0 + st) / 2 * a['cal'] * os_ * DAYS[q] / 1e6)
        nov = put('im_nov', q, orders * na / 10)
        ig[q] = put('im_gov', q, nov * a['im_gov'] / a['nov'])
        cpo = a['cpo']
        for k in ('im_rev', 'im_ads', 'im_mix', 'im_inv'): cpo += put(k, q, ramp(P[k], q, 0.0))
        cpo += put('im_store_leverage', q, S('im_store_s') * (1 - a['ospd'] / os_))
        put('im_contribution_per_order', q, cpo)
        put('im_contribution', q, cpo * orders / 10)
        ioh = put('im_overhead', q, a['im_oh'] * (nov / a['nov']) ** S('im_oh_e') * (1 - ramp(P['im_oh_cut'], q, 0.0) / 100))
        ie = put('im_ebitda', q, R['im_contribution'][q] - ioh)
        sc = put('scd_ebitda', q, ramp(P['scd'], q, a['scd']))
        be = put('bets_ebitda', q, ramp(P['bets'], q, a['bets']))
        gg = put('gig_cost', q, -S('gig'))
        E = put('group_ebitda', q, fe + oe + ie + sc + be + gg)
        put('b2c_gov', q, fg[q] + og[q] + ig[q])
        put('b2c_gov_yoy', q, R['b2c_gov'][q] / (fg[prev(q, 4)] + og[prev(q, 4)] + ig[prev(q, 4)]) - 1)
        rent_ix *= st / st0 * (1 + S('rent_infl') / 100) ** .25
        rent = put('rent_added_back', q, a['rent'] * rent_ix)
        sbp = put('share_based_pay', q, -ramp(P['sbp'], q, a['sbp']))
        oi = put('other_income', q, cash * S('yield') / 400)
        own_dep += (capex_p - own_dep) / S('dep_life')
        dep = put('depreciation', q, -(a['dep'] * P['rou_share']['all'] * rent_ix + own_dep))
        fin = put('finance_cost', q, -((a['fin'] - P['nonlease_int']['all']) * rent_ix + P['nonlease_int']['all']))
        one = put('one_offs', q, -S('oneoff'))
        pbt = put('profit_before_tax', q, E + rent + sbp + oi + dep + fin + one)
        tax = put('tax', q, -max(pbt, 0) * S('tax_rate') / 100)
        put('pat', q, pbt + tax)
        capex_p = S('capex_base') + max(S('im_adds'), 0) * S('capex_store')
        put('capex', q, -capex_p)
        wc = put('working_capital', q, -(nov - nov_p) * 4 * S('wc_pct') / 100); nov_p = nov
        fcf = put('net_cash_flow', q, E + oi - capex_p + wc + one + tax - P['nonlease_int']['all'])
        cash = put('closing_cash', q, cash + fcf)
        put('im_cash_flow', q, ie - S('im_adds') * S('capex_store') * (S('im_adds') > 0) - S('im_capex_share') * S('capex_base') + wc + one)
    return R

STOCK = {'im_stores', 'closing_cash', 'im_orders_per_store_day', 'im_net_basket', 'food_cm', 'im_contribution_per_order', 'im_rev', 'im_ads', 'im_mix', 'im_inv', 'im_store_leverage', 'b2c_gov_yoy'}
def fy(R, line, y):
    v = [R[line][q] for q in QS if q[4:] == str(y)]
    return v[-1] if line in STOCK else sum(v)
def breakeven(R, line='group_ebitda'):
    """First quarter from which the line stays at or above zero."""
    ok = None
    for q in reversed(QS):
        if R[line][q] >= 0: ok = q
        else: break
    return ok or 'not by Q4FY31'
