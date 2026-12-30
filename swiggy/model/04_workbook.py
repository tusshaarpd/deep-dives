"""Excel workbook with live formulas. Run: python -I 04_workbook.py <data_dir> <out.xlsx>
Same logic as engine.py, one sheet per scenario. Change any yellow cell in Assumptions and every sheet updates."""
import sys, os, csv, site
sys.path.append(site.getusersitepackages()); H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from engine import *
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter as CL
D, OUT = sys.argv[1], sys.argv[2]
A, META = load_assumptions(os.path.join(H, 'assumptions.csv')); a, V, L = load_actuals(D)
Y, G, HD, BO = PatternFill('solid', fgColor='FFF2CC'), PatternFill('solid', fgColor='EDEDED'), PatternFill('solid', fgColor='1F3864'), Font(bold=True)
wb = Workbook(); ws = wb.active; ws.title = 'README'
NAMES = {'base': 'Base', 'upside': 'Upside', 'downside': 'Downside', 'current': 'Current course', 'focus': 'Focus'}
for t in ['Swiggy: driver model, as of Q2 FY27. Independent outside-in study on public data. Not investment advice.', 'INR crore unless a row says otherwise. Fiscal years end 31 March. GOV is before discounts; NOV is after discounts.', '',
          'Live: Assumptions, Base, Upside, Downside, Current course, Focus, Summary, Break-even tool, Checks. Change yellow cells only.', 'Not live: sheets starting with "Py" are results copied from the Python model at the shipped assumptions.', '',
          'Quarters to Q4 FY29 are the model period. FY30 and FY31 use the same logic and are a rough extension.', 'Contribution per order excludes wage inflation and the gain from bigger baskets. We assume the two cancel.',
          'New stores are assumed to run at the network average, so the drag from young stores is not shown.', 'Moving to owned inventory will raise reported revenue sharply (full price of goods). The model does not forecast revenue for that reason.', 'Focus is an option we test, not a forecast.']: ws.append([t])
ws['A1'].font = BO; ws.column_dimensions['A'].width = 120
def head(w, row, vals):
    for i, v in enumerate(vals, 1): c = w.cell(row, i, v); c.font = Font(bold=True, color='FFFFFF'); c.fill = HD; c.alignment = Alignment(wrap_text=True, vertical='top')

wa = wb.create_sheet('Assumptions'); head(wa, 1, ['Driver id', 'Applies to', 'Assumption', 'Unit'] + [NAMES[s] for s in SCN] + ['Basis', 'Evidence'])
ADDR = {}
for i, r in enumerate(META, 2):
    for j, v in enumerate([r['id'], r['applies'], r['label'], r['unit']] + [float(r[s]) for s in SCN] + [r['basis'], r['evidence']], 1):
        c = wa.cell(i, j, v)
        if 5 <= j <= 9: c.fill = Y; c.number_format = '0.0%' if r['unit'] == 'ratio' else '0.00'
    for k, s in enumerate(SCN): ADDR[s, r['id'], r['applies']] = f'Assumptions!${CL(5 + k)}${i}'
for c, w in zip('ABCDEFGHIJK', (16, 10, 48, 24, 10, 10, 10, 14, 10, 26, 90)): wa.column_dimensions[c].width = w
wa.freeze_panes = 'E2'
wc = wb.create_sheet('Actuals'); head(wc, 1, ['Item (Q2 FY27 unless stated)', 'Value', 'Source']); AC = {}
rows = [(k, v) for k, v in a.items() if not isinstance(v, dict)] + [(f'{k}_{q}', v) for k in ('fgov', 'ogov', 'igov') for q, v in a[k].items()]
DER = {'cal': 'Derived: effective stores / simple average', 'food_oh': 'Derived: contribution less adjusted EBITDA', 'ooh_oh': 'Derived: contribution less adjusted EBITDA', 'im_oh': 'Derived: contribution less adjusted EBITDA', 'naov': 'Derived: NOV / orders', 'cpo': 'Derived: contribution / orders'}
for i, (k, v) in enumerate(rows, 2): wc.append([k, v, DER.get(k, 'Reported: KPI workbook or Q2 FY27 letter')]); AC[k] = f'Actuals!$B${i}'
wc.column_dimensions['A'].width = 30; wc.column_dimensions['C'].width = 50

PQ = ['Q3FY26', 'Q4FY26', 'Q1FY27', 'Q2FY27']; COL = {q: i for i, q in enumerate(PQ + QS, 3)}; col = lambda q: CL(COL[q])
LINES = [('days', 'Days in quarter'), ('h1', 'FOOD DELIVERY'), ('food_gov', 'GOV'), ('food_cm', 'Contribution margin, % of GOV'), ('food_contribution', 'Contribution'), ('food_overhead', 'Costs below contribution'), ('food_ebitda', 'Adjusted EBITDA'),
         ('h2', 'OUT-OF-HOME'), ('ooh_gov', 'GOV'), ('ooh_cm', 'Contribution margin, % of GOV'), ('ooh_contribution', 'Contribution'), ('ooh_overhead', 'Costs below contribution'), ('ooh_ebitda', 'Adjusted EBITDA'),
         ('h3', 'INSTAMART'), ('im_stores', 'Dark stores at quarter end'), ('im_orders_per_store_day', 'Orders per store per day'), ('im_net_basket', 'Net basket, Rs'), ('im_orders_mn', 'Orders, million'), ('im_nov', 'NOV'), ('im_gov', 'GOV'),
         ('im_rev', 'Price investment reversed, Rs per order'), ('im_ads', 'Ads and take rate, Rs per order'), ('im_mix', 'Own brands and mix, Rs per order'), ('im_inv', 'Owned inventory, Rs per order'), ('im_store_leverage', 'Busier stores, Rs per order'),
         ('im_contribution_per_order', 'Contribution per order, Rs'), ('im_contribution', 'Contribution'), ('im_cut', 'Step cut in overhead, %'), ('im_overhead', 'Costs below contribution'), ('im_ebitda', 'Adjusted EBITDA'),
         ('h4', 'GROUP'), ('scd_ebitda', 'Supply chain adjusted EBITDA'), ('bets_ebitda', 'New bets adjusted EBITDA'), ('gig_cost', 'Gig-worker cost not passed on'), ('group_ebitda', 'GROUP ADJUSTED EBITDA'), ('b2c_gov', 'Consumer GOV'), ('b2c_gov_yoy', 'Consumer GOV growth'), ('flag', 'Stays at or above zero from here (1 = yes)'), ('im_flag', 'Instamart: same test'),
         ('h5', 'EBITDA TO PAT'), ('rent_ix', 'Lease index'), ('rent_added_back', 'Lease rent added back'), ('share_based_pay', 'Share-based pay'), ('other_income', 'Other income'), ('own_dep', 'Owned-asset depreciation'), ('depreciation', 'Depreciation'), ('finance_cost', 'Finance cost'), ('one_offs', 'One-offs'), ('profit_before_tax', 'Profit before tax'), ('tax', 'Tax'), ('pat', 'PROFIT AFTER TAX'),
         ('h6', 'CASH'), ('capex', 'Capex'), ('working_capital', 'Working capital'), ('net_cash_flow', 'Net cash flow'), ('closing_cash', 'CLOSING CASH')]
ROW = {k: i for i, (k, _) in enumerate(LINES, 4)}
YC = {y: CL(COL[QS[-1]] + 2 + i) for i, y in enumerate((28, 29, 30, 31))}
def sheet(s):
    w = wb.create_sheet(NAMES[s]); w['A1'] = f'{NAMES[s]} case, INR crore'; w['A1'].font = BO
    head(w, 3, ['Line', 'Status'] + PQ + QS + [''] + [f'FY{y}' for y in YC])
    for q in PQ: w.cell(2, COL[q], 'actual')
    for q in QS: w.cell(2, COL[q], 'model' if int(q[4:]) < 30 else 'extension')
    X = lambda k, q: f'{col(q)}{ROW[k]}'
    def S(k, q):
        for p in (q, 'FY27H2' if q[4:] == '27' else 'FY' + q[4:], 'all'):
            if (s, k, p) in ADDR: return ADDR[s, k, p]
    def ramp_(k, q, start):
        pts = [(START, start)] + sorted(((p, ADDR[s2, i, p]) for (s2, i, p) in ADDR if s2 == s and i == k), key=lambda t: dist(START, t[0]))
        for (p0, x), (p1, y) in zip(pts, pts[1:]):
            if dist(q, p1) >= 0: return f'({x}+({y}-{x})*{dist(p0, q)}/{dist(p0, p1)})'
        return pts[-1][1]
    for k, lab in LINES:
        w.cell(ROW[k], 1, lab)
        if k[0] == 'h' and k[1:].isdigit(): w.cell(ROW[k], 1).font = BO; [setattr(w.cell(ROW[k], j), 'fill', G) for j in range(1, 30)]
        if lab.isupper(): w.cell(ROW[k], 1).font = BO
    for q in PQ:
        for k, z in (('food_gov', 'fgov'), ('ooh_gov', 'ogov'), ('im_gov', 'igov')): w[X(k, q)] = '=' + AC[f'{z}_{q}']
        w[X('b2c_gov', q)] = f"={X('food_gov', q)}+{X('ooh_gov', q)}+{X('im_gov', q)}"
    p = START
    for k, z in dict(food_contribution='food_c', food_overhead='food_oh', food_ebitda='food_e', ooh_contribution='ooh_c', ooh_overhead='ooh_oh', ooh_ebitda='ooh_e', im_stores='stores', im_orders_per_store_day='ospd', im_net_basket='naov', im_orders_mn='orders', im_nov='nov',
                     im_contribution_per_order='cpo', im_contribution='im_c', im_overhead='im_oh', im_ebitda='im_e', scd_ebitda='scd', bets_ebitda='bets', rent_added_back='rent', other_income='oi', pat='pat', closing_cash='cash').items(): w[X(k, p)] = '=' + AC[z]
    for k, z in dict(share_based_pay='sbp', depreciation='dep', finance_cost='fin', capex='capex').items(): w[X(k, p)] = '=-' + AC[z]
    w[X('group_ebitda', p)] = f"={X('food_ebitda', p)}+{X('ooh_ebitda', p)}+{X('im_ebitda', p)}+{X('scd_ebitda', p)}+{X('bets_ebitda', p)}"
    w[X('rent_ix', p)] = 1; w[X('own_dep', p)] = f"={AC['dep']}*(1-{S('rou_share', p)})"
    w[X('food_cm', p)] = f"={AC['food_c']}/{AC['fgov_' + p]}*100"; w[X('ooh_cm', p)] = f"={AC['ooh_c']}/{AC['ogov_' + p]}*100"
    for q in QS:
        o, y4 = prev(q), prev(q, 4); F = {}
        F['days'] = DAYS[q]
        for z, m in (('food', 'food'), ('ooh', 'ooh')):
            F[f'{z}_gov'] = f"={X(f'{z}_gov', y4)}*(1+{S(f'{z}_g', q)})"; F[f'{z}_cm'] = '=' + ramp_(f'{z}_cm', q, f"${col(START)}${ROW[f'{z}_cm']}")
            F[f'{z}_contribution'] = f"={X(f'{z}_gov', q)}*{X(f'{z}_cm', q)}/100"; F[f'{z}_overhead'] = f"={X(f'{z}_overhead', o)}*(1+{S(f'{z}_oh_g', q)})^0.25"
            F[f'{z}_ebitda'] = f"={X(f'{z}_contribution', q)}-{X(f'{z}_overhead', q)}"
        F['im_stores'] = f"={X('im_stores', o)}+{S('im_adds', q)}"; F['im_orders_per_store_day'] = f"={X('im_orders_per_store_day', o)}*(1+{S('im_ospd_g', q)})"; F['im_net_basket'] = f"={X('im_net_basket', o)}*(1+{S('im_naov_g', q)})"
        F['im_orders_mn'] = f"=({X('im_stores', o)}+{X('im_stores', q)})/2*{AC['cal']}*{X('im_orders_per_store_day', q)}*{X('days', q)}/1000000"
        F['im_nov'] = f"={X('im_orders_mn', q)}*{X('im_net_basket', q)}/10"; F['im_gov'] = f"={X('im_nov', q)}*{AC['im_gov']}/{AC['nov']}"
        for k in ('im_rev', 'im_ads', 'im_mix', 'im_inv'): F[k] = '=' + ramp_(k, q, '0')
        F['im_store_leverage'] = f"={S('im_store_s', q)}*(1-{AC['ospd']}/{X('im_orders_per_store_day', q)})"
        F['im_contribution_per_order'] = f"={AC['cpo']}+SUM({X('im_rev', q)}:{X('im_store_leverage', q)})"; F['im_contribution'] = f"={X('im_contribution_per_order', q)}*{X('im_orders_mn', q)}/10"
        F['im_cut'] = '=' + ramp_('im_oh_cut', q, '0'); F['im_overhead'] = f"={AC['im_oh']}*({X('im_nov', q)}/{AC['nov']})^{S('im_oh_e', q)}*(1-{X('im_cut', q)}/100)"
        F['im_ebitda'] = f"={X('im_contribution', q)}-{X('im_overhead', q)}"
        F['scd_ebitda'] = '=' + ramp_('scd', q, AC['scd']); F['bets_ebitda'] = '=' + ramp_('bets', q, AC['bets']); F['gig_cost'] = '=-' + S('gig', q)
        F['group_ebitda'] = '=' + '+'.join(X(k, q) for k in ('food_ebitda', 'ooh_ebitda', 'im_ebitda', 'scd_ebitda', 'bets_ebitda', 'gig_cost'))
        F['b2c_gov'] = f"={X('food_gov', q)}+{X('ooh_gov', q)}+{X('im_gov', q)}"; F['b2c_gov_yoy'] = f"={X('b2c_gov', q)}/{X('b2c_gov', y4)}-1"
        nx = QS[QS.index(q) + 1] if q != QS[-1] else None
        for f_, k in (('flag', 'group_ebitda'), ('im_flag', 'im_ebitda')): F[f_] = f"=IF(AND({X(k, q)}>=0,{X(f_, nx) + '=1' if nx else 'TRUE'}),1,0)"
        F['rent_ix'] = f"={X('rent_ix', o)}*{X('im_stores', q)}/{X('im_stores', o)}*(1+{S('rent_infl', q)}/100)^0.25"; F['rent_added_back'] = f"={AC['rent']}*{X('rent_ix', q)}"
        F['share_based_pay'] = '=-' + ramp_('sbp', q, AC['sbp']); F['other_income'] = f"={X('closing_cash', o)}*{S('yield', q)}/400"
        F['own_dep'] = f"={X('own_dep', o)}+(-{X('capex', o)}-{X('own_dep', o)})/{S('dep_life', q)}"; F['depreciation'] = f"=-({AC['dep']}*{S('rou_share', q)}*{X('rent_ix', q)}+{X('own_dep', q)})"
        F['finance_cost'] = f"=-(({AC['fin']}-{S('nonlease_int', q)})*{X('rent_ix', q)}+{S('nonlease_int', q)})"; F['one_offs'] = '=-' + S('oneoff', q)
        F['profit_before_tax'] = '=' + '+'.join(X(k, q) for k in ('group_ebitda', 'rent_added_back', 'share_based_pay', 'other_income', 'depreciation', 'finance_cost', 'one_offs'))
        F['tax'] = f"=-MAX({X('profit_before_tax', q)},0)*{S('tax_rate', q)}/100"; F['pat'] = f"={X('profit_before_tax', q)}+{X('tax', q)}"
        F['capex'] = f"=-({S('capex_base', q)}+MAX({S('im_adds', q)},0)*{S('capex_store', q)})"; F['working_capital'] = f"=-({X('im_nov', q)}-{X('im_nov', o)})*4*{S('wc_pct', q)}/100"
        F['net_cash_flow'] = '=' + '+'.join(X(k, q) for k in ('group_ebitda', 'other_income', 'capex', 'working_capital', 'one_offs', 'tax')) + '-' + S('nonlease_int', q); F['closing_cash'] = f"={X('closing_cash', o)}+{X('net_cash_flow', q)}"
        for k, v in F.items(): w[X(k, q)] = v
    for y, c in YC.items():
        f_, l_ = col(f'Q1FY{y}'), col(f'Q4FY{y}')
        for k in ROW:
            if (k[0] == 'h' and k[1:].isdigit()) or k in ('flag', 'im_flag', 'rent_ix', 'im_cut', 'ooh_cm', 'im_net_basket'): continue
            r = ROW[k]; w[f'{c}{r}'] = f'={l_}{r}' if k in STOCK else f'=SUM({f_}{r}:{l_}{r})'
    for y, c in YC.items(): w[f"{c}{ROW['food_cm']}"] = f"={c}{ROW['food_contribution']}/{c}{ROW['food_gov']}*100"; w[f"{c}{ROW['im_contribution_per_order']}"] = f"={c}{ROW['im_contribution']}/{c}{ROW['im_orders_mn']}*10"
    for y, c in YC.items():
        r = ROW['b2c_gov']; w[f"{c}{ROW['b2c_gov_yoy']}"] = f"={c}{r}/" + (f"SUM({col('Q1FY27')}{r}:{col('Q4FY27')}{r})" if y == 28 else f'{YC[y - 1]}{r}') + '-1'
    for k, r in ROW.items():
        for j in range(3, 30): w.cell(r, j).number_format = '0.0%' if k == 'b2c_gov_yoy' else '0.0' if k in ('food_cm', 'ooh_cm', 'im_rev', 'im_ads', 'im_mix', 'im_inv', 'im_store_leverage', 'im_contribution_per_order', 'im_cut') else '0.000' if k == 'rent_ix' else '#,##0'
    w.column_dimensions['A'].width = 44; w.freeze_panes = 'C4'
for s in SCN: sheet(s)

w = wb.create_sheet('Summary', 1); w['A1'] = 'Scenario summary (live)'; w['A1'].font = BO; head(w, 3, ['INR crore'] + [NAMES[s] for s in SCN])
f, l = col(QS[0]), col(QS[-1]); hdr = f'${f}$3:${l}$3'
SUM = [('Group adjusted EBITDA, Q4 FY28', lambda n: f"='{n}'!{col('Q4FY28')}{ROW['group_ebitda']}"), ('Group break-even quarter (stays positive)', lambda n: f"=IFERROR(INDEX('{n}'!{hdr},MATCH(1,'{n}'!{f}{ROW['flag']}:{l}{ROW['flag']},0)),\"not by Q4FY31\")"),
       ('Instamart break-even quarter', lambda n: f"=IFERROR(INDEX('{n}'!{hdr},MATCH(1,'{n}'!{f}{ROW['im_flag']}:{l}{ROW['im_flag']},0)),\"not by Q4FY31\")"), ('PAT, FY29', lambda n: f"='{n}'!{YC[29]}{ROW['pat']}"), ('PAT, FY30', lambda n: f"='{n}'!{YC[30]}{ROW['pat']}"),
       ('Lowest closing cash', lambda n: f"=MIN('{n}'!{f}{ROW['closing_cash']}:{l}{ROW['closing_cash']})"), ('Quarter of lowest cash', lambda n: f"=INDEX('{n}'!{hdr},MATCH(MIN('{n}'!{f}{ROW['closing_cash']}:{l}{ROW['closing_cash']}),'{n}'!{f}{ROW['closing_cash']}:{l}{ROW['closing_cash']},0))"),
       ('Consumer GOV growth, FY28', lambda n: f"='{n}'!{YC[28]}{ROW['b2c_gov_yoy']}"), ('Consumer GOV growth, FY29', lambda n: f"='{n}'!{YC[29]}{ROW['b2c_gov_yoy']}")]
for i, (lab, fn) in enumerate(SUM, 4):
    w.cell(i, 1, lab)
    for j, s in enumerate(SCN, 2): c = w.cell(i, j, fn(NAMES[s])); c.number_format = '0.0%' if 'growth' in lab else '#,##0'
for i, (lab, cond) in enumerate([('Target: EBITDA at or above zero in Q4 FY28', '{c}4>=0'), ('Target: positive PAT in FY29', '{c}7>0'), ('Target: GOV growth of 20% in FY28 and FY29', 'AND({c}11>=0.2,{c}12>=0.2)'), ('Target: funded from existing cash', '{c}9>0')], 14):
    w.cell(i, 1, lab)
    for j in range(2, 7): w.cell(i, j, f'=IF({cond.format(c=CL(j))},"met","not met")')
w.column_dimensions['A'].width = 48; [setattr(w.column_dimensions[c], 'width', 16) for c in 'BCDEF']

w = wb.create_sheet('Break-even tool', 2); w.column_dimensions['A'].width = 62; w.column_dimensions['B'].width = 14
T_ = [('Instamart break-even tool (live)', None), ('Annualised NOV at break-even', 60000), ('Net basket, Rs', '=' + AC['naov']), ('Contribution per order, Rs', 30), ('Overhead growth for each 1% of NOV growth', .3), ('Extra cost counted by Blinkit but not by Instamart (supply chain loss)', 0), ('', None),
      ('Orders a quarter, million', '=B2/4/B3*10'), ('Contribution a quarter', '=B8*B4/10'), ('Costs below contribution at that size', f"={AC['im_oh']}*(B2/4/{AC['nov']})^B5+B6"), ('Result a quarter', '=B9-B10'), ('Contribution per order needed, Rs', '=B10/B8*10'), ('Most that costs below contribution may be', '=B9-B6'), ('Growth allowed against Q2 FY27', f"=B13/{AC['im_oh']}-1")]
for i, (x, y) in enumerate(T_, 1):
    w.cell(i, 1, x)
    if y is not None: c = w.cell(i, 2, y); c.number_format = '0.0%' if 'Growth allowed' in x else '0.00' if 'Overhead growth' in x else '#,##0.0'; c.fill = Y if 2 <= i <= 6 else G
w['A1'].font = BO

w = wb.create_sheet('Checks'); head(w, 1, ['Check', 'Value', 'Result']); i = 2
def ck(lab, fm):
    global i; w.cell(i, 1, lab); w.cell(i, 2, '=' + fm); w.cell(i, 3, f'=IF(ABS(B{i})<0.5,"pass","FAIL")'); i += 1
ck('Q2 FY27 segments less reported group EBITDA', f"Base!{col(START)}{ROW['group_ebitda']}-{AC['ebitda']}")
ck('Q2 FY27 EBITDA to PAT walk less reported PAT', f"{AC['ebitda']}+{AC['rent']}-{AC['sbp']}+{AC['oi']}-{AC['dep']}-{AC['fin']}-{AC['assoc']}-{AC['pat']}")
for s in SCN:
    n = NAMES[s]; rg = lambda k: f"SUM('{n}'!{f}{ROW[k]}:{l}{ROW[k]})"
    ck(f'{n}: opening cash + flows - closing cash', f"{AC['cash']}+{rg('net_cash_flow')}-'{n}'!{l}{ROW['closing_cash']}")
    ck(f'{n}: segments - group EBITDA, all quarters', '+'.join(rg(k) for k in ('food_ebitda', 'ooh_ebitda', 'im_ebitda', 'scd_ebitda', 'bets_ebitda', 'gig_cost')) + '-' + rg('group_ebitda'))
    ck(f'{n}: EBITDA walk - PAT, all quarters', '+'.join(rg(k) for k in ('group_ebitda', 'rent_added_back', 'share_based_pay', 'other_income', 'depreciation', 'finance_cost', 'one_offs', 'tax')) + '-' + rg('pat'))
i += 1; w.cell(i, 1, 'Excel against the Python model at shipped assumptions. These will show FAIL once you change an input; that is expected.').font = BO; i += 1
for s in SCN:
    r = run(A[s], a)
    for k in ('group_ebitda', 'im_ebitda', 'pat', 'closing_cash'):
        for q in ('Q4FY28', 'Q4FY29', 'Q4FY31'): ck(f'{NAMES[s]} {k} {q}', f"'{NAMES[s]}'!{col(q)}{ROW[k]}-({r[k][q]!r})")
w.column_dimensions['A'].width = 70
for nm, fn in [('Py bridge', 'model_bridge_q4fy28'), ('Py initiatives', 'model_initiatives'), ('Py sensitivity', 'model_sensitivity'), ('Py target paths', 'model_what_would_hit'), ('Py options', 'model_options'), ('Py options by multiple', 'model_options_by_multiple'), ('Py milestones', 'model_milestones'), ('Py peer break-even', 'model_breakeven_peer')]:
    w = wb.create_sheet(nm)
    for j, r in enumerate(csv.reader(open(os.path.join(D, fn + '.csv'), encoding='utf-8')), 1):
        for z, v in enumerate(r, 1):
            try: v = float(v)
            except ValueError: pass
            c = w.cell(j, z, v)
            if isinstance(v, float): c.number_format = '#,##0.0'
    head(w, 1, [c.value for c in w[1]]); w.column_dimensions['A'].width = 52
wb.save(OUT); print('workbook written:', OUT)
