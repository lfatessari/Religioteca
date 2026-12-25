"""Pendências 145-148 (post da Abeler & Söhne publicado em 25/12/2026).
Uso: python3 abeler_145_148.py ENTRADA.xlsx SAIDA.xlsx abeler_E.json historia.txt"""
import sys,json,openpyxl,time
ENT,SAI,EJ,HI=sys.argv[1:5]; t=time.time()
def snap(p):
    wb=openpyxl.load_workbook(p,read_only=True)
    a=[r for r in wb['Marcas'].iter_rows(max_col=13,values_only=True)]; b=[r for r in wb['Relógios'].iter_rows(max_col=5,values_only=True)]
    wb.close(); return a,b
m0,r0=snap(ENT)
wb=openpyxl.load_workbook(ENT); m=wb['Marcas']; w=wb['Relógios']; prev={}
L=[r for r in range(2,m.max_row+1) if m.cell(r,1).value=='Abeler & Söhne']; assert len(L)==1; L=L[0]
def put(ws,s,r,c,v): ws.cell(r,c).value=v; prev[(s,r,c)]=v
put(m,'M',L,9,open(HI,encoding='utf-8').read().strip())
j=m.cell(L,10).value; a='o mergulhador AS1001 de 44 mm com Ronda Mecano R150'; assert j.count(a)==1
put(m,'M',L,10,j.replace(a,'o mergulhador AS1001 de 44 mm, também com Sellita SW200'))
put(m,'M',L,13,m.cell(L,13).value+' | Atualizado a partir do post publicado em 25/12/2026: I trocada pela história do post. Fontes: site oficial (Über Abeler & Söhne, Impressum, página do AS0150Li); My Modern Darcy (26/09/2019, encontro com Guido Abeler: convite de Glashütte em 1893, relançamento em 2007); Discover Germany (02/03/2017: nove lojas no século XX); Watches & Jewellery Germany (2021: 1898, 2007, montagem final na Alemanha). J: AS1001 usa Sellita SW200, segundo o site oficial (o catálogo de 2023 dizia Ronda Mecano R150). Aba Relógios: AS1001 corrigido e características de 84 relógios preenchidas com as fichas da loja oficial.')
for r,(nome,old,new) in json.load(open(EJ,encoding='utf-8')).items():
    r=int(r); assert w.cell(r,1).value=='Abeler & Söhne' and w.cell(r,2).value==nome and w.cell(r,5).value==old,r
    put(w,'R',r,5,new)
r=201841; assert w.cell(r,2).value=='Sportliche Edelstahl-Herrenuhr - AS1001'
put(w,'R',r,5,'Mergulho. Caixa e pulseira de aço, 44 mm, 20 bar, coroa de rosca, luneta com cerâmica preta, automático Sellita SW200 (site oficial; o catálogo 2023, p. 34, dizia Ronda Mecano R150). Loja oficial abeler-soehne.de, € 989.')
wb.save(SAI); del wb,m,w
m1,r1=snap(SAI); mud={}
for s,a0,a1 in(('M',m0,m1),('R',r0,r1)):
    assert len(a0)==len(a1),(s,len(a0),len(a1))
    for i,(x,y) in enumerate(zip(a0,a1),1):
        if x!=y:
            for c in range(len(x)):
                if x[c]!=y[c]: mud[(s,i,c+1)]=y[c]
print('mudanças',len(mud),'previstas',len(prev),round(time.time()-t),'s')
print('ABELER:', 'OK' if mud==prev else 'FALHOU')
sys.exit(0 if mud==prev else 1)
