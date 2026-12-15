import sys, json, openpyxl
from openpyxl.worksheet.formula import ArrayFormula
ENT,SAI,CFG=sys.argv[1:4]; cfg=json.load(open(CFG))
def snap(wb): return {ws.title:{c.coordinate:c.value for c in ws._cells.values() if c.value is not None and not isinstance(c.value,ArrayFormula)} for ws in wb.worksheets}
wb=openpyxl.load_workbook(ENT); before=snap(wb); w=wb['Relógios']; perm=set()
rows={(w.cell(r,1).value,w.cell(r,2).value):r for r in range(1,w.max_row+1) if w.cell(r,1).value==cfg['marca']}
for it in cfg['fotos']:
    r=rows[(cfg['marca'],it['modelo'])]; c=w.cell(r,3); print(r,c.value,'->',it['foto'])
    c.value=it['foto']; c.hyperlink=it['foto']; perm.add(f'C{r}')
wb.save(SAI); after=snap(openpyxl.load_workbook(SAI)); ok=True
for t in before:
    mud=[k for k in set(before[t])|set(after[t]) if before[t].get(k)!=after[t].get(k)]
    extra=[k for k in mud if not (t=='Relógios' and k in perm)]
    print(t,len(mud),extra[:5]); ok&=not extra
print('RESULTADO:','OK' if ok else 'FALHOU')
