import re
B='https://www.lagomwatches.com/cdn/shop/products/'
img={
9:'SHK_9890_WEB.JPG?v=1543386759',15:'SHK_9894_WEB.JPG?v=1543386658',16:'SHK_9894_WEB_c53e7995-93ea-485d-a7e5-0c7700b427dc.JPG?v=1543386648',
29:'SHK6979.jpg?v=1584680403',30:'SHK6979_5c64a31f-3c5d-4735-aded-3ce7c914d34c.jpg?v=1584680525',31:'LW031-BlackSilverBrown_Detail_2_hi-res.jpg?v=1584680641',
32:'SHK6979_b1092fc0-c067-4319-ba3c-279062359298.jpg?v=1584680763',33:'SHK6974.jpg?v=1584680888',34:'SHK6974_24598db6-345d-4291-8c3c-cf0ced49c02a.jpg?v=1584680953',
35:'SHK0580.jpg?v=1587094741',36:'SHK6910.jpg?v=1587093915',37:'SHK6969.jpg?v=1584681177',38:'SHK0250.jpg?v=1587094194',
39:'SHK6969_36009e53-ec81-4869-bbbf-102691360ad8.jpg?v=1584681646',40:'SHK0331.jpg?v=1587094426',41:'SHK6965_304aed51-d2ae-4bc2-8e5f-a6e0288478a3.jpg?v=1584681903',
42:'SHK6965_33195b27-a200-40c4-ad12-d155caf9beb4.jpg?v=1584681972',43:'SHK6965_ee1cb58a-37d5-47e8-b53a-16dcefb52ba5.jpg?v=1584685299',
44:'SHK6972NEWlowres_1200x1200.jpg?v=1586146981',45:'SHK6929_WEB_b3f87fda-a9a2-4197-9a8e-2e45dcd7d9b3.jpg?v=1586147109',
46:'SHK6972NEWlowres_edf06507-b886-4383-8a94-cda5ddf07d9b.jpg?v=1586147228',47:'SHK6972NEWlowres_eee673b7-0c00-4d1a-956c-7f831c609166.jpg?v=1586147348',
48:'SHK1760_1200x1200.jpg?v=1580288562',49:'SHK1760_774c6b1d-5ef0-4c8e-b9c9-86b53ce67583_1200x1200.jpg?v=1580288600',
50:'SHK1760_8e9390ea-6914-4443-b7d5-aa90c5104e60_1200x1200.jpg?v=1580288628',51:'SHK1760_8eb2d2b3-cf5c-4d84-906c-ff5eacdc3d93_1200x1200.jpg?v=1580288657',
52:'SHK0560_1200x1200.jpg?v=1587094690',53:'SHK1760_9a15336b-991a-49d6-8e47-1676854bc8c6_1200x1200.jpg?v=1580288734',
54:'SHK1760_02d61de0-13de-4ad5-81cb-90eed442069c_1200x1200.jpg?v=1580288780',55:'SHK1760_68226c51-db6e-418d-b55b-06a924e48297_1200x1200.jpg?v=1580288827',
56:'SHK1760_9440ba90-ddd4-4af9-ae1a-d7c5cdd79cfc_1200x1200.jpg?v=1580288894',57:'SHK1760_761e30fd-79ba-4a56-948b-73135e6b8a08_1200x1200.jpg?v=1580288919',
58:'LW058-GoldBrown_GreenBrownDetail1_1200x1200.jpg?v=1591157406',59:'LW059-GoldBrown_GreenBeige_1200x1200.jpg?v=1588917308',
60:'SHK5804_1200x1200.jpg?v=1591157459',61:'LW061-RoseGoldBeige_TurquoiseMintDetail2_1200x1200.jpg?v=1589523948',
62:'LW062-GoldWhite_RedPaleBlue_1200x1200.jpg?v=1588917582',63:'SHK5784_1200x1200.jpg?v=1591157691',
64:'LW064-BlackWhite_BlackDarkGreyDetail2_1200x1200.jpg?v=1589438323',65:'LW065-BlackWhite_BlackNavy_1200x1200.jpg?v=1588917768',
66:'SHK5811_1200x1200.jpg?v=1591157738',67:'LW067-RoseGoldPink_TurquoiseLinio_1200x1200.jpg?v=1588918123',
68:'LW068-RoseGoldBeige_TurquoiseBeige_1200x1200.jpg?v=1588918259',69:'LW069-RoseGoldBeige_TurquoisePaleBlueDetail1.jpg?v=1589438360',
70:'Shopify_1200x1200.jpg?v=1591157957',71:'LW071-RoseGoldBeige_TurquoiseMeshDetail1.jpg?v=1589438399',
72:'Petite-LW-072-Gold.Black.Black.jpg?v=1596426438',73:'PetiteLW-073Gold.Black.CamelStyling1_1200x1200.jpg?v=1606113294',
74:'Petite-LW-074-Gold.Black.Navy-Side.jpg?v=1596097106',75:'Petite-LW-075-Gold.Gold.Black.jpg?v=1596097196',
76:'Petite-LW-076-Gold.Gold.Camel_1200x1200.jpg?v=1596097297',77:'Petite-LW-077-Gold.Gold.Navy_1200x1200.jpg?v=1596097360',
78:'Petite-LW-078-Gold.Gold.Mesh-Side.jpg?v=1596097532',79:'PetiteLW-079RoseGold.Silver.GreyStyling1.jpg?v=1606114152',
80:'Petite-LW-080-RoseGold.Silver.Beige.jpg?v=1596097907',81:'Petite-LW-081-RoseGold.Silver.Pink_1200x1200.jpg?v=1596098014',
82:'PetiteLW-082RoseGold.Black.BlackStyling2.jpg?v=1606114387',83:'Petite-LW-083-RoseGold.Black.Grey.jpg?v=1596098319',
84:'PetiteLW-084RoseGold.Black.NavyStyling2.jpg?v=1606114623',85:'Petite-LW-085-RoseGold.RoseGold.Black_1200x1200.jpg?v=1596098476',
86:'Petite-LW-086-RoseGold.RoseGold.Grey_1200x1200.jpg?v=1596098566',87:'Petite-LW-087-RoseGold.RoseGold.Beige_1200x1200.jpg?v=1596098617',
88:'PetiteLW-088RoseGold.RoseGold.MeshStyling1_1200x1200.jpg?v=1606114925',89:'Petite-LW-089-Silver.Silver.Grey.jpg?v=1596098873',
90:'Petite-LW-090-Silver.Silver.Beige_1200x1200.jpg?v=1596098974',91:'Petite-LW-091-Silver.Silver.Pink_1200x1200.jpg?v=1596099037',
92:'PetiteLW-092Silver.Silver.MeshStyling2_1200x1200.jpg?v=1606115065',93:'LW093-BlackBrownGreenBlack_1200x1200.jpg?v=1597713232',
94:'LW094-BlackBrownGreenBrown_1200x1200.jpg?v=1597713290',95:'LW095-BlackBrownGreenMesh_1200x1200.jpg?v=1597920105',
96:'LW096-BlackWhiteRedBlack_1200x1200.jpg?v=1597713944',97:'LW097-BlackWhiteRedNavy_1200x1200.jpg?v=1597714312',
98:'LW098-BlackWhiteRedBrown_1200x1200.jpg?v=1597714439',99:'LW099-BlackBlackBlack_GOLD__Web_1200x1200.jpg?v=1603762997',
100:'LW100-BlackBlackNavy_GOLD_Side_Web_1200x1200.jpg?v=1605582219',101:'LW101-BlackBlackGreyStitching_GOLD__Web_1200x1200.jpg?v=1603763264',
102:'LW102-BlackBlackNavyV_GOLD_Styling6_1200x1200.jpg?v=1627308495',103:'LW103-BlackDarkRedBlackSide_Web_1200x1200.jpg?v=1605582274',
104:'LW104-BlackDarkRedGreyStitching_Web_1200x1200.jpg?v=1603764145',105:'LW105-BlackDarkRedBrownLizardStyling6_1200x1200.jpg?v=1627308570',
106:'LW106-GoldGreenBlackStyling1_1200x1200.jpg?v=1614575147',107:'LW107-GoldGreenBrownSide_Web_1200x1200.jpg?v=1627308300',
108:'LW108-GoldGreenBeige_Web_1200x1200.jpg?v=1603764862',109:'LW109-GoldGreenBrownLizard_Web_1200x1200.jpg?v=1603764935',
110:'LW110-SilverGreyBlack_Web_1200x1200.jpg?v=1603765065',111:'LW111-SilverGreyBrown_Web_1200x1200.jpg?v=1603765151',
112:'LW112-SilverGreyDarkGreySide_Web_1200x1200.jpg?v=1627308653',113:'LW113-SilverGreyGreyStitchingStylingis9_1200x1200.jpg?v=1614575948',
114:'LW114-SilverGreySilverMesh_Web_1200x1200.jpg?v=1603765505',115:'LW115-SilverSalmonBlack_Web_1200x1200.jpg?v=1603765651',
116:'LW116-SilverSalmonGrey_Web_1200x1200.jpg?v=1603765917',117:'LW117-SilverSalmonSilverMeshSide_Web_1200x1200.jpg?v=1627308402',
118:'LW118-RoseGoldBlackMint_Web_1200x1200.jpg?v=1605583061',119:'LW119-RoseGoldBlackPinkSide_Web_1200x1200.jpg?v=1605583283',
120:'SHK0043_WEB_1200x1200.jpg?v=1627308347',121:'LW121-Gold.Blue.Browncopy_1200x1200.jpg?v=1673256430',
122:'LW122-Gold.Blue.GreyStitchingcopy_1200x1200.jpg?v=1673256505',123:'LW123-Gold.BlueGradient.Navycopy_1200x1200.jpg?v=1673256525',
124:'LW124-Black.Blue.Blackcopy_1200x1200.jpg?v=1673256561',125:'LW125-Black.Blue.BrownLizzardcopy_1200x1200.jpg?v=1673256601',
126:'LW126-Black.BlueGradient.NavyVegancopy_1200x1200.jpg?v=1673256640',127:'LW127-Black.Blue.BlackMeshcopy_1200x1200.jpg?v=1673256679',
128:'LW128-RoseGold.Green.Beigecopy_1200x1200.jpg?v=1673256718',130:'LW130-RoseGold.Green.Meshcopy_1200x1200.jpg?v=1673256928'}
img={k:B+v for k,v in img.items()}
extra={7:'https://www.zubushiro.com/wp-content/uploads/2019/03/Lagom-Watches1.jpg',
8:'https://ima-present.com/wp-content/uploads/2019/06/15b536825d4d4777469387783439b682.jpg',
10:'https://www.orologichepassione.com/1227-default_md/borja-lw010.jpg',12:'https://www.orologichepassione.com/1242-default_md/borja-lw012.jpg',
14:'https://www.orologichepassione.com/1247-default_md/borja-lw014.jpg',17:'https://www.orologichepassione.com/1301-product_main_2x/borja-lw017.jpg',
27:'https://ima-present.com/wp-content/uploads/2019/07/8faa3e60fc3d11dc6b4a19f2b6b7ca98.jpg'}
img.update(extra)
titles={}
for l in open('/home/claude/trabalho/lagom_lista.txt'):
    t=l.split('|')[0]; n=int(re.match(r'LW(\d+)',t).group(1)); titles[n]=re.sub(r'^LW\d+( Petite)?-','',t)
titles[7]='Black.Gold.Brown';titles[8]='Gold.Black.Navy';titles[27]='Black.DarkBlue.Brown';titles[10]=titles[12]=titles[14]='x.x.x';titles[17]='Black.Black.x'
SOLD={9,15,16,37,38,39,48,50,51,54,58,59,60,61,62,65,66,67,68,69,70,71,76,77,81,85,86,87,88,93,94,95,96,97,98,110}
tr={'Black':'preta','Silver':'prateada','Gold':'dourada','RoseGold':'ouro rosé','Navy':'azul-marinho','Grey':'cinza','DarkGrey':'cinza-escura','Brown':'marrom','Beige':'bege',
'Offwhite':'off-white','Mint':'menta','PaleBlue':'azul-claro','Linio':'linho (Linio)','Camel':'caramelo','Pink':'rosa','LightPink':'rosa-claro','Salmon':'salmão',
'Green':'verde','Blue':'azul','Blue Gradient':'azul degradê','MahoganyRed':'vermelho-mogno','DarkBlue':'azul-escuro','Brown/Green':'marrom e verde','White/Red':'branco e vermelho',
'White/Black':'branco e preto','Beige/Turquoise':'bege e turquesa','GreyStitching':'cinza com costura','Grey Stitching':'cinza com costura','BrownLizard':'marrom com textura de lagarto',
'Brown Lizzard':'marrom com textura de lagarto','NavyVegan':'azul-marinho vegana','Navy Vegan':'azul-marinho vegana (couro de maçã)',
'Mesh':'de malha de aço','GoldMesh':'de malha de aço dourada','RoseGoldMesh':'de malha de aço ouro rosé','SilverMesh':'de malha de aço prateada','BlackMesh':'de malha de aço preta','Black Mesh':'de malha de aço preta'}
def col(n):
    if n in range(29,48) or n in range(52,57): return 'Sjö'
    if n in range(72,93): return 'Petite'
    if n in range(58,72) or n in range(93,99): return 'Börja Swedish Midsummer – edição limitada'
    return 'Börja'
def ring(n):
    if n in range(36,48) or n in range(54,57): return 'Ocean (azul com ondas)'
    if n in range(79,93): return 'Linnaea Borealis'
    return 'tartaruga (tortoise)'
out=[]
for n in sorted(img):
    t=titles[n].replace('(GOLD)','')
    parts=t.split('.')
    case,dial,strap=parts[0],parts[1],'.'.join(parts[2:])
    c=col(n); cs=tr.get(case,case); dl={'preta':'preto','prateada':'prateado','dourada':'dourado','cinza-escura':'cinza-escuro'}.get(tr.get(dial,dial),tr.get(dial,dial)); st=strap
    stp=tr.get(st,st)
    pulseira=('pulseira '+stp) if 'malha' in stp else ('pulseira vegana azul-marinho' if 'vegana' in stp else 'pulseira de couro '+stp.replace('cinza-escura','cinza-escuro'))
    if c=='Petite':
        spec=f'Caixa de 28 mm (com o anel de acetato), 7,4 mm de espessura, quartzo suíço Ronda 762 (2 ponteiros), 5 ATM.'
    else:
        mov='Ronda 705' if n>=99 else 'Ronda 515'
        spec=f'Caixa de 40 mm (com o anel de acetato), 7,4 mm de espessura, quartzo suíço {mov}, 3 ponteiros e data, 5 ATM.'
    e=f'Caixa interna {cs} em aço 316L, anel de acetato italiano Mazzucchelli {ring(n)}, mostrador {dl}, {pulseira}. {spec}'
    if c=='Sjö': e='Coleção Sjö ("lago" em sueco). '+e
    if 99<=n<=120: e='Coleção outono/inverno 2020, caixa polida. '+e
    if n>=121: e='Linha de 2023 com mostradores azul e verde. '+e
    if c.startswith('Börja Swedish'): e='Edição limitada Swedish Midsummer (nº de peças não publicado). '+e
    if n in SOLD: e+=' Esgotado no site oficial.'
    if n in (10,12,14):
        e=f'Coleção Börja. Visto só na loja italiana Orologi che Passione (BÖRJA LW0{n}); cores não informadas na listagem. 40 mm, quartzo Ronda 515.'
    if n==17: e='Coleção Börja. Caixa interna preta (IP escovado) em aço 316L, anel de acetato Mazzucchelli tartaruga, mostrador preto, pulseira de couro italiano. 40 mm, 7,4 mm, quartzo suíço Ronda 515, 5 ATM. Visto na loja Orologi che Passione (não aparece no site oficial).'
    if n==7: e='Coleção Börja (a primeira, 2017). Mostrador preto com índices e ponteiros dourados, pulseira de couro marrom. 40 mm, 7,4 mm, 5 ATM. Visto só na resenha japonesa Zubushiro (2019); não aparece no site oficial.'
    if n==8: e='Coleção Börja. Caixa interna dourada, mostrador preto, pulseira azul-marinho. 40 mm. Visto só na resenha japonesa ima-present (2019); não aparece no site oficial.'
    if n==27: e='Coleção Börja. Mostrador azul-escuro com data, anel de acetato tartaruga, caixa interna preta em aço 316L, pulseira marrom. 40 mm, 7,4 mm, quartzo Ronda 515, 5 ATM; ¥21.150 na época. Visto só na resenha japonesa ima-present (2019); esgotado.'
    code=f'LW{n:03d}'
    out.append(f'{c}|{code}|{img[n]}|{e}')
open('/home/claude/trabalho/dados_Lagom.txt','w').write('\n'.join(out)+'\n')
print(len(out))
