import sys, openpyxl, time, copy
ENT, SAI = sys.argv[1:3]
t0=time.time(); MARCA='Aittokoski Timecrafts Fractalis'
OBS=' | Atualizado a partir do post publicado em 15/12/2026: '+open('/home/claude/trab/posts/obs.txt').read()
NOVOS=[('Quantalor Aerotype','https://www.aittokoski.watch/buy',
 "Visto só na página de compra do site oficial (link da página; sem foto publicada no site). Mostrador estilo piloto/aviador, fundo preto ou branco. Caixa, fundo e alças de aço 316L, acabamento escovado ou acetinado. Miyota 9039 (opcional ETA 2892-A2 ou Sellita 300). Vidro mineral plano de 1,0 mm na frente e no fundo. Pulseira de borracha ou couro, ou bracelete de aço (+€ 140). € 4.250 com IVA.")]
def snapro(p):
    wb=openpyxl.load_workbook(p,read_only=True)
    mar=[list(r) for r in wb['Marcas'].iter_rows(min_row=1,max_col=13,values_only=True)]
    rel=[list(r) for r in wb['Relógios'].iter_rows(min_row=1,max_col=5,values_only=True)]
    wb.close(); return mar,rel
mar0,rel0=snapro(ENT)
wb=openpyxl.load_workbook(ENT); m=wb['Marcas']; w=wb['Relógios']; print('load',round(time.time()-t0),flush=True)
l=[c.row for c in m._cells.values() if c.column==1 and c.value==MARCA]; assert len(l)==1; lm=l[0]
m.cell(lm,13).value=(m.cell(lm,13).value or '')+OBS
rows=sorted(c.row for c in w._cells.values() if c.column==1 and c.value==MARCA)
assert rows==list(range(rows[0],rows[0]+len(rows))) and len(rows)==10, rows
last=rows[-1]; k=len(NOVOS)
for key in sorted((x for x in w._cells if x[0]>last), reverse=True):
    cell=w._cells.pop(key); cell.row=key[0]+k; w._cells[(key[0]+k,key[1])]=cell
for i,(nome,foto,car) in enumerate(NOVOS,1):
    r=last+i
    for col in range(1,6):
        c=w.cell(r,col); c._style=copy.copy(w.cell(last,col)._style)
    w.cell(r,1).value=MARCA; w.cell(r,2).value=nome; w.cell(r,3).value=foto; w.cell(r,3).hyperlink=foto; w.cell(r,5).value=car
for c in w._cells.values():
    if c.hyperlink is not None: c.hyperlink.ref=c.coordinate
wb.save(SAI); print('salvo',round(time.time()-t0),flush=True)
del wb,m,w
mar1,rel1=snapro(SAI); ok=True
dif=[(i,j) for i,(a,b) in enumerate(zip(mar0,mar1)) for j in range(13) if a[j]!=b[j]]
print('Marcas difs',dif); ok&= len(mar0)==len(mar1) and dif==[(lm-1,12)]
rel1f=rel1[:last]+rel1[last+k:]
ok&= len(rel0)==len(rel1f)
difr=[(i,j) for i,(a,b) in enumerate(zip(rel0,rel1f)) for j in range(5) if a[j]!=b[j]]
print('difs Relógios',difr); ok&= not difr
print('novas',rel1[last:last+k]); print('linha seguinte:',rel1[last+k][:2])
wb=openpyxl.load_workbook(SAI); w=wb['Relógios']
ruins=[r for r in range(rows[0],rows[0]+400) if w.cell(r,3).value and (not w.cell(r,3).hyperlink or w.cell(r,3).hyperlink.target!=w.cell(r,3).value)]
ruins+=[r for r in range(w.max_row-300,w.max_row+1) if w.cell(r,3).value and (not w.cell(r,3).hyperlink or w.cell(r,3).hyperlink.target!=w.cell(r,3).value)]
print('hyperlinks ruins (amostra):',ruins, '| max_row',w.max_row); ok&= not ruins
print('RESULTADO:','OK' if ok else 'FALHOU',round(time.time()-t0))
