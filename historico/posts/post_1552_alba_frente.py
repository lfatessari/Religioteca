"""v1552: 7 fotos da Alba trocadas pela de frente. Uso: rapido.py este.py ENTRADA SAIDA"""
import sys,time,re,openpyxl
from collections import Counter
sys.path.insert(0,'historico/alba_novos_2026-12-29'); from fotos_v1551 import D,FRENTE
ENT,SAI=sys.argv[1:3]; t0=time.time()
M=" | Fotos em 29/12/2026: das 160 linhas que ainda tinham só link de página, %d ganharam foto (e características, quando a ficha trazia); 12 delas usam o endereço padrão de foto do site oficial internacional, sem abrir a ficha. Restam %d com link de página, porque a ficha não abriu ou não apareceu em busca."
def snap(p):
    wb=openpyxl.load_workbook(p,read_only=True); o={}
    for ws in wb.worksheets: o[ws.title]=[tuple(r) for r in ws.iter_rows(max_col={'Marcas':13,'Relógios':5}.get(ws.title,12),values_only=True)]
    wb.close(); return o
def links(ws): return {c.coordinate:c.hyperlink.target for c in ws._cells.values() if c.hyperlink is not None}
pag=lambda u: not re.search(r'\.(jpe?g|png|webp|gif|avif)|/image|images|img',u or '',re.I)
s0=snap(ENT); wb=openpyxl.load_workbook(ENT); m=wb['Marcas']; w=wb['Relógios']; lk0=[links(m),links(w)]
prev=set(); novos={}
for i,r in enumerate(s0['Relógios'],1):
    k=(r[1] or '').rsplit(' - ',1)[-1]
    if r[0]=='Alba' and k in FRENTE:
        assert r[2]==D[k][0]; c=w.cell(i,3); c.value=FRENTE[k]; c.hyperlink=FRENTE[k]; novos[f'C{i}']=FRENTE[k]; prev.add(('Relógios',i,'C'))
assert len(novos)==7
for ws in (m,w):
    for c in ws._cells.values():
        if c.hyperlink is not None: c.hyperlink.ref=c.coordinate
wb.save(SAI); del wb,m,w
s1=snap(SAI); ok=list(s0)==list(s1); dif=set()
for t in s0:
    ok&=len(s0[t])==len(s1[t]); dif|={(t,i+1,'ABCDEFGHIJKLM'[j]) for i,(a,b) in enumerate(zip(s0[t],s1[t])) if a!=b for j in range(len(a)) if a[j]!=b[j]}
ok&=dif==prev; b=openpyxl.load_workbook(SAI); esp=dict(lk0[1]); esp.update(novos); ok&=links(b['Marcas'])==lk0[0] and links(b['Relógios'])==esp
print('trocadas',len(novos))
print('RESULTADO:','OK' if ok else 'FALHOU',round(time.time()-t0),'s')
