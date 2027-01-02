import json
T='/home/claude/trabalho/'
VD='https://vostradesigns.com/cdn/shop/files/'; RZ='https://rzewatches.com/cdn/shop/files/'
FR='https://www.fratellowatches.com/cdn-cgi/image/anim=false/wp-content/uploads/'
vec='Cronógrafo de aço 316L de 40 mm, 13 mm de espessura, movimento meca-quartz Seiko VK63, safira, 100 m, pulseira de aço. Mostrador '
alt='Digital de caixa translúcida de bio-resina de 42 mm com fundo de aço, safira, módulo RZE-8080 com segundo fuso, cronômetro, contagem regressiva e alarmes, luz azul-esverdeada, 100 m, pulseira de silicone. '
ves=' Relógio-anel digital de aço, 20 mm, vidro mineral, hora e data, 50 m. Foto do conjunto da coleção (a marca não mostra foto separada desta versão).'
F1=RZ+'Formation_1_1800x1800.jpg?v=1796456346'
def w(n,l):
    open(T+f'dados_{n}.txt','w').write('\n'.join('|'.join(x) for x in l)+'\n')
w('Vostra',[
('Vector Gamma Grey','',VD+'VOSTRA-2nd-batch-TITLE-GREY.jpg?v=1739138310',vec+'cinza fosco. Lançado em fevereiro de 2025.'),
('Vector Electro Yellow','',VD+'VOSTRA-2nd-batch-TITLE-YELLOW.jpg?v=1739138378&width=3000',vec+'amarelo fosco. Lançado em fevereiro de 2025.'),
('Vector Atomic Blue','',VD+'VOSTRA-2nd-batch-TITLE-BLUE-corrected.jpg?v=1739138436&width=3000',vec+'azul fosco. Lançado em fevereiro de 2025.'),
('ALT-8080 Mist','VOS-ALT-8080-CLEAR',RZ+'2.1720.png?v=1795717556&width=1080',alt+'Cor cinza-claro translúcido. 2026.'),
('ALT-8080 Smoke','VOS-ALT-8080-SMOKE',RZ+'2.1712.png?v=1795717591&width=1080',alt+'Cor preta translúcida. 2026.'),
('ALT-8080 Purple','VOS-ALT-8080-PURPLE',RZ+'2.1735.png?v=1795717576&width=1080',alt+'Cor roxa translúcida. 2026.'),
('Vesta Starforge Silver','',F1,'Todo prateado.'+ves),
('Vesta Void Signet','',F1,'Prateado com preto.'+ves),
('Vesta Nebula Splash','',F1,'Prateado com turquesa.'+ves),
('Vesta Stellar Fusion','',F1,'Dois tons.'+ves),
('Vesta Radiant Pulse','',F1,'Todo dourado.'+ves),
('Vesta Cosmic Eclipse – edição limitada de 50 peças','',F1,'Todo preto, vendido só no conjunto Formation Pack.'+ves),
('Vesta Astral Nexus – edição limitada de 2 peças','',F1,'Luneta com 36 diamantes, sorteada nas caixas-surpresa.'+ves),
])
vx='Hora saltante 12/24 h com módulo próprio sobre o automático suíço Soprod Newton P092, 44 h de reserva. Caixa decagonal de aço 904L de 41,4 mm com fundo de titânio, 12,2 mm de espessura, safira, 120 m. Pulseira de aço integrada ou de Alcantara. Entregas previstas para fevereiro de 2027. Mostrador '
V='https://voxelwatches.com/cdn/shop/files/'
w('Voxel',[
('Meridion VX01-E Silver Star – edição limitada de 60 peças','',V+'greey.jpg?v=1798479990&width=1200',vx+'prateado raiado.'),
('Meridion VX01-E Charcoal Black – edição limitada de 120 peças','',V+'black.jpg?v=1798480105&width=1200',vx+'cinza-carvão.'),
('Meridion VX01-E Electric Blue – edição limitada de 120 peças','',V+'Bleu.jpg?v=1798480049&width=1200',vx+'azul-elétrico.'),
])
h='Corda manual Sellita SW216-1 com certificado COSC, pequenos segundos. Aço 316L de 37,5 mm, 9,8 mm de espessura, safira, 120 m. Primeira série numerada de 300 peças, 100 por cor (2024). '
v='Mergulhador automático Sellita SW300-1b com certificado COSC, 56 h de reserva. Aço 316L de 39 mm, 9,34 mm de espessura, luneta de cerâmica, safira, 200 m. Lançado em janeiro de 2026; o site fala em 300 peças. Mostrador '
w('VPC_Watch',[
('Type 37HW Dove Grey','','https://watchesbysjx.com/wp-content/uploads/2024/02/VPC-Type-37HW-Hero-Grey.jpg',h+'Mostrador cinza. Esgotado em junho de 2025.'),
('Type 37HW Delft Blue','',FR+'2024/03/VPC-Type-37HW-6.jpg',h+'Mostrador azul. Esgotado em agosto de 2026.'),
('Type 37HW Forest Green','',FR+'2024/03/VPC-Type-37HW-3.jpg',h+'Mostrador verde. Esgotado em junho de 2026; as 20 últimas viraram o Type 37MOD.'),
('Type 37MOD – edição limitada de 20 peças','','https://vpcwatch.co/wp-content/uploads/2026/09/VPC-Type-37-HW-Sodalite-Dial-17-1920x1080.jpg','Type 37HW modificado com mostrador de pedra sodalita, sem marcadores de hora. Corda manual Sellita SW216-1 com certificado COSC. Aço 316L de 37,5 mm, 120 m. Acompanha o mostrador verde original.'),
('Type 39VM Graphite','',FR+'2026/01/VPC-Type-39VM-Hig-Res-11-scaled.jpg',v+'preto fosco.'),
('Type 39VM Frost','',FR+'2026/01/VPC-Type-39VM-Hig-Res-12-scaled.jpg',v+'branco-prateado.'),
])
def cfg(n,marca,fontes,obs,**k):
    d=dict(marca=marca,usa_codigos=False,logo='',site_bloqueado='',vermelho=False,grande=False,complemento=False,observacoes=obs,fontes=[dict(url=u,passada=1,novos=q) for u,q in fontes],**k)
    json.dump(d,open(T+f'marca_{n}.json','w'),ensure_ascii=False,indent=1)
z=lambda *a:[(u,0) for u in a]
ks='https://www.kickstarter.com/projects/vostradesigns/vostra-vector-a-chronograph-designed-for-us/description'
abt='https://www.ablogtowatch.com/hands-on-affordable-horological-fun-with-the-vostra-vesta-ring-watch/'
gp='https://www.gearpatrol.com/watches/rze-vostra-alt-8080-digital-watch/'
tt='https://timeandtidewatches.com/vostra-vector-micro-mondays/'
rob='https://www.robbieandwatches.co.uk/single-post/introducing-vostra-alt-8080-a-different-kind-of-digital'
tb='https://www.thetimebum.com/2025/02/introducing-the-vostra-vector.html'
gg='https://vostradesigns.com/products/gamma-grey'; vv='https://vostradesigns.com/pages/vostra-vesta'; col='https://rzewatches.com/collections/vostra'
aeon='https://www.aeonzegarki.com/VOSTRA-DESIGNS/pr/26'
cfg('Vostra','Vostra',[(gg,3)]+z('https://vostradesigns.com/pages/designing-the-vector')+[('https://vostradesigns.com/products/vostra-vesta',6)]+z(vv)+[(col,3)]+z('https://rzewatches.com/pages/vostra')+[('https://rzewatches.com/products/vesta-ring',1)]+z('https://rzewatches.com/products/alt-8080-purple','https://rzewatches.com/products/alt-8080-smoke','https://rzewatches.com/products/alt-8080-clear',gp,tt,'https://thecalibratedwrist.com/2025/02/14/the-vostra-vector-retro-futurism-at-an-affordable-price/','https://hiconsumption.com/watches/vostra-designs-vector-mecha-quartz-chronograph/',abt,'https://www.aeonzegarki.com/Untitled-product-p639',ks,rob,tb,'https://shop.watchpoint.com.au/products/vostra-vesta-blind-box',aeon),
"Relógios gravados em 02/01/2027 (13): 3 Vector, 3 ALT-8080 e 7 relógios-anel Vesta. Só o ALT-8080 tem código na loja. Corrigido: H @vostrawatches → @vostradesigns (Instagram ligado no site oficial); I, texto genérico trocado pelos fatos confirmados; J 'Coleções de design contemporâneo' → os três modelos. Só anotado: vostradesigns.com agora redireciona para rzewatches.com/pages/vostra, e a loja atual fica no site da RZE. As tiragens do Cosmic Eclipse (50) e do Astral Nexus (2) são do aBlogtoWatch. Os 7 Vesta usam a mesma foto do conjunto. A página do Vector mostra um espaço 'XXX' com imagem de mistério, sem nome nem venda: não entrou.",
correcoes={'H':'@vostradesigns',
'I':'A Vostra, ou Vostra Designs, é a marca irmã da RZE, de Singapura: foi criada pela mesma equipe para fazer relógios mais ligados ao design e à brincadeira. O nome quer dizer "sua", em italiano.\n\nA estreia foi o Vector, um cronógrafo de inspiração retrô com movimento meca-quartz Seiko VK63, lançado no Kickstarter em 14 de fevereiro de 2025 em três cores. Depois veio o Vesta, um relógio digital em forma de anel, vendido em caixas-surpresa. Em dezembro de 2026 a marca apresentou o ALT-8080, um digital de caixa translúcida com vidro de safira, por US$ 119, vendido na loja da RZE.',
'J':'Vector — cronógrafo meca-quartz Seiko VK63 de 40 mm; US$ 279\n\nALT-8080 — digital translúcido com safira e 100 m; US$ 119\n\nVesta — relógio-anel digital em caixa-surpresa; US$ 69,99'},
correcoes_fontes={'H':[gg,vv],'I':[gp,abt,tt,ks,tb,rob,col,'https://thecalibratedwrist.com/2025/02/14/the-vostra-vector-retro-futurism-at-an-affordable-price/'],'J':[gg,col,'https://rzewatches.com/products/vesta-ring']})
terms='https://voxelwatches.com/pages/terms-and-conditions'; about='https://voxelwatches.com/pages/voxel-about'
import openpyxl,pickle
R,M=pickle.load(open('/home/claude/trab/p.pkl','rb'))
I=next(r for r in M if r[0]=='Voxel')[8]; alvo=' [⚠️ a confirmar: design baseado em Lyon]'; assert alvo in I
cfg('Voxel','Voxel',[('https://voxelwatches.com/',3)]+z('https://voxelwatches.com/collections/meridion','https://voxelwatches.com/pages/meridion','https://voxelwatches.com/pages/voxel-reveal-landing','https://voxelwatches.com/pages/find-us','https://voxelwatches.com/fr/blogs/articles/voxel-enters-independent-watchmaking-with-the-meridion-and-its-12-24-jumping-display',terms,about,'https://voxelwatches.com/products/meridion-silver-star-dial','https://voxelwatches.com/policies/privacy-policy','https://oracleoftime.com/voxel-debut-meridion-vx01-e/','https://www.wristenthusiast.com/latest/hands-on-review-voxel-meridion-vx01-e','https://thecalibratedwrist.com/2026/09/02/voxel-meridion-vx01-e-hands-on/','https://www.dialicious.com/en/voxel/meridion_vx01-e','https://monochrome-watches.com/buying-guide-independent-watchmaking-marcu-initial-neode-n01-voxel-meridion-atelier-pieters-tourbillon-alexandre-martin-1965-specs-pics-price/','https://whowatchwear.com/voxel-meridion-vx01-e-debuts-with-a-jumping-12-and-24-hour-display/'),
"Relógios gravados em 02/01/2027 (3, as três cores do único modelo). A marca não publica código. Corrigido em I: saiu o aviso sobre Lyon, porque os termos do site oficial dão o endereço em Lyon. Ainda a verificar: o site mostra preço único de € 3.000 com impostos; a imprensa dá € 2.500 (Alcantara) e € 2.850 (aço), sem impostos.",
correcoes={'I':I.replace(alvo,' A empresa fica em Lyon, na França.')},correcoes_fontes={'I':[terms]})
va='https://vpcwatch.co/the-archives/'; v39='https://vpcwatch.co/product/type-39vm-ultra-thin-dive-watch/'; v37m='https://vpcwatch.co/product/type-37mod/'; v37='https://vpcwatch.co/product/type-37hw/'
cfg('VPC_Watch','VPC Watch',[('https://vpcwatch.co/shop/',0),(va,3),(v37,0),('https://vpcwatch.co/product/type-39vm-coming-soon/',2),(v39,0),(v37m,1)]+z('https://vpcwatch.co/about/','https://vpcwatch.co/faq/','https://timeandtidewatches.com/vpc-type-37hw-introducing/','https://monochrome-watches.com/first-look-vpc-venustas-per-constantiam-type-37hw-thomas-van-straaten-sellita-sw216-top-grade-gada-go-anywhere-do-anything-live-pics-specs-price/','https://watchesbysjx.com/2024/03/vpc-type-37hw.html','https://coolhunting.com/design/vpcs-debut-wristwatch-the-type-37hw/','https://threequarterplate.com/blog/vpc-type-39vm-graphite-dial/','https://wornandwound.com/a-watch-writer-creates-his-ultimate-go-anywhere-do-anything-watch-with-the-vpc-type37hw/','https://timenews.app/introducing-the-vpc-type-39vm/','https://threequarterplate.com/blog/vpc-type-37hw-dove-grey/','https://monochrome-watches.com/vpc-type-39vm-thinnest-200m-automatic-dive-watch-on-market-price-introducing/','https://hiconsumption.com/watches/vpc-type-39vm-200m-dive-watch/','https://wornandwound.com/vpc-introduces-the-type-39vm-an-uncommonly-thin-dive-watch/','https://www.fratellowatches.com/introducing-the-impressive-vpc-type-39vm/','https://www.fratellowatches.com/introducing-the-vpc-type-37hw/'),
"Relógios gravados em 02/01/2027 (6). A marca não usa códigos. Corrigido em J: o Type 39VM usa Sellita SW300-1b com certificado COSC, não STP 6-15; preços em euros, como no site; entrou o Type 37MOD. Ainda a verificar: tiragem do Type 39VM (o site diz 300 peças; Fratello e Monochrome, de 300 a 500); as fotos do Type 37HW Delft Blue e Forest Green foram ligadas à cor pela posição no texto da Fratello.",
correcoes={'J':'Type 37HW — Sellita SW216-1 de corda manual, COSC, 37,5 mm; € 2.479 sem impostos\n\nType 39VM — mergulhador automático de 200 m, Sellita SW300-1b, COSC, 39 mm; a partir de € 2.768 sem impostos\n\nType 37MOD — 20 peças com mostrador de sodalita; € 2.779 sem impostos'},
correcoes_fontes={'J':[v37,v39,v37m]})
json.dump({"data":"2027-01-02","prefixo":"Passada única","celulas":{
"Vostra":{"B":"Singapura","C":"Cingapura","M":"B e C: a página da própria marca no Kickstarter dá 'Singapore, Singapore'; a Gear Patrol a descreve como irmã da RZE, de Singapura."},
"Voxel":{"B":"França","C":"Lyon","H":"@voxel.watches","K":"https://voxelwatches.com/cdn/shop/files/logo-light.png?v=1779284979&width=200","M":"B e C: termos do site oficial (VOXEL WATCHES, 88 Boulevard des Belges, Lyon, França); os relógios são montados na Suíça. H: rodapé do site oficial. K: logo do cabeçalho do site oficial (versão clara, pode sumir em fundo branco)."},
"VPC Watch":{"K":"https://threequarterplate.com/assets/images/logos/vpc.png","M":"K: o site oficial não entrega o arquivo do logo na leitura; foi usado o logo da marca publicado pela revista Three-Quarter Plate."},
"Voutilainen":{"M":"Mesma marca da linha Kari Voutilainen (mesmo site e mesmo Instagram), que já tem 109 relógios na aba Relógios. Não foi pesquisada de novo."}}},
open('/home/claude/trab/lote_1645.json','w'),ensure_ascii=False,indent=1)
