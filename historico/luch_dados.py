# coleção|slug|desc PT|artigos (m/w/u/- gênero ; x=esgotado) preços US$
COL=r'''
1801|1801|Feminino; caixa de latão, vidro mineral, movimento mecânico Luch 1801.1|97460638=199 97467639=199 777469634=199 777469637=199 77467636=x
Retro Quartz|retro|Caixa fina inspirada no antigo Vympel, movimento de quartzo japonês|78567582=169 78567583=169 98567475=159 78297799=189 78297798=189 78290797=189 78560581=169 78560580=169 78560578=169 98560577=169
Retro Mechanics|retro-mekhanika|Masculino; caixa de aço, 41 mm, vidro mineral esférico com antirreflexo, movimento mecânico de corda manual Vostok 2409, pulseira de couro|77397265=€299 77397263=€299 477398263=€299 77390264=€299 77397271=€299 477398271=€299 77390270=€299 77390269=€299 477398265=x
One-hand Watch 3.0|odnostrelochnik|Um só ponteiro; caixa de aço, vidro mineral abaulado, movimento mecânico Luch 1801.1H, 15 rubis|71957546=209 71957545=199 71950544=199 71950543=209 71957542=209 71957541=209 71950540=199 91957539=209 91950538=209 71950537=199 71950536=199 71950535=199
Basic|basic|Unissex, linha básica de uso diário|78440380=139 78440384=139 78440382=139 78447391=139 78440383=139 778449383=139 778449381=139 378448390=139 78447390=x
70 Years – edição limitada de 70 peças (aniversário de 70 anos da fábrica)|70-let-mchz|Caixa de aço (35 ou 41 mm, conforme o modelo), vidro de safira, movimento mecânico Luch 1809 com 17 rubis|77760220=x 77190219=x
Memory – edição limitada de 500 peças (80 anos da Vitória)|pamyat|Masculino; caixa de aço, fundo transparente, vidro de safira com antirreflexo, movimento Vostok 2409, mostrador com o mapa gravado da aldeia de Khatyn, pulseira de couro bordada|74030925=x
Phoenix. Stones|feniks-kamni|Automático, vidro de safira, mostrador de pedra natural (granada, larvikita ou olho de ferro)|929530707=509 929530726=509 929537704=509 929997709=449 929530706=x
Orion|orion|Masculino; caixa almofadada de aço, 34,5 × 39,5 mm, corda manual Sellita SW210-1b (Luch 2609M), vidro de safira, fundo transparente|740567717=979 740567716=979 740567715=979 740560714=979
Revolve 2|revolve-2|Masculino; caixa de aço, vidro de safira esférico, ponteiros e tambores giratórios com dois horários independentes, inspirado na fita cassete|940580227=469 940580226=469
BelAZ – colaboração BelAZ (edição limitada)|belaz|Masculino; caixa maciça de aço, vidro de safira, mostrador inspirado na grade dos caminhões BelAZ|940480689=x
Slutsk Belts|slutskiya-payasy|Unissex; mostrador e lenços de seda com desenhos dos cintos de Slutsk (1758), pulseira de couro com lenço intercambiável|35487945=199 35487944=199 35487943=199 35480942=199 35480941=199
Uskhod|uskhod|Unissex; caixa de aço, movimento mecânico Luch 1801.1, números que mudam em janelas do mostrador, vidro mineral, pulseira de silicone|777099491=279 77090490=279
One-hand. Quartz|odnostrelochnik-kvarts|Unissex; um só ponteiro, caixa grande de aço, quartzo Miyota 2025, vidro de safira, pulseira de couro|78450216=169 78450217=169 378458215=169 378458211=169 378458210=169
Persona|persona|Feminino; caixa de aço, quartzo Luch 2360M, vidro mineral|98680485=199 98680487=199 98680486=x
Shine|shine|Caixa de aço, quartzo Miyota 2025, vidro de safira, mostrador floral ou marmorizado|78377663=189 378378663=189 78370659=189 398378664=179 78370662=189
Diana|diana|Feminino; caixa de aço, quartzo Ronda 753, vidro de safira|740440703=319 740440680=319 740447681=319 940447681=319 940440680=319
Aviator|aviator|Masculino; caixa de aço, quartzo Miyota, vidro de safira, 100 m|740280595=409 740280594=x 740280598=x
'''
# vistos só em listagens/buscas (coleção já conhecida)
AVULSOS=r'''
Phoenix 3.0 Women's|feniks-3-0-zhenskiy|929990661=349
Vandrounik|vandrounik|877520682=499
Steel Gear|stillgir|940367713=669 940367712=669 940360711=669 940360710=669
Metallic 2.0|metallic-2-0|940417670=299 940417669=299
Painted Patterns|raspisnye-uzory-|71657517=179 71650514=179 71650513=179 71657715=179
Elegance|elegance|78377674 98377676
Defender|defender|97430554 77430556 77431556
Duet|duet|740500695 940500693
Retro Quartz|retro|478568582 71711363
Phoenix 4.0|feniks-4-0|740400666
Phoenix 3.0 Men's|feniks-3-0|929530642 929530645
Sirius|sirius|740270635 740270654 740270655 740278441
Twist|twist|77497732
Speed|speed|77490693
80's|80-s|740257585
Dot|dot|78447326
Adventure|adventure|731959995
The 9th of May|9-maya|78431245
Outlet|outlet|74481687
Amphibian|amphibian|76720563
'''
# alltime.ru (foto https://static.alltime.ru/obj/catalog/watch/luch/img/normal2020/<art>.jpg)
ALLTIME={k:v for k,v in (x.split('=') if '=' in x else (x,'') for x in '''77740961=Masculino, automático, safira abaulada, 50 m;940547702=Feminino, quartzo, safira, 17,8 × 21,5 mm;940410668=Feminino, quartzo, safira, 22,5 × 22,5 mm;940540699=Feminino, quartzo, safira, 17,8 × 21,5 mm;929530706=Masculino, automático, safira, 41 mm;929530642=Masculino, automático, safira, 41 mm;77497732=Automático;929530645=Masculino, automático, safira, 41 mm;77497730=Automático;940417669=Feminino, quartzo, safira, 22,5 × 22,5 mm;72087604=Quartzo, vidro mineral, 40,4 mm;940417670=Feminino, quartzo, safira, 22,5 × 22,5 mm;940540700=Feminino, quartzo, safira, 17,8 × 21,5 mm;71957980=Mecânico, vidro mineral abaulado, 30 m;929537704=Masculino, automático, safira, 41 mm;929990649=Feminino, automático, safira, 33,6 mm;929530644=Masculino, automático, safira, 41 mm;71950016=Mecânico, vidro mineral abaulado, 30 m;929990648=Feminino, automático, safira, 33,6 mm;77390270=Masculino, mecânico, 41 mm;72080606=Quartzo, vidro mineral, 40,4 mm;740400666;929990646;731959996;31950996;78450217;31950995;76730567;940360710;929990661;78440388;78440387;97460638;940417672;477398271;72080607;929530707;731959995;740577721;940447681;740447681;740577719;940367713;77390264;78450216;71951922;71951923;98420801;777469637;71951924;72087605;378458211;77397265;97467639;78440389;740380662;78560581;78450261;98440385;929530643;940367712;78420801;77390269;740400667;78457262;477398263;78297799;78560580;78297798;940490692;78307250;76730569;740490694;78567582;77497731;329530708'''.replace('\n','').split(';'))}
ONLINER={'929530644':('https://content.onliner.by/catalog/device/2025/d4e802961e69f7587079ae48d21a11ed.jpg','Masculino, automático, aço, 41 mm, safira, 100 m'),
'777499690':('https://content.onliner.by/catalog/device/2026/897887f1e8416720cf118dfbd81bc467.jpg','Masculino, automático, aço, 42 mm, safira, 50 m'),
'76720563':('https://content.onliner.by/catalog/device/2020/998e36898a2bd8a2e12fcd6e1877b8ee.jpeg','Masculino, quartzo, aço, 46,8 mm, safira, 100 m'),
'929530645':('https://content.onliner.by/catalog/device/2025/9fcded470f5ad8b4cdd099c3835aa6db.jpg','Masculino, automático, aço, 41 mm, safira, 100 m'),
'77490691':('https://content.onliner.by/catalog/device/2025/016c88158bb10ae7e69c80439c3d9d8f.jpg','Masculino, automático, aço, 42 mm, safira, 50 m'),
'77520682':('https://content.onliner.by/catalog/device/2025/2707447d77c51dbc2fbe0277f5c800a5.jpg','Masculino, automático, aço, 46 mm, safira')}
COL+=r'''Amphibian|amphibian|Masculino; caixa de aço, 46,8 mm, quartzo Miyota, vidro de safira com antirreflexo, luneta móvel, dia e data, 100 m|76720563=339 96720564=349
Nude 2.0|nyud-2-0|Feminino; tons com nomes de flores, fundo de aço com a flor gravada, pulseira de couro ou malha milanesa|98977482=159 78977479=159 98970478=159 78970483=159 78970481=159 78970480=159
Light Style 2.0|light-style-2-0|Feminino minimalista; caixa de aço, pulseira de couro ou metal|72080755=159 72087754=159 72087753=159 92080752=159 92080751=159 92087749=159 92087750=x
Phoenix 3.0 Men's|feniks-3-0|Masculino; automático, 41 mm, vidro de safira|929530645=409 329530708=569 929530644=409 929530643=409 929530642=409
Phoenix 3.0 Women's|feniks-3-0-zhenskiy|Feminino; caixa de aço, 33,6 mm, automático, vidro de safira|929990661=349 929990648=349 929990649=349 929990646=349
Sirius|sirius|Masculino; caixa de aço, automático suíço, vidro de safira, ponteiros luminosos, 50 m, pulseira de couro|740278725=979 740270724=979 740270723=979 740270722=979 740278655=979 740270655=979
Casual|casual|Unissex; caixa de aço, quartzo Miyota 2035, vidro de safira, pulseira de couro|71657544=199 71657550=199 71650546=199 71650547=199 371658544=199 71650545=199 71650551=199 71650549=199 71650548=199 371658550=x
Classic|classic|Masculino; caixa de aço, quartzo Ronda, vidro de safira convexo, 50 m, pulseira de couro|76730569=279 76730567=279 76730568=279
Skeleton|skeleton|Masculino; caixa de titânio, automático Miyota 8N24 esqueletizado, vidro de safira, pulseiras de couro e silicone|337060337=459
Echo|echo|Feminino; caixa pequena (17,8 × 21,5 mm), quartzo, vidro de safira esférico, mostrador guilhochado, bracelete rígido|940547702=229 940547701=229 940540699=229 940540700=x
Pulse|pulse|Unissex; caixa de aço, quartzo Miyota 2025, vidro mineral plano, duas pulseiras de troca rápida|98450204=189 398458203=189 778459202=189 78450201=189 98450202=189
Avalon|avalon|Masculino; caixa oval de aço, automático Sellita SW200-1, vidro de safira esférico, centro de madrepérola|77157450=1279 77150449=1279
Dreva|dra-lyanaya-2-0|Caixa de madeira com partes de metal, quartzo japonês|440170557=169 440170617=169 440150549=149 440180632=159 440180560=159 440180559=159 440180558=159 440160552=149 440160554=149 440170630=169
Dreva. Square|dreva-kvadrat|Masculino; caixa quadrada de madeira, 40 × 52 mm, quartzo Miyota 2315, vidro mineral|440450684=199 440450683=x 440450682=?
Minsk-ISS – edição especial com a Roscosmos|minsk-mks|Unissex; ponteiros que giram ao contrário, mostrador com a ISS e a Terra, em homenagem ao voo da cosmonauta Marina Vasilevskaya|72087645=279
Blackout 2|blackout2|Unissex; caixa redonda de aço, 37,6 mm, quartzo Luch 1656M (Miyota 2035), vidro mineral|778449724=169 778449725=169 778449723=169
Damascus Steel|damasskaya-stal|Masculino; caixa de aço damasco, 42 mm, automático Luch 2638M (Miyota 82S5), vidro de safira, 50 m, pulseira de borracha amarela|77490694=839
Cyberfarm|kiberderevnya|Unissex; caixa de aço, 40,4 mm, quartzo Luch 1658M (Miyota 2025), vidro mineral, pulseira de silicone|78457262=249 78450261=249
Ceramics. Day & Night|keramika-den-noch|Feminino; caixa quadrada, 30 × 36,5 mm, com cerâmica, quartzo Luch 1656M (Miyota 2035), vidro de safira|940477688=249 940477687=249 940477686=249 940470685=249
Defender|defender|Masculino; caixa de aço, 41 mm, corda manual Luch 1801.1, vidro mineral|77430556=209 77430552=209 877430555=209 97430554=209 77431556=x
Spirit|spirit|Unissex; caixa de aço, 37,6 mm, quartzo Luch 1656M (Miyota 2035), vidro de safira, pulseira de couro|78440388=209 98440386=209 78440387=209 78440389=209 98440385=209
Speed|speed|Masculino; caixa de aço, 42 mm, automático Luch 2638M (Miyota 82S5), vidro de safira, 50 m|77490693=589
'''
AVULSOS+=r'''
Minskiye|minskie|78300248=229
One-hand. Hatches|odnostrelochnik-lyuki|71950971=229
MustArt. Zhavaranak|must-art-zhavaranak|71657165=229
Painted Patterns|raspisnye-uzory-|71650713=179
Sirius Woman|sirius-zhenskiy|740350641=929
Ego II|ego2|37800335=409 37800334=409 97800333=409 437808332=409
Big One-hand Watch|bolshoy-odnostrelochnik|77490691=569 77490690=569 97490689 797499690
Formal 2.0|formal-2-0|98420801=309 78420801=309
Duet|duet|740490694=279
Asoba. Vladimir Mulyavin|asoba-vladimir-mulyavin|76730560=339
Phoenix 4.0|feniks-4-0|740380662=349
'''
# og:image (fotos boas) das fichas abertas
OG={'740560714':'ae4/fyc1gn033cu6v1w3hlo82ifisb2qqgqk/naruchnye_chasy_muzhskie_luch_orion_740560714.png',
'778449724':'a5f/2mowrrjz7hnrg1ar97ep56pr0rbv891n/Naruchnye_chasy_luch_778449724.png',
'77490694':'f2e/4u8ftngvsz0d47e2ymk3p79ulknr94cw/Naruchnye_chasy_luch_77490694.png',
'78457262':'a72/4212h4e5bajxfvfu83nqp5ot0e117nc1/Naruchnye_chasy_luch_78457262.PNG',
'940477688':'a2e/64xsmckfym7f959aw5hsi7p713qq48as/naruchnye_chasy_zhenskie_luch_keramika_den_noch_940477688.png',
'440450683':'391/f9u0ekv3wfj9s5zsolim0vgyai2uq6no/naruchnye_chasy_muzhskie_luch_dreva_2_0_440450683.png',
'77430556':'119/u6om624ejjk8ww0kesdufqg3mjgxd5g0/naruchnye_chasy_muzhskie_luch_defender_77430556.png',
'78440388':'6e4/5icmlvmniltyk6r75e2q2dacibsrsosq/Naruchnye_chasy_luch_78440388.png',
'77490693':'94c/ggiuz5eeq3nx7odheux1k5bmyf0yjtb9/naruchnye_chasy_muzhskie_luch_speed_77490693.png'}
M='https://museum.luch.by/en/'
MUSEU=[("Zarya (calibre Luch-1800) – o primeiro relógio da fábrica, 1955",M+'qr9',"Feminino; movimento mecânico de 18 mm com 16 rubis; os primeiros saíram da linha em 14/12/1955"),
("Luch-1800 'Krab'/'Skobka' – com bracelete",M+'qr9',"Bracelete de alumínio dourado; 1961"),
("Minsk (Luch-1300) – lote experimental, 1961",M+'qr9',"Feminino; movimento de 13 mm, fundo de aço inoxidável; anunciado como o menor relógio de pulso feminino do país"),
("Luch-2209",M+'qr9',"Masculino extrafino; mecânico com segundo central e proteção contra choques; de 1963 a 1987"),
("Luch-2209 – edição das Olimpíadas de Moscou 1980",M+'qr9',"Masculino extrafino; mecânico"),
("Luch-1809",M+'qr10',"Feminino; mecânico de 18 mm com segundo central; produção em série desde 1968"),
("Luch-1814",M+'qr10',"Feminino; mecânico com data; desde 1969"),
("Luch-1815",M+'qr10',"Feminino; automático; 1972"),
("Luch-1816",M+'qr10',"Feminino; automático com data de ajuste rápido; 1972; medalha de ouro na Feira de Leipzig de 1974"),
("Luch-3045",M+'qr11',"Eletromecânico com balanço-motor; protótipos em 1971, pequena série em 1973"),
("Luch-3055",M+'qr11',"Masculino; eletromecânico com estabilização a quartzo, dia e data; lote experimental em 1974"),
("Luch-1956",M+'qr12',"Quartzo com motor de passo; medalha de ouro na Feira de Plovdiv de 1981; houve versões médicas com escala de pulso"),
("Luch-2356",M+'qr12',"Quartzo; produção desde 1984"),
("Luch-2356 – para cegos",M+'qr12',"Quartzo; a tampa abre para sentir os ponteiros com os dedos"),
("Luch-2356 – homenagem ao voo de Chkalov (edição dos exploradores polares, 1987)",M+'qr12',"Quartzo; mostrador com escala geográfica"),
("Luch-2350",M+'qr12',"Quartzo; segundo central, dia e data de ajuste rápido; de 1984 a 2003"),
("Luch-2350 'Mineiro'",M+'qr12',"Quartzo; com tampa de proteção"),
("Luch-2350 – calendário perpétuo até 2036 (1988)",M+'qr12',"Quartzo"),
("MustArt UNOVIS – edição limitada (3 modelos de 250 peças)",M[:-3]+'en25qrmustarteclipse',"Mostrador suprematista do estúdio GRAFIT; mecânico Luch 1801.1; 2020"),
("MustArt Vinyl – edição limitada de 250 peças",M[:-3]+'en25qrmustarteclipse',"Mostrador de disco de vinil, desenho de Denis Sheremetiev; quartzo Miyota, três pulseiras; 2021"),
("MustArt Face of Minsk 'Panelka' – edição limitada de 100 peças",M[:-3]+'en25qrmustarteclipse',"Um só ponteiro; mecânico Luch 1801.1; mostrador de Liza Khihlushka; 2023"),
("MustArt Face of Minsk 'Troitskoye' – edição limitada de 100 peças",M[:-3]+'en25qrmustarteclipse',"Um só ponteiro; mecânico Luch 1801.1; mostrador de Liza Khihlushka; 2023"),
("MustArt Face of Minsk 'Stalinka' – edição limitada de 100 peças",M[:-3]+'en25qrmustarteclipse',"Um só ponteiro; mecânico Luch 1801.1; mostrador de Liza Khihlushka; 2023"),
("MustArt Eclipse masculino – edição limitada de 150 peças",M[:-3]+'en25qrmustarteclipse',"Quartzo Miyota, duas pulseiras; desenho de Mikhail Subtselny"),
("MustArt Eclipse feminino – edição limitada de 150 peças",M[:-3]+'en25qrmustarteclipse',"Quartzo Miyota, duas pulseiras; desenho de Mikhail Subtselny")]

# ---- execução de 28/12/2026, 21h40 UTC ----
COL+=r"""Twist|twist|Um só ponteiro; caixa de aço com cobertura soft-touch fosca, automático Miyota 82S5, vidro de safira abaulado|77497732=569 77497731=569 77497730=569
Zarya|zarya|Feminino; caixa de aço, 22 mm, corda manual Luch 1801.1, vidro de safira|940537698=269 940537697=269 940530696=269
Ego II|ego2|Masculino; caixa de aço, automático Miyota 8205, vidro de safira|37800335=409 37800334=409 97800333=409 437808332=409 97800336=x
Duet|duet|Unissex; caixa de aço, vidro de safira plano, mostrador com escovado radial|740500695=259 740490694=279 740507691=259 740497690=279 940500693=259 940490692=279
Elegance|elegance|Caixa de aço, quartzo Miyota, vidro mineral|378378674=189 98377676=x 78370671=189 78377675=189 78370672=189 78377674=189 398378676=x 98370673=x 378378675=?
Commander|commander|Masculino; caixa de aço, quartzo suíço Ronda, vidro de safira com antirreflexo, 100 m|76760565=349 96760566=369
Dot|dot|Unissex; ponteiros com círculos, preto e branco; caixa de latão cromado, quartzo Miyota, vidro mineral, pulseira de couro|78447326=199 78440327=199
Temper|temper|Feminino compacto para o dia a dia|78550504=169 78550505=169 378558506=x 78557506=x
Adventure|adventure|Unissex; caixa de aço, movimento mecânico Luch 1801.1, vidro de safira, 30 m, pulseira de couro|731959996=199 31950996=199 731959995=199 31950995=199
Phoenix 4.0|feniks-4-0|Automático, caixa de aço, vidro de safira, data, fundo transparente|940390664=379 740400666=369 740400667=369 940397665=379 740380662=349 740387663=?
Metallic 2.0|metallic-2-0|Caixa e bracelete de aço, quartzo, clássico|940417670=299 940417669=299 940417734=299 940417672=299 940410671=299 940410668=299
Formal 2.0|formal-2-0|Masculino clássico, linhas limpas|98420801=309 78420801=309
Simple 2|simple2|Unissex; caixa de aço, movimento mecânico Luch 1801.1, vidro mineral, pulseira de couro|71951924=199 71951923=199 71951922=199
Reverse 2.0|obratnyy-khod-2-0|Unissex; ponteiros que giram ao contrário, caixa de aço, quartzo Luch 2356, vidro mineral|72087605=159 72087604=159 72080607=159 72080606=159
Big One-hand Watch|bolshoy-odnostrelochnik|Masculino; um só ponteiro, caixa grande de aço, automático Miyota, vidro de safira|77490691=569 77490690=569 97490689=569 797499690=569 77497692=569 777499690=569
Painted Patterns|raspisnye-uzory-|Motivos de artesanato eslavo; caixa de aço, vidro de safira, fundo gravado, pulseira de couro na cor do desenho|71657517=179 71650514=179 71650513=179 71657715=179 71650713=179 71657716=179 71657515=x
Sirius Woman|sirius-zhenskiy|Feminino; caixa de aço, automático suíço Luch 2016M (SW200-1a), vidro de safira, data, fundo transparente, 50 m|740350652=899 740350651=899 740350641=929 3740358653=899 740350650=899
MustArt Eclipse – edição limitada de 150 peças|mustart-zatmenie|Desenho de Mikhail Subtselny, inspirado num eclipse; quartzo Miyota, duas pulseiras|78567477=229 78297377=?
The 9th of May – edição limitada (75 anos da Vitória)|9-maya|Caixa de latão, quartzo Miyota, vidro mineral|71950792=x 78431245=x 678439246=x 278439247=x
Mova 2024 – edição limitada de 100 peças|mova-2024|Mostrador fosco de alpaca, movimento mecânico Luch 1801.1H, caixa de aço, vidro de safira, pulseira de couro|77670905=219 71950906=x
Mova 2026 – edição limitada de 200 peças|mova-2026|Caixa de aço, movimento mecânico Luch 1801, vidro de safira, duas pulseiras|71950966=x 375238967=x
Patsa-Vatsa – edição limitada (coleção Asoba)|patsa-vatsa|Mecânico de um só ponteiro|777019527=x 77010526=x
Sputnik PS-1 – edição limitada (65 anos do primeiro satélite)|sputnik-ps-1|Unissex; caixa de aço, quartzo, vidro mineral|98560603=x 78560602=x
Volat|volat|Caixa de aço, quartzo, vidro de safira, 100 m; série com edições limitadas de heróis bielorrussos|928387622=x 728377387=x 728377386=x 728377385=x 728377384=x 728377624=x 928387623=x 928380621=x 928377620=x 928370619=x
Yanka Kupala – edição limitada de 200 peças|yanka-kupala|Inspirado num relógio de pulso do museu Yanka Kupala|78451200=x
Blackout|blackout|Unissex; ponteiro de segundos luminoso, pulseira de couro ou feltro|274291323=x 274291324=x 74291321=x 74291320=?
Vyshivanka|vyshivanka|Desenhos do ornamento nacional bielorrusso|36431625=x
Vyshivanka 2.0|vyshivanka-2-0|Feminino; caixa de plástico, 40 mm, quartzo Luch 1656M (Miyota 2035), pulseira de silicone|729345349=129 729345350=x 75481722=?
Light Style|light-style|Feminino de linhas finas; caixa de latão|72081652=139
100 anos da BSU – edição limitada de 100 peças|bsu|Unissex; centenário da Universidade Estatal da Bielorrússia, desenho de Olga Korzhenevich|71650109=x
LUCH x ZNWR – colaboração ZNWR|luch-x-znwr|Unissex; um só ponteiro, movimento mecânico Luch 1801.1, duas pulseiras de silicone|777019115=x 77010114=x
Ignat Dameyka – edição limitada de 220 peças (220 anos de Ignacy Domeyko)|ignat-dameyka|Unissex; mostrador com a fórmula do mineral domeykita|377448582=x
Colours of Armenia – edição limitada|kraski-armenii|Feminino; mostrador feito à mão a partir de pinturas de Martiros Saryan, caixa de aço, pulseira de couro|78370623=x 78370626=x 78370625=x 78370624=x
Stones (Kamni)|kamni|Pedras naturais no bracelete, movimento mecânico Luch 1801.1; produção do início dos anos 2000|8329124=x
Vandrounik|vandrounik|Masculino; caixa de aço, automático Miyota, vidro de safira, pulseiras de tecido e de silicone|877520682=499 77520682=499
80's|80-s|Caixa quadrada de aço, 36 mm, luneta de plástico usinada com desenho único em cada peça, quartzo Luch 1656M (Miyota 2035), vidro mineral|740247583=199 740247581=x 740247582=x 740247584=199 740257585=209 740257586=x 740257587=209 740257588=209
Submariner|submariner|Masculino; caixa de aço, 45 mm, quartzo Luch 2360M (Miyota 2115), vidro de safira, 200 m, data|740260592=x 740260590=x
Ego|ego|Masculino; caixa de aço, automático Luch 2627M (Miyota 8205), vidro de safira, 50 m, data|75937233=x
Deco|deco|Masculino; caixa quadrada de latão, 33 mm, quartzo Luch 1656M (Miyota 2035), vidro orgânico, data|371547258=x
Mastaki|mastaki|Masculino; caixa de latão, 37,6 mm, corda manual Luch 1801.1, vidro mineral|78751581=x 78751580=?
Dotter|dotter|Unissex; caixa de aço, 35 mm, quartzo, vidro mineral, data, pulseira de couro|78560571=x
Women's One-hand Watch 2.0|odnostrelochnik-zhenskiy-2-0|Feminino; um só ponteiro, caixa de aço, movimento mecânico Luch 1801.1H, 15 rubis, vidro mineral|77677414=x 97677411=x 377678417=x 377678414=x 77670413=x 97670412=x 97670410=x 77670409=x 77670408=x 397678411=x
One-hand. Hatches|odnostrelochnik-lyuki|Unissex; um só ponteiro, mostrador com desenho de tampa de bueiro, caixa de aço, 37,6 mm, corda manual Luch 1801.1H, vidro de safira, fundo transparente|71950969=229 71950968=229 71950971=229 71950970=229 71950967=229
Revolve|revolve|Masculino; caixa de aço, 46,5 mm, quartzo Luch 3651M, vidro mineral, 50 m, bracelete milanês|940330625=x
Metallic|metallic|Feminino; caixa de aço, 32,5 mm, quartzo Luch 1656M (Miyota 2035), vidro mineral|940027611=x 940027640=x
MWP|mwp|Minimalista; caixa de latão, movimento mecânico Luch 1801, 15 rubis, vidro mineral|78370621=? 78370622=x 88370620=x 91951398=x
LUCH x MIO – colaboração MIO|luch-x-mio|Unissex; caixa de aço, 40,4 mm, quartzo Luch 1658M (Miyota 2025), vidro mineral, mostrador colorido|78450214=x
Wargaming – colaboração Wargaming|wargaming|Masculino; caixa de latão, 37,6 mm, corda manual Luch 1801.1, vidro de safira, pulseiras de couro e zulu|271951746=x 277471744=?
Time Back|vremya-vspyat|Ponteiros que giram ao contrário, mostrador espelhado; quartzo Luch 2356 reverse|32089643=? 32089644=? 32089639=?
#STOPCOVID-19|chasdapamagats||71951749=?
Florian Zhdanovich|florian-zhdanovich||71650810=?
Pimen Panchanka|pimen-panchenko||378568600=?
European Games|evropeyskie-igry|Unissex|940307603=? 740320607=?
Outlet|outlet||796019881=? 94398438=? 337127408=? 98358526=? 78549259=? 92849907=? 95831304=?
"""
OG.update({'940537698':'e43/c00thl9fudprcfrs9fdg2fkcmqgv32ej/Naruchnye_chasy_luch_940537698.png',
'940390664':'8c2/lx8ihxef7fgiaxp9jzcj9424axwrrc9l/Naruchnye_chasy_luch_940390664.jpg',
'72087605':'5ca/nzytikk112jlwy2y76dpe8yh0ogmp06r/naruchnye_chasy_uniseks_luch_obratnyy_khod_2_0_72087605.png',
'740350652':'ef6/9ae37077srwc3v4x88szs6ch4affx7zm/naruchnye_chasy_zhenskie_luch_sirius_zhenskiy_740350445.png',
'729345349':'1d1/1bn4pej8yry9vxl91onzwej2r43qnkdl/Naruchnye_chasy_luch_729345349.png',
'740247583':'121/fa9vs4wqsuv897gprg32zqpg76lth8mx/naruchnye_chasy_zhenskie_luch_80_s_740247583.png',
'740260592':'1c3/Naruchnye_chasy_luch_740260592.jpg',
'75937233':'ee5/krrm0bgmplouct1qhvaf8z82qrbbj7pu/Naruchnye_chasy_luch_75937233.png',
'371547258':'7b6/a3vqxy33lilxoc9144u7kfaao74zxavo/naruchnye_chasy_muzhskie_luch_deco_371547258.png',
'78751581':'9a6/Naruchnye-chasy-luch-2.jpg',
'78560571':'8df/cwvcge0211axiqiols68hkkwjanexsuk/naruchnye_chasy_uniseks_luch_dotter_78560571.png',
'71950969':'682/d8cgevk90xql1v4hq59ekoze15g0fcuf/Naruchnye_chasy_luch_71950969.PNG',
'940330625':'4cb/naruchnye_chasy_muzhskie_luch_revolve_chasy_naruchnye_luch_3651m.png',
'940027611':'bef/Naruchnye_chasy_luch_940027611.jpg',
'271951746':'3fe/Naruchnye_chasy_luch_WG01.png'})
ONLINER['78450214']=('https://luch.by/upload/dev2fun.imagecompress/webp/iblock/05c/uldzz8mbgvarzgincm58q5dt9x056hed/naruchnye_chasy_uniseks_luch_luch_x_mio_78450214.webp','')
RU={'940307603','740320607','78450214'}
MUSEU=[x for x in MUSEU if not x[0].startswith('MustArt Eclipse')]
E='https://i.ebayimg.com/images/g/%s/s-l1200.webp'
SW='https://sovietwatchstore.com/'
NO='https://nostalgia.su/'
_f={"Luch-2209 – edição das Olimpíadas de Moscou 1980":E%'ROYAAOSwjc9oXUyd',"Luch-3045":E%'j40AAeSwvIxq7X67',"Luch-3055":SW+'wp-content/uploads/2025/02/Luch-16543_KOM_5817.webp',"Luch-2356 – para cegos":E%'bMkAAeSwzf9qmcAr'}
assert all(any(x[0]==k for x in MUSEU) for k in _f)
MUSEU=[(n,_f.get(n,u),d) for n,u,d in MUSEU]
P2=[("Luch-2356 'Perestroika' – foice e martelo",'',SW+'wp-content/uploads/2026/10/Luch-21551_KOM_5347.webp',"Quartzo; fim dos anos 1980 a 1991; as letras de ПЕРЕСТРОЙКА no lugar das horas, foice e martelo vermelhos no centro"),
("Luch-2356 'Perestroika' – CCCP e estrela alada",'',SW+'wp-content/uploads/2026/10/Perestroika-21532_KOM_5257.webp',"Quartzo; fim dos anos 1980 ao início dos 1990; mostrador branco com emblema alado e estrela vermelha"),
("Luch 'Perestroika' – estrela vermelha (1991)",'',SW+'product/time-capsule-soviet-luch-perestroika-quartz-watch-new-old-stocknos-2/',"Quartzo; visto só no título do anúncio (link da página)"),
("Luch 'Perestroika' – torre do Kremlin (1990)",'',SW+'product/time-capsule-soviet-luch-perestroika-quartz-watch-new-old-stocknos/',"Quartzo; visto só no título do anúncio (link da página)"),
("Luch-1956 'Medicina' – com escala de pulso",'',SW+'wp-content/uploads/2026/10/Luch-18364_KOM_9911.webp',"Quartzo; anos 1980; mostrador creme com escala vermelha de 15 batimentos e bastão de Asclépio"),
("Luch-2209 De Luxe",'',E%'zCQAAeSweWJopB7q',"Masculino ultrafino; mecânico de 23 rubis; visto em anúncios"),
("Luch-2209 'TV'",'',E%'u-AAAeSwSZJq0IO3',"Caixa em forma de televisor, canelada, folheada a ouro AU10; corda manual de 23 rubis; visto em anúncio"),
("Luch 'Lunnik' – com fase da lua",'',E%'J1EAAeSwdJBqAV0~',"Visto só em anúncio"),
("Luch-2356 – brasão da URSS",'',E%'tGUAAeSwp5VrK8li',"Masculino; quartzo; visto só em anúncio"),
("Luch-1801.1 infantil 'Gnomo com lanterna'",'',E%'OGcAAeSwBPhrBO7-',"Infantil; mecânico; visto só em anúncio"),
("Luch-2356 De Luxe",'','https://dumarko.com/collections/soviet-watches/products/luch-de-luxe-cal-2356-quartz-vintage-soviet-watch-from-1970s',"Quartzo; visto só no título do anúncio (link da página)"),
("Luch-2209 – 60 anos da URSS",'',NO+'redkie-ultratonkie-chasi-luch-mehanicheskie-2209-60-let-sssr-novie-s-hraneniya/',"Mecânico ultrafino; visto só no título do anúncio (link da página)"),
("Luch-2209 – 60 anos do Komsomol da Calmúquia",'',NO+'mehanicheskie-chasi-luch-2209-60-let-komsomolu-kalmikii-bivshie-v-ispolzovanii/',"Mecânico; visto só no título do anúncio (link da página)"),
("Luch – 70 anos da Revolução",'',NO+'krayne-redkie-chasi-luch-mehanicheskie-sssr-70-let-revolucii-novie-s-hraneniya/',"Mecânico; visto só no título do anúncio (link da página)"),
("Luch – Jogos da Boa Vontade em São Petersburgo (1994)",'',NO+'redkie-chasy-luch-igry-dobroy-voli-v-s-peterburge-1994-god/',"Visto só no título do anúncio (link da página)"),
("Luch de bolso – 60 anos da URSS (1982)",'',NO+'karmannye-mekhanicheskie-chasy-luch-60-let-sssr-1982-god/',"Relógio de bolso mecânico; visto só no título do anúncio (link da página)"),
("Luch-2209",'901609','https://www.dialicious.com/en/luch',"Vintage; caixa de latão cromado, 34 mm, 23 rubis; citado numa avaliação de dono (link da página)"),
("Luch-1801.1",'75349026','https://www.dialicious.com/en/luch',"Caixa de latão cromado, 36 mm, mostrador branco; citado numa avaliação de dono (link da página)"),
("One-hand Automatic",'77497580',CH:='https://www.chronopolis.co.uk/blogs/news/luch-one-hand-watch-free-yourself-from-the-digital-age-with-these-vintage-style-minimalist-watches',"Um só ponteiro; caixa de aço, 42 mm, automático Miyota, vidro de safira, 50 m (link do artigo)"),
("One-hand",'91950789',CH,"Um só ponteiro; caixa de latão, 38 mm, corda manual Luch 1801.1, vidro de safira, bracelete milanês (link do artigo)"),
("One-hand feminino",'011221757',CH,"Feminino; um só ponteiro verde, 30 mm, corda manual Luch 1801.1, vidro mineral (link do artigo)"),
("One-hand Premium",'97490576','https://www.ebay.com/itm/177251408682',"Um só ponteiro; mecânico automático, preto; visto só no título do anúncio (link da página)")]

PDF='https://luch.by/files/Luch_catalogue_web.pdf'

if __name__=='__main__':
    out={}
    def foto(a,slug):
        if a in OG: return 'https://luch.by/upload/iblock/'+OG[a]
        if a in ALLTIME and a!='329530708': return f'https://static.alltime.ru/obj/catalog/watch/luch/img/normal2020/{a}.jpg'
        if a in ONLINER: return ONLINER[a][0]
        return f'https://luch.by/{"" if a in RU else "en/"}kollektsii/{slug}/{a}/' if slug else ''
    def preco(p):
        if not p or p=='?': return ''
        if p=='x': return 'Esgotado na loja oficial em 12/2026'
        return (p[0]+' '+p[1:] if p[0]=='€' else 'US$ '+p)+' (12/2026)'
    def lin(a,nome,slug,desc,p):
        if a in out: return
        partes=[desc] if desc else []
        if not desc:
            d=ALLTIME.get(a) or (ONLINER[a][1] if a in ONLINER else '')
            if d: partes.append(d)
        if preco(p): partes.append(preco(p))
        out[a]=(nome,a,foto(a,slug),'. '.join(partes))
    for l in COL.strip().splitlines():
        n,s,d,arts=l.split('|')
        for x in arts.split():
            a,_,p=x.partition('='); lin(a,n,s,d,p)
    for l in AVULSOS.strip().splitlines():
        if not l.strip(): continue
        n,s,arts=l.split('|')
        for x in arts.split():
            a,_,p=x.partition('='); lin(a,n,s,'',p)
    n1=len(out)
    for l in open('luch_pdf2018.txt',encoding='utf-8'):
        n,cal,mm,arts,pg=l.rstrip('\n').split('|')
        for a in arts.split():
            if a in out: continue
            d=[]
            if cal: d.append('calibre '+cal)
            if mm: d.append(mm)
            d.append(f'catálogo oficial de 2018, p. {pg} (link do PDF)')
            t=', '.join(d); out[a]=(n,a,PDF,t[0].upper()+t[1:])
    n2=len(out)
    sem=[a for a in list(ALLTIME)+list(ONLINER) if a not in out]
    for a in sem: lin(a,'Luch (coleção não identificada)','','',None)
    rows=[r for r in list(out.values())+[(n,'',u,d) for n,u,d in MUSEU]+P2 if True]
    with open('parcial_Luch_relogios.txt','w',encoding='utf-8') as f:
        for r in rows: assert '|' not in ''.join(r); f.write('|'.join(r)+'\n')
    nomes=[(r[0],r[1]) for r in rows]; assert len(nomes)==len(set(nomes))
    print('atuais',n1,'pdf',n2-n1,'a descobrir',len(sem),sorted(sem),'museu',len(MUSEU),'total',len(rows))
    print('com foto',sum('/upload/' in r[2] or 'alltime' in r[2] or 'onliner' in r[2] for r in rows))
