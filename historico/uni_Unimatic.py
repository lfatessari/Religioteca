# coding: utf-8
import json
WB='https://watchbase.com/unimatic/'
R={}  # code -> [name, img, specs, fam]
def add(code,name,img='',specs='',fam=None):
    k=code.upper().replace('UWK-','')
    if k in R:
        r=R[k]
        if img and not r[1]: r[1]=img
        if specs and not r[2]: r[2]=specs
        return
    R[k]=[name,img,specs,fam]
uno="""U1S-GMT-M|Modello Uno GMT – Maxfield
U1-H|Modello Uno – colaboração Hodinkee
U1S-FAI|Modello Uno – colaboração Fondo per l'Ambiente Italiano (FAI)
U1-EM|Modello Uno
U1-A|Modello Uno (primeiro modelo da marca, 2015)
U1-PAN|Modello Uno – colaboração Esercito Italiano (DLC)
U1S-HS|Modello Uno – colaboração Disney × Highsnobiety "Fantasia"
UC1|U1 Classic
U1-HGMT|Modello Uno GMT – colaboração Hodinkee
U1-U|Modello Uno – colaboração Undefeated
U1-MOMA-G|Modello Uno – colaboração MoMA (verde)
U1S-C-GMT-H|Modello Uno Carbon GMT – colaboração Hodinkee
U1-MOMA-Y|Modello Uno – colaboração MoMA (amarelo)
U1-EN|Modello Uno
U1S-TGMT|Modello Uno GMT Titanium
U1-E|Modello Uno
U1S-MN|Modello Uno
U1-EC|Modello Uno – colaboração South Park "Eric Cartman"
U1S-8B|Modello Uno – edição Venice
U1S-PD3|Modello Uno Prodiver
U1S-ET|Modello Uno – colaboração Exquisite Timepieces, edição limitada de 100 peças
U1S-PD5|Modello Uno Prodiver
U1S-MB|Modello Uno
U1S-M|Modello Uno
U1S-MP|Modello Uno – edição limitada de 500 peças
U1-GM|Modello Uno – colaboração Grimoldi
U1S-HS2|Modello Uno – colaboração Disney × Highsnobiety
U1S-GMT-RR|Modello Uno GMT "Arctic Fox" – colaboração Revolution × The Rake
U1-SS3|Modello Uno – colaboração SpongeBob SquarePants (3ª)
U1S-REV|Modello Uno Milsub "Blue" – colaboração Revolution, edição limitada de 200 peças
U1-C|Modello Uno – colaboração Colette
U1S-MPN|Modello Uno – edição limitada de 400 peças
U1-D|Modello Uno
U1S-T-MP|Modello Uno Titanium
U1-FD|Modello Uno
U1-PA|Modello Uno Paracadutisti – colaboração Esercito Italiano, edição limitada de 300 peças
U1-B|Modello Uno
U1-BFN|Modello Uno – colaboração Bettinardi
U1S-8BB|Modello Uno All Black – edição limitada de 99 peças
U1-DZN|Modello Uno
U1-SS2|Modello Uno – colaboração SpongeBob SquarePants (2ª)
U1-FDN|Modello Uno
U1-MLM|Modello Uno – colaboração Massena LAB
U1-NU|Modello Uno – colaboração Nous Paris
U1-FM|Modello Uno
U1-ER|Modello Uno – colaboração Eroica
U1S-8O|Modello Uno – edição Tuscany, edição limitada de 400 peças
U1-SWN1|Modello Uno – colaboração Sincere Fine Watches
U1-EMN|Modello Uno
U1-DZ|Modello Uno
U1-SP|Modello Uno – colaboração NASA
U1-NRN|Modello Uno – colaboração Norwegian Rain
U1-NR|Modello Uno – colaboração Norwegian Rain
U1S-8N|Modello Uno – edição Capri
U1-F|Modello Uno
U1-BF|Modello Uno – colaboração Bettinardi
U1-MOMA-B|Modello Uno – colaboração MoMA (azul)
U1-DW|Modello Uno
U1-KSA|Modello Uno – KSA
U1-DL|Modello Uno – colaboração Luisaviaroma
U1-DHK|Modello Uno – colaboração WOAW
U1-FMN|Modello Uno
U1-BTP|Modello Uno – colaboração Biotop
U1-MP|Modello Uno – colaboração Mr Porter
U1-MY|Modello Uno – colaboração Mihara Yasuhiro
U1-DN|Modello Uno
U1-FN|Modello Uno
U1-EG|Modello Uno
U1-SS|Modello Uno – colaboração SpongeBob SquarePants (20º aniversário), edição limitada de 50 peças
U1-SW1|Modello Uno – colaboração Sincere Fine Watches
U1-MLB|Modello Uno – colaboração Massena LAB
U1-ML6|Modello Uno – colaboração Massena LAB, edição limitada de 99 peças
U1-BN|Modello Uno
U1-DWN|Modello Uno
U1-MY2|Modello Uno – colaboração Mihara Yasuhiro (2ª)"""
for l in uno.split('\n'):
    c,n=l.split('|'); add(c,n,fam='modello-uno')
due="""U2-H|Modello Due – colaboração Hodinkee
U2S-T-MP|Modello Due Titanium
U2-BN|Modello Due
U2-AG|Modello Due
U2-C|Modello Due
U2-AB|Modello Due
U2S-T-L|Modello Due Titanium – colaboração Lorenzi
U2S-T-HS|Modello Due – colaboração Disney × Highsnobiety
U2S-8O|Modello Due – edição Tuscany, edição limitada de 400 peças
U2S-M|Modello Due
U2S-8N|Modello Due – edição Capri
U2-NC|Modello Due "Antarctica" – colaboração Nigel Cabourn
U2S-8B|Modello Due – edição Venice
U2-CN|Modello Due
U2S-MB|Modello Due
U2-FN|Modello Due
U2S-MN|Modello Due
U2-F|Modello Due
U2-MMC|Modello Due – colaboração Morgan Motor Company, edição limitada de 80 peças
U2-B|Modello Due
U2S-8BB|Modello Due All Black – edição limitada de 99 peças"""
for l in due.split('\n'):
    c,n=l.split('|'); add(c,n,fam='modello-due')
tre="""U3-CDL|Modello Tre – colaboração Centomiglia del Lario
UC3|U3 Classic
U3-AN|Modello Tre
U3-U|Modello Tre – colaboração Uncrate
U3-ULV|Modello Tre – colaboração Undefeated
U3-F|Modello Tre – edição limitada de 600 peças
U3-FN|Modello Tre
U3-8B|Modello Tre – edição Venice
U3-ULVN|Modello Tre "Five Strike" – colaboração Undefeated
U3-RUF-G|Modello Tre – colaboração RUF (verde)
U3-A|Modello Tre
U3-HS|Modello Tre – colaboração Disney × Highsnobiety
U3-AS|Modello Tre – Missão Apollo-Soyuz
U3-8N|Modello Tre – edição Capri
U3-FFF|Modello Tre – colaboração FiveFortyFive
U3-8O|Modello Tre – edição Tuscany, edição limitada de 400 peças
U3-RUF-B|Modello Tre – colaboração RUF (azul)"""
for l in tre.split('\n'):
    c,n=l.split('|'); add(c,n,fam='modello-tre')
qua="""U4S-MEOS|Modello Quattro – colaboração Claesson Koivisto Rune (MEOS)
UC4|U4 Classic
U4S-BRZ-ML|Modello Quattro Bronze – colaboração Massena LAB
UT4-B|Modello Quattro Toolwatch UT4-B
UT4-AA|Modello Quattro – colaboração Automobili Amos
U4S-8B|Modello Quattro – edição Venice
UT4-T-M|Modello Quattro Titanium – colaboração MAAP
UT4-AA2|Modello Quattro – colaboração Automobili Amos (2ª)
U4-TA|Modello Quattro – colaboração Trupo Alpine
U4S-MEOB|Modello Quattro – colaboração Claesson Koivisto Rune (MEOB)
U4S-T-HS|Modello Quattro Titanium – colaboração Henry Singer
U4S-KNT|Modello Quattro – colaboração Kiton (KNT)
U4-RE|Modello Quattro – colaboração Royal Enfield
U4S-HM|Modello Quattro Earthform – colaboração Huckberry (HM)
U4S-BRZ-MLL|Modello Quattro Bronze – colaboração Massena LAB (MLL)
U4-BTS|Modello Quattro "Inquisitive Explorer" – colaboração BAIT (BTS)
U4-BTY|Modello Quattro "Inquisitive Explorer" – colaboração BAIT (BTY)
U4-A|Modello Quattro
U4S-8BB|Modello Quattro All Black – edição limitada de 99 peças
U4S-8N|Modello Quattro – edição Capri
U4S-C-H|Modello Quattro Carbon – colaboração Hodinkee
U4S-MEOG|Modello Quattro – colaboração Claesson Koivisto Rune (MEOG)
U4S-HS|Modello Quattro Earthform – colaboração Huckberry (HS)
U4S-HG|Modello Quattro Earthform – colaboração Huckberry (HG)
U4S-8O|Modello Quattro – edição Tuscany, edição limitada de 400 peças"""
for l in qua.split('\n'):
    c,n=l.split('|'); add(c,n,fam='modello-quattro')
for c,n in [('U5S-TA','Modello Cinque – colaboração The Armoury'),('U5S-A','Modello Cinque'),('U5S-AN','Modello Cinque')]:
    add(c,n,fam='modello-cinque')
ET='https://cdn.shopify.com/s/files/1/0716/2783/3515/files/'
RM='https://cdn.shopify.com/s/files/1/0697/3653/0199/files/rmw-1x1-'
TB='https://cdn.shopify.com/s/files/1/0278/9723/3501/files/'
add('U1-A','',TB+'Unimatic-U1-A-2015-2_2048x2048.jpg?v=1724252966','Caixa de 40 mm, mostrador preto liso, bezel preto com escala de 60 minutos, movimento Seiko, 300 m. Lançado em 2015.')
add('UC1','',TB+'Unimatic-Classic-UC1-2_2048x2048.jpg?v=1724100524','Caixa de aço de 41,5 × 13,6 mm, safira, 300 m, automático Seiko NH35A, bezel giratório com inserto de alumínio preto.')
add('UC2','U2 Classic',TB+'Unimatic-UC-2-2_2048x2048.jpg?v=1724100565','Caixa de aço de 38,5 × 12,7 mm, safira, 300 m, automático Seiko NH35A, bezel fixo.')
add('UC3','',TB+'Unimatic-UC3-2_2048x2048.jpg?v=1724100611','Cronógrafo meca-quartz Seiko VK64. Caixa de aço de 41,5 × 13,7 mm, safira, 300 m.')
add('UC4','',TB+'Unimatic-UC-4-2_2048x2048.jpg?v=1724100664','Caixa de aço de 40 × 13,9 mm, safira, 300 m, automático Seiko NH35A, coroa de rosca com protetores.')
add('UT1','Modello Uno Toolwatch',TB+'Unimatic-Toolwatch-UT-1-2_2048x2048.jpg?v=1724100942','Quartzo Seiko VH31. Caixa de aço de 41,5 × 13,2 mm, safira, 300 m, bezel de contagem regressiva 60-0.')
add('UT1-GMT','Modello Uno Toolwatch GMT',TB+'Unimatic-Toolwatch-front-2_0672c80c-0815-414c-ac27-105a88cea40e_2048x2048.jpg?v=1724100809','Quartzo suíço Ronda 515.24D com janela de 24 horas às 12 h. Caixa de aço de 41,5 × 13,2 mm, safira, 300 m.')
add('UT4','Modello Quattro Toolwatch',TB+'Unimatic-Toolwatch-UT4-2_2048x2048.jpg?v=1724101593','Quartzo Seiko VH31. Caixa de aço de 40 × 12 mm, safira, 300 m, bezel escovado, detalhes laranja.')
add('UT4-GMT','Modello Quattro Toolwatch GMT',TB+'Unimatic-Toolwatch-UT4-GMT-2_2048x2048.jpg?v=1724101708','Quartzo Ronda 515.24D com janela de 24 horas. Caixa de aço jateado de 40 × 12 mm, safira, 300 m.')
add('U5S-MP','Modello Cinque – colaboração Mr Porter, edição limitada de 50 peças',TB+'Unimatic-Mr-Porter-2_2048x2048.jpg?v=1724255561','Mostrador verde-sálvia. Caixa de 36 × 11,05 mm, safira, 300 m, automático Sellita SW200-1.')
add('U2-MMC','',TB+'Unimatic-Morgan-Motor-Co-2_2048x2048.jpg?v=1724255661','Mostrador azul soleil. Caixa de aço 316L de 38 × 12,7 mm, safira, 300 m, automático NH35A, emblema Morgan no fundo, pulseira de couro.')
add('U5S-ML','Modello Cinque – colaboração Massena LAB, edição limitada de 300 peças',TB+'Unimatic-Massena-LAB-2_2048x2048.jpg?v=1724258327','Primeira caixa de 36 mm da marca (11,05 mm), aço escovado, safira, 300 m, automático Sellita SW200-1, data às 6 h.')
add('U1-PA','',TB+'Unimatic-U1-PA-Paratroopers-2_2048x2048.jpg?v=1724265971','Caixa de 40 × 13,6 mm, safira, 300 m, automático NH35A, primeiro bezel de bússola da marca, pulseira de jacquard camuflado.')
add('U1S-PD6-RB','Modello Uno Prodiver – edição limitada',ET+'5627745324.jpg?v=1780845840','Caixa de aço de 41 mm, automático.')
add('U1S-PD6-B','Modello Uno Prodiver – edição limitada',ET+'5627680032.jpg?v=1780845839','Caixa de aço de 41 mm, automático.')
add('U1-GMT','Modello Uno GMT – edição limitada',ET+'4510422386.jpg?v=1780845775','Caixa de aço de 40 mm, automático.')
add('U1S-PD3','',ET+'3901699798.jpg?v=1780845773','Caixa de aço de 40 mm, automático. Edição limitada.')
add('U1S-M','',ET+'3294816572.jpg?v=1780845763','Caixa de aço de 40 mm, automático. Edição limitada.')
add('U1S-ET','',ET+'3444778045.jpg?v=1780846084','Aço 316 escovado com DLC, 300 m, automático Sellita SW200-1.')
add('U1-PD3-OR','Modello Uno Prodiver Orange – edição limitada',ET+'5100489315.jpg?v=1780845742','Aço 316 escovado, 300 m, automático NH35A, 41 h.')
add('UT1-AS','Modello Uno Toolwatch "Italian Alps" – edição limitada de 300 peças',ET+'5448339343.jpg?v=1780845742','Aço jateado, 300 m, quartzo VH31A.')
add('UT1-GO','Modello Uno Toolwatch "Italian Alps" – edição limitada de 300 peças',ET+'5450119804.jpg?v=1780845741','Aço jateado, 300 m, quartzo VH31A.')
rm=[('U1-FL','Modello Uno "Full Lume" – edição limitada de 100 peças','a282c6f818','v=1797536697','Primeiro Unimatic com mostrador todo luminoso. Caixa de aço 316 de 40 mm, 300 m, automático NH35A, 41 h.'),
('U2-RA','Modello Due – edição limitada de 100 peças','0449f2e87c','v=1797536696','Inspirado na arquitetura racionalista italiana. Caixa de aço com DLC preto de 38 mm, 300 m, automático NH35A, 41 h.'),
('UT4-SP','Modello Quattro Toolwatch – colaboração South Park, edição limitada de 200 peças','5c1815d1d7','v=1797536695','Caixa de aço 316 de 40 mm, 300 m, quartzo Seiko VH31.'),
('U1-DHN','Modello Uno Diving Heritage – edição limitada de 300 peças','c6c1089232','v=1797536692','Caixa de aço 316L de 40 mm, 300 m, automático NH35A.'),
('U1-GMT-DHN','Modello Uno GMT Diving Heritage – edição limitada de 300 peças','13da2d509a','v=1797536692','Caixa de aço 316L de 40 mm, 300 m, automático GMT NH34A.'),
('U3-DHN','Modello Tre Diving Heritage – edição limitada de 300 peças','5ca0f35409','v=1797536691','Cronógrafo meca-quartz VK64. Caixa de aço 316L de 40 mm, 300 m.'),
('U1-DHBR','Modello Uno Diving Heritage – edição limitada de 300 peças','fa268d1ab8','v=1797536691','Caixa de aço 316L de 40 mm, 300 m, automático NH35A.'),
('U1-GMT-DHBR','Modello Uno GMT Diving Heritage – edição limitada de 300 peças','e3f656db18','v=1797536691','Caixa de aço 316L de 40 mm, 300 m, automático GMT NH34A.'),
('U3-DHBR','Modello Tre Diving Heritage – edição limitada de 300 peças','270c896efe','v=1797536691','Cronógrafo meca-quartz VK64. Caixa de 40 mm, 300 m.'),
('U1-DHB','Modello Uno Diving Heritage – edição limitada de 300 peças','a71097b00a','v=1797536691','Caixa de 40 mm, 300 m, automático NH35A.'),
('U1-GMT-DHB','Modello Uno GMT Diving Heritage – edição limitada de 300 peças','507a4ec871','v=1797536691','Caixa de 40 mm, 300 m, automático GMT NH34A.'),
('U3-DHB','Modello Tre Diving Heritage – edição limitada de 300 peças','c0d86086fa','v=1797536691','Cronógrafo meca-quartz VK64. Caixa de 40 mm, 300 m.'),
('U1S-T-PD6-B','Modello Uno Prodiver Titanium – edição limitada de 300 peças','5629412ce5','v=1797536690','Caixa de titânio grau 2 de 41,5 mm, 600 m, automático Sellita SW200-1.'),
('U1-PD3-OR','','cceaaecea0','v=1797536687',''),
('U1-PD3-B','Modello Uno Prodiver – edição limitada de 300 peças','3af4c77597','v=1797536687','Caixa de aço 316L de 40 mm (41,5 mm com o bezel), 300 m, automático NH35A.'),
('U5S-BLN','Modello Cinque – edição limitada de 300 peças','4d68b18f06','v=1797536687','Caixa de aço com DLC preto de 36 mm, 300 m, automático Sellita SW200-1 b.'),
('U5S-BL','Modello Cinque – edição limitada de 300 peças','8532af087a','v=1797536686','Caixa de aço de 36 mm, 300 m, automático Sellita SW200-1 b.'),
('UT2-NST','Modello Due Toolwatch – colaboração Rocky Mountain Watches × NST, edição limitada de 100 peças','458772f32a','v=1797536681',''),
('U1-AEG','Modello Uno – edição limitada de 250 peças','23368c0175','v=1797536710','Caixa de aço 316L de 40 mm, 300 m, automático NH35A.'),
('U1-AEB','Modello Uno – edição limitada de 250 peças','2e5595d82b','v=1797536710','Caixa de aço 316L de 40 mm, 300 m, automático NH35A.'),
('U1-GMT-AEB','Modello Uno GMT – edição limitada de 250 peças','4383b6c2e6','v=1797536711','Caixa de aço 316L de 40 mm, 300 m, automático GMT.'),
('U4-AEG','Modello Quattro – edição limitada de 250 peças','a1195fb5c8','v=1797536711','Caixa de aço 316L de 40 mm, 300 m, automático NH35A.'),
('U4-AEB','Modello Quattro – edição limitada de 250 peças','86f334b8b0','v=1797536714','Caixa de aço 316L de 40 mm, 300 m, automático NH35A.'),
('U4-GMT-AEG','Modello Quattro GMT – edição limitada de 250 peças','abed7f4936','v=1797536714','Caixa de aço 316L de 40 mm, 300 m, automático GMT NH34A.'),
('U5SS-SAB','Modello Cinque SuperSlim "Fango" – edição limitada de 150 peças','8e82e83628','v=1797536721','Quartzo suíço Ronda 1013. Caixa de aço 316L de 36 × 8,25 mm, 300 m, mostrador fango fosco.'),
('U5SS-SAP','Modello Cinque SuperSlim "Baby Pink" – edição limitada de 150 peças','54b933d243','v=1797536721','Quartzo suíço Ronda 1013. Caixa de aço 316L de 36 × 8,25 mm, 300 m, mostrador rosa fosco.')]
for c,n,h,v,s in rm: add(c,n,RM+h+'.jpg?'+v+'&width=1200',s)
add('U3-AEB','Modello Tre – edição limitada de 250 peças','https://cdn.shopify.com/s/files/1/0161/9826/files/U3-AEB-Hero-1600x1600_png.webp?v=1788282748&width=1200','Cronógrafo meca-quartz VK64. Caixa de aço 316 de 40 mm (41,5 com o bezel), 300 m, bezel com inserto de 24 h.')
add('U3-AEG','Modello Tre – edição limitada de 250 peças','','Caixa de 41,5 mm, cronógrafo meca-quartz.')
add('UC4','','https://cdn.shopify.com/s/files/1/0161/9826/files/UC-4-Hero.png?v=1775317476&width=1200','')
add('U2S-NPT','Modello Due – edição limitada')
add('U2S-NPB','Modello Due – edição limitada')
add('U2S-T-W','Modello Due Titanium')
add('U2-KKD','Modello Due – colaboração Kaikado × ERG Media (150º aniversário da Kaikado), edição limitada de 150 peças','','Caixa de aço escovado de 38 mm, safira, 300 m, automático NH35A, 41 h. 2025.')
add('U1S-REV','','https://image-cdn.hypb.st/https%3A%2F%2Fhypebeast.com%2Fimage%2F2023%2F08%2Funimatic-revolution-modello-uno-ref-u1s-rev-milsub-blue-collaboration-release-info-001.jpg?cbr=1&q=90','Caixa de aço de 40 mm com Cerakote, 300 m, automático Sellita SW200-1 b, 41 h.')
add('U1S-MP','','','Caixa de aço escovado de 40 mm, 300 m, automático Sellita SW200-1, bezel de 60 minutos.')
add('U1S-MPN','','','Caixa de aço com DLC preto de 40 mm, 300 m, automático Sellita SW200-1.')
for c in ('U1S-8BB','U2S-8BB','U4S-8BB'): add(c,'','','Aço com DLC preto, automático suíço Sellita SW200-1 b. 2024.')
add('UT4-SPT','Modello Quattro Toolwatch "NASA Artemis II" – colaboração Massena LAB, edição limitada')
add('U1-SPG','Modello Uno "NASA Artemis" – colaboração Massena LAB, edição limitada')
add('U1S-MD','Modello Uno All Black')
add('U1S-T-SE','Modello Uno Titanium – colaboração SEASE, edição limitada')
add('U3S-TFA','Modello Tre Titanium – cronógrafo automático')
add('UT4-AA3','Modello Quattro Toolwatch – colaboração Automobili Amos (3ª), edição limitada')
add('UT5-TANC','Modello Cinque Toolwatch – colaboração Nigel Cabourn × The Armoury, edição limitada','','2026.')
add('U1-ML6','','https://timeandtidewatches.com/wp-content/uploads/2020/03/uni1.png','')
add('U1-SS','','https://timeandtidewatches.com/wp-content/uploads/2020/03/Screen-Shot-2020-03-26-at-8.06.49-pm-e1585214435726.png','')
add('U2-NC','','https://timeandtidewatches.com/wp-content/uploads/2020/03/Screen-Shot-2020-03-26-at-8.07.12-pm-e1585214482868.png','')
AB='https://www.ablogtowatch.com/wp-content/uploads/2026/10/UNIMATIC-Langhe-Moss-Fog-Truffle-2026-watches-5.jpg'
cores={'NPB':'Moss','NPF':'Fog','NPT':'Truffle'}
for p,nm,mm in (('U1S','Modello Uno','40'),('U2S','Modello Due','38'),('U4S','Modello Quattro','40'),('U5S','Modello Cinque','36')):
    for s,c in cores.items():
        add(f'{p}-{s}',f'{nm} Langhe "{c}" – edição limitada de 200 peças',AB,f'Coleção Langhe (2026). Caixa de aço de {mm} mm, automático suíço Sellita SW200-1 b. Foto de grupo da coleção.')
GP='https://www.gearpatrol.com/wp-content/uploads/sites/2/2025/12/Unimatic-Italian-Alps-Collection-Lead.webp'
add('UT5-AS','Modello Cinque Toolwatch "Italian Alps" – edição limitada de 300 peças',GP,'Alpine Sky. Caixa de 36 mm, quartzo VH31A, 300 m. Foto de grupo da coleção (2025).')
add('UT5-GO','Modello Cinque Toolwatch "Italian Alps" – edição limitada de 300 peças',GP,'Glacier White. Caixa de 36 mm, quartzo VH31A, 300 m. Foto de grupo da coleção (2025).')
R.pop('UT5-TANC',None)
FT='https://www.fratellowatches.com/cdn-cgi/image/anim=false/wp-content/uploads/2026/03/Editorial-UT5-TANC-011.jpg'
add('UT5-TANC-A','Modello Cinque Toolwatch – colaboração Nigel Cabourn × The Armoury, edição limitada de 150 peças',FT,'Caixa com Cerakote verde-floresta de 36 × 13,5 mm, quartzo Seiko VH31A, 300 m. 2026.')
add('UT5-TANC-B','Modello Cinque Toolwatch – colaboração Nigel Cabourn × The Armoury, edição limitada de 150 peças',FT,'Caixa com Cerakote azul-marinho de 36 × 13,5 mm, quartzo Seiko VH31A, 300 m. 2026.')
TS='https://mrstateless.com/wp-content/uploads/2025/11/Unimatic_ModelloQuattroU4GMTToddSnyder_1100x667_1.jpg'
add('','Modello Quattro GMT – colaboração Todd Snyder, mostrador preto, edição limitada de 100 peças',TS,'Aço com revestimento preto, 40 × 12 mm, automático GMT Seiko NH34A. 2025. Referência não publicada.')
R['#TS-CREME']=['Modello Quattro GMT – colaboração Todd Snyder, mostrador creme, edição limitada de 250 peças',TS,'Aço, 40 × 12 mm, automático GMT Seiko NH34A. 2025. Referência não publicada.',None]
R['#TS-PRETO']=R.pop('')
add('UT2-NST','','https://masterhorologer.com/wp-content/uploads/2026/03/UNIMATIC-x-Rocky-Mountain-Watches-Modello-Due-Toolwatch-Limited-Edition-1.jpg','Colaboração Rocky Mountain Watches × Natural Selection. Caixa de 38 × 12,7 mm, quartzo VH31A. 2026.')
R['UT2-NST'][1]='https://masterhorologer.com/wp-content/uploads/2026/03/UNIMATIC-x-Rocky-Mountain-Watches-Modello-Due-Toolwatch-Limited-Edition-1.jpg'
R['UT2-NST'][0]='Modello Due Toolwatch – colaboração Rocky Mountain Watches × Natural Selection, edição limitada de 100 peças'
HK='https://wornandwound.com/library/uploads/2021/07/Hodinkee-Unimatic-LE-1.jpg'
add('U1-HGMT','Modello Uno GMT – colaboração Hodinkee, edição limitada de 500 peças',HK,'Caixa de 41,5 mm, automático Sellita SW330-2, bezel bidirecional de 24 h. 2021.')
add('U1-H','',HK,'Caixa de 41,5 × 11,8 mm, automático Sellita SW200, 300 m, bezel de 120 cliques. Edição de 500 peças, 2021. Foto de grupo da coleção.')
add('U2-H','',HK,'Caixa de 38,5 mm, mostrador "California". Edição de 500 peças, 2021. Foto de grupo da coleção.')
WW='https://wornandwound.com/library/uploads/2023/05/Unimatic-x-Huckberry-1.jpg'
for c in ('U4S-HS','U4S-HM','U4S-HG'): add(c,'',WW,'Coleção Earthform (Sandstone, Lichen, Redwood) com a Huckberry, 75 peças de cada. Caixa de 40 × 12,4 mm, automático Sellita SW200. 2023. Foto de grupo da coleção.')
add('U1S-8O','','https://www.classicdriver.com/sites/default/files/styles/article_full/public/article_images/u1s-8o-worn-01.png.jpg','Série 8 "Olive Drab", 400 peças, automático Sellita SW200-1 b. 2023.')
add('U3-8O','','https://www.classicdriver.com/sites/default/files/styles/article_full/public/article_images/u3-8o-worn-01.png.jpg','Série 8 "Olive Drab", 400 peças. 2023.')
add('U1S-PD6-B','','','Caixa de aço de 40 mm (41,5 com o bezel), 600 m, automático Sellita SW200-1, 41 h. 300 peças. 2026.')
add('U1S-PD6-RB','','','Mostrador azul royal. Caixa de aço de 40 mm (41,5 com o bezel), 600 m, automático Sellita SW200-1, 41 h. 300 peças. 2026.')
add('U3S-HS','Modello Tre – colaboração Henry Singer, edição limitada de 36 peças','https://mrstateless.com/wp-content/uploads/2025/05/Unimatic_HenrySinger_ModelloTreU3SHS_1100x667_1.jpg','Cronógrafo automático Sellita SW510 BH b, 62 h. Caixa de aço de 40 × 15,2 mm. 2025.')
MM='https://masterhorologer.com/wp-content/uploads/2024/10/MoMA-UNIMATIC-Modello-Cinque-Limited-Edition-1.jpg'
for s,c in (('B','azul'),('R','vermelho'),('Y','amarelo')):
    add('U5S-MOMA-'+s,f'Modello Cinque – colaboração MoMA Design Store (ponteiro de segundos {c}), edição limitada de 75 peças',MM,'Caixa de aço 316 de 36 mm, automático Sellita SW200-1 b, 41 h. 2024. Foto de grupo.')
add('U3FB-TS','Modello Tre – colaboração Todd Snyder, edição limitada de 100 peças','','Cronógrafo meca-quartz VK64. Caixa monobloco de aço 316L de 40 mm. Foto não aproveitada: a da loja mostra outro modelo.')
add('U3FB-ROPS','Modello Tre Chronograph – edição limitada','https://teddybaldassarre.com/products/u3fb-rops','Visto só no título da página do produto (link da página). Caixa de 40 mm, mostrador preto, ponteiros dourados, pulseira de borracha.')
add('U5S-NS','Modello Cinque – colaboração Luca Nichetto (Nichetto Studio), edição limitada de 30 peças','https://www.designboom.com/wp-content/uploads/2026/01/multicolor-windows-luca-nichetto-watch-UNIMATIC-designboom-1800.jpg','Caixa de aço jateado, automático Sellita SW200-1, janelas coloridas nas horas. 2026.')
add('U1-PD3-B','','https://wornandwound.com/library/uploads/2025/08/Unimatic-Prodivers-7.jpg','2025.')
add('U1S-PD6-B','','https://www.europastar.com/local/cache-gd2/b4/0ae6686c12d160b2d82e9d3840d90a.jpg','')
add('U3-AEG','Modello Tre Impronte – edição limitada de 250 peças','https://www.gearpatrol.com/wp-content/uploads/sites/2/2026/08/U3-Aeb-16x9-Lead-1.webp','Mostrador alumínio. Cronógrafo meca-quartz Seiko VK64 modificado, caixa de 40 mm (41,5 com o bezel). 2026.')
R['U3-AEB'][0]='Modello Tre Impronte – edição limitada de 250 peças'
add('U5S-BL','','https://www.fratellowatches.com/cdn-cgi/image/anim=false/wp-content/uploads/2026/02/Unimatic-Modello-Cinque-U5SBL-12.jpg','')
add('U4S-T-HS','Modello Quattro Titanium GMT – colaboração Henry Singer, edição limitada de 100 peças','https://masterhorologer.com/wp-content/uploads/2023/03/UNIMATIC-x-HENRY-SINGER-Modello-Quattro-U4S-T-HS-1.jpg','Caixa de titânio de 40 mm, automático GMT ETA 2893-2. 2023.')
R['U4S-T-HS'][1]='https://cdn.watchbase.com/watch/unimatic/modello-quattro/u4s-t-hs-93.jpg'
add('U5S-TA','','https://cdn.watchbase.com/watch/unimatic/modello-cinque/u5s-ta-51.jpg','Automático Sellita SW200-1 b.')
add('U5S-AN','','','Caixa de aço com DLC de 36 mm, automático Sellita SW200-1 b. 300 peças, 2024.')
add('U5S-A','','','Caixa de aço escovado de 36 mm, mostrador cinza, automático Sellita SW200-1 b. 300 peças, 2024.')
add('U3-RUF-G','Modello Tre – colaboração RUF × Highsnobiety (85º aniversário da RUF), edição limitada de 100 peças','','Cronógrafo meca-quartz Seiko VK64A. Caixa de aço 316 de 40 mm.')
add('U5S-ML','','http://www.watchgecko.com/cdn/shop/articles/U5S-ML-U5S-ML24.jpg?v=1701852199','')
add('U4-BLB','Modello Quattro All Black DLC – edição limitada de 99 peças','https://monochrome-watches.com/wp-content/uploads/2025/10/Unimatic-Modello-Quattro-U4-BLB-all-black-DLC-2.jpg','Caixa de aço 316L com DLC preto de 40 × 13,7 mm, automático Seiko NH35A. 2025.')
add('U5S-TA2','Modello Cinque "10.15" – colaboração The Armoury (10 anos da Unimatic e 15 da The Armoury), edição limitada de 120 peças','https://www.gearpatrol.com/wp-content/uploads/sites/2/2025/10/unimatic-armoury-1015.webp?w=1920','Caixa de aço escovado de 36 mm, 300 m, automático Sellita SW200-1 b. 2025.')
add('U4-GMT-MMC','Modello Quattro GMT – colaboração Morgan Motor Company','https://monochrome-watches.com/unimatic-modello-quattro-u4-blb-all-black-dlc-automatic-price-introducing/','Visto só no título de um link de matéria na Monochrome (link da página).')
add('U3-MMC','Modello Tre – colaboração Morgan Motor Company, edição limitada','https://masterhorologer.com/2023/11/09/royal-enfield-x-unimatic-modello-quattro-u4-re-limited-edition/','Visto só no título de uma matéria de 21/12/2026 listada na MasterHorologer (link da página).')
add('U4-RE','Modello Quattro – colaboração Royal Enfield, edição limitada de 122 peças','https://masterhorologer.com/wp-content/uploads/2024/01/Royal-Enfield-x-UNIMATIC-Modello-Quattro-U4-RE-Limited-Edition-1.jpg','Caixa de aço 316L jateado de 40 mm, 300 m, automático Seiko NH35A, 41 h. 2023.')
R['U4-RE'][1]='https://masterhorologer.com/wp-content/uploads/2024/01/Royal-Enfield-x-UNIMATIC-Modello-Quattro-U4-RE-Limited-Edition-1.jpg'
R['U4-RE'][0]='Modello Quattro – colaboração Royal Enfield, edição limitada de 122 peças'
add('U1-ML6','','','Caixa de 40 mm, automático Seiko NH35A, 41 h. Lançado em março de 2020.')
R['U1-ML6'][1]='https://cms.gphg.org/uploads/H_Oab_Dd_G2lkaxz_Jh7_Lcvu_907ceab7b9.jpg'
add('U1S-MN','','https://silodrome.com/wp-content/uploads/2023/05/Unimatic-U1S-MN-Watch.jpeg','Aço 316, automático Sellita SW200-1. Edição de 400 peças, 2023.')
R['U1S-MN'][0]='Modello Uno – edição limitada de 400 peças'
GPb='https://www.gearpatrol.com/wp-content/uploads/sites/2/2024/05/'
R['U1S-8BB'][1]=GPb+'Unimatic-Modello-Uno-U1S-8BB-jpg.webp?w=1600'
R['U2S-8BB'][1]=GPb+'unimatic-Modello-Due-U2S-8BB-jpg.webp?w=1600'
R['U4S-8BB'][1]=GPb+'Unimatic-Modello-Quattro-U4S-8BB-jpg.webp?w=1600'
R['U1-PD3-B'][1]='https://monochrome-watches.com/wp-content/uploads/2025/08/Unimatic-Modello-Uno-Prodiver-U1-PD3-B-steel-dive-watch-300m-4.jpg'
R['U1S-T-PD6-B'][1]='https://monochrome-watches.com/app/uploads/2025/08/Unimatic-Modelo-Uno-Prodiver-U1S-T-PD6-B-600m-titanium-dive-watch-1.jpg'
R['U1-FM'][2]='Aço, 40 mm, automático Seiko NH35A. Edição de 400 peças.'
R['U1-EMN'][2]='Mostrador preto fosco, pulseira Horween preta, 300 m.'
R['U3-ULVN'][2]='Cronógrafo meca-quartz Seiko VK64A. Caixa de aço 316L de 40 mm, 300 m. Duas versões: DLC preto (99 peças) e aço "reverse panda" (150 peças). 2023.'
R['U4-TA'][2]='Série Esercito Italiano. Caixa de aço 316 jateado preto de 40 mm, automático Seiko NH35A. 2022.'
