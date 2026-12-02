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
