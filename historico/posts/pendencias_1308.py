import sys, openpyxl, time
ENT, SAI = sys.argv[1:3]
t0=time.time(); P=' | Atualizado a partir do post publicado em 15/12/2026: '
MARCA='Ajwain Watches'
I=("A Ajwain nasceu da paixão de Vikram Narula por relógios mecânicos, herdada da coleção do pai. Depois de anos no mundo corporativo, o interesse virou estudo em 2016, a marca foi fundada em Mumbai em 2018 e os primeiros lotes limitados chegaram em 2019. Desde então, ela segue independente, lançando poucos relógios e apostando no acabamento em vez da escala. ¶ "
"Cada coleção conta uma história da Índia. O Kakori 8 Down marca os cem anos da ação dos combatentes da independência contra um trem em Kakori, em 1925. O DASARA traz no mostrador a Gandaberunda dourada, a águia de duas cabeças de Karnataka, e o DEVI tem como ponteiro de segundos o tridente da deusa. Os cronógrafos Sholavaram III usam o Seagull ST1901 mecânico, enquanto as linhas Khaki e Shastra têm caixa de titânio, corda manual e 100 metros de resistência à água. ¶ "
"O lançamento mais recente é o IAF Kshitij, feito em parceria oficial com a Força Aérea da Índia: 600 peças com caixa de titânio grau 5, das quais só 400 vão para o público, em versões automática ou quartzo GMT. Na loja, os preços vão de cerca de R$ 900 a R$ 2.800.").replace(' ¶ ','\n\n')
J=("IAF Kshitij (parceria oficial com a Força Aérea da Índia, 600 peças) — ₹ 31.050 quartzo GMT / ₹ 44.500 automático ¶ "
"Sholavaram III Vintage Panda e Type 49 — ₹ 33.950 a 37.950; Sholavaram III Black — ₹ 34.950; Sholavaram III Combi — ₹ 37.950 ¶ "
"Kakori 8 Down Centenary Edition — ₹ 35.025 a 39.525; DASARA — ₹ 26.001 a 29.501; SORTIE — ₹ 28.500 a 30.950 ¶ "
"DEVI — ₹ 14.950 a 17.950; Shastra — ₹ 15.951 (Stealth ₹ 17.951); Khaki — ₹ 14.501 a 14.950").replace(' ¶ ','\n\n')
M=("I igual à história do post publicado em 15/12/2026 (instagram.com/p/Dg_Kap_Ea9K). Fontes: site oficial ajwa.in, lido no navegador em 14 e 15/12/2026 (página /pages/watches, 'The Accidental Watchmaker' e linha do tempo: 2016 The Beginning, 2018 Ajwain is Founded, 2019 First Limited Releases; páginas dos produtos Kakori 8 Down Centenary Edition, DASARA: Namma Karnataka, DEVI, Sholavaram III, Khaki, Shastra e IAF Kshitij Limited Edition; products.json para os preços). Fundação: o site oficial diz 2018; a menção a 2017 vem de reportagens (Esquire e texto de imprensa reproduzido no site) e fica só anotada. Conversão das rúpias pelo câmbio de R$ 0,0626 (open.er-api.com, 15/12/2026). "
"J refeita com os preços do site oficial (products.json da loja ajwa.in em 15/12/2026). A J antiga trazia preços desatualizados (Sholavaram III Black ₹ 37.950; no site ₹ 34.950). "
"Fundação 2018 pelo site oficial (linha do tempo); o post de 15/12/2026 usou 2018 na capa.")
REL={'DASARA: Namma Karnataka':' Movimento Miyota 9039 automático, reserva de marcha de 42 h, 21 mm entre alças.',
 'DEVI – homenagem à força divina':' Vidro de safira, 11,4 mm de espessura com o vidro, reserva de marcha de 42 h.',
 'Kakori 8 Down – edição do centenário (homenagem ao assalto ao trem de Kakori, 1925)':' Caixa em aço 316L, vidro de safira, reserva de marcha de 42 h.'}
def snap(p):
    wb=openpyxl.load_workbook(p,read_only=True)
    a=[list(r) for r in wb['Marcas'].iter_rows(max_col=13,values_only=True)]
    b=[list(r) for r in wb['Relógios'].iter_rows(max_col=5,values_only=True)]
    wb.close(); return a,b
m0,r0=snap(ENT); print('snap',round(time.time()-t0),flush=True)
wb=openpyxl.load_workbook(ENT); m=wb['Marcas']; w=wb['Relógios']; print('load',round(time.time()-t0),flush=True)
l=[c.row for c in m._cells.values() if c.column==1 and c.value==MARCA]; assert len(l)==1; la=l[0]
m.cell(la,9).value=I; m.cell(la,10).value=J
m.cell(la,13).value=(m.cell(la,13).value or '')+P+M
rows={}
for c in list(w._cells.values()):
    if c.column==2 and c.value in REL and w.cell(c.row,1).value==MARCA: rows[c.value]=c.row
assert len(rows)==3, rows
for k,r in rows.items():
    e=w.cell(r,5).value or ''
    if REL[k].strip() not in e: w.cell(r,5).value=e+REL[k]
for ws in wb.worksheets:
    for c in ws._cells.values():
        if c.hyperlink is not None: c.hyperlink.ref=c.coordinate
wb.save(SAI); del wb; print('save',round(time.time()-t0),flush=True)
m1,r1=snap(SAI)
dm=sorted((i,j) for i,(a,b) in enumerate(zip(m0,m1)) for j in range(13) if a[j]!=b[j])
dr=sorted((i,j) for i,(a,b) in enumerate(zip(r0,r1)) for j in range(5) if a[j]!=b[j])
print('Marcas',dm,'Relógios',dr,len(m0),len(m1),len(r0),len(r1))
ok=dm==[(la-1,8),(la-1,9),(la-1,12)] and dr==sorted((r-1,4) for r in rows.values()) and len(m0)==len(m1) and len(r0)==len(r1) and m1[la-1][8]==I and m1[la-1][9]==J
print('RESULTADO:','OK' if ok else 'FALHOU',round(time.time()-t0))
