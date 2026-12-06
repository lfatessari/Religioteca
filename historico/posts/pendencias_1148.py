import sys, openpyxl, time
ENT, SAI = sys.argv[1:3]
t0=time.time(); P=' | Atualizado a partir do post publicado em 06/12/2026: '
MARCA='Aision'
D="Microbrand de Hong Kong com desenho próprio e mostradores de pedra natural, meteorito e até turbilhão"
I_raw="""A Aision Design nasceu em Hong Kong com o lema "Your Vision, Our Mission" e tem loja em Tsim Sha Tsui, na Nathan Road. O designer por trás dos relógios é Lee Cheuk Chung. A estreia veio no fim de 2018, no Kickstarter, com o AN-S01, um automático inspirado no espaço e nos discos voadores: caixa simétrica em forma de óvni, vidro bem abaulado e discos no lugar dos ponteiros. Em 2020 voltou à plataforma com o AN-S03, que manteve o vidro duplamente abaulado, agora de safira, e ganhou um anel luminoso no aro. ¶ Hoje o coração da marca é a linha HANG, de caixa facetada e bracelete integrado. Ela aparece com mostradores de charoíta, pietersita, bronzita e meteorito, em laca colorida e na série HANG Crafts, de acabamento artesanal com folha de ouro ou prata; a versão Gold Leaf Hanmon Kurosome teve só 50 peças. O HANG GMT, de madrepérola, arrecadou mais de 120 mil dólares no Kickstarter em 2024, e o HANG Abyssus é o mergulhador de 300 metros, agora também com o mostrador inteiro luminoso. Completam a família os turbilhões AN-T01, AN-T02 e AN-T03, o NGIZED Layer-0, de mostrador "suspenso", e o colorido CMYK, que chamou atenção no Concurso de Design de Relógios de Hong Kong de 2024. ¶ Em 2026, a marca voltou às origens com o KONG, seu primeiro relógio com Hong Kong como tema central. Os números chineses do mostrador setorizado usam a fonte Zansyu, criada pelo designer Adonis Chan a partir da caligrafia das placas das lojas da cidade entre os anos 1940 e 1980. A caixa tem 38,5 mm e só 10,1 mm de espessura, com o automático Miyota 9039. Na loja, os preços vão de 2.400 a 6.000 dólares de Hong Kong, e os turbilhões chegaram a 13.800."""
I="\n\n".join(p.strip() for p in I_raw.split('¶'))
M106="D igual ao ⭐ do post publicado em 06/12/2026 (instagram.com/p/Dgnhv6okc36)."
M107="I igual à história do post publicado em 06/12/2026 (instagram.com/p/Dgnhv6okc36). A antiga sai inteira (tinha frases genéricas, como 'as informações públicas ainda são escassas'). Fontes: site oficial aisiondesign.com, lido no navegador em 06/12/2026 (Contact: lema 'Present the unique aesthetics of AISION with design and production' e endereço Shop 10, G/F, Tsim Sha Tsui Mansion, 83-97 Nathan Road; Latest Project: KONG, 'home-grown Hong Kong brand', primeiro relógio com Hong Kong como centro, fonte 北魏真書體 Zansyu de Adonis Chan baseada no estilo Beiwei das placas de 1940–1980, caixa de 38,5 mm, 10,1 mm, Miyota 9039; products.json: preços HK$ 2.400 a 6.000 dos modelos à venda, turbilhões HK$ 11.800 a 13.800 com movimento Hangzhou modificado, HANG Crafts Gold Leaf Hanmon Kurosome 'Limited Edition 50pcs', HANG Abyssus 30 ATM e versão Full Lume de 29/09/2026); logo da foto de perfil do Instagram @aision_design ('Your Vision Our Mission'); Yanko Design 07/01/2019 e 29/01/2019 (AN-S01, 'Designer: Lee Cheuk Chung', discos concêntricos, inspiração espacial e em óvnis); Geeky Gadgets 18/12/2018 (AN-S01 no Kickstarter, vidro Hesalite alto) e 14/02/2020 (AN-S03 no Kickstarter, vidro duplamente abaulado de safira e anel luminoso no aro); BackerKit (HANG GMT no Kickstarter de 30/04 a 15/05/2024, US$ 122.730, 351% da meta de US$ 35.000); Quill & Pad 22/09/2024 (CMYK de Lee Cheuk Chung, patrocinado pela Aision Design, no 41º Hong Kong Watch & Clock Design Competition). Só anotado: a Quill & Pad de 12/09/2026 chama o fundador de 'Thomas Lee' (fonte única; não confirma se é o mesmo Lee Cheuk Chung), por isso ficou fora."
def snap(p):
    wb=openpyxl.load_workbook(p,read_only=True)
    a=[list(r) for r in wb['Marcas'].iter_rows(max_col=13,values_only=True)]
    b=[list(r) for r in wb['Relógios'].iter_rows(max_col=5,values_only=True)]
    wb.close(); return a,b
m0,r0=snap(ENT); print('snap',round(time.time()-t0),flush=True)
wb=openpyxl.load_workbook(ENT); m=wb['Marcas']; print('load',round(time.time()-t0),flush=True)
l=[c.row for c in m._cells.values() if c.column==1 and c.value==MARCA]; assert len(l)==1; la=l[0]
assert m.cell(la-1,1).value=='Airain'
m.cell(la,4).value=D; m.cell(la,9).value=I
m.cell(la,13).value=(m.cell(la,13).value or '')+P+M106+P+M107
for ws in wb.worksheets:
    for c in ws._cells.values():
        if c.hyperlink is not None: c.hyperlink.ref=c.coordinate
wb.save(SAI); del wb
m1,r1=snap(SAI)
dm=[(i,j) for i,(a,b) in enumerate(zip(m0,m1)) for j in range(13) if a[j]!=b[j]]
dr=[(i,j) for i,(a,b) in enumerate(zip(r0,r1)) for j in range(5) if a[j]!=b[j]]
print(la,dm,dr)
ok=len(m0)==len(m1) and len(r0)==len(r1) and set(dm)=={(la-1,3),(la-1,8),(la-1,12)} and dr==[] and m1[la-1][8]==I and m1[la-1][3]==D
print('RESULTADO:','OK' if ok else 'FALHOU',round(time.time()-t0))
