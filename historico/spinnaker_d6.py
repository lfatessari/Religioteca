from base_spin import *
L='https://longislandwatch.com/cdn/shop/files/'
MH='https://masterhorologer.com/2022/04/08/spinnaker-cahill-300-automatic-43mm-reference-sp-5096/'
C3='NH35, 43 mm, 13,6 mm, 300 m.'
add('SP-5096-66-HH','Cahill 300 Canberra – edição limitada de 600 peças Help for Heroes','https://spinnaker-watches.com/products/cahill-300-automatic-help-for-heroes-limited-edition-canberra-sp-5096-66-hh','Automático com data, 43 mm, 13 mm, 300 m, mostrador branco. Foto: link da página do site oficial.')
add('SP-5096-55-HH','Cahill 300 Lancelot – edição limitada de 600 peças Help for Heroes','https://spinnaker-watches.com/products/cahill-300-automatic-help-for-heroes-limited-edition-lancelot-sp-5096-55-hh','Automático com data, 43 mm, 13 mm, 300 m, mostrador preto. Foto: link da página do site oficial.')
add('SP-5096-77-HH','Cahill 300 Invincible – edição limitada de 600 peças Help for Heroes','https://spinnaker-watches.com/products/cahill-300-automatic-help-for-heroes-limited-edition-invincible-sp-5096-77-hh','Foto: link da página do site oficial.')
add('SP-5125-11','Cahill 300 Calamar Red – edição limitada de 300 peças MCS (Marine Conservation Society)','https://www.ablogtowatch.com/wp-content/uploads/2023/06/Spinnaker-Cahill-300-Automatic-MCS-Limited-Edition-21.jpg','NH35, 43 mm, 13 mm, 300 m, mostrador vermelho com lula-gigante.')
add('SP-5096-01','Cahill 300 Carbon',L+'SP-5096-01-zoom__17756.1651591219.1280.1280_1200x1200.jpg?v=1779791168',C3+' Mostrador preto texturizado.')
add('SP-5096-04','Cahill 300 Malbec',L+'SP-5096-04-zoom__57814.1651591466.1280.1280_1200x1200.jpg?v=1779791169',C3+' Mostrador bordô.')
R['SP-5096-02'][1]=L+'SP-5096-02-zoom__66417.1651591325.1280.1280_1200x1200.jpg?v=1779791173'; R['SP-5096-02'][2]=C3+' Mostrador azul.'
add('SP-5096-33','Cahill 300 Stone Green','https://www.seriouswatches.com/cdn/shop/products/SPI186SP-5096-332_600x.png?v=1670269349',C3+' Safira.')
for r,n in [('SP-5096-03','Cahill 300 Forest Green'),('SP-5096-11','Cahill 300 Classic Black'),('SP-5096-22','Cahill 300 Oxford Blue'),('SP-5096-44','Cahill 300 Black Gold')]:
    add(r,n,MH,C3+' Visto só na lista de referências da matéria da Masterhorologer (link da matéria).')
J='https://assets.jamtangan.com/images/product/spinnaker/'
B='NH35, 42 mm, 15 mm, 180 m, mostrador de carbono.'
add('SP-5111-11','Bradner Bascom Steel Carbon – edição limitada de 600 peças',J+'SP-5111-11/1l_800x800.jpg',B)
add('SP-5111-33','Bradner Bascom Stealth Carbon – edição limitada de 600 peças',J+'SP-5111-33/1l_800x800.jpg',B+' Caixa e pulseira com IP preto.')
add('SP-5111-22','Bradner Bascom Medallion Carbon – edição limitada de 600 peças',J+'SP-5111-22/1l_800x800.jpg',B+' Caixa e pulseira com IP dourado.')
BL='NH35, 42 mm, 14,7 mm, 180 m, safira abaulada, estilo compressor.'
add('SP-5062-LIW22','Bradner Compressor Burnt Orange – edição limitada de 50 peças, colaboração Islander (Long Island Watch)',L+'SP-5062-LIW22-01__96450.1693495028.1280.1280_1200x1200.jpg?v=1779791324',BL)
add('SP-5062-LIW11','Bradner Compressor Blue and Orange – edição limitada de 50 peças, colaboração Islander (Long Island Watch)',L+'SP-5062-LIW11-01__48437.1693495093.1280.1280_1200x1200.jpg?v=1779791323',BL)
add('SP-5072-02','Hull Riviera Black Champagne Gradient','https://keepthetime.com/?p=131701','NH35, caixa almofadada preta de 42 mm, 15 mm, 100 m. Foto: link da página da Keep The Time.')
add('SP-5072-03','Hull Riviera Green','https://watchard.com/media/catalog/product/z/e/zegarek-meski-spinnaker-hull-riviera-automatic-sp-5072-03_0.jpg','NH35A, 42 mm, 100 m.')
W='https://www.ablogtowatch.com/introducing-the-spinnaker-wreck-watch-collection'
add('SP-5065-01','Wreck Black (2019)','https://www.ablogtowatch.com/wp-content/uploads/2019/04/Spinnaker-Wreck-23.jpeg','NH35, 43 mm, 14,5 mm, 100 m, safira, caixa envelhecida prateada, pulseira de couro marrom.')
for r,n,c in [('SP-5065-02','Wreck Slate Blue (2019)','mostrador e bezel azul-ardósia, pulseira de couro azul'),('SP-5065-03','Wreck Green Bronze-tone (2019)','mostrador e bezel verdes, caixa envelhecida rosé'),('SP-5065-04','Wreck Black Grey Bronze-tone (2019)','mostrador preto, bezel cinza, caixa envelhecida rosé')]:
    add(r,n,W,'NH35, 43 mm, 100 m, '+c+'. Foto: link da matéria da aBlogtoWatch (mostra os quatro).')
