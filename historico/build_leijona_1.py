# -*- coding: utf-8 -*-
import json,re
L='https://laatukoru.com/products/'
LC='https://laatukoru.com/cdn/shop/'
LF='https://laatukoru.fi/cdn/shop/'
KC='https://www.kulta-center.com/media/catalog/product/cache/6360e336b2a70951114dbd37294096ee/'
SH='https://cdn.shopify.com/s/files/1/0309/5291/5083/files/'
R={}  # ref -> dict(nome, img, e)
def add(ref,nome,img='',e='',pag=''):
    r=R.get(ref)
    if r is None:
        R[ref]={'nome':nome,'img':img,'e':e,'pag':pag}
    else:
        if img and not r['img']: r['img']=img
        if e and len(e)>len(r['e']): r['e']=e
        if pag and not r['pag']: r['pag']=pag
        if len(nome)>len(r['nome']) and not nome.startswith('Relógio'): r['nome']=nome
# ---- imagens/fichas abertas (laatukoru oembed/produto, kulta-center, watchesonline, karkkainen) ----
F=[
('5012-2632','Sport Tyrsky Blue',KC+'5/0/5012-2632.jpg','Caixa de 40 mm em aço, quartzo Miyota 2115-3H, safira, 200 m, mostrador azul, pulseira jubilee de aço.'),
('5012-2631','Sport Tyrsky Black',KC+'t/y/tyrsky_5012-2631_fullhd.jpg','Caixa de 40 mm em aço, quartzo 2115-3H, safira, 200 m, mostrador preto.'),
('5012-2633','Sport Tyrsky Green','','Caixa de 40 mm em aço, quartzo, safira, 200 m, mostrador verde.'),
('5012-2636','Sport Tyrsky Orange','','Caixa de 40 mm em aço, quartzo, safira, 200 m, mostrador laranja.'),
('5012-742','Relógio masculino de aço',KC+'5/0/5012-742.jpg','Aço, quartzo, mostrador azul.'),
('5010-2441','Luoto',LF+'products/Leijona_Luoto_5010_2441_rannekello.jpg?v=1669630598','Caixa de 40 mm em aço dourado, quartzo Miyota 2115, 50 m, mostrador preto.'),
('5012-1867','Relógio masculino',KC+'l/e/leijona_-rannekello_5012-1867.jpg','Aço, quartzo, mostrador prateado, pulseira cinza. Descontinuado.'),
('5020-2251','Relógio masculino',KC+'l/e/leijona_-rannekello_5020-2251.jpg','Aço, quartzo, mostrador preto. Descontinuado.'),
('5170-3837','Relógio feminino',KC+'5/1/5170-3837_webbikelpoinen_kuva_1_.jpg','Caixa de 30 mm em aço dourado, quartzo, 30 m, mostrador branco. Descontinuado.'),
('5020-2147','Relógio masculino',KC+'l/e/leijona_-rannekello_5020-2147.jpg','Aço, quartzo, mostrador branco. Descontinuado.'),
('5170-4017','Relógio feminino',KC+'l/e/leijona_naisten_rannekello_5170-4017.jpg','Aço, quartzo, pulseira dourada.'),
('5120-4671','Hoods Töölö Tuxedo Black',KC+'5/1/5120-4671.jpg','Caixa de 37,5 mm em aço cinza, quartzo, 50 m, mostrador preto, pulseira de couro preta.'),
('5120-4380','Kinos',KC+'5/1/5120-4380.jpg','Caixa de 28 mm em aço, quartzo, 50 m, mostrador prateado, pulseira de couro marrom.'),
('5020-2337','Malla',KC+'5/0/5020-2337.jpg','Caixa de 40 mm em aço, quartzo, 50 m, mostrador cinza, pulseira de couro preta.'),
('5170-4489','Kuura','','Caixa de 33 mm em aço dourado, quartzo, 50 m, mostrador branco.'),
('5012-2519','Blägä',KC+'5/0/5012-2519_webbikelpoinen_kuva.jpg','Caixa de 41 mm em aço, quartzo, 50 m, mostrador azul. Descontinuado.'),
('5223-917','Nautic Junior','','Caixa de 35 mm, quartzo, 100 m, mostrador cinza, pulseira de silicone preta.'),
('5120-4670','Hoods Töölö Afterwork',LF+'files/Leijona_Hoods_Toolo_5120_4670_rannekello.jpg?v=1743405595','Caixa de 37,5 a 38 mm em aço dourado, quartzo, 50 m, mostrador preto, pulseira de couro preta.'),
('5120-4331','Classic Utö',KC+'5/1/5120-4331.jpg','Caixa de 33 mm em aço, quartzo, 50 m, mostrador preto, pulseira de couro preta.'),
('5170-4019','Legends Myllykoski (Stretch)',KC+'5/1/5170-4019.jpg','Caixa de 34 mm em aço dourado, quartzo, 30 m, mostrador azul, pulseira elástica dourada.'),
('5012-2584','Hoods Olari',KC+'5/0/5012-2584.jpg','Caixa de 40 mm em aço, quartzo, mostrador vermelho-escuro, pulseira de malha de aço.'),
('5012-2361','Saaristomeri',KC+'5/0/5012-2361.jpg','Caixa de 38 mm em aço, quartzo, 50 m, mostrador preto.'),
('5170-1997','Relógio feminino folheado a ouro','https://img.karkkainen.com/images/e_trim:4/c_pad%2Cf_auto%2Ch_320%2Cq_auto%2Cw_260/v1/tuotekuvat/6419265118254/leijona-5170-1997-n-rannekello.jpg','Feminino, folheado a ouro (kultadublee).'),
('5012-2652','Sport Harju Midnight Blue',SH+'Leijona_Sport_Harju_Midnight_Blue_5012_2652_rannekello.jpg?v=1770234008','Cronógrafo de 42 mm em aço, quartzo Miyota 0S20, taquímetro, data, 50 m, mostrador azul.'),
('5012-2651','Sport Harju Blacktop',SH+'Leijona_Sport_Harju_Blacktop_5012_2651_rannekello.jpg?v=1770227834','Cronógrafo de 42 mm em aço, quartzo Miyota 0S20, taquímetro, data, 50 m, mostrador preto.'),
('5012-2657','Sport Harju Silverline',SH+'Leijona_Sport_Harju_Silverline_5012_2657_rannekello.jpg?v=1770273221','Cronógrafo de 42 mm em aço, quartzo Miyota 0S20, taquímetro, data, 50 m, mostrador prateado.'),
('5012-2658','Sport Harju Gravel Gray',SH+'Leijona_Sport_Harju_Gravel_Gray_5012_2658_rannekello_2.jpg?v=1770278703','Cronógrafo de 42 mm em aço, quartzo Miyota 0S20, taquímetro, data, 50 m, mostrador cinza.'),
('5172-4733','Jewellery Sointu Glam Green',SH+'Leijona_Jewellery_Sointu_5172_4733_rannekello.jpg?v=1770224555','Caixa de 22 mm em aço, quartzo Miyota 2025, 30 m, mostrador verde.'),
('5172-4734','Jewellery Sointu Razzle Red',SH+'Leijona_Jewellery_Sointu_Razzle_Red_5172_4734_rannekello.jpg?v=1770225277','Caixa de 22 mm em aço, quartzo Miyota 2025, 30 m, mostrador vermelho.'),
('5172-4347','Classic',SH+'Leijona_Classic_5172_4347_rannekello.jpg?v=1770297461','Caixa de 24 mm em aço, quartzo, 30 m, mostrador prateado.'),
('5172-4748','Colorful Säihke',SH+'Leijona_Colorful_Saihke_5172_4748_rannekello.jpg?v=1770198462','Caixa quadrada de 22 mm em aço, pulseira de malha, quartzo, 30 m.'),
('5172-4744','Colorful Säihke',SH+'Leijona_Colorful_Saihke_5172_4744_rannekello.jpg?v=1770196028','Caixa quadrada de 22 mm em aço, mostrador rosa, pulseira de malha, quartzo, 30 m.'),
('5531-43','Relógio de bolso folheado a ouro e gravado',SH+'Leijona_Pocket_Watch_keltakullattu_ja_kuvioitu_5531_43_taskukello.jpg?v=1770367653','Relógio de bolso (não é de pulso). Caixa de 50 mm em aço folheado a ouro amarelo, gravada, mostrador branco, pequeno segundos.'),
('5013-677','Stretch 34 Two Tone White',LF+'files/Leijona_Stretch_34_Two_Tone_White_501_677_rannekello.jpg?v=1742721700','Caixa de 34 mm bicolor, pulseira elástica, quartzo, 50 m, mostrador branco.'),
('5020-2487','Swiss',LF+'files/Leijona_Swiss_5020_2487_rannekello.jpg?v=1743094735','Caixa de 39 mm em aço, quartzo suíço ETA F06.411, data, 100 m, mostrador branco, pulseira de couro preta.'),
('5020-2580','Hoods Olari Green',LF+'files/Leijona_Hoods_Olari_5020_2580_rannekello.jpg?v=1743096109','Caixa de 41 mm em aço, quartzo, data, 50 m, mostrador verde, pulseira de couro preta.'),
('5170-4446','Jewelry',LF+'products/Leijona_Jewelry_5170_4446_rannekello.jpg?v=1669716013','Caixa de 28 mm, pulseira folheada a ouro, mostrador de madrepérola, data, quartzo, 50 m.'),
('5120-4467','Pohjankangas',LF+'files/Leijona_Pohjankangas_5120_4467_rannekello.jpg?v=1743323029','Caixa retangular de 26 x 32,5 mm rosé, quartzo, 30 m, mostrador branco, pulseira de couro marrom.'),
('5120-4537','Relógio quadrado',LF+'products/Leijona_5120_4537_rannekello.jpg?v=1669810969','Caixa quadrada de 27 mm dourada, data, quartzo, 30 m, mostrador branco, couro preto.'),
('5323-784','Infantil (menina) com cavalo',LF+'products/5323-784.jpg?v=1581616692','Caixa de 22 mm em aço, mostrador branco com cavalo, pulseira de borracha rosa, quartzo, 50 m.'),
('5020-2127','Relógio masculino dourado',LF+'products/Leijona_5020_2127_rannekello.jpg?v=1670241248','Caixa de 38 mm em aço dourado, data, quartzo, 30 m, mostrador branco, couro marrom.'),
('5120-4611','Routa',LC+'files/Leijona_Routa_5120_4611_rannekello.jpg?v=1743325361','Caixa de 32 mm em aço dourado, mostrador de madrepérola escura, quartzo, 50 m, couro marrom-escuro.'),
('5012-2561','Classic Automatic Kataja',LC+'files/Leijona_Kataja_5012_2561_rannekello.jpg?v=1742570293','Caixa de 39 mm em aço, automático (42 h), 100 m, mostrador preto, pulseira de aço.'),
('5012-1861','Oulanka',LC+'products/Leijona_Oulanka_5012_1861_rannekello.jpg?v=1670580775','Caixa de 41 mm em aço, dia e data, quartzo, 50 m, mostrador preto.'),
('5012-1862','Oulanka',LC+'products/Leijona_Oulanka_5012_1862_rannekello.jpg?v=1669924209','Caixa de 41 mm em aço, dia e data, quartzo, 50 m, mostrador azul.'),
('5012-677','Legends Stretch',LC+'products/Leijona_Legends_Strech_5012_677_rannekello.jpg?v=1669804368','Caixa de 34 mm em aço, pulseira elástica, safira, quartzo, 50 m, mostrador branco.'),
('5012-2622','Hoods Pispala Steel & Blue',LC+'files/Leijona_Hoods_Pispala_Steel___Blue_5012_2622_rannekello.jpg?v=1742574573','Caixa de 41 mm em aço, mostrador azul texturizado, data, quartzo, 50 m.'),
('5012-1857','Kurjenrahka',LC+'products/Leijona_Kurjenrahka_5012_1857_rannekello.jpg?v=1669645568','Caixa de 37,5 mm em aço, safira, quartzo Miyota 2115-3H, 100 m, mostrador branco.'),
('5012-1657','Sport',LC+'products/Leijona_Sport_5012_1657_rannekello.jpg?v=1669751163','Caixa de 40 mm em aço, mostrador branco texturizado, data, quartzo, 100 m.'),
('5120-4492','Red & Blue',LC+'files/Leijona_Red___Blue_5120_4492_rannekello.jpg?v=1743323903','Caixa de 30 x 42 mm em aço, mostrador azul elétrico, quartzo, 50 m, couro azul-marinho.'),
('5120-4580','Hoods Eira',LC+'products/Leijona_Hoods_Eira_5120_4580_rannekello.jpg?v=1670673071','Caixa de 26 mm dourada, mostrador perolado, quartzo, 50 m, couro marrom-claro.'),
('5170-3406','Relógio feminino folheado a ouro',LC+'products/5170-3406.jpg?v=1581615598','Caixa de 39 mm, pulseira flexível folheada a ouro, data, quartzo, 50 m, mostrador branco.'),
('5172-4081','Hoods Malmi',LC+'products/Leijona_Hoods_Malmi_5172_4081_rannekello.jpg?v=1669726917','Caixa de 32 mm em aço, quartzo, 30 m, mostrador preto.'),
('5010-2306','Hoods Töölö (City centre)',LC+'products/Leijona_Hoods_Toolo_5010_2306_rannekello.jpg?v=1669893866','Caixa de 41 mm em aço dourado, quartzo, 50 m, mostrador branco.'),
('5172-4697','Hoods Eira Solar 26 Steel & White',LC+'files/Leijona_Hoods_Eira_Steel___White_5172_4697_rannekello.jpg?v=1718955200','Caixa de 26 mm em aço, solar Epson AS01, 50 m, mostrador branco.'),
('5020-2647','Sport Kajo',LC+'files/Leijona_Sport_Kajo_5020_2647_rannekello.jpg?v=1770222428','Caixa de 39 mm em aço, quartzo Miyota 2035, 100 m, mostrador branco.'),
('5188-88-471-7A','Ruokolahti',LC+'files/Leijona_Ruokolahti_5188_88_471_7A_rannekello.jpg?v=1754580084','Caixa de 28 mm em titânio, quartzo GL32, 50 m, mostrador branco, pulseira de titânio.'),
('5088-1670','Legends Lapinlahti',LC+'products/Leijona_Legends_Lapinlahti_5088_1670_rannekello.jpg?v=1669707319','Caixa de 38 mm em titânio, quartzo, 50 m, mostrador branco, couro preto.'),
('5120-970','Legends Toivakka',LC+'products/Leijona_Legends_Toivakka_5120_970_rannekello.jpg?v=1669492553','Caixa de 26 mm em aço, quartzo, 30 m, mostrador branco, couro preto.'),
('5012-2597','74 Solar Base White',LC+'files/Leijona_74_Solar_Base_White_5012_2597_rannekello.jpg?v=1718959168','Solar Epson AS32, 50 m, mostrador branco, aço.'),
('5120-4667','Paletti',LC+'products/Leijona_Paletti_5120_4667_rannekello.jpg?v=1670489948','Caixa de 32 mm rosé, quartzo, 50 m, mostrador prateado, couro verde.'),
('5120-1567','Relógio feminino retangular',LC+'products/le16-5120-1567.jpg?v=1581612960','Caixa de 20 x 25 mm folheada a ouro, quartzo, 30 m, mostrador branco, couro preto.'),
('5323-889','Infantil com unicórnio (lilás)',LF+'products/Leijona_5323_889_lasten_rannekello.jpg?v=1669629944','Caixa de 28 mm em aço, quartzo, 50 m, mostrador branco e lilás, pulseira de unicórnio.'),
('5020-2362','Sport Luosto',LC+'products/Leijona_Sport_Luosto_5020_2362_rannekello.jpg?v=1670592695','Caixa de 46 mm em aço, quartzo, 100 m, mostrador azul, couro azul.'),
('5323-651','Kids',LC+'files/Leijona_Kids_5323_651_rannekello.jpg?v=1770318834','Caixa de 23 mm em aço, quartzo, 50 m, mostrador dourado, pulseira branca.'),
('5323-911','Waffle Blue (infantil)',LC+'products/Leijona_Waffle_Blue_5323_911_lasten_rannekello.jpg?v=1670919348','Caixa de 29,5 mm em aço, quartzo, 50 m, mostrador azul xadrez.'),
('5323-934','Infantil rosé',LC+'products/Leijona_5323_934_lasten_rannekello.jpg?v=1669491258','Caixa de 27 mm em aço rosé, quartzo, 50 m, mostrador branco, pulseira rosa.'),
('5323-884','Infantil com unicórnio (rosa)',LF+'products/Leijona_5323_884_lasten_rannekello.jpg?v=1669729948','Caixa de 28 mm em aço, quartzo, 50 m, mostrador branco e rosa.'),
('5323-899','Infantil (menina) laranja',LC+'products/Leijona_5323_899_tyttojen_rannekello.jpg?v=1669882785','Caixa de 27 mm em aço, quartzo 2035, 50 m, mostrador branco com índices laranja.'),
('5323-864','Cotton Candy Pink (infantil)',LF+'products/Leijona_Cotton_Candy_Pink_5323_864_lasten_rannekello.jpg?v=1669622884','Caixa de 27 mm em aço, quartzo 2035, 50 m, pulseira rosa estampada.'),
('5323-894','Infantil (menina) vermelho','','Caixa de 27 mm em aço, quartzo 2035, 50 m, mostrador branco com índices vermelhos.','leijona-5323-894-tyttojen-rannekello'),
('5223-891','Camo (infantil)','','Caixa de 33 mm, quartzo, 100 m, mostrador preto, pulseira de tecido camuflada.','leijona-camo-5223-891-lasten-rannekello'),
('5223-782','Infantil (menino) futebol',LC+'products/5223-782.jpg?v=1581616647','Caixa de 34 mm em aço, quartzo, 30 m, mostrador azul, pulseira com motivo de futebol.'),
('5223-870','Infantil (menino) azul e branco','','Caixa de 31 mm em aço, 100 m, mostrador branco, pulseira de silicone azul e branca.','leijona-5223-870-poikien-rannekello'),
('5323-794','Infantil (menina) com corações','','Caixa de 28 mm, quartzo, 50 m, mostrador branco com corações rosa.','leijona-5323-794-tyttojen-rannekello'),
('5120-4579','Classic',LC+'products/Leijona_Classic_5120_4579_rannekello.jpg?v=1669710565','Caixa de 34 mm em aço, quartzo, 50 m, mostrador de madrepérola, couro.'),
('5170-4507','Classic Soisalo',LC+'files/Leijona_Classic_Soisalo_5170_4507_rannekello.jpg?v=1743428529','Caixa de 27 mm em aço dourado, quartzo, 100 m, mostrador branco.'),
('5012-2217','Classic Hossa',LC+'products/Leijona_Classic_Hossa_5012_2217_rannekello.jpg?v=1670421257','Caixa de 41 mm em aço, pulseira de malha, quartzo, 50 m, mostrador prateado.'),
('5012-2218','Classic Hossa',LC+'products/Leijona_Classic_Hossa_5012_2218_rannekello.jpg?v=1669794230','Caixa de 41 mm em aço, pulseira de malha, quartzo, 50 m, mostrador cinza-escuro.'),
('5020-2469','Koivusuo',LC+'files/Leijona_Koivusuo_5020_2469_rannekello.jpg?v=1743092000','Caixa de 40 mm em aço, quartzo, 50 m, mostrador preto, couro.'),
('5120-977','Legends Toivakka',LC+'products/Leijona_Legends_Toivakka_5120_977_rannekello.jpg?v=1669812443','Caixa de 26 mm em aço, quartzo, 30 m, couro preto.'),
('5120-976','Legends (feminino folheado a ouro)','','Caixa de 26 mm folheada a ouro, quartzo, 30 m, mostrador champanhe, couro preto.','leijona-naisten-rannekello'),
('5010-677','Relógio masculino folheado a ouro (Legends Stretch)',LC+'products/le13-5010-677.jpg?v=1581615318','Caixa de 34 mm, pulseira elástica, quartzo, 50 m, mostrador branco.'),
('5010-2518','Blägä',LC+'products/Leijona_Blaga_5010_2518_rannekello.jpg?v=1669894205','Caixa de 41 mm em aço dourado, quartzo, 50 m, mostrador branco.'),
('5170-4506','Kuura',LC+'files/Leijona_Kuura_5170_4506_rannekello.jpg?v=1743428118','Caixa de 30 mm em aço dourado, quartzo, 50 m, mostrador prateado.'),
('5020-2483','Swiss',LC+'files/Leijona_Swiss_5020_2483_rannekello.jpg?v=1743093566','Caixa de 39 mm em aço, quartzo suíço, 100 m, mostrador verde, couro marrom.'),
('5170-4027','Relógio feminino folheado a ouro',LC+'products/Leijona_5170_4027_rannekello.jpg?v=1670674604','Caixa de 23 mm, pulseira elástica folheada a ouro, quartzo, 30 m, mostrador branco.'),
('5120-4665','Paletti',LC+'products/Leijona_Paletti_5120_4665_rannekello.jpg?v=1670674222','Caixa de 32 mm folheada a ouro, quartzo, 50 m, mostrador verde-menta, couro.'),
('5020-2291','Relógio masculino',LC+'products/Leijona_5020_2291_rannekello.jpg?v=1670590433','Caixa de 37 mm em aço, quartzo, 50 m, mostrador preto, couro.'),
('5020-1917','Pielavesi',LC+'products/Leijona_Pielavesi_5020_1917_rannekello.jpg?v=1669660575','Caixa de 39 mm em aço, quartzo, 50 m, mostrador branco, couro preto.'),
('5012-2363','Saaristomeri','','Quartzo, 50 m, mostrador verde, pulseira de aço.','leijona-saaristomeri-5012-2363-rannekello'),
('5170-4331','Utö',LF+'files/Leijona_Uto_5170_4331_rannekello.jpg?v=1743411495','Caixa de 33 mm em aço, quartzo, 50 m, mostrador de madrepérola escura.'),
('5120-4571','Relógio feminino',LC+'products/Leijona_5120_4571_rannekello.jpg?v=1670489689','Caixa de 34 mm em aço, quartzo, 50 m, mostrador de madrepérola, couro preto.'),
('5172-4448','Relógio feminino',LC+'products/Leijona_5172_4448_rannekello.jpg?v=1669876352','Caixa de 28 mm em aço, quartzo, 50 m, mostrador de madrepérola.'),
('5010-2513','Blägä (rosé)','','Caixa de 41 mm em aço rosé, quartzo, 50 m, mostrador verde.','leijona-blaga-5010-2513-rannekello'),
('5120-4450','Jewelry Tola',LF+'files/Leijona_Jewelry_Tola_5120_4450_rannekello.jpg?v=1743174703','Caixa de 20 x 31 mm em aço, quartzo, 30 m, mostrador branco, couro branco.'),
('5172-4142','Vaskijärvi',LF+'files/Leijona_Vaskijarvi_5172_4142_rannekello.jpg?v=1743493534','Caixa de 30 mm em aço, quartzo, 30 m, mostrador azul-escuro.'),
('5170-4364','Kuura',LF+'files/Leijona_Kuura_5170_4364_rannekello.jpg?v=1743411954','Caixa de 27,7 mm em aço rosé, quartzo, 50 m, mostrador prateado.'),
('5020-1911','Pielavesi','','Caixa de 39 mm em aço, quartzo, 50 m, mostrador preto, couro preto.','leijona-pielavesi-5020-1911-rannekello'),
('5120-4460','Pohjankangas','','Caixa de 26 x 32,5 mm em aço, quartzo, 30 m, mostrador branco, couro branco.','leijona-pohjankangas-5120-4460-rannekello'),
('5088-1677','Lapinlahti (pulseira de titânio)','','Caixa de 38 mm em titânio, quartzo, 50 m, mostrador branco.','leijona-5088-1677-rannekello-titaaniranneke'),
('5120-4587','Hoods Eira',LC+'products/Leijona_Hoods_Eira_5120_4587_rannekello.jpg?v=1670673424','Caixa de 26 mm em aço, quartzo, 50 m, mostrador de madrepérola, couro rosa.'),
('5126-101','Relógio feminino de ouro 14K',LF+'products/5126-101.jpg?v=1581615640','Titânio com ouro 14K, pulseira de couro preta.'),
('5010-2557','Sport Järwi Snow White',LF+'products/Leijona_Sport_Jarwi_Snow_White_rannekello_5010-2557.jpg?v=1674501016','Caixa de 40 mm em aço dourado, automático Miyota 8215, 200 m, mostrador branco.'),
('5223-933','Junior Sport Diver',LC+'products/Leijona_Junior_Sport_Diver_5223_933_rannekello.jpg?v=1669728521','Caixa de 35,5 mm em aço, quartzo, 100 m, mostrador verde.'),
('5323-267','Infantil (menina)',LC+'products/le-5323-267.jpg?v=1581614795','Caixa de 23 mm em aço, quartzo, 50 m, mostrador branco, couro preto.'),
('5323-967','Infantil rosa e prata',LC+'products/Leijona_5323_967_lasten_rannekello.jpg?v=1670417666','Caixa de 28,5 mm em aço, quartzo, 50 m, mostrador branco e rosa.'),
('5323-264','Infantil (menina)',LC+'products/le-5323-264.jpg?v=1581614793','Caixa de 23 mm em aço, quartzo, 50 m, mostrador branco, couro vermelho.'),
('5323-1006','Kids Little Heart',LC+'files/Leijona_Kids_Little_Heart_5323_1006_rannekello.jpg?v=1770318168','Caixa de 22,5 mm em aço, quartzo, 50 m, mostrador branco, pulseira amarela.'),
('5223-272','Infantil (menino)',LF+'products/le-5223-272.jpg?v=1581614778','100 m, pulseira de poliuretano.'),
('5323-650','Infantil (menina) lilás',LF+'products/le-5323-650.jpg?v=1581614798','Caixa de 23 mm, quartzo, 30 m, mostrador lilás.'),
('5223-231','Infantil (menino)',LC+'products/le-5223-231.jpg?v=1581614767','Caixa de 27 mm em aço, quartzo, 30 m, mostrador preto, pulseira de tecido preta.'),
('5012-1911','Konnevesi',LC+'products/Leijona_Konnevesi_5012_1911_rannekello.jpg?v=1670581331','Caixa de 39 mm em aço, quartzo, 50 m, mostrador preto, pulseira de aço.'),
('5012-747','Relógio masculino de aço',LF+'products/le12-5012-747.jpg?v=1581614482','Caixa de 38 mm em aço, quartzo, 50 m, mostrador branco.'),
('5120-4228','Relógio feminino',LF+'products/Leijona_5120_4228_rannekello.jpg?v=1670595229','Caixa de 34 mm em aço, quartzo, 30 m, mostrador prateado, couro branco.'),
('5012-2487','Swiss',LC+'files/Leijona_Swiss_5012_2487_rannekello.jpg?v=1742543959','Caixa de 39 mm em aço, quartzo suíço ETA F06.411, 100 m, mostrador branco, pulseira de aço.'),
('5010-1916','Classic Vaskijärvi (masculino folheado a ouro)',LC+'products/5010-1916_b_leijona.jpg?v=1581618506','Folheado a ouro, 50 m, mostrador champanhe.'),
('5223-233','Junior Pilot','','Caixa de 27 mm, quartzo, 30 m, mostrador verde, pulseira de tecido preta. Saiu da linha do importador.','https://www.watchesonline.com/leijona-junior-pilot-5223-233'),
]
for t in F:
    ref,n,img,e=t[:4]; pag=t[4] if len(t)>4 else ''
    add(ref,n,img,e,pag)
# ---- listas laatukoru (páginas 1,5,6,7) e hintaopas: só título, ref, link ----
LST='''5223-931|Junior Sport Diver|leijona-junior-sport-diver-5223-931-rannekello
5223-933|Junior Sport Diver|leijona-junior-sport-diver-5223-933-rannekello
5012-2632|Sport Tyrsky Blue|leijona-sport-tyrsky-blue-5012-2632-rannekello
5026-102|Jalopeura (ouro 9 quilates)|leijona-jalopeura-rannekello-9-k-kulta-5026-102
5323-9317|Junior Nova Pöllö|leijona-junior-nova-pollo-rannekello-metalliseos-5323-9317
5323-9314|Junior Nova (dourado)|leijona-junior-nova-rannekello-kullanvarinen-metalliseos-5323-9314
5012-1411|Ylläs|leijona-yllas-5012-1411-miesten-rannekello
5323-937|Infantil (menina)|leijona-5323-937-tyttojen-rannekello
5012-2711|Sport Viima|leijona-sport-viima-5012-2711-rannekello
5010-2368|Saaristomeri|leijona-saaristomeri-5010-2368-rannekello
5170-4728|Kuiske|leijona-kuiske-5170-4728-rannekello
5012-2661|Vintage Saukko|leijona-vintage-saukko-5012-2661-rannekello
5088-621|Legends Kolari|leijona-legends-kolari-5088-621-rannekello
5171-4507|Classic Soisalo|leijona-classic-soisalo-5171-4507-rannekello
5120-4587|Hoods Eira|leijona-hoods-eira-5120-4587-rannekello
5323-9313|Junior Nova (mostrador verde)|leijona-junior-nova-rannekello-kullanvarinen-vihrea-taulu-5323-9313
5223-950|Junior Nova|leijona-junior-nova-lasten-rannekello-kullanvarinen-5223-950
5223-957|Junior Nova Jääkiekko (hóquei)|leijona-junior-nova-jaakiekko-rannekello-metalliseos-5223-957
5013-1412|Sport Ylläs (aço e azul)|leijona-sport-yllas-rannekello-teras-ja-sininen-5013-1412
5188-88-471-7A|Ruokolahti|leijona-ruokolahti-5188-88-471-7a-rannekello
5012-2562|Classic Automatic Kataja Berry Blue|leijona-kataja-5012-2562-rannekello
5088-742|Titanium & Blue|leijona-titanium-blue-5088-742-rannekello
5012-2361|Saaristomeri|leijona-saaristomeri-5012-2361-rannekello
5223-932|Junior Sport Diver|leijona-junior-sport-diver-5223-932-rannekello
5012-2362|Saaristomeri|leijona-saaristomeri-5012-2362-rannekello
5223-790|Kids Hat Trick|leijona-kids-hat-trick-5223-790-rannekello
5012-1911|Konnevesi|leijona-konnevesi-5012-1911-rannekello
5012-742|Relógio masculino de aço|leijona-5012-742-miesten-rannekello-teras
5172-4052|Classic Soisalo|leijona-classic-soisalo-5172-4052-rannekello
5172-4780|Classic Lumo|leijona-classic-lumo-5172-4780-rannekello
5323-9347|Kids Tiny Rocks (aço dourado)|leijona-kids-tiny-rocks-rannekello-kullanvarinen-teras-5323-9347
5010-1411|Sport Ylläs (aço dourado)|leijona-sport-yllas-rannekello-kullanvarinen-teras-5010-1411
5323-9307|Kids Tiny Rocks (aço)|leijona-kids-tiny-rocks-rannekello-teras-5323-9307
5172-4735|Sointu Golden Groove|leijona-sointu-golden-groove-rannekello-teras-5172-4735
5170-4019|Legends Stretch (Myllykoski)|leijona-legends-stretch-rannekello-kullanvarinen-teras-5170-4019
5223-234|Junior Pilot|leijona-junior-pilot-rannekello-metalliseos-5223-234
5120-4331|Classic Utö|leijona-uto-5120-4331-rannekello
5020-1911|Konnevesi|leijona-konnevesi-5020-1911-rannekello
5172-1997|Relógio feminino|leijona-5172-1997-naisten-rannekello
5172-4347|Classic|leijona-classic-5172-4347-rannekello
5012-2636|Sport Tyrsky Orange|leijona-sport-tyrsky-orange-5012-2636-rannekello
5120-1490|Legends Kiiminki|leijona-legends-kiiminki-5120-1490-rannekello
5010-2366|Saaristomeri|leijona-saaristomeri-5010-2366-rannekello
5120-4589|Hoods Eira|leijona-hoods-eira-5120-4589-rannekello
21.400.01.521|x|
5012-747|Relógio masculino de aço|leijona-5012-747-miesten-rannekello-teras
5172-4698|Hoods Eira Steel & Steel|leijona-hoods-eira-steel-steel-5172-4698-rannekello
5172-4137|Relógio feminino|leijona-5172-4137-rannekello
5012-2552-NA23HT|Sport Järwi Evergreen Pond Canvas|leijona-sport-jarwi-evergreen-pond-canvas-5012-2552-na23ht
5010-2487|Swiss (dourado)|leijona-swiss-5010-2487-rannekello
5010-1907|Pielavesi (dourado)|leijona-pielavesi-5010-1907-rannekello
5323-914|Kids White|leijona-kids-rannekello-teras-sininen-taulu-5323-914
5120-1407|Legends Halikko|leijona-legends-halikko-5120-1407-rannekello
5020-1917|Pielavesi|leijona-pielavesi-5020-1917-rannekello
5170-4691|Hoods Eira Solar 26 Rose Gold & Steel|leijona-hoods-eira-5170-4691-rannekello
5012-1917|Konnevesi|leijona-konnevesi-5012-1917-rannekello
5020-1912|Pielavesi|leijona-pielavesi-5020-1912-rannekello
5120-4248|Arlot|leijona-arlot-5120-4248-rannekello
5172-4471|Jewelry Geta|leijona-jewelry-geta-5172-4471-rannekello
5010-1916|Classic Vaskijärvi (aço dourado)|leijona-classic-vaskijarvi-rannekello-kullanvarinen-teras-5010-1916
5013-2627|Hoods Pispala Gold Tone & Silver|leijona-hoods-pispala-gold-tone-silver-5013-2627-rannekello
5020-2541|Kolovesi|leijona-kolovesi-5020-2541-rannekello
5010-2588|Hoods Olari Silver|leijona-hoods-olari-5010-2588-rannekello
5172-4228|Relógio feminino|leijona-5172-4228-rannekello
5120-1497|Legends Kiiminki|leijona-legends-kiiminki-5120-1497-rannekello
5010-2447|Luoto|leijona-luoto-5010-2447-rannekello
5180-86-471-7A|Ruokolahti|leijona-ruokolahti-5180-86-471-7a-rannekello
5170-4458|Jewelry Tola|leijona-jewelry-tola-5170-4458-rannekello
5180-01-471-7A|Ruokolahti|leijona-ruokolahti-5180-01-471-7a-rannekello
5120-1487|Legends Kiiminki|leijona-legends-kiiminki-5120-1487-rannekello
5020-1907|Pielavesi|leijona-pielavesi-5020-1907-rannekello
5170-4017|Relógio feminino|leijona-5170-4017-rannekello
5172-4592|Classic Swiss (azul)|leijona-classic-swiss-rannekello-teras-sininen-5172-4592
5170-4758|Vintage Lähde|leijona-vintage-lahde-5170-4758-rannekello
5020-2644|Sport Kajo|leijona-sport-kajo-5020-2644-rannekello
5120-4651|Ruska|leijona-ruska-5120-4651-rannekello
5170-1997|Relógio feminino folheado a ouro|leijona-5170-1997-naisten-kultadublee-rannekello
5010-677|Legends Stretch (aço dourado)|leijona-legends-stretch-rannekello-teras-kullanvarinen-5010-677
5120-4450|Jewelry Tola|leijona-jewelry-tola-5120-4450-rannekello
5020-2642|Sport Kajo|leijona-sport-kajo-5020-2642-rannekello
5020-1900|Pielavesi|leijona-pielavesi-5020-1900-rannekello
5172-4601|Classic Swiss|leijona-classic-swiss-rannekello-teras-5172-4601
5020-678|Relógio masculino com pulseira de couro|leijona-5020-678-miesten-rannekello-nahkaranneke
5172-4402|Finnö (azul)|leijona-finno-rannekello-teras-sininen-5172-4402
5323-978|Junior Sport Army|leijona-junior-sport-army-lasten-rannekello-teras-5323-978
5400-05|Relógio de enfermeira (de lapela)|leijona-5400-05-sairaanhoitajakello
5172-4757|Vintage Lähde|leijona-vintage-lahde-5172-4757-rannekello
5172-4705|Colorful Hehku Peach|leijona-colorful-hehku-peach-5172-4705-rannekello
5172-4608|Classic Swiss|leijona-classic-swiss-rannekello-teras-5172-4608
5323-913|Kids Yellow (laranja)|leijona-kids-yellow-lasten-rannekello-teras-oranssi-5323-913
5120-2187|Laitasaari|leijona-laitasaari-5120-2187-rannekello
5223-317|Infantil (menino)|leijona-5223-317-poikien-rannekello
5120-4672|Hoods Töölö|leijona-hoods-toolo-5120-4672-rannekello
5012-2592|74 Solar Midnight Blue|leijona-74-solar-midnight-blue-5012-2592-rannekello
5120-4661|Paletti|leijona-paletti-5120-4661-rannekello
5223-792|Kids Hat Trick|leijona-kids-hat-trick-5223-792-rannekello
5012-1417|Ylläs|leijona-yllas-5012-1417-miesten-rannekello
5323-994|Kids Soccer|leijona-kids-soccer-5323-994-rannekello
5030-2571|Hoods Skatta Steel Grit|leijona-hoods-skatta-steel-black-5030-2571-rannekello
5172-4582|Hoods Eira|leijona-hoods-eira-5172-4582-rannekello
5170-2757|Relógio feminino|leijona-5170-2757-rannekello
5323-9310|Junior Nova (dourado, pulseira cinza)|leijona-junior-nova-rannekello-kullattu-metalliseos-5323-9310
5012-2633|Sport Tyrsky Green|leijona-sport-tyrsky-green-5012-2633-rannekello
5172-3777|Legends Stretch|leijona-legends-strech-5172-3777-rannekello
5012-1912|Konnevesi|leijona-konnevesi-5012-1912-rannekello
5012-2441|Luoto|leijona-luoto-5012-2441-rannekello
5223-898|Army Winter Camo (infantil)|leijona-army-winter-camo-5223-898-lasten-rannekello
5323-896|Kids Yellow|leijona-kids-yellow-5323-896-rannekello
5170-4331|Utö|leijona-uto-5170-4331-rannekello
5170-4450|Jewelry Tola|leijona-jewelry-tola-5170-4450-rannekello
5010-2567|Classic Automatic Kataja|leijona-kataja-5010-2567-rannekello
5170-4507|Classic Soisalo|leijona-classic-soisalo-5170-4507-rannekello
5012-2652|Sport Harju Midnight Blue|leijona-sport-harju-midnight-blue-5012-2652-rannekello
5172-4697|Hoods Eira Solar 26|leijona-hoods-eira-steel-white-5172-4697-rannekello'''
for l in LST.splitlines():
    ref,n,slug=l.split('|')
    if n=='x': continue
    add(ref,n,'','',slug)
# hintaopas (só os que não apareceram acima): ref|nome|p
HO='''5012-2511|Relógio masculino|5728913
5012-2512|Relógio masculino|5728914
5013-2442|Relógio masculino|5471963
5012-2442|Relógio masculino|5471961
5172-4547|Relógio feminino|5294297
5012-2551|Sport Järwi Wetsuit Black|11122834
5171-4580|Hoods Eira|11122852
5012-2552|Sport Järwi Marine Blue|11967336
5171-2757|Classic Pilpasuo|13807154
5172-4704|Colorful Hehku Coral & Steel|14438976
5170-4727|Kuiske|14650652
5010-2593|74 Solar KDBL Green|14837788
5183-88-471-7A|Ruokolahti|14837807
5188-01-471-7A|Ruokolahti|14837790
5172-4785|Classic Lumo|16658761
5120-4769|Relógio feminino|24014968
5404-05|Relógio de enfermeira (de lapela)|5293847
5172-3406|Relógio feminino|5293870
5012-1852|Kurjenrahka|5293886
5323-872|Infantil|5293946
5223-741|Infantil|5294008
5020-677|Relógio masculino|5294017
5020-671|Relógio masculino|5294019
5010-1911|Konnevesi (dourado)|5294070
5172-4371|Relógio feminino|5294222
5323-999|Infantil|5371009
5120-4010|Relógio feminino|5434079
5088-741|Titanium|5434112
5012-2167|Relógio masculino|5434170
5020-2681|Hoods Olari Multifunction|13807167
5020-2601|Sport Ohra Solar Chrono|13660156
5030-2570|Hoods Skatta Pitch Black|13807160
5020-2610|Sport Ohra Gold Tone & Black|14438954
5020-2611|Sport Ohra Steel & Brown|14438960
5010-2557|Sport Järwi Snow White|11967335'''
for l in HO.splitlines():
    ref,n,p=l.split('|')
    add(ref,n,'','', 'https://hintaopas.fi/product.php?p='+p)
# hintaseuranta (só título)
HS='''5172-4212|Relógio feminino|https://hintaseuranta.fi/korut-rannekellot-lompakot-ja-aurinkolasit/leijona-5172-4212-rannekello/14956174
5171-4449|Relógio feminino|https://hintaseuranta.fi/korut-rannekellot-lompakot-ja-aurinkolasit/leijona-5171-4449-rannekello/14956034
5172-4327|Relógio feminino|https://hintaseuranta.fi/korut-rannekellot-lompakot-ja-aurinkolasit/leijona-5172-4327-rannekello/14955759
5170-4542|Relógio feminino|https://hintaseuranta.fi/korut-rannekellot-lompakot-ja-aurinkolasit/leijona-5170-4542-rannekello/14956044
5172-4542|Relógio feminino|https://hintaseuranta.fi/korut-rannekellot-lompakot-ja-aurinkolasit/leijona-5172-4542/7827360
5172-4743|Relógio feminino|https://hintaseuranta.fi/korut-rannekellot-lompakot-ja-aurinkolasit/leijona-5172-4743-rannekello/16113166
5172-4261|Redamo|https://hintaseuranta.fi/korut-rannekellot-lompakot-ja-aurinkolasit/leijona-redamo-5172-4261-rannekello/14955947
5120-4011|Relógio feminino|https://hintaseuranta.fi/korut-rannekellot-lompakot-ja-aurinkolasit/leijona-rannekello-5120-4011/11851632
5323-883|Infantil|https://hintaseuranta.fi/korut-rannekellot-lompakot-ja-aurinkolasit/leijona-lasten-rannekello-5323-883/12118113
5010-741|Relógio masculino|https://hintaseuranta.fi/korut-rannekellot-lompakot-ja-aurinkolasit/leijona-5010-741-miesten-rannekello/13963358'''
for l in HS.splitlines():
    ref,n,p=l.split('|'); add(ref,n,'','',p)
json.dump(R,open('/home/claude/trabalho/leijona_R.json','w'),ensure_ascii=False,indent=0)
print(len(R))
