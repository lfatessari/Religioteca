import sys, json, re, time, openpyxl
ENT, SAI, PLANO = sys.argv[1:4]
P = json.load(open(PLANO, encoding='utf-8'))
t0=time.time()
def snap(path):
    wb=openpyxl.load_workbook(path,read_only=True)
    mar=[list(r) for r in wb['Marcas'].iter_rows(min_row=1,max_col=13,values_only=True)]
    rel=[list(r) for r in wb['Relógios'].iter_rows(min_row=1,max_col=5,values_only=True)]
    wb.close(); return mar,rel
mar0,rel0=snap(ENT)
wb=openpyxl.load_workbook(ENT); m=wb['Marcas']; w=wb['Relógios']
esp_rel={}; esp_mar={}
for r,cols in P['relogios'].items():
    r=int(r); assert w.cell(r,1).value=='Aeroluft Watch Company', r
    for col,val in cols.items():
        c={'B':2,'C':3,'E':5}[col]; w.cell(r,c).value=val
        if col=='C': w.cell(r,3).hyperlink=val
        esp_rel[(r,c)]=val
lm=[r for r in range(2,m.max_row+1) if m.cell(r,1).value==P['marca']]; assert len(lm)==1; lm=lm[0]
for col,val in P['marcas'].items():
    c='ABCDEFGHIJKLM'.index(col)+1
    if col=='M':
        old=m.cell(lm,13).value or ''; val=(old+' | ' if old else '')+val
    m.cell(lm,c).value=val; esp_mar[(lm,c)]=val
wb.save(SAI); print('salvo',round(time.time()-t0),flush=True)
del wb
wb=openpyxl.load_workbook(SAI)
hl=[r for (r,c) in esp_rel if c==3 and (wb['Relógios'].cell(r,3).hyperlink is None or wb['Relógios'].cell(r,3).hyperlink.target!=esp_rel[(r,c)])]
wb.close()
mar1,rel1=snap(SAI); ok=len(mar0)==len(mar1) and len(rel0)==len(rel1)
bad=[]
for name,a,b,esp in (('Marcas',mar0,mar1,esp_mar),('Relógios',rel0,rel1,esp_rel)):
    for i,(x,y) in enumerate(zip(a,b),start=1):
        for j,(u,v) in enumerate(zip(x,y),start=1):
            if u!=v and esp.get((i,j))!=v: bad.append((name,i,j))
    for (i,j),v in esp.items():
        if b[i-1][j-1]!=v: bad.append(('faltou',name,i,j))
print('inesperadas',bad[:10],'hyperlinks ruins',hl)
ok = ok and not bad and not hl
print('RESULTADO:','OK' if ok else 'FALHOU',round(time.time()-t0))
