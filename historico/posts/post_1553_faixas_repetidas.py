"""v1553 (aprovado pelo usuário em 29/12/2026): E de Bōken, Maitres du Temps e Marathon pela tabela de F; apaga 3 linhas idênticas da aba Relógios."""
import sys,time,openpyxl
ENT,SAI=sys.argv[1:3]; t0=time.time(); EF={'Bōken':(5,4),'Maitres du Temps':(8,10),'Marathon':(3,4)}; APAGA=[140,405,409]
def snap(p):
    wb=openpyxl.load_workbook(p,read_only=True); o={}
    for ws in wb.worksheets: o[ws.title]=[tuple(r) for r in ws.iter_rows(max_col={'Marcas':13,'Relógios':5}.get(ws.title,12),values_only=True)]
    wb.close(); return o
def links(ws): return {c.coordinate:c.hyperlink.target for c in ws._cells.values() if c.hyperlink is not None}
def est(ws,rs): return [[(c.font.b,c.font.name,c.font.sz,c.fill.fgColor.rgb,c.alignment.wrap_text) for c in (ws.cell(r,k) for k in range(1,6))] for r in rs]
s0=snap(ENT); wb=openpyxl.load_workbook(ENT); m=wb['Marcas']; w=wb['Relógios']; lm0=links(m); lr0=links(w); n0=w.max_row
prev=set(); e0=est(w,[139,141,404,406,408,410,1193,n0])
for i,r in enumerate(s0['Marcas'],1):
    if r[0] in EF:
        a,b=EF[r[0]]; assert r[4]==a; m.cell(i,5).value=b
        m.cell(i,13).value=(r[12] or '')+f' | Corrigido em 29/12/2026, a pedido do usuário: E {a} → {b}, pela tabela de faixas (F = R$ {r[5]}).'; prev|={('Marcas',i,'E'),('Marcas',i,'M')}
assert len(prev)==6
R=s0['Relógios']
for r in APAGA: assert R[r-1]==R[r-2],r
alt={k:v.height for k,v in w.row_dimensions.items() if v.height}
for r in sorted(APAGA,reverse=True):
    w.delete_rows(r)
def novo(r): return r-sum(1 for x in APAGA if x<r)
for k in alt: w.row_dimensions[k].height=None
for k,h in alt.items():
    if k not in APAGA: w.row_dimensions[novo(k)].height=h
for ws in (m,w):
    ws._hyperlinks=[]
    for c in ws._cells.values():
        if c.hyperlink is not None: c.hyperlink.ref=c.coordinate; ws._hyperlinks.append(c.hyperlink)
wb.save(SAI); del wb,m,w
s1=snap(SAI); ok=list(s0)==list(s1)
ok&=[x for i,x in enumerate(R,1) if i not in APAGA]==s1['Relógios']
dif={(t,i+1,'ABCDEFGHIJKLM'[j]) for t in s0 if t!='Relógios' for i,(a,b) in enumerate(zip(s0[t],s1[t])) if a!=b for j in range(len(a)) if a[j]!=b[j]}
ok&=dif==prev and all(len(s0[t])==len(s1[t]) for t in s0 if t!='Relógios')
b=openpyxl.load_workbook(SAI); esp={f'{k[0]}{novo(int(k[1:]))}':v for k,v in lr0.items() if int(k[1:]) not in APAGA}  # há links também em D
print('links',len(lr0),'->',len(links(b['Relógios'])),links(b['Relógios'])==esp,links(b['Marcas'])==lm0); ok&=links(b['Relógios'])==esp and links(b['Marcas'])==lm0
ok&=est(b['Relógios'],[139,140,novo(404),novo(406),novo(408),novo(410),novo(1193),n0-3])==e0
print('linhas',n0,'->',b['Relógios'].max_row,'mudanças',sorted(dif)); print('RESULTADO:','OK' if ok else 'FALHOU',round(time.time()-t0),'s')
