"""v1551: fotos (C) e características (E) de linhas da Alba que tinham só link de página. Uso: rapido.py este.py ENTRADA SAIDA"""
import sys,time,re,openpyxl
from collections import Counter
sys.path.insert(0,'historico/alba_novos_2026-12-29'); from fotos_v1551 import D
ENT,SAI=sys.argv[1:3]; t0=time.time()
M=" | Fotos em 29/12/2026: das 160 linhas que ainda tinham só link de página, %d ganharam foto (e características, quando a ficha trazia); 12 delas usam o endereço padrão de foto do site oficial internacional, sem abrir a ficha. Restam %d com link de página, porque a ficha não abriu ou não apareceu em busca."
def snap(p):
    wb=openpyxl.load_workbook(p,read_only=True); o={}
    for ws in wb.worksheets: o[ws.title]=[tuple(r) for r in ws.iter_rows(max_col={'Marcas':13,'Relógios':5}.get(ws.title,12),values_only=True)]
    wb.close(); return o
def links(ws): return {c.coordinate:c.hyperlink.target for c in ws._cells.values() if c.hyperlink is not None}
pag=lambda u: not re.search(r'\.(jpe?g|png|webp|gif|avif)|/image|images|img',u or '',re.I)
s0=snap(ENT); wb=openpyxl.load_workbook(ENT); m=wb['Marcas']; w=wb['Relógios']; lk0=[links(m),links(w)]
prev=set(); novos={}; ach=Counter(); resta=[]
for i,r in enumerate(s0['Relógios'],1):
    if r[0]!='Alba' or not pag(r[2]): continue
    k=r[1].rsplit(' - ',1)[-1]
    if k not in D: resta.append((i,r[1])); continue
    u,t=D[k]; ach[k]+=1; assert u.startswith('https://') and ' ' not in u and '|' not in t
    c=w.cell(i,3); c.value=u; c.hyperlink=u; w.cell(i,5).value=t; novos[f'C{i}']=u; prev|={('Relógios',i,'C'),('Relógios',i,'E')}
assert set(ach)==set(D) and max(ach.values())==1,(set(D)-set(ach))
la=[i for i,r in enumerate(s0['Marcas'],1) if r[0]=='Alba'][0]; assert len(D)+len(resta)==160,(len(D),len(resta))
m.cell(la,13).value+=M%(len(D),len(resta)); prev.add(('Marcas',la,'M'))
for ws in (m,w):
    for c in ws._cells.values():
        if c.hyperlink is not None: c.hyperlink.ref=c.coordinate
wb.save(SAI); del wb,m,w
s1=snap(SAI); ok=list(s0)==list(s1); dif=set()
for t in s0:
    ok&=len(s0[t])==len(s1[t]); dif|={(t,i+1,'ABCDEFGHIJKLM'[j]) for i,(a,b) in enumerate(zip(s0[t],s1[t])) if a!=b for j in range(len(a)) if a[j]!=b[j]}
ok&=dif==prev; b=openpyxl.load_workbook(SAI); esp=dict(lk0[1]); esp.update(novos); ok&=links(b['Marcas'])==lk0[0] and links(b['Relógios'])==esp
print('fotos',len(D),'restam',len(resta),[x[1].rsplit(' - ',1)[-1] for x in resta]); print('fotos repetidas',[k for k,v in Counter(novos.values()).items() if v>1])
print('RESULTADO:','OK' if ok else 'FALHOU',round(time.time()-t0),'s')
