import re, json, sys
from bs4 import BeautifulSoup
s = open(sys.argv[1], encoding='utf-8', errors='replace').read()
L = s[:s.find('ff_list_ed_right')]
soup = BeautifulSoup(L, 'html.parser')
T = lambda el: re.sub(r'\s+', ' ', el.get_text(' ')).strip()
def kwtext(span):
    t = T(span)
    if t.startswith('Tactician'):
        cols = [re.search(r'color:\s*([a-z]+)', x.get('style', '')).group(1) for x in span.find_all('span', style=True)]
        m = {'gray': 'Black', 'orange': 'Orange', 'green': 'Green'}
        t = 'Tactician (' + ', '.join(m.get(c, c) for c in cols) + ')'
    return re.sub(r'\s+([,)])', r'\1', re.sub(r'\(\s+', '(', t))
def weapons(tbl):
    out = []
    for tr in tbl.find_all('tr', recursive=False) or tbl.find('tbody').find_all('tr', recursive=False):
        tds = tr.find_all('td', recursive=False)
        if len(tds) == 5:
            out.append({'n': T(tds[0]), 'r': T(tds[1]), 'd': T(tds[2]), 'ap': T(tds[3]), 'k': ', '.join(kwtext(x) for x in tds[4].find_all('span', class_='builder_drawer_button')) or '-'})
    return out
units = []
for div in soup.select('div.ff_unit_listing'):
    title = div.select_one('.ff_unit_title')
    name = T(title.find('h4'))
    tds = title.find_all('td')
    tp = T(tds[1])
    mt = re.match(r'(\w+)\s*\[(\d+)\+?\]', tp)
    u = {'id': int(div['class'][1].rsplit('_', 1)[1]), 'name': name, 'type': mt.group(1), 'pts': int(mt.group(2))}
    form = div.find('form')
    tables = form.select('div.ff_unit_listing_table_wrapper > table')
    hdr = [T(x) for x in tables[0].find_all('th')]
    vals = [T(x) for x in tables[0].find_all('tr')[1].find_all('td')]
    u['stats'] = dict(zip(hdr, vals))
    kw = form.select_one('.ff_unit_listing_keywords')
    lines = [[]]
    for ch in kw.children:
        if getattr(ch, 'name', None) == 'br': lines.append([]); continue
        lines[-1].append(ch)
    kws, orders, cmd, special = [], [], '', []
    for ln in lines:
        spans = []
        for ch in ln:
            if getattr(ch, 'name', None) != 'span': continue
            if 'builder_drawer_button' in (ch.get('class') or []): spans.append(ch)
            else: spans += ch.find_all('span', class_='builder_drawer_button', recursive=False)
        txt = ' '.join(T(c) if hasattr(c, 'get_text') else str(c) for c in ln).strip()
        if txt.startswith('Commander Orders'): cmd = ', '.join(kwtext(x) for x in spans)
        elif ln and getattr(ln[0], 'name', None) == 'span' and 'no_italic' in (ln[0].get('class') or []):
            for x in spans:
                t = kwtext(x)
                (special if t.startswith('Special') else orders).append(t)
        else: kws += [kwtext(x) for x in spans]
    u['kw'] = kws; u['orders'] = orders; u['cmd'] = cmd
    if special: u['note'] = '; '.join(re.sub(r'^Special \(\s*|\)$', '', x) for x in special)
    comps = []
    for tr in tables[1].find_all('tr', recursive=False) if tables[1].find('tbody') is None else tables[1].find('tbody').find_all('tr', recursive=False):
        tds = tr.find_all('td', recursive=False)
        if len(tds) < 2: continue
        b = tds[0].find('b')
        c = {'n': T(b).rstrip('*'), 'opt': '*' in T(b)}
        cnt = re.search(r'x\s*(\d+)', ''.join(str(x) for x in b.next_siblings if isinstance(x, str)))
        c['x'] = int(cnt.group(1)) if cnt else 1
        if T(tds[0]).startswith('[Drone]'): c['drone'] = True
        inner = tds[1].find_all('table', recursive=False)
        c['w'] = weapons(inner[0].find('tbody') or inner[0])
        for sel in tds[0].find_all('select'):
            opts = [o for o in sel.find_all('option') if o['value'] != '0']
            first = T(sel.find('option'))
            if 'component_extra_count_select' in sel['class']:
                c['extraKind'] = 'optional' if first == 'Not Selected' else 'more'
                c['extra'] = [int(re.search(r'\[\+(\d+)\]', T(o)).group(1)) for o in opts]
            elif sel.get('data-global'):
                tb = tds[1].find('table', class_='ff_comp_upgrade_option_table_' + sel['data-global'])
                c['gup'] = {'n': re.sub(r'\s*\[.*', '', T(opts[0])), 'p': [int(re.search(r'\[\+(\d+)\]', T(o)).group(1)) for o in opts], 'w': weapons(tb.find('tbody') or tb) if tb else []}
            else:
                ups = []
                for o in opts:
                    m = re.match(r'\[\+(\d+)\]\s*(.*)', T(o))
                    tb = tds[1].find('table', class_='ff_comp_upgrade_option_table_' + o['value'])
                    ups.append({'n': m.group(2), 'p': int(m.group(1)), 'w': weapons(tb.find('tbody') or tb) if tb else []})
                c['up'] = ups
        comps.append(c)
    u['comps'] = comps
    units.append(u)
json.dump(units, open(sys.argv[2], 'w'), ensure_ascii=False, indent=1)
print(len(units))
