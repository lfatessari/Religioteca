"""v1555: fotos de linhas antigas da Alba que só tinham link de página + texto da coluna M. Os modelos novos entram depois com gravar_marca.py.
Uso: python3 rapido.py post_1555_alba_arquivo.py ENTRADA SAIDA NUM_NOVOS"""
import sys,json,time,re,openpyxl
ENT,SAI,N=sys.argv[1:4]; t0=time.time(); F=json.load(open('historico/alba_arquivo_2026-12-29/fotos_linhas_antigas.json'))
def snap(p):
    wb=openpyxl.load_workbook(p,read_only=True); o={}
    for ws in wb.worksheets: o[ws.title]=[tuple(r) for r in ws.iter_rows(max_col={'Marcas':13,'Relógios':5}.get(ws.title,12),values_only=True)]
    wb.close(); return o
def links(ws): return {c.coordinate:c.hyperlink.target for c in ws._cells.values() if c.hyperlink is not None}
s0=snap(ENT); wb=openpyxl.load_workbook(ENT); m=wb['Marcas']; w=wb['Relógios']; lk0=[links(m),links(w)]; prev=set(); novos={}
for i,r in enumerate(s0['Relógios'],1):
    k=(r[1] or '').rsplit(' - ',1)[-1]
    if r[0]=='Alba' and k in F and not re.search(r'\.(jpe?g|png|webp)',r[2] or '',re.I):
        u,t=F[k]; c=w.cell(i,3); c.value=u; c.hyperlink=u
        e=re.sub(r'; link da página[^.]*\.|\s*\(link da página, sem foto conferida\)','',r[4] or '').strip(); e=(e+('' if e.endswith('.') or not e else '.')+' '+t).strip()
        w.cell(i,5).value=e; novos[f'C{i}']=u; prev|={('Relógios',i,'C'),('Relógios',i,'E')}
assert len(novos)==len(F),(len(novos),len(F))
la=[i for i,r in enumerate(s0['Marcas'],1) if r[0]=='Alba'][0]
m.cell(la,13).value+=f" | Arquivo internacional em 29/12/2026 (aprovado pelo usuário): entraram {N} modelos antigos, achados no catálogo TheSeikoGuy (2.166 referências, com calibre) e nas listas das lojas e distribuidores oficiais (Filipinas, Malásia, Austrália e outras). Cada código foi conferido pela foto no site oficial albawatches.com ou, quando ela não existe mais, pela foto de uma loja. 'Linha internacional' = a fonte não diz a coleção. Outras 322 referências sem foto nenhuma não entraram; estão em historico/alba_arquivo_2026-12-29/sem_foto_nao_gravados.txt. Também ganharam foto mais {len(F)} linhas que só tinham link de página; restam 8."
prev.add(('Marcas',la,'M'))
for ws in (m,w):
    for c in ws._cells.values():
        if c.hyperlink is not None: c.hyperlink.ref=c.coordinate
wb.save(SAI); del wb,m,w
s1=snap(SAI); dif={(t,i+1,'ABCDEFGHIJKLM'[j]) for t in s0 for i,(a,b) in enumerate(zip(s0[t],s1[t])) if a!=b for j in range(len(a)) if a[j]!=b[j]}
b=openpyxl.load_workbook(SAI); esp=dict(lk0[1]); esp.update(novos); ok=dif==prev and links(b['Marcas'])==lk0[0] and links(b['Relógios'])==esp and all(len(s0[t])==len(s1[t]) for t in s0)
for i in list({x[1] for x in prev if x[0]=='Relógios'})[:4]: print(s1['Relógios'][i-1][1:])
print('linhas',len(novos)); print('RESULTADO:','OK' if ok else 'FALHOU',round(time.time()-t0),'s')
