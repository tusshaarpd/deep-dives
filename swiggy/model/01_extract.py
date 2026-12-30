"""Swiggy KPI workbook -> tidy CSV. Run: python -I 01_extract.py <xlsx> <data_dir>
Every row keeps its source sheet and cell. INR bn is also given in INR crore (x100)."""
import sys, site
sys.path.append(site.getusersitepackages())   # -I hides user packages; add that one trusted path
import csv, re, os
import openpyxl

src, out = sys.argv[1], sys.argv[2]
wb = openpyxl.load_workbook(src, data_only=True, read_only=False)
SEG = {'1': 'platform', '2': 'food_delivery', '3': 'quick_commerce', '4': 'out_of_home',
       '5': 'supply_chain', '6': 'platform_innovations'}
PER = re.compile(r'^(Q[1-4])?FY\d\d$')

def slug(s):
    s = s.lower().replace('(*)', '').replace('%', 'pct').replace('#', '')
    s = re.sub(r'\(as a pct of gov\)', 'pct_gov', s).replace('adj ebitda', 'adjusted ebitda')
    s = re.sub(r'\([^)]*\)', '', s) if 'pct_gov' not in s else s
    return re.sub(r'_+', '_', re.sub(r'[^a-z0-9]+', '_', s)).strip('_')

def unit(sheet_unit, label):
    l = label.lower()
    if l in ('yoy', 'qoq') or '%' in l: return 'ratio'
    if '(million)' in l: return 'million'
    if 'inr per order' in l: return 'INR per order'
    if 'mn sq ft' in l: return 'million sq ft'
    if l.startswith('platform frequency'): return 'orders per user per month'
    if 'orders/dark store' in l: return 'orders per store per day'
    if '(#)' in l or 'dark stores' in l: return 'count'
    return sheet_unit

rows, skipped = [], []
for ws in wb:
    if ws.title in ('Cover', 'Glossary'): continue
    seg, periods, base, last, block = None, {}, 'INR bn', None, ''
    for r in ws.iter_rows():
        cells = [c for c in r if c.value is not None]
        if not cells: continue
        first = cells[0]; label = str(first.value).strip()
        m = re.match(r'^(\d)\) ', label)
        if m: seg = SEG[m.group(1)]; periods = {}; continue
        if label == 'Consolidated cash balance': seg, block = 'cash_walk', ''; continue
        if re.match(r'^i+\)', label): seg = 'recon_revenue' if label.startswith('i) ') else 'recon_ebitda'; continue
        hdr = {c.column: str(c.value).strip() for c in cells[1:] if PER.match(str(c.value).strip())}
        if len(hdr) >= 3:
            periods = hdr; base = 'INR crore' if 'INR Cr' in label else 'INR bn'; last = None; continue
        if not periods or len(cells) < 2: continue
        name = slug(label)
        u = unit(base, label)
        if name in ('yoy', 'qoq'): name = f'{last}_{name}'
        else: last = name
        for c in cells[1:]:
            if c.column not in periods: continue
            if not isinstance(c.value, (int, float)):
                skipped.append((ws.title, c.coordinate, repr(c.value))); continue
            cr = c.value * 100 if u == 'INR bn' else (c.value if u == 'INR crore' else '')
            rows.append([periods[c.column], seg, name, c.value, u, cr, ws.title, c.coordinate, label])
with open(os.path.join(out, 'kpi_tidy.csv'), 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f); w.writerow('period segment metric value unit value_inr_cr source_sheet source_cell source_label'.split()); w.writerows(rows)
print(len(rows), 'values;', len(skipped), 'non-numeric cells skipped:', skipped)
