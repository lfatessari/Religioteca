import sys, copy, time, openpyxl
from openpyxl.worksheet.formula import ArrayFormula
ENT, SAI = sys.argv[1:3]; t0=time.time(); MARCA='Alain Silberstein'
leg=open('historia_as.txt',encoding='utf-8').read().rstrip('\n')
PH='https://dist.phillips.com/auction-assets/'; PQ='.jpg?fit=bounds&optimize=medium&width=960&height=960'
W='https://www.alainsilberstein.ch/wp-content/uploads/2026/11/'
D='Relógios coloridos inspirados na Bauhaus; marca fechada em 2012 e relançada em Genebra em dezembro de 2026'
J='''Conjunto de 40 anos (dezembro de 2026, 40 conjuntos, CHF 84.000 os três juntos): Skirkel Arty, Kawaii Retro-Jumper e Pikto Secret Tourbillon

Cronógrafos: Krono Bauhaus, Krono Bauhaus 2, Krono 2, Krono Saphir, Kronomarine, Bolido Krono e iKrono

Turbilhões: Tourbillon Volant, Tourbillon Marine, Marine Tourbillon "Black Sea" e Krono Tourbillon

Outros: Pikto-Smileday, Le Perpétuel, Klub Medio, Pavé Smileday e Karavan Moon

Parcerias: Louis Erard, MB&F, Romain Jerome, Ressence e Yema'''
M=' | Atualizado a partir do post publicado em 25/12/2026: D, E, F, G, I, J e K. I igual à história do post (nascido em Paris, e não em Besançon; marca relançada em Genebra em dezembro de 2026, seis dias depois da morte dele). F: média dos 19 relógios do post = R$ 112.986 (cada relógio do conjunto de 40 anos contado como um terço de CHF 84.000; preços antigos são o último valor de venda ou de loja; câmbio de 25/12/2026: CHF 6,538445, HKD 0,720151, USD 5,644010, EUR 6,04423) → E = 8 (era 5). B e C ficam com a origem (França, Besançon); a empresa nova é de Genebra. K: logo do site oficial. Fontes: alainsilberstein.ch, Instagram oficial, Phillips, Sotheby\'s, Antiquorum, Ineichen, Delray Watch, Monochrome, Deployant, Hodinkee. Aba Relógios: 14 linhas novas, 12 fotos no lugar de links de página e 2 nomes corrigidos (KV11 = Karavan Moon; VS 11 = Pavé Smileday).'
FOTOS={ # nome atual: foto
 'Krono Bauhaus Gummy (aço revestido de borracha)':PH+'HK080323/183875_001'+PQ,
 'Krono 2 (PVD preto) - 1994/1405':PH+'HK080124/198929_001'+PQ,
 'Krono Saphir (caixa de safira)':PH+'HK080117/1016_001'+PQ,
 'iKrono (titânio)':PH+'HK080218/805_001'+PQ,
 'Marine Tourbillon "Black Sea" (titânio PVD) - MTT2-004N':PH+'HK080121/152620_001'+PQ,
 'Tourbillon Volant - TMA1-002':PH+'HK010323/186548_001'+PQ,
 'Pikto-Smileday Le Perpétuel':PH+'CH080124/197770_001'+PQ,
 'Santa Claus (esmalte cloisonné) - PN08A':PH+'HK080217/926_001'+PQ,
 'Kronomarine BT Noir (PVD)':'https://sothebys-md.brightspotcdn.com/d1/e9/25a9d1a341a583b84292d57732cc/117n10955-c7w8v-1.jpg',
 'Krono Tourbillon (10 peças, 1997)':W+'AS_KRONO_TOURBILLON_1997.png',
 'Nomade Tourbillon (relógio de bolso)':W+'AS_TOURBILLON_NOMADE_1997.png',
 'Window (topo esmaltado preto)':W+'AS_WINDOW_1999.png',
 'KV11 (56 mm) - KV11':'https://www.sothebys.com/buy/2f46a7fb-6cec-453a-b61a-df126306f2a7/lots/3291d953-e320-4c76-9808-58d8a40d9322'}
NOMES={'KV11 (56 mm) - KV11':'Karavan Moon - KV11','VS 11 - VS 11':'Pavé Smileday - VS11'}
C40='conjunto dos 40 anos, 40 conjuntos'
LE='https://www.louiserard.com/cdn/shop/files/'
NOVAS=[
 (f'Skirkel Arty ({C40}, 2026)',W+'skirkel_champ_logo-or_v3-2-scaled.jpg','Automático AS12, 38 × 38 mm, titânio grau 5, safira, 10 ATM, mais de 60 h de reserva. Vendido só no conjunto de três relógios, por CHF 84.000.'),
 (f'Kawaii Retro-Jumper ({C40}, 2026)',W+'kawaii-champignon_logo-or_v2-scaled.jpg','Automático AS23A, 41 mm, titânio com DLC preto, safira, 10 ATM, 4 dias de reserva. Vendido só no conjunto de três relógios, por CHF 84.000.'),
 (f'Pikto Secret Tourbillon ({C40}, 2026)',W+'champ_logo-or_v1pikto-scaled.jpg','Automático AS22A com turbilhão, 42 mm, titânio grau 5, safira, 10 ATM, 4 dias de reserva. Vendido só no conjunto de três relógios, por CHF 84.000.'),
 ('Tourbillon Volant (500 peças) - TMA1-001','https://cdn11.bigcommerce.com/s-bpf02c8y86/images/stencil/2000x2000/products/7292/48856/5768_1__34599.1717185935.jpg?c=2','Corda manual ASC 1.1, turbilhão, 40 mm, aço, safira, mostrador prateado e pulseira de borracha.'),
 ('Tourbillon Volant (200 peças)',PH+'HK080225/215396_001'+PQ,'Aço, mostrador semiesqueletizado com data, pulseira de aço (Phillips, lote 215396, nº 28 de 200).'),
 ('Klub Medio Cloisonné - KM05AS','https://images-catalog.antiquorum.swiss/images/73/lots/291/291.jpg','Peça única. Automático ETA 2892A2, 37 mm, ouro branco 18k, safira, 10 ATM, mostrador de esmalte cloisonné com dragão.'),
 ('Tourbillon Marine "Day" (1996)','https://www.instagram.com/p/Cjpjzj6tG3D/','Visto no Instagram oficial (link da publicação).'),
 ('Kronomarine Mango (2011)',W+'AS_KRONOMARINE_MANGO_2011.png','Mostrador marrom e pulseira laranja; foto da linha do tempo do site oficial.'),
 ('Louis Erard x AS Smile-Day Blue - 75357TT05.BTT90',LE+'75357TT05.BTT90.png?v=1773322778','40 mm, titânio graus 2 e 5, safira, 10 ATM, mostrador azul.'),
 ('Louis Erard x AS Le Régulateur Tourbillon Blue - 89356TT05.BTT90',LE+'89356TT05.BTT90_6e029e91-ea42-411c-8de8-a587fbd4b68c.png?v=1776079153','Turbilhão, 40 mm, mostrador azul.'),
 ('Louis Erard x AS Le Régulateur Blue - 85358TT05.BTT90',LE+'85358TT05.BTT90.png?v=1788251952','Regulador de mostrador azul, safira, 10 ATM.'),
 ('Yema x AS Marine 1 (500 peças) - 20.24.66.TN.U6','https://yema.com/cdn/shop/files/AlainSilbersteinFrontFacingW1500.webp?v=1749121477','Micro-rotor CMM.20, titânio grau 5 com DLC preto.'),
 ('Yema x AS Marine 2 - 20.26.20.05.TN.U6','https://longislandwatch.com/cdn/shop/files/20-26-20-05-TN-U6_0000_01__08359.1776955082.1280.1280.jpg?v=1779791719&width=1024','Micro-rotor CMM.20, 40 mm, titânio grau 5 com DLC preto.'),
 ('Yema x AS Marine 3 (100 peças) - 20.26.20.06.TN.U6','https://www.gearpatrol.com/wp-content/uploads/sites/2/2026/12/yema-alain-silberstein-marine-3-1x1-Edited-1.webp','40 mm, titânio grau 5 com DLC preto; última edição da parceria (dezembro de 2026).')]
def snap(p):
    wb=openpyxl.load_workbook(p,read_only=True); o={}
    for ws in wb.worksheets:
        n={'Marcas':16,'Relógios':5}.get(ws.title,12)
        o[ws.title]=[tuple(r) for r in ws.iter_rows(max_col=n,values_only=True)]
    n=wb.sheetnames; wb.close(); return o,n
s0,n0=snap(ENT)
wb=openpyxl.load_workbook(ENT); m=wb['Marcas']; w=wb['Relógios']
l=[c.row for c in list(m._cells.values()) if c.column==1 and c.value==MARCA]; assert len(l)==1; la=l[0]
for col,v in ((4,D),(5,8),(6,112986),(7,'alainsilberstein.ch'),(9,leg),(10,J),(11,W+'logov2-noir.svg')): m.cell(la,col).value=v
c=m.cell(la,13); c.value=(c.value or '')+M
rs=[r for r in range(2000,w.max_row+1) if w.cell(r,1).value==MARCA]
assert rs==list(range(rs[0],rs[-1]+1)); fim=rs[-1]
ex={w.cell(r,2).value for r in rs}
for k in list(FOTOS)+list(NOMES): assert k in ex,k
novos=[n for n,_,_ in NOVAS]+list(NOMES.values()); assert len(set(novos))==len(novos) and not set(novos)&ex, set(novos)&ex
mud={}
for r in rs:
    n=w.cell(r,2).value
    if n in FOTOS: w.cell(r,3).value=FOTOS[n]; w.cell(r,3).hyperlink=FOTOS[n]; mud[r]=1
    if n in NOMES: w.cell(r,2).value=NOMES[n]; mud[r]=1
# desce o que vem depois do bloco e encaixa as linhas novas no fim da marca
mx=w.max_row; k=len(NOVAS)
for r in range(mx,fim,-1):
    for col in range(1,6):
        a=w.cell(r,col); b=w.cell(r+k,col); h=a.hyperlink.target if a.hyperlink is not None else None
        b.value=a.value; b._style=copy.copy(a._style); b.hyperlink=None
        if h: b.hyperlink=h; b._style=copy.copy(a._style)
st=[copy.copy(w.cell(rs[5],c)._style) for c in (1,2,3,4,5)]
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
print('Marcas:',sorted(dm)); ok&=len(s0['Marcas'])==len(s1['Marcas']) and dm<={(la,j) for j in (4,5,6,7,9,10,11,13)}
a,b=s0['Relógios'],s1['Relógios']
b2=b[:fim]+b[fim+k:]
dr=[i+1 for i,(x,y) in enumerate(zip(a,b2)) if x!=y]
print('Relógios mudadas:',dr,'| linhas',len(a),'->',len(b)); ok&=len(a)==len(b2) and set(dr)==set(mud) and len(b)==len(a)+k
bl=[x[0] for x in b[rs[0]-1:]]; ch=[bl[0]]+[bl[i] for i in range(1,len(bl)) if bl[i]!=bl[i-1]]
print('bloco:',rs[0],'a',fim+k)
wb=openpyxl.load_workbook(SAI); w=wb['Relógios']
ruins=[r for r in range(rs[0],w.max_row+1) if w.cell(r,3).value and (w.cell(r,3).hyperlink is None or w.cell(r,3).hyperlink.target!=w.cell(r,3).value)]
wb0=openpyxl.load_workbook(ENT); w0=wb0['Relógios']
r0=[r for r in range(rs[0],w0.max_row+1) if w0.cell(r,3).value and (w0.cell(r,3).hyperlink is None or w0.cell(r,3).hyperlink.target!=w0.cell(r,3).value)]
print('links ruins:',len(ruins),'antes',len(r0)); ok&=len(ruins)<=len(r0)
print('RESULTADO:','OK' if ok else 'FALHOU',round(time.time()-t0),'s')
