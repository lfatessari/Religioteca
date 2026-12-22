import json,re
o=json.load(open('tsk_grid.json'))
FAM={'SEVEN 16 MM':('Seven Mini 16 mm','Quartzo suíço Ronda 1042. Caixa de aço 316L de 16 mm, mostrador de madrepérola com um diamante, safira com antirreflexo, 3 ATM.'),
'SEVEN 16 MM CHAMELEON':('Seven Mini 16 mm Chameleon','Quartzo suíço Ronda 1042. Caixa de aço 316L de 16 mm, mostrador de madrepérola com um diamante, safira com antirreflexo, 3 ATM.'),
'SEVEN 32 MM':('Seven 32 mm','Linha feminina (a primeira da marca). Quartzo suíço Ronda 1064. Caixa de aço 316L de 32 mm, safira com antirreflexo, 5 ATM; há versões com pedras.'),
'SEVEN 36 MM':('Seven 36 mm','Linha feminina. Quartzo suíço Ronda 6003B. Caixa de aço 316L com PVD de 36 mm, mostrador de madrepérola com índices de zircônia, safira com antirreflexo, bracelete de metal, 5 ATM.'),
'SEVEN 40MM':('Seven 40 mm','Cronógrafo de quartzo suíço Ronda 5040E. Caixa de aço 316L de 40 mm, safira com antirreflexo, 5 ATM.'),
'SEVEN 42MM':('Seven 42 mm','Cronógrafo de quartzo suíço Ronda 4003B. Caixa de aço 316L de 42 mm, safira com antirreflexo, 5 ATM.'),
'SEVEN 46 MM':('Seven 46 mm (Seven Gents)','Cronógrafo de quartzo suíço Ronda 5040B, inspirado nos carros esportivos britânicos. Caixa de aço 316L de 46 mm (escovado ou PVD preto), data grande às 12 h, safira com antirreflexo, 5 ATM.'),
'SEVEN AUTOMATIC':('Seven Automatic','Automático suíço ETA 2824-2 com rotor Tsikolia, mostrador esqueletizado. Caixa de aço 316L de 46 mm.'),
'SEVEN AUTOMATIC CHRONOGRAPH':('Seven Automatic Chronograph','Cronógrafo automático suíço ETA Valjoux 7750-2. Caixa de aço de 46 mm, coroa em forma de turbina. Coleção 2026.'),
"Kolkhi's":("Kolkhi's",''),
'Classic':('Classic','Quartzo suíço Ronda 715. Caixa de aço 316L de 42 mm, safira com antirreflexo, 5 ATM.'),
'MARINA DIVER':('Marina Diver','Mergulhador automático Miyota 9015 (o primeiro automático montado na Geórgia), nome em homenagem a Marina, esposa de Zviad Tsikolia. Caixa de aço 316L escovado de 42 mm, luneta unidirecional, safira, fundo transparente.'),
'ORI':('Ori','Automático Miyota 9015 montado na Geórgia, rotor gravado. Caixa trapezoidal de 35,6 × 10,4 mm em aço polido ou PVD dourado.'),
'VOGUE':('Vogue','Linha feminina. Quartzo suíço Ronda 1042. Caixa assimétrica de 38 mm com zircônia na coroa, mostrador solar descentralizado, pulseira de borracha.'),
'GDF':('GDF','Mergulhador desenvolvido para as Forças de Defesa da Geórgia. Quartzo suíço Ronda 515. Caixa de aço 316L de 44 mm, safira com antirreflexo, 200 m.'),
'SUPIRVELI':('Supirveli','Primeiro relógio feito inteiramente na Geórgia; montado à mão, série de 30 peças por ano, sob encomenda. Automático Miyota 9015. Caixa de aço 316L de 46 mm com luneta dourada, Super-LumiNova, safira.')}
KOL={'TWK-22':"Kolkhi's Women. Quartzo suíço Ronda 1064, letras georgianas no lugar dos índices, safira com antirreflexo, 3 ATM.",
'TWK-30':"Kolkhi's (masculino). Caixa facetada de aço 316L, quartzo suíço Ronda 1064, safira com antirreflexo, 3 ATM.",
'TWK-16':"Gold Kolkhi's. Caixa de ouro 18K (19,96 g), quartzo suíço Ronda 1042, safira com antirreflexo, 3 ATM."}
STR={'M':'bracelete de metal','R':'pulseira de borracha','L':'pulseira de couro','LBK':'pulseira de couro preta','BW':'opção BW','HC':'opção HC'}
drop={'TWSP-SUPIRVELI':'duplicata do TWSP-46-3BK','TWK-22-1BUM-Mnew':'duplicata do TWK-22-1BUM-M'}
groups={}
for c,v in o.items():
    if c in drop: continue
    t=c.split('-')
    if c.startswith('TW7-46CH'):
        base='-'.join(t[:4]); suf='-'.join(t[4:])
    elif t[-1] in STR and len(t)>2:
        base='-'.join(t[:-1]); suf=t[-1]
    else: base=c; suf=None
    groups.setdefault(base,[]).append((c,suf,v))
lines=[]
for base,its in groups.items():
    its.sort(key=lambda x:(x[1]!='M',x[0]))
    c0,s0,v=its[0]
    nm,e=FAM[v['name']]
    if v['name']=="Kolkhi's": e=KOL[base[:6]]
    code=base
    if len(its)>1 or its[0][1]:
        if base.startswith('TW7-46CH'):
            e+=f" No site, {len(its)} opções de pulseira/bracelete ({', '.join(x[0] for x in its)})."
        else:
            e+=' Opções no site: '+'; '.join(f"{STR.get(x[1],x[1])} ({x[0]})" for x in its)+'.'
    prices=sorted({float(x[2]['price']) for x in its if x[2]['price']})
    if prices: e+=' Preço no site oficial: US$ '+(f"{prices[0]:.0f}" if len(prices)==1 else f"{prices[0]:.0f} a {prices[-1]:.0f}")+' (dez/2026).'
    lines.append((nm,code,v['img'],e))
# antigos / ocultos
lines+= [("Seven 42 mm","TW7-42-3EB","https://tsikolia.com/home/en/USD/TW7-42-3EB-R","Visto só no título da página do produto no site oficial, que aparece na busca mas hoje dá 404 (link da página). Código completo TW7-42-3EB-R (pulseira de borracha)."),
("UNIQ P-47 Thunderbolt Chronograph – edição limitada de 100 peças","UW-P47-BU4101","https://www.ablogtowatch.com/wp-content/uploads/2014/06/Uniq-P-47-Chronograph-Watch-5.jpg","Fase UNIQ (2014). Cronógrafo de quartzo suíço Ronda 5040.D, caixa de aço 316L escovado de 47 mm, safira, 5 ATM, pulseira de couro e nylon Zulu. A embalagem ganhou o Red Dot de 2014. Código da loja R2A Watches (título: 5040.D/1004101)."),
("UNIQ GAF – edição limitada de 100 peças","","https://www.ablogtowatch.com/wp-content/uploads/2012/08/IMG_1143.jpg","Fase UNIQ (2012). Quartzo suíço Ronda com data, caixa de aço de 44 × 11,5 mm, safira plana com antirreflexo; mostradores preto, cinza, bege e verde. Fornecido às Forças Armadas da Geórgia. US$ 350 no lançamento."),
("UNIQ GAF44 – edição limitada de 70 peças","","https://www.watchreport.com/wp-content/uploads/2014/04/photo142.jpg","Fase UNIQ (2014), segunda versão do GAF. Quartzo suíço Ronda, caixa de aço 316L escovado de 44 × 12 mm, safira com antirreflexo, 10 ATM; mostradores preto, cinza, verde cáqui e areia. US$ 349 no lançamento."),
("UNIQ M21 – edição limitada de 300 peças","","https://www.ablogtowatch.com/wp-content/uploads/2012/04/UNIQ-M21-061.jpg","Fase UNIQ (2012). Quartzo suíço Ronda, caixa de aço 316L escovado de 44 × 13,5 mm, safira abaulada, 5 ATM. US$ 475 no lançamento."),
("UNIQ Caterham Seven (conceito, 2012)","","https://ablogtowatch.com/uniq-caterham-seven-watch","Fase UNIQ. Conceito feito com a Caterham: cronógrafo de quartzo suíço Ronda com data grande, caixa de aço de 44 mm. Visto só na matéria do aBlogtoWatch (link da página); não se achou confirmação de que foi vendido.")]
with open('/home/claude/trabalho/dados_Tsikolia.txt','w') as F:
    for l in lines:
        assert '|' not in ''.join(l); F.write('|'.join(l)+'\n')
print(len(lines), len(groups))
