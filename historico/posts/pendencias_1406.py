import sys, openpyxl, time, copy
ENT, SAI = sys.argv[1:3]
t0=time.time(); P=' | Atualizado a partir do post publicado em 22/12/2026: '
MARCA='Akrone'
def par(s): return '\n\n'.join(x.strip() for x in s.split('¶'))
I=par("""A Akrone nasceu em Nantes, no oeste da França, em janeiro de 2015, criada pelos amigos Jean-François Kerboul e Erwan Kerneur. O nome vem de "achrone", que quer dizer "fora do tempo", e o K é uma homenagem aos sobrenomes dos dois. Em setembro daquele ano, eles levaram o primeiro relógio, o K-01, ao Kickstarter. A marca conta que foi a primeira relojoaria francesa a tentar esse caminho, e deu certo: as 300 peças foram reservadas em poucos dias. ¶ O segundo modelo já nasceu para o trabalho pesado. Em 2016, o K-02 desceu a 267 metros no pulso do mergulhador Frédéric Swierczynski, dentro da caverna inundada de La Mescla, no sul da França. Daí em diante, a Akrone virou parceira de quem depende do relógio em campo: já são mais de 100 projetos sob medida, para a aviação do exército francês, a Legião Estrangeira, o GIGN, pilotos e companhias aéreas. ¶ Essa experiência aparece nas três linhas de hoje: a C-02, de mergulho, a C-03, de aviação, com caixa de titânio, e o S-05, um cronógrafo de titânio que pesa só 41 gramas sem a pulseira. Os movimentos vêm da Suíça, da França ou do Japão, conforme o modelo, e cada automático passa pelo menos sete dias em teste no ateliê de Nantes antes de sair. O próximo passo é o C-02 Tactik Evo, que chega em 2027 com 65 horas de reserva e um brilho que continua visível no escuro por mais de 90 horas.""")
J=par("""C-02 (mergulho, aço): Nérée (39 mm, Sellita SW200-1, 200 m, muitas cores), Héritage (41 mm) e Baby Héritage (39 mm), com movimento France Ébauches e 300 m, e Tactik Evo Noctis e Sonar (41 mm, Sellita SW200-2 Power+, 65 h, 300 m; pedidos a partir do 1º trimestre de 2027) ¶ C-03 (aviação, titânio com DLC, Soprod P024, 100 m): Horizon, Worldtimer, Carbon Fury e BRI Lyon; GMT ¶ S-05 (cronógrafo meca-quartz VK64 em titânio, 39 mm, 41 g sem a pulseira): Vert Orion, Orange Nitro e Gris Asphalte, entre outras cores ¶ Históricos: K-01 (2015), K-02, K-03 GMT, K-04, K-05 Chronographe, C-04""")
M131="I igual à história do post da Akrone de 22/12/2026. Fontes: akrone.fr (página Akrone; blog dos 10 anos: criação em janeiro de 2015 e K-01 no Kickstarter em setembro de 2015; artigo do K-02 com Frédéric Swierczynski; páginas dos produtos); Le Journal des Entreprises (300 K-01 encomendados em poucos dias); unidivers.fr, dez/2026 (origem dos movimentos: França, Suíça ou Japão). Textos antigos citam um terceiro amigo na criação, Jérémy Lecarour; o site oficial cita só dois fundadores."
M132="J atualizada com as fichas técnicas do site oficial (22/12/2026)."
M133="F: média dos 29 relógios com preço na loja oficial em 22/12/2026 (sem o Tactik Lumepro, ainda não lançado) = € 577,67, no valor que o site mostra para o Brasil, sem o imposto francês, × 6,0727 = R$ 3.508. Na França, com imposto, os preços são 20% maiores (ex.: Nérée € 699)."
M134="Post de 22/12/2026: preços em real pelo euro sem imposto × 6,0727 (open.er-api.com). Capa: logo branco do site (akrone-logo-white.svg) sobre #111111. As linhas 'C-02 Tactik Marine' e 'Marina (Pacific Purple - estilo Abingdon)' da aba Relógios só têm o link do site e não aparecem na loja: a confirmar."
M135="Aba Relógios: 6 linhas novas (C-02 Baby Héritage No Bat, C-02 Tactik Evo Noctis e Sonar, S-05 Vert Orion, Orange Nitro e Gris Asphalte), coluna E preenchida em 14 linhas e referência (SKU da loja oficial) acrescentada ao nome de 11 linhas, pelas páginas dos produtos em akrone.fr (22/12/2026). Ficha da S-05 Gris Asphalte conferida em akrone.fr/en/products/s-05-gris-asphalte."
S05="Cronógrafo meca-quartz VK64 a bateria. Caixa monobloco de titânio jateado de 39 × 11,4 mm, 46 mm entre as pontas das alças, 41 g sem a pulseira. Safira, coroa de rosca, 10 ATM. Pulseira de nylon forrada de couro."
CDN='https://cdn.shopify.com/s/files/1/0708/7813/4492/files/'
NOVOS=[("C-02 Baby Héritage No Bat (39 mm) - AKR-C02-HER-BNOB",CDN+"C02_NEREE_NOBAT_SOLDAT_RUBBER.jpg","Automático France Ébauches, 44 h. Edição de 25 peças. Caixa de aço 316L de 39 × 11,5 mm, 47 mm entre as pontas das alças. Bezel giratório de cerâmica, safira, coroa de rosca, BGW9. 30 ATM com o fundo fechado (10 ATM com o fundo transparente). Pulseira Tropic de borracha preta."),
("C-02 Tactik Evo Noctis - AKR-C02-TAC-NOC",CDN+"C02_TACTIK_EVO_NOCTIS_SOLDAT_NICK.jpg","Automático Sellita SW200-2 Power+, 65 h. Caixa de aço 316L com DLC de 41 × 11,6 mm, 47 mm entre as pontas das alças. Mostrador azul em degradê, ponteiro de segundos vermelho, data às 3 h. Bezel de cerâmica fosca luminosa, safira, coroa de rosca, 30 ATM. Pulseira elástica da Nick Mankey Designs. Pedidos a partir do 1º trimestre de 2027."),
("C-02 Tactik Evo Sonar - AKR-C02-TAC-SON",CDN+"C02_TACTIK_EVO_SONAR_SOLDAT_NICK.jpg","Automático Sellita SW200-2 Power+, 65 h. Caixa de aço 316L com DLC de 41 × 11,6 mm, 47 mm entre as pontas das alças. Mostrador preto com índices de brilho verde, data às 3 h. Bezel de cerâmica fosca luminosa, safira, coroa de rosca, 30 ATM. Pulseira elástica da Nick Mankey Designs. Pedidos a partir do 1º trimestre de 2027."),
("S-05 Vert Orion (cronógrafo meca-quartz) - AKR-S05-ORI",CDN+"S05_VERT_ORION_SOLDAT_TEXTILE.jpg",S05),
("S-05 Orange Nitro (cronógrafo meca-quartz) - AKR-S05-NIT",CDN+"S05_ORANGE_NITRO_SOLDAT_TEXTILE.jpg",S05),
("S-05 Gris Asphalte (cronógrafo meca-quartz) - AKR-S05-ASP",CDN+"S05_GRIS_ASPHALTE_SOLDAT_TEXTILE.jpg",S05)]
NER="Automático Sellita SW200-1, 38 h. Caixa de aço 316L de 39 × 11,5 mm, 47 mm entre as pontas das alças. Bezel giratório de 120 cliques, safira, coroa de rosca, BGW9. 20 ATM com o fundo fechado (10 ATM com o fundo transparente). Pulseira de borracha FKM."
FUR="Automático Soprod P024, 38 h. Caixa de titânio grau 2 com DLC de 39 × 11,4 mm, 46,5 mm entre as pontas das alças. Mostrador de carbono forjado, safira, BGW9, 10 ATM. Pulseira de borracha FKM."
WOR="Automático Soprod P024, 38 h. Edição numerada de 100 peças. Caixa de titânio grau 2 com DLC de 41 × 12,2 mm, 48,4 mm entre as pontas das alças. Bezel bidirecional com 24 cidades, safira, 10 ATM. Pulseira de borracha FKM."
HOR="Automático Soprod P024, 38 h. Caixa de titânio grau 2 com DLC de 41 × 12,2 mm, 48,4 mm entre as pontas das alças. Bezel bidirecional de 60 cliques, safira, BGW9, 10 ATM. Pulseira de borracha FKM."
E={"C-02 Nérée Atlantique":NER,"C-02 Nérée Sunrise":NER,"C-02 Nérée Sunset":NER,"C-02 Nérée Pastèque":NER,"C-02 Nérée Cenote":NER,"C-02 Nérée Banquise":NER,
"C-02 Héritage Bourbon":"Automático France Ébauches, 44 h. Edição de 70 peças. Caixa de aço 316L de 41 × 14,5 mm com o vidro, 47 mm entre as pontas das alças. Bezel giratório de cerâmica, safira abaulada, coroa de rosca. 30 ATM com o fundo fechado (10 ATM com o fundo transparente). Pulseira Tropic de borracha preta.",
"C-02 Baby Héritage Karmin (39 mm)":"Automático France Ébauches, 44 h. Edição de 50 peças. Caixa de aço 316L de 39 × 11,5 mm, 47 mm entre as pontas das alças. Bezel giratório de cerâmica, safira, coroa de rosca, BGW9. 30 ATM com o fundo fechado (10 ATM com o fundo transparente). Pulseira Tropic de borracha preta.",
"C-03 Carbon Fury Rouge":FUR,"C-03 Carbon Fury Jaune":FUR,"C-03 Worldtimer Sable":WOR,"C-03 Worldtimer Fusion":WOR,"C-03 Horizon Black S 41 mm":HOR,"C-03 BRI Lyon (Brigade de Recherche et d'Intervention)":HOR}
REN={"C-02 LumePro (pré-venda)":"C-02 LumePro (pré-venda) - AKR-C02-TAC-LUM","C-02 Nérée Cenote":"C-02 Nérée Cenote - AKR-C02-NER-CEN","C-02 Nérée Banquise":"C-02 Nérée Banquise - AKR-C02-NER-BAN","C-02 Nérée Basalte":"C-02 Nérée Basalte - AKR-C02-NER-BAS","C-02 Nérée Lagon":"C-02 Nérée Lagon - AKR-C02-NER-LAG","C-03 Horizon Black 39 mm":"C-03 Horizon Black 39 mm - AKR-C03-HOR-BLA39","C-03 Horizon Black 41 mm":"C-03 Horizon Black 41 mm - AKR-C03-HOR-BLA41","C-03 Horizon Black S 41 mm":"C-03 Horizon Black S 41 mm - AKR-C03-HOR-BLAS41","C-03 Worldtimer Sable":"C-03 Worldtimer Sable - AKR-C03-WOR-SAB","C-03 Worldtimer Fusion":"C-03 Worldtimer Fusion - AKR-C03-WOR-FUS","C-03 BRI Lyon (Brigade de Recherche et d'Intervention)":"C-03 BRI Lyon (Brigade de Recherche et d'Intervention) - AKR-C03-PUB-BRIL"}
def base(n): return n.split(' - AKR-')[0]
def snap(p):
    wb=openpyxl.load_workbook(p,read_only=True)
    a=[list(r) for r in wb['Marcas'].iter_rows(max_col=13,values_only=True)]
    b=[list(r) for r in wb['Relógios'].iter_rows(max_col=5,values_only=True)]
    wb.close(); return a,b
m0,r0=snap(ENT); print('snap',round(time.time()-t0),flush=True)
nomes0={base(r[1]) for r in r0 if r[0]==MARCA}
assert not any(base(n) in nomes0 for n,_,_ in NOVOS)
exp=[]; mudE=0; mudB=0; last0=max(i for i,r in enumerate(r0) if r[0]==MARCA)
for i,row in enumerate(r0):
    row=list(row)
    if row[0]==MARCA:
        b=base(row[1])
        if b in E and not (row[4] or '').strip(): row[4]=E[b]; mudE+=1
        if row[1] in REN: row[1]=REN[row[1]]; mudB+=1
    exp.append(row)
    if i==last0:
        for n,f,c in NOVOS: exp.append([MARCA,n,f,None,c])
print('E',mudE,'B',mudB,flush=True); assert mudE==14 and mudB==11
wb=openpyxl.load_workbook(ENT); m=wb['Marcas']; w=wb['Relógios']; print('load',round(time.time()-t0),flush=True)
l=[c.row for c in m._cells.values() if c.column==1 and c.value==MARCA]; assert len(l)==1; la=l[0]
m.cell(la,9).value=I; m.cell(la,10).value=J; m.cell(la,6).value=3508
m.cell(la,13).value=(m.cell(la,13).value or '')+P+M131+P+M132+P+M133+P+M134+P+M135
rs=sorted(c.row for c in w._cells.values() if c.column==1 and c.value==MARCA)
for r in rs:
    nome=w.cell(r,2).value; b=base(nome)
    if b in E and not (w.cell(r,5).value or '').strip(): w.cell(r,5).value=E[b]
    if nome in REN: w.cell(r,2).value=REN[nome]
last=rs[-1]; k=len(NOVOS)
for key in sorted((x for x in w._cells if x[0]>last), reverse=True):
    cell=w._cells.pop(key); cell.row=key[0]+k; w._cells[(key[0]+k,key[1])]=cell
for i,(nome,foto,car) in enumerate(NOVOS,1):
    r=last+i
    for col in range(1,6):
        c=w.cell(r,col); c._style=copy.copy(w.cell(last,col)._style)
    w.cell(r,1).value=MARCA; w.cell(r,2).value=nome; w.cell(r,3).value=foto; w.cell(r,3).hyperlink=foto; w.cell(r,5).value=car
for ws in wb.worksheets:
    for c in ws._cells.values():
        if c.hyperlink is not None: c.hyperlink.ref=c.coordinate
wb.save(SAI); del wb; print('save',round(time.time()-t0),flush=True)
m1,r1=snap(SAI)
dm=[(i,j) for i,(a,b) in enumerate(zip(m0,m1)) for j in range(13) if a[j]!=b[j]]
okr=[list(x) for x in r1]==exp
ok=set(dm)=={(la-1,5),(la-1,8),(la-1,9),(la-1,12)} and len(m1)==len(m0) and okr and len(r1)==len(r0)+6 and m1[la-1][8]==I and m1[la-1][9]==J and m1[la-1][4] in (2,'2')
wb=openpyxl.load_workbook(SAI,read_only=False); w=wb['Relógios']
ruins=[r for r in range(last-80,last+200) if w.cell(r,3).value and (not w.cell(r,3).hyperlink or w.cell(r,3).hyperlink.target!=w.cell(r,3).value)]
print('la',la,'Relógios ok',okr,dm,'ruins',ruins); ok&=not ruins
print('RESULTADO:','OK' if ok else 'FALHOU',round(time.time()-t0))
