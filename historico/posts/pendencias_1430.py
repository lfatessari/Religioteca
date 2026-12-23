import sys, openpyxl, time
ENT, SAI = sys.argv[1:3]
t0=time.time(); P=' | Atualizado a partir do post publicado em 23/12/2026: '
MARCA='Akura'
B='Escócia'; G='-'; F=2891
I=('A Akura começou em novembro de 2017, em Dundee, na Escócia, pelas mãos do designer alemão Philipp Schönfisch. A paixão veio do relógio que ele herdou do avô, e o nome vem de "akkurat", que quer dizer "preciso" em alemão. Desde o início, a ideia foi desenhar o relógio junto com quem gosta de relógio: ele publicou o projeto na internet, recebeu mais de 300 comentários e refez boa parte do desenho a partir deles.'
'\n\nO resultado foi o Wayfarer, inspirado nas Highlands, as terras altas da Escócia. É um relógio de aventura com só 10 mm de espessura e um detalhe pouco comum: uma segunda coroa, na posição das 4 horas, que gira uma bússola por dentro do vidro.'
'\n\nEm 31 de julho de 2019, ele chegou ao Kickstarter por £ 399, perto de R$ 2.900 hoje. Bateu a meta em 14 horas e passou de £ 50 mil, com 103 apoiadores. Mas, em 20 de agosto, a própria marca suspendeu o projeto e todo mundo recebeu o dinheiro de volta. No fim daquele ano, o criador contou que guardaria parte dos protótipos. Em 2020, ainda mostrou o desenho de um cronógrafo, só para compartilhar com os fãs. Até hoje, não há notícia de que o Wayfarer tenha sido lançado.')
J='Wayfarer (único modelo; 41 mm, aço 316L, Miyota 9015, safira, 100 m, bússola interna girada pela segunda coroa), em cinco versões: Black / Red Highlights, Red / White Highlights, Grey / Mint Highlights, Blue / Red Highlights e White / Red Highlights. Nunca chegou a ser vendido: a campanha de 2019 no Kickstarter foi cancelada e só existem protótipos'
MS=["B: Reino Unido → Escócia (pedido do usuário no post).",
"G: akuratime.com saiu do ar; o domínio não existe mais (conferido no navegador em 22/12/2026).",
"I igual à história do post da Akura de 23/12/2026. Fontes: página do projeto no Kickstarter (fundação em novembro de 2017, ficha, preços e nomes das versões; projeto cancelado); Kicktraq e BackerKit (£ 50.021 de £ 35.000, 103 apoiadores); Instagram @akuratime (20/08/2019: projeto suspenso e apoiadores reembolsados; 02/12/2019: sem relançamento à vista e protótipos fora de venda; destaque 'Chrono Concept', 2020: desenho que não seria vendido); The Courier (05/08/2019); The Time Bum (08/2019); aBlogtoWatch (02/08/2019, texto patrocinado); Worn & Wound (31/07/2019); Scottish Watches (10/04/2019).",
"J substituído pelo texto do post de 23/12/2026.",
"F: £ 399 (preço de pré-venda no Kickstarter em 2019, o único praticado) × 7,2462 (open.er-api.com, 23/12/2026) = R$ 2.891. O preço de loja anunciado era £ 599.",
"Post de 23/12/2026: capa com o símbolo da foto de perfil do Instagram e o nome AKURA tirado de um post da marca; K continua vazia porque não existe endereço fixo do logo. A marca não usa referência (conferido no Kickstarter, nos 64 posts do Instagram e na gravação do fundo do relógio). Na aba Relógios, as linhas 'Wayfarer' (só com o link do site, que saiu do ar) e 'Wayfarer (foto oficial de lançamento, Universidade de Dundee)' repetem o mesmo relógio das cinco versões.",
"Aba Relógios: as 5 versões do Wayfarer receberam o nome oficial e as Características (post de 23/12/2026)."]
NOMES={'Wayfarer Grey/Mint (Kickstarter 2019)':'Wayfarer - Grey / Mint Highlights',
'Wayfarer Black/Red (Kickstarter 2019)':'Wayfarer - Black / Red Highlights',
'Wayfarer Red/White (Kickstarter 2019)':'Wayfarer - Red / White Highlights',
'Wayfarer Blue/Red (meta extra do Kickstarter)':'Wayfarer - Blue / Red Highlights',
'Wayfarer White/Red (meta extra do Kickstarter)':'Wayfarer - White / Red Highlights'}
CAR='Automático Miyota 9015, 42 h. Caixa de aço 316L de 41 × 10 mm, 48,5 mm entre as pontas das alças, 22 mm entre as alças. Bússola interna giratória, movida pela coroa das 4 h. Safira na frente e no fundo, BGW9, coroa principal de rosca, 10 ATM. Pulseira de aço. Projeto de 2019 no Kickstarter, cancelado: só existem protótipos.'
def snap(p):
    wb=openpyxl.load_workbook(p,read_only=True)
    a=[list(r) for r in wb['Marcas'].iter_rows(max_col=13,values_only=True)]
    b=[list(r) for r in wb['Relógios'].iter_rows(max_col=5,values_only=True)]
    wb.close(); return a,b
m0,r0=snap(ENT); print('snap',round(time.time()-t0),flush=True)
wb=openpyxl.load_workbook(ENT); m=wb['Marcas']; w=wb['Relógios']; print('load',round(time.time()-t0),flush=True)
l=[c.row for c in m._cells.values() if c.column==1 and c.value==MARCA]; assert len(l)==1; la=l[0]
m.cell(la,2).value=B; m.cell(la,6).value=F; m.cell(la,7).value=G; m.cell(la,9).value=I; m.cell(la,10).value=J
if m.cell(la,7).hyperlink is not None: m.cell(la,7).hyperlink=None
m.cell(la,13).value=(m.cell(la,13).value or '')+''.join(P+x for x in MS)
ros=[]
for old,new in NOMES.items():
    rows=[c.row for c in w._cells.values() if c.column==1 and c.value==MARCA and w.cell(c.row,2).value==old]
    assert len(rows)==1,(old,rows); ro=rows[0]
    w.cell(ro,2).value=new; w.cell(ro,5).value=CAR; ros.append(ro)
for c in w._cells.values():
    if c.hyperlink is not None: c.hyperlink.ref=c.coordinate
wb.save(SAI); del wb
m1,r1=snap(SAI)
dm=[(i,j) for i,(a,b) in enumerate(zip(m0,m1)) for j in range(13) if a[j]!=b[j]]
dr=[(i,j) for i,(a,b) in enumerate(zip(r0,r1)) for j in range(5) if a[j]!=b[j]]
print(la,ros,dm,dr)
ok=len(m0)==len(m1) and len(r0)==len(r1) and set(dm)=={(la-1,j) for j in (1,5,6,8,9,12)} and set(dr)=={(r-1,j) for r in ros for j in (1,4)} and m1[la-1][8]==I and m1[la-1][1]==B and m1[la-1][5]==F
print('RESULTADO:','OK' if ok else 'FALHOU',round(time.time()-t0))
