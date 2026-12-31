"""v1616: 3 fotos diretas da Swiss Delta no lugar do link da página (C e E da aba Relógios; M da aba Marcas)."""
import sys, openpyxl
from openpyxl.worksheet.formula import ArrayFormula
ENT,SAI=sys.argv[1:3]
def snap(wb): return {ws.title:{c.coordinate:(c.value.text if isinstance(c.value,ArrayFormula) else c.value) for c in ws._cells.values() if c.value is not None} for ws in wb.worksheets}
b='http://static1.squarespace.com/static/5bfeee0ba2772c240ea37245/5bfeeefd4d7a9ca7d69b0c8e/'
F={'A-05.Br.BP':b+'5c5380b971c10b9ce574d3b7/1546987882126/ST__0005_IMG_0534_A-05-Br-BP-1_Fr.jpg?format=1500w',
'A-05.W.BP':b+'5c11b3790e2e72a4a1d0fe0d/1548977125512/ST__0001_IMG_0530_A-05-W-BP-1c_Fr.jpg?format=1500w',
'A-22.Wp.BP':b+'5c11b601575d1f0e01f13642/1549304859280/A-22-Wp-BP-2Lc_Fr.jpg?format=1500w'}
wb=openpyxl.load_workbook(ENT); a=snap(wb); w=wb['Relógios']; m=wb['Marcas']; perm=set(); n=0
for r in range(211000,w.max_row+1):
    if w.cell(r,1).value!='Swiss Delta': continue
    k=w.cell(r,2).value.split(' - ')[-1]
    if k in F:
        c=w.cell(r,3); c.value=F[k]; c.hyperlink=F[k]; e=w.cell(r,5)
        e.value=e.value.replace(' (link da página do produto, sem foto direta.)',''); perm|={('Relógios',f'C{r}'),('Relógios',f'E{r}')}; n+=1
lm=[r for r in range(2,m.max_row+1) if m.cell(r,1).value=='Swiss Delta'][0]; c=m.cell(lm,13)
v='Quatro relógios (A-05.Br.BP, A-05.W.BP, A-22.Wp.BP e A-36.W.BP) estão com o link da página, falta a foto direta.'
assert v in c.value and n==3; c.value=c.value.replace(v,'Só o A-36.W.BP está com o link da página, falta a foto direta.'); perm.add(('Marcas',f'M{lm}'))
wb.save(SAI); d=snap(openpyxl.load_workbook(SAI))
mud={(t,k) for t in a for k in set(a[t])|set(d[t]) if a[t].get(k)!=d[t].get(k)}
print(sorted(mud)); print('RESULTADO:','OK' if mud==perm else 'FALHOU')
