"""Pedido do usuário (23/12/2026): insere na aba Marcas, em ordem alfabética, as marcas seguidas pela
@microbrand.spotter que não estavam na planilha (lista em novas.json). Grava só A (nome), H (Instagram) e M (origem).
Base: inserir_947.py. Não usa insert_rows (célula solta em XFD).
Uso: python3 inserir_447.py ENTRADA.xlsx SAIDA.xlsx novas.json estado_entrada.json estado_saida.json linhas.json"""
import sys, copy, gc, time, json, re, unicodedata, bisect
import openpyxl
ENT, SAI, NOVAS, EST0, EST1, LINHAS = sys.argv[1:7]
t0 = time.time()
novas = json.load(open(NOVAS, encoding='utf-8'))
N = len(novas)

def k(s):
    s = str(s)
    for a, b in (('ø', 'o'), ('Ø', 'O'), ('ß', 'ss'), ('æ', 'ae'), ('ł', 'l'), ('Ł', 'L')): s = s.replace(a, b)
    return re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower())

def snap_ro(path):
    wb = openpyxl.load_workbook(path, read_only=True)
    mar = [tuple(r) for r in wb['Marcas'].iter_rows(min_row=1, max_col=13, values_only=True)]
    rel = [tuple(r) for r in wb['Relógios'].iter_rows(min_row=1, max_col=5, values_only=True)]
    abas = wb.sheetnames; wb.close()
    return mar, rel, abas

mar0, rel0, abas0 = snap_ro(ENT)
nomes = [r[0] for r in mar0]                      # índice i -> linha i+1
assert all(nomes), 'linha sem nome'
exist = {k(n) for n in nomes[1:]}
rep = [n['A'] for n in novas if k(n['A']) in exist]
assert not rep, ('já existem', rep)
assert len({k(n['A']) for n in novas}) == N, 'repetida na lista'
# espinha em ordem alfabética (maior subsequência crescente): ignora as linhas antigas fora de ordem
ks = [k(n) for n in nomes[1:]]
tails, tk, prev = [], [], [None] * len(ks)
for i, x in enumerate(ks):
    p = bisect.bisect_right(tk, x)
    prev[i] = tails[p - 1] if p else None
    if p == len(tails): tails.append(i); tk.append(x)
    else: tails[p] = i; tk[p] = x
esp = []; i = tails[-1]
while i is not None: esp.append(i); i = prev[i]
esp.reverse(); ek = [ks[i] for i in esp]
print('linhas antigas fora de ordem:', len(ks) - len(esp))
antes = {}                                         # linha antiga -> novas que entram antes dela
for n in sorted(novas, key=lambda n: k(n['A'])):
    p = bisect.bisect_right(ek, k(n['A']))
    lo = esp[p - 1] + 3 if p else 2                # logo depois da vizinha anterior em ordem...
    hi = esp[p] + 2 if p < len(esp) else len(nomes) + 1   # ...até logo antes da vizinha seguinte
    x = k(n['A'])
    lin = min(range(lo, hi + 1), key=lambda q: (sum(ks[j - 2] > x for j in range(lo, q)) + sum(ks[j - 2] < x for j in range(q, hi)), -q))
    antes.setdefault(lin, []).append(n)
novo, d = {}, 0
for r in range(1, len(nomes) + 2):
    d += len(antes.get(r, [])); novo[r] = r + d
exp = []; pos = []
for r in range(1, len(nomes) + 2):
    for n in antes.get(r, []):
        exp.append((n['A'],) + (None,) * 6 + (n['H'],) + (None,) * 4 + (n['M'],)); pos.append({'marca': n['A'], 'linha': len(exp)})
    if r <= len(nomes): exp.append(mar0[r - 1])
json.dump(pos, open(LINHAS, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)

if SAI != '-':
    wb = openpyxl.load_workbook(ENT)
    m = wb['Marcas']
    print('carregado', round(time.time() - t0), 's', flush=True)
    assert len(m._hyperlinks) == 0 and len(m.merged_cells.ranges) == 0 and len(m.conditional_formatting) == 0
    print('filtro', m.auto_filter.ref, 'painel', m.freeze_panes, 'validações', len(m.data_validations.dataValidation), 'tabelas', list(m.tables))
    forms = [c.coordinate for c in m._cells.values() if isinstance(c.value, str) and c.value.startswith('=')]
    print('fórmulas', len(forms), [(c, m[c].value) for c in forms[:3]])
    assert not forms, 'há fórmulas: ajustar referências'
    vis0 = {r: tuple(m._cells[(r, c)]._style if (r, c) in m._cells else None for c in range(1, 14)) for r in range(1, len(nomes) + 1)}
    rm = nomes.index('Aevig') + 1
    limpo = nomes.index(sys.argv[7]) + 1 if len(sys.argv) > 7 else rm
    estilo = {c: copy.copy(m._cells[(limpo, c)]._style) for c in range(1, 14) if (limpo, c) in m._cells}
    alt = m.row_dimensions[limpo].height if limpo in m.row_dimensions else None
    print('estilo copiado de', nomes[limpo - 1], 'altura', alt, 'fundo A', m.cell(limpo, 1).fill.fill_type)
    cel = {}; tortos = []
    for (r, c), cell in m._cells.items():
        nr = novo.get(r, r + d); cell.row = nr; cel[(nr, c)] = cell
        if cell.hyperlink:                          # o link não acompanha a célula sozinho
            cell.hyperlink.ref = cell.coordinate
            if str(cell.value).startswith('http') and cell.hyperlink.target != cell.value:
                cell.hyperlink.target = cell.value; tortos.append(cell.coordinate)
    m._cells = cel; print('links tortos corrigidos', len(tortos))
    rd = m.row_dimensions; its = [(r, rd.pop(r)) for r in sorted(rd.keys())]
    for r, dim in its:
        nr = novo.get(r, r + d); dim.index = nr; rd[nr] = dim
    por = {n['A']: n for n in novas}
    for p in pos:
        for c, st in estilo.items(): m.cell(p['linha'], c)._style = copy.copy(st)
        n = por[p['marca']]
        m.cell(p['linha'], 1).value, m.cell(p['linha'], 8).value, m.cell(p['linha'], 13).value = n['A'], n['H'], n['M']
        if alt: rd[p['linha']].height = alt
    if m.auto_filter.ref:
        a, b = m.auto_filter.ref.split(':'); m.auto_filter.ref = a + ':' + re.sub(r'\d+', lambda x: str(novo.get(int(x.group()), int(x.group()) + d)), b)
    for r, v in vis0.items():
        for c in range(1, 14):
            if v[c - 1] is not None: assert m._cells[(novo[r], c)]._style == v[c - 1]
    wb.save(SAI); print('salvo', round(time.time() - t0), 's', flush=True)
    del wb, m, cel; gc.collect()
    mar1, rel1, abas1 = snap_ro(SAI)
    ok = True
    if rel0 != rel1: ok = False; print('ERRO Relógios diferente')
    if abas0 != abas1: ok = False; print('ERRO abas', abas0, abas1)
    if mar1 != exp:
        ok = False; print('ERRO Marcas', len(exp), len(mar1), [(i + 1, a[0], b[0]) for i, (a, b) in enumerate(zip(exp, mar1)) if a != b][:8])
    print('Marcas', len(mar0) - 1, '->', len(mar1) - 1, '| Relógios', len(rel0) - 1, '->', len(rel1) - 1)
else: ok = True

e = json.load(open(EST0, encoding='utf-8'))
nl = {n: novo[i + 1] for i, n in enumerate(nomes)}
e['proxima_linha_marcas'] = novo[e['proxima_linha_marcas']]
for nome, v in e.get('marcas_ja_feitas_fora_da_ordem', {}).items():
    v['linha_marcas'] = nl.get(nome) or novo[v['linha_marcas']]
for campo in ('marcas_pendentes', 'marcas_novas_sem_relogios'):
    for p in e.get(campo, []):
        if isinstance(p, dict) and p.get('linha_marcas'): p['linha_marcas'] = nl.get(p.get('marca')) or novo[p['linha_marcas']]
av = {}; sem = []
for ch, v in e.get('avisos', {}).items():
    def f(mm, t=ch):
        nome = mm.group(1)
        base = next((q for q in (nome.strip(), nome.split(' e ')[-1].strip()) if q in nl), None)
        if not base: sem.append(ch)
        return f"{nome}(linha {nl[base] if base else novo.get(int(mm.group(2)), int(mm.group(2)))})"
    av[re.sub(r'([^()]*?)\(linha (\d+)\)', f, ch)] = v
e['avisos'] = av
json.dump(e, open(EST1, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('avisos sem nome exato:', sem, '| proxima_linha_marcas', e['proxima_linha_marcas'])
print('RESULTADO:', 'OK' if ok else 'FALHOU', round(time.time() - t0), 's')
