import sys, openpyxl, time
ENT, SAI = sys.argv[1:3]
t0=time.time(); P=' | Atualizado a partir do post publicado em 29/11/2026: '
D="Relógios de mergulho malaios nascidos no Kickstarter, do Sea Hunt de 500 m aos modelos GMT e de titânio."
M57="D igual ao ⭐ do post publicado em 29/11/2026 (instagram.com/p/DgWKs4LEYkP)."
I=("Colecionador de relógios, Terence See fundou a Aerotec em 2016 com uma ideia simples: fazer relógios mecânicos de desenho clássico, construção moderna e preço justo, inspirados na era de ouro dos relógios-ferramenta. O nome resume a proposta ao juntar \"Aero\", das linhas fluidas, e \"Tec\", da técnica."
"\n\nA marca malaia cresceu com campanhas no Kickstarter. Em 2019 apresentou o Sea Hunt, mergulhador de 40 mm resistente a 500 m, com válvula de hélio, calibre Miyota 9015 e opção de mostrador de meteorito. Em 2021 veio o Coral Bay, com versões em madrepérola, e depois o Ace X GMT, equipado com o calibre Seiko NH34."
"\n\nHoje o catálogo reúne o Atlantic, minimalista em titânio de 40 mm, o Atlantic Star de mostradores em degradê, a Black Label Wave, que usa pedras como amazonita, ametista e aventurina, e a Spectra, com versão esqueletizada. A novidade de 2026 é o Halo, lançado pelo Kickstarter.")
M58=("I igual à história do post publicado em 29/11/2026 (instagram.com/p/DgWKs4LEYkP). Fontes: site oficial aerotecwatches.com, página Contact, lida em 29/11/2026 ('Founded in 2016', 'watch collector Terence See', 'golden age of tool watches', nome = 'Aero' de 'streamlined design' + 'Tec' de 'technical mastery'); The Time Bum (Sea Hunt, 07/10/2019: 40 mm, 500 m, válvula de hélio, Miyota 9015, meteorito; Coral Bay, 26/10/2021: madrepérola); Carl Thompson (Ace X GMT com Seiko NH34); loja oficial, products.json de 29/11/2026 (Atlantic: caixa de titânio de 40 mm, 75 g; Atlantic Star: mostradores em dois tons, ex. Coastal Mirage 'Soft Salmon → Slate Grey'; Black Label Wave com variantes Amazonite, Amethyst e Aventurine; Spectra V1 'Skeleton Dial'); Instagram @aerotecwatches em 29/11/2026 (bio: 'AEROTEC HALO – WE'RE LIVE ON KICKSTARTER… Super Early Bird US$499'; post 'A closer look at Halo Teal… 7 days to launch! 17 November · 11 PM MYT'). A cidade (Kuala Lumpur) segue sem confirmação no site oficial; o post saiu com 'Malásia – Kuala Lumpur', como na planilha.")
M59=("Aba Relógios: 'Black Label Wave – Sunset Orange' renomeado para 'Black Label Wave – Orange' (loja oficial, products.json de 29/11/2026, variante 'Orange'; nenhuma fonte para 'Sunset' nas notas da pesquisa); Halo Teal/Amber/Violet com data do Kickstarter (17/11/2026) acrescentada às características.")
KS=" Lançado no Kickstarter em 17/11/2026 (Instagram @aerotecwatches; Super Early Bird a US$ 499)."
TEAL=" Mostrador de madrepérola iridescente; pulseira de couro ou de aço (Instagram da marca: 'iridescent MOP dial… leather or stainless steel')."
def snap(p):
    wb=openpyxl.load_workbook(p,read_only=True)
    a=[list(r) for r in wb['Marcas'].iter_rows(max_col=13,values_only=True)]
    b=[list(r) for r in wb['Relógios'].iter_rows(max_col=5,values_only=True)]
    wb.close(); return a,b
m0,r0=snap(ENT)
wb=openpyxl.load_workbook(ENT); m=wb['Marcas']; w=wb['Relógios']
l=[c.row for c in m._cells.values() if c.column==1 and c.value=='Aerotec']; assert len(l)==1; la=l[0]
m.cell(la,4).value=D; m.cell(la,9).value=I
m.cell(la,13).value=(m.cell(la,13).value or '')+P+M57+P+M58+P+M59
rows={w.cell(c.row,2).value:c.row for c in w._cells.values() if c.column==1 and c.value=='Aerotec'}
ro=rows['Black Label Wave – Sunset Orange']; w.cell(ro,2).value='Black Label Wave – Orange'
ht,ha,hv=rows['Halo – Teal'],rows['Halo – Amber'],rows['Halo – Violet']
for r in (ht,ha,hv): w.cell(r,5).value=w.cell(r,5).value.rstrip()+KS
w.cell(ht,5).value=w.cell(ht,5).value+TEAL
for c in w._cells.values():
    if c.hyperlink is not None: c.hyperlink.ref=c.coordinate
wb.save(SAI); del wb
m1,r1=snap(SAI)
dm=[(i,j) for i,(a,b) in enumerate(zip(m0,m1)) for j in range(13) if a[j]!=b[j]]
dr=[(i,j) for i,(a,b) in enumerate(zip(r0,r1)) for j in range(5) if a[j]!=b[j]]
print(dm,dr); print(r1[ht-1][4])
ok=len(m0)==len(m1) and len(r0)==len(r1) and set(dm)=={(la-1,3),(la-1,8),(la-1,12)} and set(dr)=={(ro-1,1),(ht-1,4),(ha-1,4),(hv-1,4)}
print('RESULTADO:','OK' if ok else 'FALHOU',round(time.time()-t0))
