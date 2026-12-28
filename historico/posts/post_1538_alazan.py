"""Itens 164 a 167 (Alazan): J, F e M na aba Marcas; preço/situação em 4 linhas da aba Relógios (coluna E)."""
import sys,time,openpyxl
ENT,SAI=sys.argv[1:3]; MARCA='Alazan'; t0=time.time()
J="\n\n".join(["Dynamic 360 — ponteiros e duas telas digitais, 44 mm; US$ 150","Meridian — ponteiros sobre tela digital, 42 mm; US$ 120","Aurora — ponteiros e três telas, 40 mm; US$ 110 a 179,99","Prestige e Compass — os mais novos (dezembro de 2026), digitais; US$ 100 e US$ 65","Trail — esportivo de plástico, 38 mm, dez cores; US$ 50","Vector — 43 mm; US$ 100","Orbit (masculino e feminino), Transit, Eclipse, Empress e Solara — digitais de aço; US$ 55 a 139,99"])
M=" | Atualizado a partir do post publicado em 28/12/2026: Post da Alazan publicado em 28/12/2026, com a história igual à I. Na tarde de 28/12/2026 a loja passou os quatro Dynamic 360 para US$ 150 (três deles custavam US$ 120 ou 140) e o Eclipse Rose Gold esgotou; F recalculada: média das 41 versões, US$ 89,15 × 5,648306. Cidade procurada a pedido do usuário e não encontrada: o cadastro da loja no Shopify dá Sheridan, Wyoming (endereço de registro da East Heritage LLC); um aplicativo do site usa o fuso Asia/Amman, que vale para toda a Jordânia; a página do Facebook (facebook.com/alazanwatches, nome AL AZAN), a biblioteca de anúncios da Meta e as 26 publicações do Instagram não trazem cidade. O registro da empresa no Wyoming não foi consultado (pede código anti-robô). C continua vazia: não escrever Amã sem confirmação da marca. Fundação 2025, usada na capa, deduzida da abertura da loja."
T={'DTSRKDXM':("US$ 140.","US$ 150."),'DTBSXDXM':("US$ 120.","US$ 150."),'DTBRKDXM':("US$ 120.","US$ 150."),
'ECRLBLIF':("US$ 72 (cheio US$ 84,99).","US$ 72 (cheio US$ 84,99); esgotado em 28/12/2026.")}
def snap(p):
    wb=openpyxl.load_workbook(p,read_only=True); o={}
    for ws in wb.worksheets:
        n={'Marcas':13,'Relógios':5}.get(ws.title,12)
        o[ws.title]=[tuple(r) for r in ws.iter_rows(max_col=n,values_only=True)]
    wb.close(); return o
def links(ws): return {c.coordinate:c.hyperlink.target for c in ws._cells.values() if c.hyperlink is not None}
s0=snap(ENT)
wb=openpyxl.load_workbook(ENT); m=wb['Marcas']; w=wb['Relógios']; lk0=[links(m),links(w)]
print('aberta',round(time.time()-t0),'s',flush=True)
l=[c.row for c in list(m._cells.values()) if c.column==1 and c.value==MARCA]; assert len(l)==1; la=l[0]
assert m.cell(la,6).value=='494' and m.cell(la,5).value=='1'
m.cell(la,10).value=J; m.cell(la,6).value='504'  # F é texto em toda a coluna
m.cell(la,13).value=m.cell(la,13).value+M
esp={}
for i,r in enumerate(s0['Relógios'],1):
    if r[0]==MARCA:
        for k,(a,b) in T.items():
            if r[1].endswith(' - '+k):
                e=r[4]; assert e.endswith(a) and k not in esp,(k,e)
                w.cell(i,5).value=e[:-len(a)]+b; esp[k]=i
assert len(esp)==4
for ws in (m,w):
    for c in ws._cells.values():
        if c.hyperlink is not None: c.hyperlink.ref=c.coordinate
wb.save(SAI); del wb,m,w; print('salva',round(time.time()-t0),'s',flush=True)
s1=snap(SAI); ok=list(s0)==list(s1); dif=[]
for t in s0:
    ok&=len(s0[t])==len(s1[t])
    dif+=[(t,i+1,'ABCDEFGHIJKLM'[j]) for i,(a,b) in enumerate(zip(s0[t],s1[t])) if a!=b for j in range(len(a)) if a[j]!=b[j]]
prev={('Marcas',la,c) for c in 'FJM'}|{('Relógios',i,'E') for i in esp.values()}
print('mudanças:',dif); ok&=set(dif)==prev
wb=openpyxl.load_workbook(SAI); lk1=[links(wb['Marcas']),links(wb['Relógios'])]
print('links iguais:',lk0==lk1,len(lk0[1])); ok&=lk0==lk1
for i in esp.values(): print(i,s1['Relógios'][i-1][1],'|',s1['Relógios'][i-1][4][-60:])
print('RESULTADO:','OK' if ok else 'FALHOU',round(time.time()-t0),'s',flush=True)
