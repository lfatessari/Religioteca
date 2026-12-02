# entradas: (nome, ref, img, carac)
H='https://img07.shop-pro.jp/PA01402/513/product/'
def h(pid): return H+f'{pid}.png'
def hp(pid): return f'https://hrd-web.com/?pid={pid}'
R=[]
def add(n,ref,img,e): R.append((n,ref,img,e))
# Seven Windows (Harada gid=2744925)
sw=[('Seven Windows - mostrador preto, pulseira de aço','VM15-M01NBK-SSB',171307651,'aço; 726.000 ienes'),
('Seven Windows - mostrador azul, pulseira de aço','VM15-M01NBL-SSB',171307743,None),
('Seven Windows - mostrador branco, pulseira de aço','VM15-M01NWH-SSB',171307757,'aço; 726.000 ienes'),
('Seven Windows - mostrador cinza, pulseira de aço','VM15-M01NGY-SSB',171307787,'aço; 726.000 ienes'),
('Seven Windows - mostrador azul-gelo, pulseira de aço','VM15-M01NIB-SSB',171307892,None),
('Seven Windows - mostrador preto, couro','VM15-LBKNBK-SSD',171307935,'couro; 583.000 ienes'),
('Seven Windows - mostrador azul, couro','VM15-LDNNBL-SSD',171308038,None),
('Seven Windows - mostrador branco, couro','VM15-LDBNWH-SSD',171308099,'couro; 583.000 ienes'),
('Seven Windows - mostrador cinza, couro','VM15-LDBNGY-SSD',171308260,'couro; 583.000 ienes'),
('Seven Windows - mostrador azul-gelo, couro','VM15-LDNNIB-SSD',171308324,'couro; 583.000 ienes'),
('Seven Windows - mostrador preto, borracha','VM15-RBKNBK-SSD',171308374,'borracha; 572.000 ienes'),
('Seven Windows - mostrador azul, borracha','VM15-RBKNBL-SSD',171311240,'borracha; 572.000 ienes'),
('Seven Windows - mostrador branco, borracha','VM15-RBKNWH-SSD',171311324,'borracha; 572.000 ienes'),
('Seven Windows - mostrador cinza, borracha','VM15-RBKNGY-SSD',171311368,'borracha; 572.000 ienes'),
('Seven Windows Yukihira - mostrador azul-gelo, pulseira de aço','VM15-M01YIB-SSB',185511512,None),
('Seven Windows Yukihira - mostrador azul, pulseira de aço','VM15-M01YBL-SSB',185512039,None),
('Seven Windows Yukihira - mostrador verde, pulseira de aço','VM15-M01YGR-SSB',185512198,None),
('Seven Windows Yukihira - mostrador cinza, pulseira de aço','VM15-M01YWH-SSB',185512475,None),
('Seven Windows Yukihira - mostrador azul-gelo, couro','VM15-LBKYIB-SSD',185512814,None),
('Seven Windows Yukihira - mostrador azul, couro','VM15-LDNYBL-SSD',185513013,None),
('Seven Windows Yukihira - mostrador verde, couro','VM15-LDBYGR-SSD',185513115,None),
('Seven Windows Yukihira - mostrador cinza, couro','VM15-LDBYWH-SSD',185513300,None),
('Seven Windows Yukihira - mostrador azul-gelo, borracha','VM15-RBKYIB-SSD',185520897,None),
('Seven Windows Yukihira - mostrador azul, borracha','VM15-RBKYBL-SSD',185520925,None),
('Seven Windows Yukihira - mostrador verde, borracha','VM15-RBKYGR-SSD',185520959,None),
('Seven Windows Yukihira - mostrador cinza, borracha','VM15-RBKYWH-SSD',185520974,None),
('Seven Windows Yusai - pulseira de aço','VM15-M01TTB-SSB',188517477,None),
('Seven Windows Yusai - couro preto','VM15-LBKTTB-SSD',188517579,None),
('Seven Windows Urushi Maki-e "Shiki" (Quatro Estações)','VM15-LBKMA1-SSD',190840130,'Mostrador de laca urushi maki-e; couro; 2.013.000 ienes'),
('Seven Windows Urushi Maki-e "Yamazakura"','VM15-LBKMA4-SSD',190840705,'Mostrador de laca urushi maki-e; couro; 2.013.000 ienes'),
('Seven Windows Yusai - couro taupe','VM15-LTPTTB-SSD',190841084,'Mostrador pintado à mão (Yusai); couro; 984.500 ienes'),
('Seven Windows 20º aniversário - pulseira de aço - edição limitada de 77 peças','VM15-M01GBK-SSB',188227444,None),
('Seven Windows 20º aniversário - couro - edição limitada de 77 peças','VM15-CWGGBK-SSD',188227475,None),
]
SWC='Caixa de aço 37,4 x 46,5 mm com sete cristais de safira, calibre automático KT7002 (base ETA 2892-A2), 50 m'
thumb_sw={171307651,171307757,171307787,171307935,171308099,171308260,171308324,171308374,171311240,171311324,171311368,190840130,190840705,190841084}
for n,ref,pid,e in sw:
    img = h(pid) if pid in thumb_sw else hp(pid)
    extra = '' if pid in thumb_sw else ' Foto: ver a página do produto na loja Harada (link).'
    add(n,ref,img,(SWC+'. '+(e+'.' if e else '')+extra).strip())
O='https://images.ocarat.com/'
add('Seven Windows - mostrador azul, couro','VM15-CDLNBL-SSD',O+'394490-home_default/watch-7-windows-15-cdlnbl-ssd-minase.jpg',SWC+'. Ref. 15-CDLNBL-SSD na Ocarat; 4.900 euros.')
add('Seven Windows - mostrador branco, couro marrom','VM15-CDBNWH-SSD','https://sincerewatch.com/brand/watches/minase/seven-windows/vm15-cdbnwh-ssd/',SWC+'. Visto só na ficha da Sincere (link da página).')
add('Seven Windows Urushi Maki-e "Komon" - Hakose','VM15-CBKMA2-SSD','https://cms.gphg.org/uploads/gphg2022_urushi_makie_komon_0011_3946b18e4a.jpg','Mostrador de laca urushi maki-e de Junichi Hakose; caixa de aço 38 x 47 x 13 mm; KT7002; finalista GPHG 2022; 14.862 francos suíços.')
add('Seven Windows Urushi Maki-e "Yoshino Sakura" - Hakose','','https://timeandtidewatches.com/wp-content/uploads/2023/02/Untitled-1-69-e1676335212826.jpg','Mostrador de laca urushi de Junichi Hakose (cerejeiras); aço ou ouro rosa 18k; sob encomenda; 13.850 francos suíços em aço.')
add('Seven Windows Mexico - edição limitada de 10 peças','VM15-CBKMA5-SSD','https://cms.gphg.org/uploads/gphg2025_Minase_Mexico_Limited_Edition_v3_001_63c7a231d3.jpg','Mostrador de urushi pintado à mão por Junichi Hakose; aço 316L 37 x 47 x 13 mm; 2024; 15.730 francos suíços.')
add('Seven Windows Steel 2.0','','https://www.fratellowatches.com/cdn-cgi/image/anim=false/wp-content/uploads/2025/06/Minase-7-Windows-Steel-2.0-2.jpg','Quatro mostradores novos martelados e laqueados (Yukihira em cobre eletroformado), 2025.')
add('Seven Windows - caixa em ouro rosa 18k','','https://timeandtidewatches.com/wp-content/uploads/2022/11/Untitled-2-3.jpg','Caixa de ouro 18k 38 x 47 x 13 mm, KT7002; 18.600 dólares com couro.')
add('Seven Windows (1ª série, 2018)','','https://monochrome-watches.com/wp-content/uploads/2021/03/Minase-7-windows-collection-2021-1-768x512.jpg','Lançado em 2018; coleção ampliada em 2021 com mostradores azul, cinza e preto; KT7002 (base ETA 2892-A2), 38 x 47 x 13 mm.')
# Divido VM14 (Harada)
DC='Caixa de aço 40,6 x 40,6 x 11 mm, calibre automático KT7002 (base ETA 2892)'
dv=[('Divido - mostrador cinza, borracha','VM14-RBKGBK-SSD',171313368,'572.000 ienes'),
('Divido - mostrador azul-marinho, borracha','VM14-RBKGBL-SSD',171313443,'572.000 ienes'),
('Divido - mostrador preto, borracha','VM14-RBKNBK-SSD',171313218,'572.000 ienes'),
('Divido - mostrador preto, pulseira de aço','VM14-M01NBK-SSB',171312196,'726.000 ienes'),
('Divido - mostrador verde, pulseira de aço','VM14-M01GGR-SSB',171311793,'726.000 ienes'),
('Divido - mostrador azul-gelo, borracha','VM14-RBKGIB-SSD',171313520,'572.000 ienes'),
('Divido - mostrador branco, pulseira de aço','VM14-M01NWH-SSB',171312572,'Mostrador branco Yukihira; 726.000 ienes'),
('Divido Yukihira - mostrador azul-gelo, pulseira de aço','VM14-M01GIB-SSB',171312768,'726.000 ienes'),
('Divido - mostrador azul-gelo, borracha branca','VM14-RWHGIB-SSD',171313880,'572.000 ienes'),
('Divido - mostrador azul-marinho, pulseira de aço','VM14-M01GBL-SSB',171312694,'726.000 ienes'),
('Divido - mostrador roxo, borracha','VM14-RBKNBL-SSD',171312997,'572.000 ienes'),
('Divido - mostrador verde, borracha','VM14-RBKGGR-SSD',171312849,'572.000 ienes'),
('Divido Shibo-Urushi "Scarlet Illusion" - borracha','VM14-RBKKA1-SSD',171136499,'Mostrador shibo-urushi de Junichi Hakose; 869.000 ienes'),
('Divido Shibo-Urushi "Scarlet Illusion" - pulseira de aço','VM14-M01KA1-SSB',171136608,'Mostrador shibo-urushi de Junichi Hakose; 1.023.000 ienes'),
('Divido Shibo-Urushi "Metallic Haze" - borracha','VM14-RBKKA2-SSD',171136702,'Mostrador shibo-urushi de Junichi Hakose; 869.000 ienes'),
]
for n,ref,pid,e in dv: add(n,ref,h(pid),DC+'. '+e+'.')
add('Divido - mostrador azul, pulseira de aço','VM14-M01NBL-SSB',O+'394499-home_default/divido-watch-14-m01nbl-ssb-minase.jpg',DC+'. 726.000 ienes; 6.250 euros na Ocarat.')
add('Divido Shibo-Urushi "Metallic Haze" - pulseira de aço','VM14-M01KA2-SSB',O+'404121-home_default/divido-shibo-urushi-metallic-haze-14-m01ka2-ssb-minase-watch.jpg',DC+'. Finalista GPHG 2022; 9.200 euros.')
add('Divido Shibo-Urushi "Golden Flux" - pulseira de aço','VM14-M01KA3-SSB',O+'404087-home_default/divido-shibo-urushi-golden-flux-watch-14-m01ka3-ssb-minase.jpg',DC+'. 9.200 euros.')
add('Divido Shibo-Urushi "Golden Flux" - borracha','VM14-RBKKA3-SSD',O+'404078-home_default/divido-shibo-urushi-golden-flux-watch-14-rbkka3-ssd-minase.jpg',DC+'. 7.850 euros.')
add('Divido Shibo-Urushi "A Sky Full of Shells" - borracha','VM14-RBKKA4-SSD',O+'394503-home_default/watch-divido-shibo-urushi-sky-of-shells-14-rbkka4-ssd-minase.jpg',DC+'. Mostrador de urushi com madrepérola; 7.850 euros.')
add('Divido Urushi Maki-e - pulseira de aço','VM14-M01UBL-SSB',O+'394501-home_default/divido-urushi-makie-watch-14-m01ubl-ssb-minase.jpg',DC+'. 8.700 euros.')
add('Divido - mostrador branco, borracha','VM14-RBKNWH-SSD','https://www.gressive.jp/brand/minase/hotitem',DC+'. Visto só na lista da Gressive (link da página); 572.000 ienes.')
add('Divido - mostrador branco Yukihira, pulseira de aço (modelo de loja)','VM14-M61NWH-SSB','https://www.gressive.jp/brand/minase/hotitem',DC+'. Visto só na lista da Gressive (link da página); 726.000 ienes.')
add('Divido Yukihira branco - edição limitada de 20 peças para o Japão','','https://www.gressive.jp/brand/minase/hotitem',DC+'. Visto só na lista da Gressive (loja Contévanou; link da página); 726.000 ienes.')
add('Divido 2.0 - mostrador azul-marinho, borracha (ref. Ocarat/TLE)','VM14-RBKGBL-SSD-2','',None)  # placeholder removido abaixo
R.pop()
add('Divido Yusai "Falling Stars and Mirage"','','https://mrstateless.com/wp-content/uploads/2025/11/Minase_YusaiDials_1100x667_4.jpg','Mostrador de madrepérola com pigmentos pintado à mão (Yusai); aço 40,5 x 48 x 11 mm; ETA 2892-A2; 2025; 7.800 dólares (couro) / 9.100 (aço).')
add('Divido Deep Blue Urushi Silver Maki-e','','https://monochrome-watches.com/minase-divido-with-deep-blue-urushi-silver-maki-e-dial-price/','Mostrador de urushi azul com maki-e prateado, 2020. Visto só no título do artigo da Monochrome (link da página).')
add('Divido dégradé','','https://watchesbysjx.com/2019/11/minase-divido-degrade-dial.html','Mostrador dégradé, 2019. Visto só no título do artigo do WatchesBySJX (link da página).')
# Divido VM04 (1ª geração)
D4='Divido de 1ª geração (2019): aço 40,5 mm, calibre KT7001/1 (base ETA 2824)'
add('Divido - mostrador azul, borracha','VM04-R01SD','https://majestixcollection.com/wp-content/uploads/2023/06/Minase-Divido-Stainless-Steel-Blue-Rubber-VM04-R01SD.jpg',D4+'.')
add('Divido - mostrador prateado, borracha','VM04-R02SD','https://cdn.watchbase.com/watch/lg/minase/divido/vm04-r02sd-94.jpg',D4+'.')
add('Divido - mostrador preto dégradé, borracha','VM04-R03KD','https://majestixcollection.com/wp-content/uploads/2023/06/Minase-Divido-Stainless-Steel-Black-Rubber-VM04-R03KD.jpg',D4+'.')
add('Divido - pulseira de aço','VM04-M01SB','https://www.gressive.jp/brand/minase/hotitem',D4+'. Visto só na lista da Gressive (link da página); 726.000 ienes.')
add('Divido Urushi - mostrador azul urushi e maki-e, borracha (1ª geração)','','https://thelimitededition.co.uk/wp-content/uploads/2021/03/MINASE-DIVIDO-VM04-URUSHI-600x600.jpg',D4+'. 3.850 libras na The Limited Edition (SKU "VM04 URUSHI").')
add('Divido Shibo-Urushi - borracha (1ª geração)','VM04-RBKKA4-SSD','https://www.gressive.jp/brand/minase/hotitem',D4+'. Visto só na lista da Gressive (link da página); 869.000 ienes.')
add('Fratello x Minase Divido - edição limitada de 10 peças','','https://www.fratellowatches.com/cdn-cgi/image/anim=false/wp-content/uploads/2021/03/Minase-x-Fratello.001.jpg','Aço 40,5 x 48,5 x 12 mm; mostrador azul royal laqueado; KT7001 (base SW200-1); 2021; 3.950 euros (borracha).')
# Horizon VM12 + Mid VM06 (Harada gid=2745641)
HC='Horizon 2.0: caixa de aço case-in-case 38 x 51 x 12 mm, calibre KT7002 (base ETA 2892)'
hz=[('Horizon - mostrador preto, pulseira de aço','VM12-M01NBK-SSB',171344098,'726.000'),('Horizon - mostrador cinza, pulseira de aço','VM12-M01NGY-SSB',171344189,'726.000'),('Horizon - mostrador azul, pulseira de aço','VM12-M01NBL-SSB',171344247,'726.000'),('Horizon - mostrador preto, couro','VM12-LBKNBK-SSD',171344304,'583.000'),('Horizon - mostrador cinza, couro','VM12-LDBNGY-SSD',171344479,'583.000'),('Horizon - mostrador azul, couro','VM12-LDNNBL-SSD',171344520,'583.000'),('Horizon - mostrador preto, borracha','VM12-RBKNBK-SSD',171344598,'572.000'),('Horizon - mostrador cinza, borracha','VM12-RBKNGY-SSD',171344629,'572.000'),('Horizon - mostrador azul, borracha','VM12-RBKNBL-SSD',171344666,'572.000')]
for n,ref,pid,p in hz: add(n,ref,h(pid),HC+'. '+p+' ienes.')
HM='Horizon Mid: caixa de aço 37 mm, calibre KT8001/1 (base ETA 2671)'
hm=[('Horizon Mid - mostrador azul-marinho, pulseira de aço','VM06-M01SB',171354747,'583.000'),('Horizon Mid - mostrador branco, pulseira de aço','VM06-M02SB',171354985,'583.000'),('Horizon Mid - mostrador branco, couro','VM06-L02SD-KCR',171355468,'462.000'),('Horizon Mid - mostrador rosa, borracha','VM06-R02PD',171361301,'429.000'),('Horizon Mid - mostrador rosa, borracha rosa e branca','VM06-R02PD-PKWT',171361364,'429.000'),('Horizon Mid - mostrador branco, borracha','VM06-R03SD',171361396,'429.000'),('Horizon Mid - mostrador azul-marinho, pulseira de aço, com diamantes','VM06-M01SBD',171361442,'1.111.000'),('Horizon Mid - mostrador branco, couro, com diamantes','VM06-L02SDD-KCR',171361548,'968.000'),('Horizon Mid - mostrador rosa, couro, com diamantes','VM06-L10PDD-KBK',171361586,'968.000'),('Horizon Mid - mostrador rosa, borracha preta','VM06-R02PD-RBK',186008232,'429.000'),('Horizon Mid - mostrador rosa, pulseira de aço (2026)','VM06-M20SB',192641193,'583.000'),('Horizon Mid - mostrador rosa, borracha (2026)','VM06-R20SD',192641217,'429.000')]
for n,ref,pid,p in hm: add(n,ref,h(pid),HM+'. '+p+' ienes.')
add('Horizon GEN Black DLC - edição limitada de 25 peças','','https://monochrome-watches.com/wp-content/uploads/2024/02/Minase-Horizon-GEN-DLC-2.jpg','Aço com DLC preto 38 x 51 x 12 mm; mostrador em PVD preto; ETA 2892A2; borracha; 2024; 4.700 francos suíços.')
add('Horizon (1ª geração)','VM02','https://thelimitededition.co.uk/wp-content/uploads/2021/07/Horizon-VM02-Review.jpg','Aço 38 x 51 x 12 mm; KT7001/1 (base ETA 2824); borracha ou pulseira de aço; série HiZ; 3.680 francos suíços (2020).')
# Five Windows Mid VM07 e Five Windows VM03 (Harada gid=2744935)
FM='Five Windows Mid: caixa 32 x 40,3 x 11,6 mm com cinco cristais de safira, calibre KT8001 (base ETA 2671)'
fm=[('Five Windows Mid - mostrador azul-marinho, pulseira de aço','VM07-M01SB',171346008,'605.000'),('Five Windows Mid - mostrador rosa, pulseira de aço','VM07-M02SB',171346072,'605.000'),('Five Windows Mid - mostrador cinza, pulseira de aço','VM07-M14SB',171346106,'605.000'),('Five Windows Mid - mostrador branco, couro','VM07-L02WD-KDB',171346175,'462.000'),('Five Windows Mid - mostrador azul-marinho, couro','VM07-L06SD-KBL',171346481,'462.000'),('Five Windows Mid - mostrador branco, couro creme','VM07-L12SD-KCR',171346662,'462.000'),('Five Windows Mid - mostrador cinza, couro','VM07-L14SD',171352602,'462.000'),('Five Windows Mid - mostrador branco, couro, com diamantes','VM07-L02WDD-KDB',171352864,'1.078.000'),('Five Windows Mid - mostrador azul, couro, com diamantes','VM07-L06SDD',171353098,'1.078.000'),('Five Windows Mid - mostrador branco, couro creme, com diamantes','VM07-L12SDD-KCR',171354200,'1.078.000'),('Five Windows Mid Urushi Maki-e - preto','VM07-LBKMA0-SSD',186053282,'1.892.000'),('Five Windows Mid Urushi Maki-e - vermelho','VM07-LBKMA6-SSD',186054947,'1.892.000'),('Five Windows Mid Urushi Maki-e - preto (2)','VM07-LBKMA7-SSD',186055749,'1.892.000'),('Five Windows Mid - mostrador azul, pulseira de aço (2026)','VM07-M20SB',192641030,'605.000'),('Five Windows Mid - mostrador azul, pulseira (2026)','VM07-L20SD',192641068,'462.000')]
for n,ref,pid,p in fm: add(n,ref,h(pid),FM+'. '+p+' ienes.')
for n,ref,pid,p in [('Five Windows Mid Yusai "Pluralist Garden" - pulseira de aço','VM07-M01TTG-SSB',188518248,'1.006.500'),('Five Windows Mid Yusai "Pluralist Garden" - couro preto','VM07-LBKTTG-SSD',188518458,'863.500'),('Five Windows Mid Yusai "Pluralist Garden" - couro marrom','VM07-LDBTTG-SSD',188518574,'863.500')]:
    add(n,ref,hp(pid),FM+'. Mostrador pintado à mão (Yusai), 2025; '+p+' ienes. Foto: ver a página do produto na loja Harada (link).')
add('Five Windows Mid - mostrador branco, couro marrom','VM07-C02WDD','https://sincerewatch.com/brand/watches/minase/five-windows/vm07-c02wdd/',FM+'. Visto só na ficha da Sincere (link da página).')
add('Five Windows Mid - mostrador prateado, couro','VM07-L02WD','https://shopimg.kitamura.jp/images/pd/86a/054/964/6dd/de4/6da/6e3/c2e/bcb/360/8dt/t2t/9r6/r/M.jpg',FM+'. Visto na Kitamura (usados).')
add('Five Windows Mid "Akita" - filigrana de prata','','https://monochrome-watches.com/wp-content/uploads/2020/02/Minase-Five-Windows-Akita-Silver-Filigree-3.jpg','Coleção Masterpiece: mostrador de filigrana de prata de Akita (Kasumi Takahashi); aço 32 x 40,3 x 11,6 mm; ETA 2671; 5.380 francos suíços (2020).')
F5='Five Windows: caixa 38 x 46,5 x 14 mm com cinco cristais de safira, calibre KT7001 (base ETA 2824)'
for n,ref,pid,p in [('Five Windows - mostrador cinza, pulseira de aço','VM03-M02SB',171344898,'594.000'),('Five Windows - mostrador cinza, couro de crocodilo','VM03-L01BD',171345157,'473.000')]:
    add(n,ref,h(pid),F5+'. Descontinuado (esgotado na Harada); '+p+' ienes.')
for n,ref,pid,p in [('Five Windows - pulseira de aço','VM03-M11SB',171345064,'594.000'),('Five Windows - couro','VM03-L09SD',171345116,'473.000'),('Five Windows - couro (L02)','VM03-L02SD',171345184,'473.000'),('Five Windows - couro (L11)','VM03-L11SD',171345229,'473.000'),('Five Windows - borracha','VM03-R09SD',171345293,'462.000'),('Five Windows - caixa em ouro rosa 18k, mostrador cinza e preto','VM03-K18PG',171345543,'preço sob consulta'),('Five Windows - caixa em ouro amarelo 18k, mostrador amarelo e preto','VM03-K18YG',171345641,'preço sob consulta'),('Five Windows - mostrador marrom, couro','VM03-L12BD',185988066,'473.000')]:
    add(n,ref,hp(pid),F5+'. Descontinuado (esgotado na Harada); '+(p+' ienes' if p[0].isdigit() else p)+'. Foto: ver a página do produto na loja Harada (link).')
add('Five Windows - mostrador azul, pulseira de aço','VM03-M03SB','https://shopimg.kitamura.jp/images/pd/8ef/7da/659/620/812/17a/d46/48e/0d5/d8d/5ay/mrn/rkm/y/L.jpg',F5+'. Descontinuado (esgotado na Harada, 594.000 ienes). Foto da Kitamura (usados), que escreve a ref. VM03-M03S.')
add('Five Windows - aço, mostrador branco','VM03-L04SD','https://www.watchprosite.com/watchprosite/home/251/raw/home_8306916.jpg',F5+'.')
add('Five Windows - caixa em paládio, mostrador azul','WM03-LPDS','https://www.europastar.com/local/cache-gd2/98/d1ec0174e1e66e8404fba2e63e9749.jpg','Caixa de paládio 38 x 51 x 12 mm; KT7001/1; 11.400 francos suíços. Ref. escrita "WM03-LPDS" na Europa Star.')
add('Five Windows 15 anos - edição limitada de 15 peças','VM03-L10KD-KBK','https://monochrome-watches.com/wp-content/uploads/2020/11/Minase-5-Windows-Limited-Edition-15-Years-6.jpg','Aço com PVD preto 38 x 51 x 12 mm; mostrador prateado; KT7001/1; jacaré preto; 2020; 3.950 francos suíços.')
add('Five Windows 10º aniversário com reserva de marcha - edição limitada de 100 peças','','https://nrzrbfnxu4s7ucc9gsgt7ehg.global.ssl.fastly.net/item_images/images/2015/05/1014528/02.jpg','Aço 46,5 x 38 x 14 mm; ETA 2897 com reserva de marcha e data; azul ou marrom; 2015; 426.600 ienes.')
add('Five Windows "One" - esmalte champlevé','','https://monochrome-watches.com/wp-content/uploads/2020/02/Minase-Five-Windows-One-Champleve-enamel-5.jpg','Coleção Masterpiece: caixa de paládio 38 x 51 x 12 mm; esmalte champlevé com tema de Akita (patos e folhas de bordo); até 8 peças por desenho; 39.500 francos suíços.')
add('Five Windows "Kanagawa" - gravação tradicional','','https://monochrome-watches.com/wp-content/uploads/2020/02/Minase-Five-Windows-Kanagawa-traditional-carving-1.jpg','Coleção Masterpiece: caixa de ouro amarelo gravada à mão por Kenji Kanagawa; 44.500 francos suíços.')
add('Five Windows "Needle Art"','','https://timeandtidewatches.com/wp-content/uploads/2023/02/Untitled-1-75-e1676335747734.jpg','Coleção Masterpiece: aço com DLC preto gravado com agulha.')
add('Five Windows Gray dial (série antiga)','VY01-K05SD','https://www.ebay.de/itm/306076601541','Visto só no título de anúncio do eBay (link do anúncio).')
# Uruga 42 (UG03) e 31 (UG02)
U4='Uruga 42: caixa de aço 42 x 48 x 10,2 mm, calibre KT7002 (base ETA 2892)'
for n,ref,pid,p in [('Uruga 42 - mostrador azul-marinho, borracha','UG03-RBKNBL-SSD',190773824,'572.000'),('Uruga 42 - mostrador azul-gelo, borracha','UG03-RBKNIB-SSD',187707715,'572.000'),('Uruga 42 - mostrador cinza, couro','UG03-LBKNGY-SSD',174697788,'583.000'),('Uruga 42 - mostrador azul-gelo, couro','UG03-LBKNIB-SSD',187707632,'583.000'),('Uruga 42 - mostrador branco, borracha branca','UG03-RWHNWH-SSD',190767193,'572.000'),('Uruga 42 - mostrador branco, borracha preta','UG03-RBKNWH-SSD',190767413,'572.000'),('Uruga 42 - mostrador cinza, borracha','UG03-RBKNGY-SSD',190775459,'572.000'),('Uruga 42 - mostrador branco, couro','UG03-LDBNWH-SSD',190766615,'583.000'),('Uruga 42 - mostrador azul-gelo, borracha branca','UG03-RWHNIB-SSD',187707790,'572.000')]:
    add(n,ref,h(pid),U4+'. '+p+' ienes.')
for n,ref in [('Uruga 42 - mostrador azul, couro','UG03-CDLNBL-SSD'),('Uruga 42 - mostrador verde, couro','UG03-CDBNGR-SSD'),('Uruga 42 - mostrador cinza, couro preto','UG03-CBKNGY-SSD'),('Uruga 42 - mostrador cinza, pulseira de aço','UG03-M01NGY-SSB'),('Uruga 42 - mostrador verde, pulseira de aço','UG03-M01NGR-SSB'),('Uruga 42 - mostrador azul, pulseira de aço','UG03-M01NBL-SSB')]:
    add(n,ref,'https://timeandtidewatches.com/wp-content/uploads/2023/09/minase-uruga-42mm-05.jpg',U4+'. Ref. listada no lançamento (Time+Tide, 2023); foto geral da coleção; 4.350 francos suíços (couro) / 5.550 (aço).')
U3='Uruga 31: caixa 31 x 39 x 9,9 mm, calibre KT8001 (base ETA 2671), índices com diamantes'
for n,ref,pid,p in [('Uruga 31 - mostrador cinza, pulseira de aço','UG02-M01NGY-SSB',174698793,'660.000'),('Uruga 31 - mostrador champanhe, pulseira bicolor','UG02-M01NCP-PSB',174698882,'715.000'),('Uruga 31 - mostrador branco, couro, com diamantes','UG02-LCRNWH-SSDD',174699841,'1.034.000'),('Uruga 31 - mostrador champanhe, couro, bicolor','UG02-LLPNCP-PSD',174699730,'583.000'),('Uruga 31 - mostrador champanhe, pulseira de aço','UG02-M01NCP-SSB',174698584,'660.000'),('Uruga 31 - mostrador rosa, pulseira de aço','UG02-M01NPK-SSB',174698671,'660.000'),('Uruga 31 - mostrador azul, pulseira de aço','UG02-M01NBL-SSB',174698719,'660.000')]:
    add(n,ref,h(pid),U3+'. '+p+' ienes.')
for n,ref in [('Uruga 31 - mostrador champanhe, couro','UG02-CPENCP-SSD'),('Uruga 31 - mostrador branco, couro cinza','UG02-CGYNWH-SSD'),('Uruga 31 - mostrador azul, couro','UG02-CDLNBL-SSD'),('Uruga 31 - mostrador champanhe, couro rosa, bicolor','UG02-CPKNCP-PSD')]:
    add(n,ref,'https://timeandtidewatches.com/wp-content/uploads/2023/09/Minase-uruga-1.jpg',U3+'. Ref. listada no lançamento (Time+Tide, 2023); foto geral da coleção.')
add('Uruga 42 - mostrador azul-gelo, pulseira de aço (2025)','','https://monochrome-watches.com/wp-content/uploads/2025/08/Minase-Uruga-42mm-Automatic-Ice-Blue-Dial-4.jpg',U4+'. Mostrador "ice blue" lançado em 2025; 7.100 dólares (aço).')
add('Uruga 31 - mostrador azul-gelo, borracha (2025)','','https://monochrome-watches.com/wp-content/uploads/2025/08/Minase-Uruga-31mm-Automatic-Ice-Blue-Dia.jpg',U3+'. Mostrador "ice blue" lançado em 2025; 5.200 dólares.')
# Luna Arch (UG01)
LA='Luna Arch: feminino, quartzo Cal. 2036, caixa 30,5 x 37,1 x 8,7 mm'
for n,ref,pid,p in [('Luna Arch - mostrador rosa, pulseira de aço','UG01-M01NPK-SSB',174700830,'495.000'),('Luna Arch - mostrador azul-marinho, couro, com diamantes','UG01-LDNNNV-SSDD',174703581,'858.000'),('Luna Arch - mostrador branco, pulseira de aço','UG01-M01NWH-SSB',174697359,'495.000'),('Luna Arch - mostrador azul-marinho, pulseira de aço, com diamantes','UG01-M01NNV-SSBD',174703216,'968.000'),('Luna Arch - mostrador branco, pulseira de aço, com diamantes','UG01-M01NWH-SSBD',174703150,'968.000'),('Luna Arch - mostrador bege, couro','UG01-LMBNBE-SSD',174703352,'385.000'),('Luna Arch - mostrador branco, couro','UG01-LDBNWH-SSD',174703323,'385.000'),('Luna Arch - mostrador branco, couro branco, com diamantes','UG01-LWHNWH-SSDD',174703543,'858.000')]:
    add(n,ref,h(pid),LA+'. '+p+' ienes.')
for n,ref,pid in [('Luna Arch - mostrador rosa, couro','UG01-LPKNPK-SSD',174703380),('Luna Arch - mostrador bege, pulseira de aço','UG01-M01NBE-SSB',174700718)]:
    add(n,ref,hp(pid),LA+'. Foto: ver a página do produto na loja Harada (link).')
# Master Craft M3 e J3
M3='Master Craft M3: caixa almofadada 39 x 36 x 10,5 mm, calibre KT7001 (base ETA 2824/SW200)'
add('Master Craft M3 - mostrador Yukihira azul','M3M3-DBL1',h(189417184),M3+'. Vendido só a caixa (pulseira à parte); 253.000 ienes.')
add('Master Craft M3 - mostrador sunray cinza, couro preto','M3M3-WH2-LBK-S',h(185521878),M3+'. 297.000 ienes.')
for n,ref,pid in [('Master Craft M3 - mostrador sunray azul','M3M3-BL2',189416413),('Master Craft M3 - mostrador Yukihira azul (tipo 2)','M3M3-DBL2',189418014),('Master Craft M3 - mostrador Yukihira cinza','M3M3-DGY1',189417543),('Master Craft M3 - mostrador Yukihira verde','M3M3-DGN1',189417868),('Master Craft M3 - mostrador Yukihira roxo e preto','M3M3-DBK1',189417939),('Master Craft M3 - mostrador em relevo azul','M3M3-BL1',189416792)]:
    add(n,ref,hp(pid),M3+'. Visto só no título da página do produto na Harada (link da página).')
add('Master Craft J3 - mostrador branco','J3-NBLNWH-SSD','https://monochrome-watches.com/app/uploads/2026/11/minase-mastercraft-j3-entry-level-collection-miyota-introducing-5.jpg','Aço 37 x 9,9 mm; mostrador texturizado; Miyota 90S5; 2026; 2.050 dólares (couro).')
add('Master Craft J3 - mostrador bege','J3-NGYNBE-SSD','https://monochrome-watches.com/app/uploads/2026/11/minase-mastercraft-j3-entry-level-collection-miyota-introducing-5.jpg','Aço 37 x 9,9 mm; mostrador texturizado; Miyota 90S5; 2026; foto geral da coleção.')
add('Master Craft J3 - mostrador preto','J3-NBKNBK-SSD',h(192591487),'Aço 37,4 x 42,5 x 9,9 mm; Miyota 90S5; couro preto; 264.000 ienes.')
add('Fratello x Minase M-3 "Very Peri"','','https://www.fratellowatches.com/cdn-cgi/image/anim=false/wp-content/uploads/2022/08/Minase-M3-Veri-Peri-FW-2022.023.jpg','Edição exclusiva Fratello (pedidos de 6 a 13/09/2022); aço 39 x 46 x 10,5 mm; mostrador roxo; SW200-1 sem data; 2.976 euros.')
add('Fratello x Minase M-3 "Nori"','','https://wornandwound.com/library/uploads/2023/09/Minase-x-Fratello-M-3-Nori-4.jpg','Edição exclusiva Fratello (2023); aço 39 mm; mostrador verde degradê; segundos laranja; 2.470 euros.')
add('Fratello x Minase M-3 "Shiro"','','https://monochrome-watches.com/wp-content/uploads/2024/09/Minase-M3-Shiro-Silver-Dial-Fratello-Limited-5.jpg','Edição exclusiva Fratello (2024); aço 39 x 10,6 mm; mostrador branco laqueado; segundos vermelhos; SW200-1 sem data; 2.470 euros.')
