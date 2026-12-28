import json
B='https://alazanwatches.com/cdn/shop/files/'
FN='Horários das orações para cidades do mundo todo, alarmes antes ou depois do chamado, direção da Qibla, calendários islâmico e gregoriano, tela em árabe e inglês.'
AG='resistente à água (grau não informado)'
def pr(p,de,ok): return f'US$ {p}'+(f' (cheio US$ {de})' if de else '')+('' if ok else '; esgotado em 28/12/2026')+'.'
R=[]
def add(mod,base,itens):
    for nome,cod,arq,desc,p,de,ok in itens:
        R.append((f'{mod} – {nome}',cod,B+arq,f'{base} {desc} {pr(p,de,ok)}',p))
S='aço inoxidável'
add('Compass',f'Masculino, digital, caixa quadrada de {S}, 35 × 41,5 mm, pulseira de elos de metal; {AG}.',[
('Black','CPBSXDXM','2_ad91a96d-b586-41a5-b19f-b1e5e37f352b.png','Acabamento preto, tela escura.','65','87',1),
('Silver','CPSSXDXM','1_ed56c0c3-2106-4236-8cce-540baad55f56.png','Acabamento prateado, tela escura.','65','87',1)])
add('Prestige',f'Masculino, digital, caixa de {S} de 42 mm, 11,2 mm de espessura, pulseira de borracha com relevo diagonal, 5 ATM.',[
('Black','PRBRBDXM','2.png','Caixa preta, tela escura.','100','135',0),
('Silver','PRSRBDXM','1_581c337b-74ce-45fb-89c1-3846c3f765f3.png','Caixa prateada, tela escura.','100','135',0)])
add('Dynamic 360',f'Masculino, ponteiros e duas telas digitais, aro com pontos cardeais, caixa de {S} de 44 mm, 14 mm de espessura, 200 g; {AG}.',[
('Silver, pulseira de aço','DTSSXDXM','11_a74cf7aa-baeb-46aa-aaf8-6ab408fd194d.jpg','Caixa prateada, mostrador escuro.','150','200',1),
('Silver, pulseira de borracha','DTSRKDXM','12_b43ba2a0-4667-4a31-85ff-ee4d6213a9d9.jpg','Caixa prateada, mostrador escuro, borracha preta.','140',None,1),
('Black, pulseira de aço','DTBSXDXM','10_00312e07-4bf4-437c-ad82-5a6b5999807f.jpg','Caixa e pulseira pretas.','120',None,1),
('Black, pulseira de borracha','DTBRKDXM','9_8f9ba7bb-9af3-4892-87eb-f91be4ecc191.jpg','Caixa e pulseira pretas.','120',None,1)])
add('Eclipse',f'Feminino, digital, caixa redonda de {S} de 36 mm com aros em degraus, 10 mm de espessura, 140 g, pulseira de couro; {AG}.',[
('Rose Gold','ECRLBLIF','3_776616a0-098c-49c1-b095-18ac906e2571.jpg','Caixa rosé, tela clara, couro marrom.','72','84,99',1),
('Gold','ECGLKLIF','1_8e693afd-5b92-44f8-bee6-3f53d0b07a8d.jpg','Caixa dourada, tela clara, couro preto.','84,99',None,0),
('Gold Two Tone','ECGTLLIF','2_e93ec8ca-56a4-4ef8-ac30-ee67cac8db4b.jpg','Caixa em dourado e prateado, tela clara, couro preto.','84,99',None,0)])
add('Aurora',f'Masculino, ponteiros e três telas digitais, caixa de {S} de 40 mm, 14 mm de espessura, 180 g; {AG}.',[
('Silver, pulseira de aço','AUSSXDXM','1_f4bbd243-0302-411c-a74d-1f091bb1fac1.jpg','Mostrador preto.','110','179,99',0),
('Gold Two Tone, pulseira de aço','AUGTSDXM','7_d42bb744-3653-445c-8c03-e0ba912c1df5.jpg','Dourado e prateado, mostrador preto.','179,99',None,0),
('Silver, pulseira de couro','AUSLBDXM','10_eba1c378-d405-4190-ac0a-67380f705dec.jpg','Mostrador preto, couro marrom.','120',None,0),
('Black, pulseira de couro','AUBLKDXM','13.jpg','Caixa, mostrador e couro pretos.','159,99',None,0)])
add('Vector',f'Unissex (a loja também o lista como masculino), digital, caixa de {S} de 43 mm, 12 mm de espessura, 140 g, anel com pontos cardeais; {AG}.',[
('Silver','VCSCOLIU','11.png','Caixa prateada, tela clara, pulseira caramelo.','100','119,99',1),
('Black','VCBCBDXU','22.png','Caixa preta, tela escura, pulseira preta.','100','119,99',1)])
add('Trail',f'Unissex, esportivo, digital, caixa de plástico de 38 mm, 12 mm de espessura, 120 g, anel com pontos cardeais; {AG}.',[(n,c,a,d,'50','80',1) for n,c,a,d in [
('Black/Grey','TRBGRDXU','1_e2b3810c-1bb5-4ae2-965d-1e03f92f6473.jpg','Preto com detalhes cinza, tela escura.'),
('Black/Green','TRBNRDXU','2_46e7e3e7-c8b6-4bdf-ba27-d025b291b069.jpg','Preto com detalhes verdes, tela escura.'),
('Black/Blue','TRBLRDXU','3_f6c360c4-753c-4e5a-af31-f2b82d345f22.jpg','Preto com detalhes azuis, tela escura.'),
('Black/Orange','TRBORDXU','4_a140b1c6-7877-4b9e-8c9a-7297804feb99.jpg','Preto com detalhes laranja, tela escura.'),
('Blue','TRLLRLIU','5_3e6c751e-92cd-4e59-81d6-54e786ebe5ab.jpg','Azul, tela clara.'),
('Red','TRRRRLIU','6_f1ba7d01-5de3-492b-9d6a-40c3ffae14be.jpg','Vermelho com caixa cinza, tela clara.'),
('Black/Grey, Light Dial','TRBGRLIU','7_b61f561b-ca9b-42e7-91ef-d2a0a3caa2a0.jpg','Preto com detalhes cinza, tela clara.'),
('Grey','TRGGRDXU','9_c8011fcb-7431-48c5-99eb-a8674e5dbe0b.jpg','Cinza, tela escura.'),
('Grey, Light Dial','TRGGRLIU','8_f1ea5e19-6773-496a-9224-7e719322a91f.jpg','Cinza, tela clara.'),
('White','TRWWRLIU','1.png','Branco, tela clara.')]])
EM=f'Feminino, digital, caixa redonda de {S} de 33 mm, cristais no aro e nas alças, 10 mm de espessura, 135 g, pulseira de elos; {AG}.'
add('Empress',EM,[
('Silver','EMSSXDXF','1_db14fac3-5af0-4697-9d29-1219997e7bd1.jpg','Prateado, tela escura.','99,99',None,0),
('Gold','EMGSXDXF','3_29366f1f-5a3e-47eb-a3bc-7740920a28b8.jpg','Dourado, tela escura.','75','99,99',1)])
SO=f'Feminino, digital, caixa de {S} de 36 mm com aro gravado, 12 mm de espessura, 170 g, pulseira de aço; {AG}.'
add('Solara',SO,[
('Gold Two Tone','SRGTSDXF','6_4480d7a9-bed0-4320-805c-0572a8636834.jpg','Dourado e prateado, tela escura.','139,99',None,1),
('Silver','SRSSXDXF','2_27a8da6c-a5f7-446d-8847-34bd7be97694.jpg','Prateado, tela escura.','139,99',None,0)])
add('Transit',f'Masculino, digital, caixa em formato de barril de {S}, 36 mm, 12 mm de espessura, 170 g; {AG}.',[
('Silver, pulseira de aço','TSSSXDXM','1_e3ca57f8-567a-4997-a090-290efaaca0bd.jpg','Tela escura.','68','84,99',1),
('Silver, pulseira de couro','TSSLKLIM','4_5b000f91-9d64-483b-a61e-a6b87ff26289.jpg','Tela clara, couro preto.','69,99',None,0)])
add('Orbit feminino',f'Digital, caixa e fecho de {S}, 36 mm, 10,5 mm de espessura, 160 g; {AG}.',[
('Rose Gold, pulseira de aço','ORRSXLIF','5_537666d2-e2b7-4aef-8a23-46854f529049.jpg','Rosé, tela clara.','64,99',None,1),
('Silver, pulseira de aço','ORSSXDXF','2_25460e40-b0bb-48cc-bc71-1c2f5cf1d983.jpg','Prateado, tela escura.','64,99',None,0),
('Silver, pulseira de couro marrom','ORSLBLIF','7_37a34173-55b9-414f-979a-4dde474f8ad6.jpg','Prateado, tela clara.','64,99',None,0)])
add('Orbit masculino',f'Digital, caixa de {S} de 38 mm, 12 mm de espessura, 170 g, pulseira de aço; {AG}.',[
('Silver, Light Dial','ORSSXLIM','1_18fd1547-7bbb-4b73-bf27-7b72ccc819f4.jpg','Prateado, tela clara.','55','64,99',1),
('Silver','ORSSXDXM','2_6c3d3cd5-2810-4367-9496-6f97b7011a07.jpg','Prateado, tela escura.','64,99',None,0),
('Black','ORBSXDXM','7_025c996d-7349-4c97-80fd-f14027b5eff7.jpg','Preto, tela escura.','64,99',None,0)])
add('Meridian',f'Masculino, ponteiros sobre tela digital, caixa de {S} de 42 mm, 14 mm de espessura, 180 g, pulseira de couro; {AG}.',[
('Silver','MDSLBLIM','1.jpg','Caixa prateada, tela clara, couro marrom.','120','160',1),
('Black','MDBLKDXM','8.jpg','Caixa, tela e couro pretos.','120','160',1)])
R=[(n.replace('caixa e fecho','caixa'),c,u,e.replace('caixa e fecho','caixa'),p) for n,c,u,e,p in R]
assert len(R)==41 and len({r[1] for r in R})==41 and len({r[2] for r in R})==41
med=sum(float(r[4].replace(',','.')) for r in R)/41; print('média US$',round(med,2),'R$',round(med*5.648306))
IG='https://www.instagram.com/p/'
V=' Visto só no Instagram oficial (link da publicação); cor descrita pela foto.'
HZ=f'Feminino, retangular, ponteiros e telas digitais, caixa de {S} de 30 mm, 14 mm de espessura, 180 g, pulseira de aço.'
FORA=' Saiu da loja; uma cópia antiga da página de produtos no buscador trazia o preço de US$ {}.'
X=[('Horizon – prateado','DYffQhRs6Pt',HZ+' Mostrador claro.'+FORA.format('249,99')+V),
('Horizon – rosé e prateado','DXyox5FDDWN',HZ+' Mostrador claro com telas escuras.'+FORA.format('249,99')+V),
('Halo – dourado','DYKIBUJCIVJ',f'Feminino, digital, caixa de {S} de 38 mm, 12 mm de espessura, 175 g, pulseira de aço, tela escura.'+FORA.format('199,99')+V),
('Empress – dourado e prateado','DXtnuaiDIru',EM.replace('; '+AG,'')+' Dois tons, tela escura.'+V),
('Solara – prateado, tela clara','DX_gzyciMQM',SO.replace('; '+AG,'')+V),
('Solara – rosé e prateado, tela clara','DX_gzyciMQM',SO.replace('; '+AG,'')+V),
('Solara – dourado, tela clara','DX_gzyciMQM',SO.replace('; '+AG,'')+V),
('Vector – prateado, pulseira laranja','DX_oTdbiE7j',f'Unissex, digital, caixa de {S} de 43 mm, 12 mm de espessura, 140 g, tela clara.'+V)]
with open('dados_Alazan.txt','w',encoding='utf-8') as f:
    for n,c,u,e,_ in R: f.write('|'.join((n,c,u,e))+'\n')
    for n,k,e in X: f.write('|'.join((n,'',IG+k+'/',e))+'\n')
D='https://alazanwatches.com/'
prod={'meridian-dual-time-mens-watch-1':2,'orbit-digital-mens-watch':3,'orbit-digital-womens-watch':3,'transit-digital-mens-watch':2,'solara-digital-women':2,'empress-digital-womens-watch':2,'trail-digital-unisex-watch':10,'vector-digital-unisex-watch':2,'aurora-analog-digital-mens-watch':4,'eclipse-digital-womens-watch':3,'dynamic-360-digital-analog-mens-watch':4,'prestige-digital-mens-watch':2,'compass-digital-mens-watch':2}
assert sum(prod.values())==41
F=[{'url':D+'products/'+h,'passada':1,'novos':n} for h,n in prod.items()]
F+=[{'url':D+u,'passada':1,'novos':0} for u in ('','products.json','sitemap.xml','collections/all','collections/best-sellers','collections/womens-watches','collections/mens-watches','collections/new-arrivals','pages/about-us','pages/contact','pages/terms-of-service','pages/shipping-and-delivery','pages/returns-and-refunds','pages/prayer-times-alazan-watches','blogs/news')]
json.dump({'marca':'Alazan','usa_codigos':True,'logo':'','site_bloqueado':'Não – alazanwatches.com abriu normalmente no navegador (Chrome) em 28/12/2026, inclusive products.json','vermelho':False,'grande':False,'complemento':False,
'so_site_oficial':{'dominio':'alazanwatches.com','motivo':'7 buscas em inglês e árabe (nome, modelos, empresa, Jordânia, avaliações, Horizon/Halo) só trouxeram o próprio site e relógios de mesmo nome de fabricantes de Shenzhen, sem ligação confirmada'},
'observacoes':'41 versões da loja oficial, todas com o código (SKU) da loja e foto de frente, e 8 que só aparecem no Instagram oficial @alazanwatches (26 publicações vistas): Horizon (2), Halo, Empress dois tons, Solara (3) e Vector laranja, sem código e com o link da publicação. Horizon (US$ 249,99) e Halo (US$ 199,99) saíram da loja; ficou uma cópia antiga no buscador.','fontes':F},open('marca_Alazan.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
I=('Cinco vezes por dia, um chamado convida os muçulmanos a rezar. Em árabe, ele se chama al-adhan, e é daí que vem o nome da Alazan, escrito nos dois alfabetos ao lado de uma mesquita no logo. A marca é nova: os primeiros relógios entraram na loja em novembro de 2025, e o perfil no Instagram, com base na Jordânia, é do mês seguinte. Quem está por trás dela, a marca ainda não contou.\n\n'
'A ideia é saber a hora da oração sem depender do celular. Os relógios já vêm com os horários de cidades do mundo todo, tocam antes ou depois de cada chamado e mostram a direção de Meca, para onde se reza. Também trazem o calendário islâmico, a idade da lua e um marcador que guarda o último versículo lido do Alcorão.\n\n'
'A coleção tem treze modelos, de cerca de R$ 280 a R$ 1.020. O Trail é o esportivo, em dez combinações de cores. O Dynamic 360 junta ponteiros, duas telas digitais e um aro com os pontos cardeais. O Empress, feminino, tem cristais em volta da tela, e o Transit segue o formato de barril dos relógios antigos. Os mais novos são o Prestige e o Compass, que chegaram à loja em dezembro de 2026.')
J=('Dynamic 360 — ponteiros e duas telas digitais, 44 mm; US$ 120 a 150\n\nMeridian — ponteiros sobre tela digital, 42 mm; US$ 120\n\nAurora — ponteiros e três telas, 40 mm; US$ 110 a 179,99\n\nPrestige e Compass — os mais novos (dezembro de 2026), digitais; US$ 100 e US$ 65\n\nTrail — esportivo de plástico, 38 mm, dez cores; US$ 50\n\nVector — 43 mm; US$ 100\n\nOrbit (masculino e feminino), Transit, Eclipse, Empress e Solara — digitais de aço; US$ 55 a 139,99')
M=('B (Jordânia) vem do "Sobre esta conta" do Instagram oficial (conta com base na Jordânia, criada em dezembro de 2025, verificada em maio de 2026); o site não informa o país nem a cidade da marca, por isso C fica vazia. O rodapé do site traz a empresa East Heritage LLC, em 30 N Gould St, Sheridan, Wyoming (EUA), endereço usado só para registro de empresas, e o WhatsApp é de número dos EUA. '
'Fundador não divulgado. F: média das 41 versões da loja (US$ '+f'{med:.2f}'.replace('.',',')+' × 5,648306, câmbio de 27/12/2026), com os preços de promoção de 28/12/2026. Início da loja pela data dos produtos (26/11/2025). 5 ATM só é informado para o Prestige; nos outros, o site diz apenas "water resistant"; vidro não informado. '
'Há relógios de oração "ALAZAN" da Shenzhen Jiayi Technology e de outros fabricantes de Shenzhen (Alibaba, Made-in-China); ligação não confirmada. "Dynamic 360" também é nome de um modelo da Al Fajr (WH-24), outra marca. Fontes: alazanwatches.com (loja, products.json, sobre, contato, termos, envios, página de horários) e Instagram @alazanwatches.')
json.dump({'data':'2026-12-28','prefixo':'Dados preenchidos a pedido do usuário','celulas':{'Alazan':{'B':'Jordânia','D':'Relógios digitais para muçulmanos, com horários das orações, alarmes e direção de Meca','E':1,'F':round(med*5.648306),'G':'alazanwatches.com','I':I,'J':J,'K':B+'Logo-removebg.png?v=1772048744','M':M}}},open('lote_Alazan.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
json.dump([{'A':'Alazan','H':'@alazanwatches','M':'Incluída a pedido do usuário em 28/12/2026 (marca seguida pela @relogioteca que ainda não estava na planilha).'}],open('novas.json','w',encoding='utf-8'),ensure_ascii=False)
print(len(I),len(X))
