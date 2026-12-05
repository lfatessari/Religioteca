import re, glob
def norm(c): return c.strip().upper().replace(',', '.')
recs = {}   # code -> dict
order = []
def put(code, name, img, e, src):
    k = norm(code) if code else 'NAME:' + name
    if k in recs: return
    recs[k] = dict(code=code.strip().replace(',', '.') if code else '', name=name.strip(), img=img.strip(), e=e.strip(), src=src)
    order.append(k)
# 1) extra (prioridade)
for l in open('extra.txt', encoding='utf-8'):
    if not l.strip(): continue
    n, c, i, e = (l.rstrip('\n').split('|') + ['', '', ''])[:4]
    if c.upper() == '123.U5': continue
    put(c, n, i, e, 'extra')
# 2) oficial
wbn = {}
for f in glob.glob('wb_*.txt'):
    for l in open(f, encoding='utf-8'):
        if '|' in l:
            r, n = l.rstrip('\n').split('|', 1); wbn[norm(r)] = (r.strip(), n.strip(), f)
def fundo(code, wbname):
    c = code.upper(); w = (wbname or '').lower()
    if c.endswith('.GB') or 'see-through' in w or 'glasboden' in w or 'open' in w: return 'Fundo de vidro safira.'
    if c.endswith('.SB') or 'closed' in w: return 'Fundo fechado.'
    return ''
for f in ['of_tangente.txt', 'of_store.txt', 'of_extra.txt']:
    for l in open(f, encoding='utf-8'):
        if not l.strip(): continue
        n, refs, img = l.rstrip('\n').split('|')[:3]
        n = n[0].upper() + n[1:]
        for r in [x.strip() for x in refs.split('/')]:
            if not r: continue
            put(r, n, img, fundo(r, wbn.get(norm(r), ('', '', ''))[1]), 'oficial')
# 3) twice unique
for l in open('of_twice.txt', encoding='utf-8'):
    n, img = l.rstrip('\n').split('|')
    code = '123.U5' if 'Tangente 33 Twice Unique "Now"' in n else ''
    put(code, n + ' – edição limitada de 5 pares (ouro e aço)', img, 'Série Twice Unique: cada edição tem cinco pares numerados, um relógio de ouro e um de aço.', 'oficial')
# 4) WatchBase
fam = {'wb_tangente.txt': 'tangente', 'wb_club.txt': 'club', 'wb_metro.txt': 'metro'}
def wbfam(r, f):
    if f in fam: return fam[f]
    n = int(re.match(r'\d+', r).group())
    if f == 'wb_ahoi_lambda.txt': return 'ahoi' if n < 900 else 'lambda'
    return 'tangomat' if n < 1000 else 'minimatik'
for k, (r, n, f) in wbn.items():
    slug = r.lower().replace('.', '-').replace(',', '-')
    url = f'https://watchbase.com/nomos-glashutte/{wbfam(r, f)}/{slug}'
    e = 'Visto no banco de dados WatchBase (foto na página do link).'
    fu = fundo(r, n)
    put(r, n, url, (fu + ' ' + e).strip(), 'watchbase')
# saída
out = open('dados_NOMOS.txt', 'w', encoding='utf-8')
names = set()
for k in order:
    d = recs[k]
    nm = d['name'].replace('|', '/')
    b = f"{nm} - {d['code']}" if d['code'] else nm
    assert b not in names, b
    names.add(b)
    out.write(f"{nm}|{d['code']}|{d['img']}|{d['e']}\n")
out.close()
from collections import Counter
print(len(order), Counter(recs[k]['src'] for k in order))
