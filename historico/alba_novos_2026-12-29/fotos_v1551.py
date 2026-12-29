"""Fotos e características achadas em 29/12/2026 para linhas da Alba que tinham só link de página. CÓDIGO: (foto, características)."""
S='https://www.albawatches.com/storage/product/%s.PNG'; IN='https://alba-watches.co.in/cdn/shop/files/'; AE='https://watches.ae/cdn/shop/files/alba-%s_1.jpg?v=%s'
K='https://www.sakurawatches.com/image/cache/catalog/watches/'; U=K+'seiko/UPLOAD/'
fi=' Ficha do site oficial internacional (albawatches.com).'; fn=' Ficha da loja oficial da Índia (alba-watches.co.in).'; fe=' Ficha da loja watches.ae (Emirados).'; fs=' Modelo do mercado japonês; ficha da loja Sakura Watches.'
D={}
def intl(c,t): D[c]=(S%c,t+fi)
ac='pulseira de aço, vidro mineral'
intl('AL4825X1',f'Automático Y676, caixa de aço de 42 mm, mostrador preto, aro giratório, {ac}, 10 bar.')
intl('AL4823X1',f'Automático Y676, caixa de aço de 42 mm, mostrador azul, aro giratório, {ac}, 10 bar.')
intl('AU4083X1',f'Automático Y675, caixa de aço de 42,5 mm, mostrador azul, {ac}, 10 bar.')
intl('AU4101X1',f'Automático Y675, caixa de aço de 38 mm, mostrador caramelo, {ac}, 10 bar.')
intl('AX7005X1',f'Cronógrafo VK68, caixa de aço de 44 mm, mostrador dourado em degradê, {ac}, 10 bar.')
intl('AX7011X1',f'Cronógrafo VK68, caixa de aço de 44 mm, mostrador prateado com degradê azul-escuro, {ac}, 10 bar.')
for c,m in (('AH7ER3X1','bordô'),('AH7EQ6X1','branco-prateado'),('AH7EQ8X1','branco-prateado'),('AH7EQ9X1','azul')): intl(c,f'Quartzo VJ22, caixa de aço de 24 mm, mostrador {m}, {ac}, 5 bar.')
for c,m in (('AT3L21X1','dourado'),('AT3L23X1','verde'),('AT3L27X1','preto'),('AT3L29X1','branco-prateado')): intl(c,f'Cronógrafo a quartzo VD53, caixa de aço de 39,3 mm, mostrador {m}, {ac}, 10 bar.')
# listados nas coleções atuais do site oficial; ficha não abriu; foto no endereço padrão do site (igual ao das 14 fichas abertas)
fp=' Listado na coleção %s do site oficial internacional (albawatches.com); foto no endereço padrão do site, ficha não aberta.'
for c in ('AL4761X1','AL4751X1','AL4780X1','AL4763X1','AL4801X1','AL4779X2','AL4775X2','AL4777X2'): D[c]=(S%c,'Automático.'+fp%'Mechanical')
for c in ('AS9V85X1','AS9V74X1'): D[c]=(S%c,'Quartzo.'+fp%'Prestige')
for c in ('AS9W17X1','AT3K90X1'): D[c]=(S%c,'Quartzo.'+fp%'Active')
def ind(c,f,t): D[c]=(IN+f,t+fn)
for c,f,m in (('AT3L15X1','AT3L15X1_1_1800x1800.jpg?v=1783677612','azul e branco'),('AT3L13X1','AT3L13X1_1800x1800.jpg?v=1783677514','verde e branco')): ind(c,f,f'Cronógrafo a quartzo VD53, caixa de aço de 45 mm, mostrador {m}, {ac}, 10 bar.')
ind('AH7FF2X1','AH7FF2X1_1200x1200.jpg?v=1783680734','Quartzo VJ22, caixa de 28 × 35 mm, mostrador champanhe, pulseira de couro, vidro mineral, 5 bar.')
for c,f,m in (('AH8923X1','AH8923X1_1800x1800.jpg?v=1783680311','azul'),('AH8920X1','AH8920X1_1800x1800.jpg?v=1783680212','dourado'),('AH8916X1','AH8916X1_1800x1800.jpg?v=1783680144','ouro rosé')): ind(c,f,f'Quartzo VJ21, caixa oval de 23 × 29 mm, mostrador {m}, {ac}, 3 bar.')
ind('AL4765X1','TJM_0183_1800x1800.jpg?v=1771303546',f'Automático Y676, caixa de 43 mm, mostrador prateado, {ac}, 20 bar.')
ind('AL4785X1','TJM_0420_1800x1800.jpg?v=1771304361',f'Automático Y676, caixa de 41 mm, mostrador verde, {ac}, 10 bar.')
ind('AL4733X1','AL4733X1_1800x1800.jpg?v=1751888669',f'Automático Y676, caixa de 44,5 mm, {ac}, 10 bar.')
ind('AL4719X1','alba22sku7015-1_1800x1800.jpg?v=1745905615',f'Automático Y676, caixa de 44 mm, mostrador creme, aro verde, {ac}, 10 bar.')
ind('AU4059X1','alba22sku6850_1800x1800.jpg?v=1745996959',f'Automático Y675, caixa de 42,5 mm, mostrador azul, {ac}, 10 bar.')
ind('AU4057X1','alba22sku6875-1_1800x1800.jpg?v=1745996924',f'Automático Y675, caixa de 42,5 mm, mostrador caramelo, {ac}, 10 bar.')
ind('AG8Q75X1','AG8Q75X1_1800x1800.jpg?v=1783679398',f'Quartzo VJ32, caixa de 28 mm, mostrador azul de madrepérola, {ac}, 5 bar.')
ind('AG8Q37X1','AG8Q37X1_9981ead7-4544-4320-a365-1c2a91876fd2_1800x1800.jpg?v=1791521628',f'Quartzo VJ32, caixa de 34 mm, mostrador rosa, aro preto, {ac}, 10 bar.')
ind('AG8Q81X1','AG8Q81X1_1200x1200.jpg?v=1783679630','Quartzo VJ32, caixa de 28 mm, mostrador preto de madrepérola, pulseira de couro, vidro mineral, 5 bar.')
ind('AH7EM4X1','AH7EM4X1_58b4c079-2908-44f9-8d9c-381c651b1fc1_1800x1800.jpg?v=1792737537',f'Quartzo VJ22, caixa de 31 mm com cristais, mostrador branco-prateado, {ac}, 5 bar.')
ind('AH7EY4X1','AH7EY4X1_1200x1200.jpg?v=1768913206',f'Quartzo VJ22, caixa de 26,5 mm, mostrador prateado, {ac}, 3 bar.')
ind('AH7EY6X1','AH7EY6X1_1200x1200.jpg?v=1768913359',f'Quartzo VJ22, caixa de 26,5 mm, mostrador em degradê prateado e dourado, {ac}, 3 bar.')
ind('AH7EW6X1','AH7EW6X1_1200x1200.jpg?v=1768912307',f'Quartzo VJ22, caixa de 33 mm, mostrador dourado, {ac}, 5 bar.')
ind('AH7EX1X1','AH7EX1X1_fde84704-7e62-4b4e-9b78-9cb7e69bac22_1200x1200.jpg?v=1791523205',f'Quartzo VJ22, caixa de 33 mm, mostrador bordô de madrepérola, {ac}, 5 bar.')
ind('AX7019X1','AX7019X1_1800x1800.jpg?v=1751888231',f'Cronógrafo VK68, caixa de 44 mm, mostrador azul-claro, {ac}, 10 bar.')
ind('AS9T99X1','Alba_AAS9T99X1_01_1800x1800.jpg?v=1733309134',f'Quartzo VJ42, caixa de 44 mm, mostrador preto e vermelho, {ac}, 10 bar.')
def ae(c,v,t): D[c]=(AE%(c.lower(),v),t+fe)
ae('AN8116X1','1772692148','Quartzo VJ23, caixa de 30 mm, mostrador champanhe, pulseira de aço.')
ae('AN8114X1','1772692145','Quartzo VJ23, caixa de 30 mm, mostrador branco-prateado, pulseira de aço.')
ae('AN8117X1','1772692151','Quartzo VJ23, caixa de 30 mm, mostrador azul, pulseira de aço, 5 bar.')
ae('AJ6215X1','1772692099','Quartzo VJ33, caixa de 41 mm, mostrador azul, pulseira de couro.')
ae('AJ6202X1','1772692090','Quartzo VJ33, caixa de 41 mm, mostrador prateado, pulseira de aço.')
ae('AL4743X1','1752662757','Automático, caixa de 44,5 mm, mostrador preto, pulseira de aço, 10 bar.')
ae('AH7EU8X1','1772692046','Quartzo VJ22, caixa de 30 mm, mostrador prateado, pulseira de aço.')
ae('AH7EV8X1','1772692052','Quartzo VJ22, caixa de 30 mm, mostrador branco-prateado, pulseira de aço.')
ae('AH7EZ2X1','1772692083','Quartzo VJ22, caixa de 26,5 mm, mostrador branco-prateado, pulseira de aço.')
ae('AH7EW8X1','1772692063','Quartzo VJ22, caixa de 33 mm, mostrador branco de madrepérola, pulseira de aço.')
for c,v,m in (('AS9V87X1','1772692179','verde-chá'),('AS9V97X1','1772692186','rosa'),('AS9V95X1','1772692185','dourado')): ae(c,v,f'Quartzo VJ42, caixa de 39 mm, mostrador {m}, pulseira de aço.')
D['AJ6213X1']=('https://saicreationswatches.com/cdn/shop/files/AJ6213X11.jpg?v=1772954819','Quartzo, 41 mm, mostrador verde, pulseira de couro verde, 5 bar. Ficha da loja Sai Creations (Índia).')
D['AL4662X1']=('https://www.watches88.com/prod_images_large/AL4662X1.jpg','Automático Y676, caixa de 42 mm, mostrador dourado, pulseira de couro, vidro Hardlex, 10 bar. Ficha da loja Watches88.')
D['AL4663X1']=('https://www.watches88.com/prod_images_large/AL4663X1.jpg','Automático Y676, caixa de 42 mm, mostrador prateado, pulseira de couro, vidro Hardlex, 10 bar. Ficha da loja Watches88.')
D['AX7023X1']=('https://tgtluxe.com/cdn/shop/files/alba-signa-copper-dial-men-watch-ax7023x1_1.jpg?v=1774530882&width=1300','Cronógrafo a quartzo, caixa de 43 mm, mostrador cobre, pulseira de aço, vidro mineral, 10 bar. Ficha da loja TGT Luxe (Índia).')
D['AM3955X1']=('https://www.krishnawatch.com/cdn/shop/files/1_77c025b1-56df-439e-9bec-dc313626bcc0.jpg?v=1742991247&width=600','Cronógrafo a quartzo, mostrador azul. Lojas Krishna Watch (foto da lista) e Just In Time, da Índia.')
D['AT3K79X1']=('https://wristbear.com/cdn/shop/files/alba-alba-active-at3k79x1-chronograph-quartz-blue-grey-dial-stainless-steel-mens-watch-wristbear-9509117.webp?v=1784723589&width=300','Cronógrafo a quartzo, mostrador azul-acinzentado, pulseira de aço. Loja Wristbear (foto da lista).')
D['AT3L11X1']=('https://albawatches.ph/cdn/shop/files/AT3L11X1.png?v=1787556547','Cronógrafo a quartzo VD53, caixa de 45 mm, mostrador branco-prateado, pulseira de aço, vidro mineral, 10 bar. Ficha da loja oficial das Filipinas (albawatches.ph).')
def sk(c,u,t): D[c]=(u,t+fs)
a='aço'; ao='aço banhado a ouro'; ar='aço com revestimento duro'
for c,f,q,mm,mt,m,v,r in (
('ACCK733','ACCK733_600-1000x1000.png','VJ21','32,9',a,'bege','Hardlex',30),('ACCK732','ACCK732-1000x1000.png','VJ21','32,9',ao,'rosa-claro','Hardlex',30),
('ACCK718','ACCK718-1000x1000.jpg','VJ21','36',ao,'multicolorido','mineral',30),('ACCK719','ACCK719-1000x1000.jpg','VJ21','36',a,'multicolorido','mineral',30),
('ACCK722','ACCK722-02-1000x1000.jpg','VJ21','36',a,'laranja e bege','Hardlex',30),('ACCK724','ACCK724-01-1000x1000.jpg','VJ21','36',ar,'verde','Hardlex',30),
('ACCK726','ACCK726-1000x1000.jpg','VJ21','36,5',a,'azul-claro','Hardlex',100),('ACCK727','ACCK727-1000x1000.png','VJ21','36,5',a,'rosa-claro','Hardlex',100),
('ACCK420','ACCK420-02-1000x1000.jpg','VX32','34,5',ar,'vermelho','Hardlex',100),('ACCK421','ACCK421-02-1000x1000.jpg','VX32','34,5',a,'bege','Hardlex',100),
('ACCK422','ACCK422-01-1000x1000.jpg','VJ21','36,5',ar,'azul','Hardlex',100),('ACCK423','ACCK423-01-1000x1000.jpg','VJ21','36,5',ar,'preto','Hardlex',100),
('ACCK424','ACCK424-1000x1000.jpg','VJ21','36,5',ar,'cinza','Hardlex',100),('ACCK425','ACCK425-300x350.jpg','VX32','34,5',a,'branco','mineral',100),
('ACCK426','ACCK426-1000x1000.jpg','VX32','34,5',ar,'preto','mineral',100),('AHJK726','AHJK726-1000x1000.jpg','VJ21','30',a,'branco','Hardlex',50),
('AHJK727','AHJK727-1000x1000.jpg','VJ21','30',ao,'branco','Hardlex',50),('AHJK728','AHJK728-200x200.jpg','VJ21','30',ao,'branco','Hardlex',50),
('AHJK736','AHJK736-300x350.jpg','VJ21','30',a,'branco','mineral',50),('AHJK737','AHJK737-1000x1000.jpg','VJ21','30',ao,'branco','mineral',50),
('AKQK456','../../9/313850587-seiko-alba-riki-watanabe-akqk456-1000x1000.jpg','VC01','23,3',a,'branco','Hardlex',30),('AKPK433','../../2/739517927-seiko-alba-riki-watanabe-akpk433-1000x1000.jpg','VX51','36',a,'azul','Hardlex',30),
('AKPK403','../../6/227359941-seiko-alba-riki-watanabe-akpk403-1000x1000.jpg','VX51','34',a,'azul','Hardlex',30),('AKPK432','../../1/72204927-seiko-alba-riki-watanabe-akpk432-1000x1000.jpg','VD78','36,6',a,'preto','Hardlex',30),
('AKPK428','../../9/309549088-seiko-alba-riki-watanabe-akpk428-1000x1000.jpg','VX51','36',a,'azul','Hardlex',30),('AKPK007','../../1/35362068-seiko-alba-riki-watanabe-akpk007-1000x1000.jpg','VJ21','36',ao,'bege','Hardlex',30),
('AFSJ402','../../2/375782520-seiko-alba-fusion-afsj402-1000x1000.jpg','VJ42','37',a,'cinza','Hardlex',100),('AFSK401','../../8/40785735-seiko-alba-fusion-afsk401-1000x1000.jpg','VD77','36,6',ao,'preto','Hardlex',50),
('AFSJ403','../../3/133441249-seiko-alba-fusion-school-afsj403-1000x1000.jpg','VJ32','37',ao,'bege','Hardlex',100),('AFSJ404','../../4/88996084-seiko-alba-fusion-school-afsj404-1000x1000.jpg','VJ32','37',ar,'preto','Hardlex',100),
('AFSJ406','../../7/141665083-seiko-alba-fusion-school-afsj406-1000x1000.jpg','VJ32','37',a,'branco','Hardlex',100),('AFSK406','../../3/304909147-seiko-alba-fusion-disco-afsk406-1000x1000.jpg','VJ21','34',ar,'preto','Hardlex',50),
('AFSK407','../../4/8550593-seiko-alba-fusion-disco-afsk407-1000x1000.jpg','VJ21','34',ao,'dourado','Hardlex',50),('AFSK408','../../5/438946452-seiko-alba-fusion-80-s-disco-afsk408-1000x1000.jpg','VJ21','34',a,'prateado','Hardlex',50)):
    u=K+f[6:] if f.startswith('../../') else U+f
    sk(c,u,f'Quartzo {q}, caixa de {mt} de {mm} mm, mostrador {m}, vidro {v}, {r} m.')
sk('ACCA701',U+'ACCA701-01-1000x1000.jpg','Automático Y675, caixa de aço banhado a ouro de 43 mm, mostrador preto e vermelho, vidro Hardlex, 100 m.')
sk('ACCK427',K+'3/110613647-seiko-alba-my-neighbor-totoro-character-acck427-1000x1000.jpg','Quartzo VJ21, caixa de latão banhado a paládio de 26 mm, mostrador branco, vidro Hardlex, 30 m.')
sk('ACCK407',K+'3/534169007-seiko-alba-my-neighbor-totoro-character-acck407-1000x1000.jpg','Quartzo VJ21, caixa banhada a paládio de 26 mm, mostrador cinza, vidro Hardlex, 30 m.')
sk('AFST401',K+'3/953616446-seiko-alba-fusion-afst401-1000x1000.jpg','Cronógrafo a quartzo VD53, caixa de aço com revestimento duro de 41,4 mm, mostrador preto, vidro Hardlex, 100 m.')
sk('AFSM701',K+'0/698233332-seiko-alba-fusion-creators-collaboration-model-afsm701-1000x1000.jpg','Digital a quartzo W403, caixa de aço com revestimento duro de 36 mm, alarme, cronógrafo e luz, vidro Hardlex, 50 m.')
fl=' Modelo do mercado japonês; lista da loja Sakura Watches.'
for c,f,t in (('AFSK402','9/153165876-seiko-alba-fusion-afsk402-300x350.jpg','Caixa de aço de 36,6 mm, vidro Hardlex, 50 m.'),('AFSK404','1/813860068-seiko-alba-fusion-afsk404-300x350.jpg','Caixa de aço de 36,6 mm, vidro Hardlex, 50 m.'),
('AFSK405','2/114821346-seiko-alba-fusion-afsk405-300x350.jpg','Caixa de aço de 36,6 mm, vidro Hardlex, 50 m.'),('AFSJ401','1/166024365-seiko-alba-fusion-afsj401-300x350.jpg','Caixa de aço com revestimento duro de 37 mm, vidro Hardlex, 100 m.'),
('AFSM702','1/219499898-seiko-alba-fusion-creators-collaboration-model-afsm702-300x350.jpg','Caixa de aço de 36 mm, vidro Hardlex, 50 m.'),('AFSM703','2/901345394-seiko-alba-fusion-creators-collaboration-model-afsm703-300x350.jpg','Caixa de aço de 36 mm, vidro Hardlex, 50 m.'),
('AFST402','4/528534862-seiko-alba-fusion-afst402-300x350.jpg','Caixa de aço de 41,4 mm, vidro Hardlex, 100 m.'),('AKQK455','8/740265069-seiko-alba-riki-watanabe-akqk455-200x200.jpg','')): D[c]=(K+f,(t+fl).strip())
D['AHJK466']=(U+'AHJK466-228x228.png',fl.strip())

# v1552: a og:image destas 7 mostrava o verso, a lateral ou a caixa; aqui vai a 1ª foto da galeria da mesma ficha
FRENTE={'ACCK722':U+'ACCK722-1000x1000.jpg','ACCK724':U+'ACCK724-1000x1000.png','ACCA701':U+'ACCA701-1000x1000.jpg','ACCK420':U+'ACCK420-1000x1000.jpg','ACCK421':U+'acck421-main-1000x1000.jpg','ACCK422':U+'ACCK422-1000x1000.jpg','ACCK423':U+'ACCK423-1000x1000.jpg'}
