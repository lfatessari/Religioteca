import sys,time,copy,openpyxl
ENT,SAI=sys.argv[1:3]; MARCA='Alato'; t0=time.time()
I=("Quando era menino, o sueco Pierre Strömbäck tentou dizer \"I love you\" em inglês. Saiu \"alato\". A família adotou a palavra e, desde 1990, ela virou a declaração de carinho da casa. Anos depois, Pierre, já engenheiro civil, perdeu o emprego de gerente de projetos na construção. Em 2023, resolveu recomeçar com relógios, nos arredores de Gotemburgo, e deu à marca o nome que já era da família.\n\n"
"O primeiro desenho foi o Wingman, um GMT inspirado na aviação, mostrado em protótipos naquele mesmo ano. Depois veio o Arvet, \"herança\" em sueco, lançado no Kickstarter em 2024. Seus marcadores partem do triângulo de Reuleaux, uma forma arredondada que leva o nome do engenheiro alemão Franz Reuleaux. Já o Timescope olha para o telescópio de Hans Lippershey, de 1608, e tem versões com mostrador de aventurina e até de meteorito.\n\n"
"O caçula é o Ögonsten, \"menina dos olhos\" em sueco. Ele tem ponteiro de segundos num pequeno mostrador separado e tiragem de 1.988 peças. Antes mesmo das primeiras entregas, previstas para janeiro de 2027, já foi um dos três finalistas de uma categoria do Nordic Watch Awards 2026.")
J=("Arvet Automatic — 38 mm, 100 m; SEK 6.497 (Gold two-tone SEK 7.999)\n\n"
"Timescope Automatic — 39,8 mm, 100 m; Sand SEK 7.499, Aventurine SEK 8.499, Meteorite SEK 9.999\n\n"
"Ögonsten — 38 mm, 100 m, quartzo; SEK 4.490 (Rose Gold Brown SEK 4.796); pulseira de aço à parte, SEK 1.199 (rosé SEK 1.699)")
L='Não – alato.se abriu normalmente no navegador (Chrome) em 27 e 28/12/2026, inclusive products.json'
M=(" | Atualizado a partir do post publicado em 28/12/2026: I igual à história do post da Alato de 28/12/2026. Sobrenome do fundador confirmado: Pierre Strömbäck. O 'Since 1990' do site é a origem da palavra 'alato' na família; a empresa é de 2023 (página About oficial), ano usado na capa do post. Em julho de 2023 o Instagram oficial dava outra origem para o nome (latim 'alatus', ter asas); o site e as publicações atuais contam a história da família. Preços conferidos na loja em 27 e 28/12/2026. Fontes: alato.se (About, produtos, blog, products.json); Instagram @alatoklockor (259 publicações vistas); Worn & Wound (fabricação em Hong Kong); fórum Watchlords. E, F e K não mudam."
   " Aba Relógios: referências oficiais (SKU da loja) acrescentadas aos nomes de 12 relógios, foto de frente no Timescope Meteorite e 6 linhas novas (Ögonsten com pulseira de aço ×3, Wingman GMT protótipos de 2023 ×3).")
REF={'Arvet Automatic – Black':'AA38BLACK','Arvet Automatic – Green':'AA38GREEN','Arvet Automatic – Blue':'AA38BLUE',
'Arvet Automatic – Burgundy':'AA38BURGUNDY','Arvet Automatic – White':'AA38WHITE',
'Arvet Automatic – Gold two-tone – edição limitada de 5 peças':'AA38TTGOLD',
'Timescope Automatic – Aventurine':'AT398AVENT','Timescope Automatic – Meteorite':'AT398METEO','Timescope Automatic – Sand':'AT398SAND',
'Ögonsten – Anthracite Grey – edição limitada (1.988 peças no total)':'AOSAGREY',
'Ögonsten – Royal Blue – edição limitada (1.988 peças no total)':'AOSRBLUE',
'Ögonsten – Rose Gold Brown – edição limitada (1.988 peças no total)':'AOSRGBROWN'}
METEO='https://www.alato.se/cdn/shop/files/ALATO_Timescope_automatic_telescope_inspired_watch.jpg'
PUL="com a pulseira de aço 316L da marca, vendida à parte (SEK 1.199) só junto com o relógio: elos de 3,5 mm, de 20 a 16 mm, aço endurecido contra riscos, engate rápido e ajuste fino no fecho. Caixa de 38 mm em aço 316L, quartzo suíço Ronda 6004.D, safira, 100 m. Edição limitada."
WING="Primeiro relógio desenhado pela marca, da coleção Airborne Allies, mostrado em protótipos em 2023; não há sinal de que tenha sido vendido. GMT automático Seiko NH34a, 41 h, caixa e pulseira em aço 316L, safira, data às 3, coroa rosqueada. Sem referência, preço nem diâmetro publicados. Só fotos de cena no Instagram oficial."
NOVAS=[('Ögonsten – Anthracite Grey com pulseira de aço - AOSAGREY + AO38BRCLTSS','https://cdn.shopify.com/s/files/1/0693/8915/6667/files/ALATOOgonstenAntraciteGreyBracelet.jpg','Ögonsten Anthracite Grey '+PUL),
('Ögonsten – Royal Blue com pulseira de aço - AOSRBLUE + AO38BRCLTSS','https://cdn.shopify.com/s/files/1/0693/8915/6667/files/ALATO_Ogonsten_Royal_Blue_Bracelet_ed7a8c8d-3e32-4310-ae07-3d9feffa1a2b.jpg','Ögonsten Royal Blue '+PUL),
('Ögonsten – Rose Gold Brown com pulseira de aço rosé - AOSRGBROWN + AO38BRCLTRG','https://cdn.shopify.com/s/files/1/0693/8915/6667/files/ALATO_Ogonsten_Rose_Gold_Brown_Bracelet.jpg',"Ögonsten Rose Gold Brown com a pulseira de aço 316L com PVD rosé da marca, vendida à parte (SEK 1.699) só junto com o relógio: elos de 3,5 mm, de 20 a 16 mm, engate rápido e ajuste fino no fecho. Caixa de 38 mm com PVD rosé, quartzo suíço Ronda 6004.D, safira, 100 m. Edição limitada."),
('Wingman GMT – Black (protótipo de 2023)','https://www.instagram.com/p/CwkNDI9ImQS/',WING),
('Wingman GMT – Blue (protótipo de 2023)','https://www.instagram.com/p/CxY2MdbIzic/',WING),
('Wingman GMT – Green (protótipo de 2023)','https://www.instagram.com/p/Cw95LdTIqOY/',WING+' Verde inspirado na cor militar do caça sueco Saab J35 Draken.')]
def snap(p):
    wb=openpyxl.load_workbook(p,read_only=True); o={}
    for ws in wb.worksheets:
        n={'Marcas':13,'Relógios':5}.get(ws.title,12)
        o[ws.title]=[tuple(r) for r in ws.iter_rows(max_col=n,values_only=True)]
    n=wb.sheetnames; wb.close(); return o,n
s0,n0=snap(ENT)
wb=openpyxl.load_workbook(ENT); m=wb['Marcas']; w=wb['Relógios']
l=[c.row for c in list(m._cells.values()) if c.column==1 and c.value==MARCA]; assert len(l)==1; la=l[0]
m.cell(la,9).value=I; m.cell(la,10).value=J
c=m.cell(la,12); c.value=L; c._style=copy.copy(m.cell(la,11)._style)
c=m.cell(la,13); c.value=(c.value or '')+M
rs=[r for r in range(90000,w.max_row+1) if w.cell(r,1).value==MARCA]
assert rs==list(range(rs[0],rs[-1]+1)); fim=rs[-1]
ex={w.cell(r,2).value for r in rs}
for k in REF: assert k in ex,k
mud={}
for r in rs:
    n=w.cell(r,2).value
    if n in REF:
        w.cell(r,2).value=n+' - '+REF[n]; mud[r]=1
        if n=='Timescope Automatic – Meteorite': w.cell(r,3).value=METEO; w.cell(r,3).hyperlink=METEO
assert len(mud)==12
mx=w.max_row; k=len(NOVAS)
for r in range(mx,fim,-1):
    for col in range(1,6):
        a=w.cell(r,col); b=w.cell(r+k,col); h=a.hyperlink.target if a.hyperlink is not None else None
        b.value=a.value; b._style=copy.copy(a._style); b.hyperlink=None
        if h: b.hyperlink=h; b._style=copy.copy(a._style)
st=[copy.copy(w.cell(rs[1],c)._style) for c in (1,2,3,4,5)]
for i,(n,u,e) in enumerate(NOVAS):
    r=fim+1+i
    for col,v in ((1,MARCA),(2,n),(3,u),(4,None),(5,e)):
        cc=w.cell(r,col); cc.hyperlink=None; cc.value=v
        if col==3: cc.hyperlink=u
        cc._style=copy.copy(st[1] if col==5 else st[col-1])
for c in w._cells.values():
    if c.hyperlink is not None: c.hyperlink.ref=c.coordinate
w._hyperlinks=[c.hyperlink for c in w._cells.values() if c.hyperlink is not None]
wb.save(SAI); del wb
s1,n1=snap(SAI); ok=n0==n1
for t in n0:
    if t in('Marcas','Relógios'): continue
    if s0[t]!=s1[t]: ok=False; print('mudou',t)
dm={(i+1,j+1) for i,(a,b) in enumerate(zip(s0['Marcas'],s1['Marcas'])) for j in range(len(a)) if a[j]!=b[j]}
print('Marcas:',sorted(dm)); ok&=len(s0['Marcas'])==len(s1['Marcas']) and dm<={(la,j) for j in (9,10,12,13)}
a,b=s0['Relógios'],s1['Relógios']
b2=b[:fim]+b[fim+k:]
dr=[i+1 for i,(x,y) in enumerate(zip(a,b2)) if x!=y]
print('Relógios mudadas:',dr,'| linhas',len(a),'->',len(b)); ok&=len(a)==len(b2) and set(dr)==set(mud) and len(b)==len(a)+k
wb=openpyxl.load_workbook(SAI); w=wb['Relógios']
ruins=[r for r in range(rs[0],w.max_row+1) if w.cell(r,3).value and (w.cell(r,3).hyperlink is None or w.cell(r,3).hyperlink.target!=w.cell(r,3).value)]
wb0=openpyxl.load_workbook(ENT); w0=wb0['Relógios']
r0=[r for r in range(rs[0],w0.max_row+1) if w0.cell(r,3).value and (w0.cell(r,3).hyperlink is None or w0.cell(r,3).hyperlink.target!=w0.cell(r,3).value)]
print('links ruins:',len(ruins),'antes',len(r0)); ok&=len(ruins)<=len(r0)
for r in range(rs[0],fim+k+2): print(r,w.cell(r,1).value,'|',w.cell(r,2).value,'|',str(w.cell(r,3).value)[:60])
print('RESULTADO:','OK' if ok else 'FALHOU',round(time.time()-t0),'s')
