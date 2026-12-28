import json
R=json.load(open('leijona_R.json'))
L='https://laatukoru.com/products/'
HS='https://images.hintaseuranta.fi/prod/'
def add(ref,nome,img='',e='',pag=''):
    r=R.get(ref)
    if r is None: R[ref]={'nome':nome,'img':img,'e':e,'pag':pag}; return
    if img and not r['img']: r['img']=img
    if e and len(e)>len(r['e']): r['e']=e
    if nome and (r['nome'].startswith('Relógio') or r['nome'].startswith('Infantil')) and not nome.startswith('Relógio') and not nome.startswith('Infantil'): r['nome']=nome
X=[('5012-741','Relógio masculino de aço',L.replace('products/','cdn/shop/products/')+'le-5012-741.jpg?v=1581614484','Caixa de 38 mm em aço, quartzo, 50 m, mostrador preto.'),
('5120-4651','Ruska','https://laatukoru.fi/cdn/shop/files/Leijona_Ruska_5120_4651_rannekello.jpg?v=1743325894','Caixa de 34,5 mm em aço rosé, quartzo, 50 m, mostrador preto, couro preto.'),
('5020-2601','Sport Ohra Solar Steel & Black','https://laatukoru.com/cdn/shop/files/Leijona_Ohra_Solar_Steel_Black_5020_2601_rannekello.jpg?v=1718962006','Caixa de 40,5 mm em aço, solar Epson VS71 (cronógrafo), 50 m, mostrador preto, couro preto.'),
('5020-2608','Sport Ohra Solar Steel & Brown','https://laatukoru.com/cdn/shop/files/Leijona_Ohra_Solar_Steel_Brown_5020_2608_rannekello.jpg?v=1718961535','Caixa de 40,5 mm em aço, solar Epson VS71, 50 m, mostrador branco, couro marrom.'),
('5088-621','Legends Kolari Titanium','https://laatukoru.com/cdn/shop/products/Leijona_Legends_Kolari_5088_621_rannekello.jpg?v=1669809635','Caixa de 36 mm em titânio com luneta folheada a ouro, quartzo, 100 m, mostrador preto.'),
('5180-01-471-7A','Ruokolahti','https://laatukoru.com/cdn/shop/files/Leijona_Ruokolahti_5180_01_471_7A_rannekello.jpg?v=1754557903','Caixa de 28 mm em titânio dourado, quartzo GL32, 50 m, mostrador branco, couro preto.'),
('5170-4037','Relógio feminino folheado a ouro','https://laatukoru.com/cdn/shop/products/le16-5170-4017.jpg?v=1581616067','Caixa de 25 mm, pulseira flexível dourada, quartzo, 30 m, mostrador branco. A loja mostra 5170-4037 no título e 5170-4017 no endereço.'),
('5120-4249','Arlot','https://laatukoru.fi/cdn/shop/products/Leijona_Arlot_5120_4249_rannekello.jpg?v=1670595694','Caixa de 36 mm em aço folheado a ouro, quartzo, 50 m, mostrador champanhe, couro marrom.'),
('5120-4331','Classic Utö',HS+'i25654524-orig.jpg',''),
('5120-1490','Legends Kiiminki',HS+'i82685524-orig.jpg',''),
('5171-4449','Relógio feminino',HS+'i68755861-orig.jpg',''),
('5170-4542','Relógio feminino',HS+'i68721212-orig.jpg',''),
('5172-4743','Relógio feminino',HS+'i93627839-orig.jpg',''),
('5172-4261','Redamo',HS+'i68764256-orig.jpg',''),
('5120-4011','Relógio feminino',HS+'i39544706-orig.jpg',''),
('5323-883','Infantil',HS+'i39483921-orig.jpg',''),
('5010-741','Relógio masculino',HS+'i82686090-orig.jpg',''),
('5172-4542','Relógio feminino',HS+'i52006571-orig.jpg',''),
('5323-651','Kids',HS+'i93392116-orig.jpg',''),
('5172-4601','Classic Swiss Saana','','Caixa de 25 mm em aço, quartzo suíço ETA 902.002, safira, 30 m, mostrador preto, pulseira de aço.'),
('5120-4518','Ogeli','https://kuvat.huutokaupat.com/nPJNRP8UwkZw-uYY140U31Gphe0t9DzGE3Sxfp8crtk/gravity:sm/resize:fit:1600:1600/watermark:0.8:soea:15:5/czM6Ly9odXV0b2thdXBhdC1wcm9kLWNkbi9yZXNvdXJjZXMvMDE5Y2FlMzktZmYx/OC03MzFmLWFkOTIt/ZGViMzM0YmZkZDUy.jpeg','Caixa de 31 mm em aço dourado, quartzo, 50 m, mostrador de madrepérola, couro marrom. Visto num lote de leilão com 6 relógios (foto do lote inteiro).'),
('5172-4471','Jewelry Geta','','Caixa de 33 mm em aço, quartzo Miyota, 30 m, mostrador preto, pulseira de aço.'),
('5323-914','Kids Waffle White','','Caixa de 29,5 mm, quartzo Miyota, 50 m, mostrador azul.'),
('5323-964','Heartz (infantil)','https://kuvat.huutokaupat.com/nPJNRP8UwkZw-uYY140U31Gphe0t9DzGE3Sxfp8crtk/gravity:sm/resize:fit:1600:1600/watermark:0.8:soea:15:5/czM6Ly9odXV0b2thdXBhdC1wcm9kLWNkbi9yZXNvdXJjZXMvMDE5Y2FlMzktZmYx/OC03MzFmLWFkOTIt/ZGViMzM0YmZkZDUy.jpeg','Caixa de 28,5 mm, quartzo Miyota, 50 m, mostrador branco. Visto num lote de leilão com 6 relógios (foto do lote inteiro).'),
]
for t in X: add(*t)
# 5170-4017: a foto le16-5170-4017 é da página 5170-4037; manter a de kulta-center
json.dump(R,open('leijona_R2.json','w'),ensure_ascii=False)
MH='https://i0.wp.com/masterhorologer.com/wp-content/uploads/2021/11/'
HER=[
('Voutilainen X Leijona Oiva Classic White','19.300.01.110','https://leijonaheritage.com/cdn/shop/products/19.300.01.110_cutout_800x.png?v=1625670440','Linha Heritage 1907, feita com Kari Voutilainen em Val-de-Travers (Suíça). Caixa de 39 mm x 11,6 mm em aço, automático Sellita SW200-1 (38 h), safira, 30 m, mostrador branco-marfim com índices dourados, couro de aligátor marrom. EUR 2.590.'),
('Voutilainen X Leijona Oiva Classic Graphite Black','19.300.01.210','https://majestixcollection.com/wp-content/smush-webp/2023/06/Leijona-Heritage-Oiva-Classic-Graphite-Black-19.300.01.210-300x300.jpg.webp','Linha Heritage 1907 com Kari Voutilainen. Caixa de 39 mm x 11,6 mm em aço, automático Sellita SW200-1 (38 h), 30 m, mostrador grafite, couro de aligátor. EUR 2.590.'),
('Voutilainen X Leijona Môtiers Classic – edição limitada de 50 peças','19.300.02.311',MH+'Leijona-Heritage-Motiers-Limited-Edition.jpg?resize=550%2C860&ssl=1','Lançado em 2019. Caixa de 39 mm x 11,6 mm em aço, mostrador azul, automático Sellita SW200-1 (38 h), 30 m, couro de aligátor marrom, Swiss Made. EUR 2.790 (2021).'),
('Voutilainen X Leijona Urho Chrono White Panda','19.100.01.110','https://leijonaheritage.com/cdn/shop/products/Leijona-Urho-Chrono-19.100.01.110_1800x1800_b92ac854-bf14-40c7-895e-cc18a65f179d_800x.png?v=1622442253','Cronógrafo de 42 mm x 13,2 mm em aço, Sellita SW510 BH (48 h), safira, 100 m, fundo com visor, couro preto. EUR 4.990.'),
('Voutilainen X Leijona Urho Chrono Black','19.100.01.210',MH+'Urho-Chrono-Black.jpg?resize=550%2C801&ssl=1','Cronógrafo de 42 mm x 13,2 mm em aço, Sellita SW510 BH, 100 m, couro marrom-claro. EUR 4.990.'),
('Voutilainen X Leijona Urho Chrono Toivo','20.100.01.310','https://leijonaheritage.com/cdn/shop/products/Leijona-Urho-Chrono-20.100.01.310_1800x1800_ac995cc5-088f-403a-ac16-a858a8e0942d_800x.png?v=1622442115','Cronógrafo de 42 mm x 13,2 mm em aço, mostrador azul-céu, Sellita SW510 BH (48 h), 100 m, couro azul. EUR 4.990.'),
('Voutilainen X Leijona Jalo Sport Sunburst Gray','19.200.01.410',MH+'Jalo-Sport-Sunburst-Gray.jpg?resize=550%2C832&ssl=1','Caixa de aço com 13,2 mm de espessura, automático Sellita SW200-1 (38 h), 100 m, mostrador cinza raiado, pulseira de couro e borracha. EUR 2.590.'),
('Voutilainen X Leijona Jalo Sport Royal Blue','19.200.01.310',MH+'Jalo-Sport-Royal-Blue.jpg?resize=551%2C826&ssl=1','Caixa de aço com 13,2 mm de espessura, automático Sellita SW200-1 (38 h), 100 m, mostrador azul. EUR 2.590.'),
('Voutilainen X Leijona Försti Diver','21.400.01.220','https://monochrome-watches.com/wp-content/uploads/2021/12/Leijona-Forsti-Diver-6.jpg','Mergulhador de 2021. Caixa de 41 mm x 12,75 mm em aço, automático Sellita SW200-1 (38 h), 200 m, mostrador preto, luneta vermelha e preta, pulseira de aço e de borracha. EUR 4.490. Foto do artigo (mostra a coleção).'),
('Voutilainen X Leijona Försti Diver – edição limitada de 50 peças','21.400.01.521','https://monochrome-watches.com/leijona-forsti-diver-made-with-kari-voutilainen-specs-price/','Mergulhador de 2021, mostrador branco-gelo e luneta azul. Caixa de 41 mm x 12,75 mm em aço, Sellita SW200-1, 200 m. EUR 4.490. Visto só no artigo da Monochrome (link da página).'),
]
VIN=[
('Vintage Kehrä','','https://masterhorologer.com/2026/12/13/finnish-watch-brand-leijona-celebrates-120-years-in-2027/','Coleção Leijona Vintage dos 120 anos (dez/2026). Caixa oval de aço inspirada nos anos 1970, mostrador branco. EUR 119–129. Visto só no artigo (link da página).'),
('Vintage Louhisaari (cronógrafo)','','https://masterhorologer.com/2026/12/13/finnish-watch-brand-leijona-celebrates-120-years-in-2027/','Coleção Leijona Vintage dos 120 anos (dez/2026). Cronógrafo, mostrador preto, safira, couro marrom. EUR 269. Visto só no artigo (link da página).'),
('Vintage Routa (corda manual)','','https://masterhorologer.com/2026/12/13/finnish-watch-brand-leijona-celebrates-120-years-in-2027/','Coleção Leijona Vintage dos 120 anos (dez/2026). Corda manual Seagull ST-17, pequeno segundos, mostrador preto ou claro. EUR 269. Visto só no artigo (link da página).'),
]
out=[]
def clean(s): return s.replace('|','/').strip()
for ref,r in sorted(R.items(), key=lambda kv:kv[0]):
    img=r['img']
    e=r['e']
    if not img:
        p=r['pag']
        img = p if p.startswith('http') else (L+p if p else '')
        if img:
            e=(e+' ' if e else '')+'Foto não encontrada; link da página do produto na loja.'
    if not img: img='https://hintaopas.fi/s/leijona-kellot/'; e=(e+' ' if e else '')+'Visto só na lista de preços Hintaopas (link da lista).'
    out.append(f"{clean(r['nome'])}|{ref}|{img}|{clean(e)}")
for n,ref,img,e in HER+VIN: out.append(f"{clean(n)}|{ref}|{img}|{clean(e)}")
open('dados_Leijona.txt','w').write('\n'.join(out)+'\n')
print(len(out), sum(1 for o in out if '/products/' in o.split('|')[2] or 'hintaopas' in o.split('|')[2] or 'watchesonline.com/leijona' in o.split('|')[2] or 'hintaseuranta.fi/koru' in o.split('|')[2]))
