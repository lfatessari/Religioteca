# (nome, codigo, img, caracteristicas)
OF=lambda r: f"https://viceroy.es/cdn/shop/files/{r}.jpg?width=1200"
CM="https://viceroy.es/en/collections/mens-watches"
CA="https://viceroy.es/en/collections/analog-watches-for-men"
CS="https://viceroy.es/en/collections/sports-watches-for-men"
CW="https://viceroy.es/en/collections/women-watches"
CK="https://viceroy.es/en/collections/childrens-watches"
CG="https://viceroy.es/en/collections/girl-watches"
CSW="https://viceroy.es/en/collections/smart-watches-for-women"
R=[]
def a(n,c,i,e=''): R.append((n,c,i,e))
V="Visto só no título da página da coleção no site oficial (link da página). "
# --- oficiais com foto ---
for r,d in [('41116-09','luneta de eco-cerâmica branca, pulseira de silicone branca'),('41116-69','eco-cerâmica turquesa, pulseira de silicone turquesa'),('41116-99','eco-cerâmica violeta, pulseira de silicone violeta'),('41116-59','luneta de eco-cerâmica preta, pulseira de silicone preta')]:
    a('Eco Cerâmica',r,OF(r),f'Caixa de aço, {d}, 5 ATM, quartzo. Coleção ecológica do site oficial.')
for r in ['401345-37','401345-17']:
    a('Ecosolar',r,OF(r),'Relógio masculino solar, caixa de aço reciclado, pulseira vegana.')
for r,d in [('46869-67','aço IP verde'),('46869-57','aço IP preto'),('46869-47','aço IP marrom, bracelete dourado'),('46867-57','aço IP preto e cinza'),('46867-37','aço IP azul'),('401507-17','bicolor IP cinza'),('401507-37','bicolor IP azul')]:
    a('Abraham Mateo',r,OF(r),f'Coleção do cantor Abraham Mateo. {d[0].upper()+d[1:]}.')
a('Abraham Mateo','46871-17','https://relojeriaroldan.com/en/viceroy-watches/28177-reloj-viceroy-automtico-acero-ip-marrn-brazalete.html','Coleção do cantor Abraham Mateo. Automático, aço IP marrom bicolor, bracelete. Visto só em página de loja sem foto (link da página).')
for r,d in [('401501-57','IP preto, pulseira de silicone'),('401505-67','IP verde, pulseira de silicone'),('401503-97','IP rosé')]:
    a('Abraham Mateo',r,CA,V+f'Coleção Abraham Mateo, {d}.')
for r,d in [('401509-57','bicolor aço e IP dourado, 10 ATM'),('401509-47','bicolor aço e IP rosé, 10 ATM'),('401509-37','aço, 10 ATM'),('401511-17','bicolor aço e IP rosé'),('401511-57','bicolor aço e IP preto'),('401511-67','aço, bracelete maciço, 10 ATM'),('46863-87','bicolor aço e IP marrom, 20 ATM'),('46863-57','aço, bracelete maciço, 20 ATM'),('46863-37','aço e IP preto, 20 ATM'),('46865-37','bicolor aço e IP azul, 20 ATM'),('46865-57','aço e IP preto, bracelete maciço, 20 ATM'),('46865-67','aço, 20 ATM'),('46859-57','bicolor aço e IP preto, pulseira de silicone'),('46859-07','bicolor aço, IP rosé e preto, pulseira de silicone'),('45123-17','aço e IP cinza, pulseira de couro com costura laranja'),('45123-37','bicolor aço e IP azul, pulseira de couro com costura azul'),('45129-57','aço, 10 ATM, bracelete de aço'),('45129-87','bicolor aço e IP rosé, bracelete IP dourado'),('401479-17','aço, mostrador cinza, data'),('401479-57','aço, mostrador preto, data, 10 ATM'),('401449-34','aço, 5 ATM, pulseira de couro preta'),('401449-64','aço IP dourado, 5 ATM, pulseira de couro verde'),('401457-37','bicolor aço e IP azul, 20 ATM'),('401457-67','bicolor aço e IP verde, 20 ATM'),('401493-05','aço IP dourado, mostrador branco'),('401493-55','aço, mostrador preto, 5 ATM'),('401493-65','aço, mostrador verde')]:
    a('Masculino',r,OF(r),f'Relógio masculino da coleção atual do site oficial: {d}.')
for r,d in [('41185-95','aço'),('41185-55','aço e IP preto'),('41185-25','aço e IP dourado'),('41185-85','bicolor aço e IP dourado')]:
    a('Extra Slim',r,OF(r),f'Relógio masculino extrafino, {d}.')
for r,d in [('41183-67','verde'),('41183-57','preta'),('41183-37','azul')]:
    a('Flat Ceramic',r,OF(r),f'Relógio masculino plano com cerâmica {d}.')
for r,d in [('41179-67','aço, luneta de cerâmica verde, bracelete maciço'),('41179-37','cronógrafo, aço, luneta de cerâmica marrom')]:
    a('Ceramic Bezel',r,OF(r),d[0].upper()+d[1:]+'.')
for r,d in [('41181-67','cerâmica verde'),('41181-57','cerâmica preta, data')]:
    a('Automático',r,OF(r),f'Automático, aço, luneta de {d}.')
for r,d in [('45111-27','aço e IP dourado'),('45111-87','bicolor aço e IP dourado'),('45111-67','bicolor aço e IP verde'),('45111-37','aço'),('45111-17','bicolor aço e IP cinza'),('45124-73','bicolor aço e IP rosé, diamantes criados em laboratório'),('45124-03','aço maciço, diamantes criados em laboratório'),('45122-83','aço maciço, vidro de safira, mostrador prateado'),('45122-13','aço maciço, vidro de safira, malha'),('45122-53','aço IP dourado, vidro de safira'),('45122-23','bicolor aço e IP dourado, vidro de safira')]:
    a('Laura Escanes',r,OF(r),f'Coleção da influenciadora Laura Escanes. {d[0].upper()+d[1:]}.')
for r,d in [('41163-60','aço IP verde'),('41163-10','aço IP cinza, pulseira de silicone preta'),('41163-30','aço IP azul')]:
    a('Smart',r,CSW,V+f'Smartwatch, {d}.')
a('Smart','41139-70',CSW,V+'Smartwatch masculino, caixa bicolor, malha milanesa de aço.')
for r,d in [('41165-70','alumínio, malha milanesa, IP dourado'),('41165-60','alumínio, malha milanesa, IP preto'),('41165-10','alumínio, malha milanesa'),('41165-50','alumínio, malha milanesa, IP preto'),('41121-00','alumínio, malha de aço'),('41121-90','alumínio dourado, bracelete IP dourado'),('41117-40','pulseira vermelha'),('41117-30','pulseira azul'),('41117-50','pulseira preta'),('41117-60','pulseira verde'),('41119-50','cinza, malha de aço e pulseira preta extra'),('41119-00','pulseira de aço e pulseira preta extra')]:
    a('Smart Pro',r,OF(r),f'Smartwatch feminino, {d}.')
for r,d in [('401362-87','bicolor aço e IP dourado, 10 ATM'),('401362-37','aço, 10 ATM'),('401362-17','bicolor aço e IP rosé, 10 ATM'),('401360-67','IP rosé'),('401360-17','IP dourado'),('401358-97','aço'),('401358-77','IP rosé'),('401358-57','IP preto'),('401356-67','IP dourado'),('401356-97','IP rosé'),('401356-77','aço'),('401356-17','bicolor IP rosé'),('401354-57','IP preto, malha milanesa'),('401354-17','IP rosé, malha milanesa'),('401352-27','IP dourado'),('401352-17','bicolor IP rosé'),('401350-57','aço'),('401350-67','aço'),('401350-37','IP rosé'),('401350-07','IP dourado'),('401334-97','aço'),('401334-37','aço'),('401334-17','IP dourado'),('41170-65','aço, 5 ATM'),('41170-55','IP preto, 5 ATM'),('41170-35','bicolor IP dourado, 5 ATM'),('41168-95','aço, 5 ATM'),('41168-25','IP dourado, 5 ATM'),('41168-15','bicolor IP rosé, 5 ATM'),('401228-77','bicolor, pulseira e mostrador rosa'),('401228-67','aço dourado'),('401228-37','aço'),('401224-65','aço'),('401224-75','aço'),('401222-15','bicolor, pulseira rosa, mostrador cinza'),('401222-35','aço'),('401312-37','aço, malha milanesa'),('401312-67','IP dourado, malha milanesa'),('401312-17','IP rosé, malha milanesa')]:
    a('Feminino',r,OF(r),f'Relógio feminino da coleção atual do site oficial: {d}.')
for r,d in [('41174-85','bicolor IP dourado'),('41174-55','aço'),('41174-25','IP dourado'),('41174-15','bicolor IP rosé')]:
    a('Slim',r,OF(r),f'Relógio feminino fino, {d}.')
for r,d in [('41172-57','preta'),('41172-17','cinza'),('41172-37','azul')]:
    a('Flat Ceramic',r,OF(r),f'Relógio feminino plano com cerâmica {d}.')
a('Feminino','401340-67',CW,V+'Aço, mostrador verde.')
a('Cadet Atlético de Madrid','41140-05',CW,V+'Aço. Licença do Atlético de Madrid.')
# --- oficiais sem foto no HTML (link da coleção) ---
for r,d in [('45125-67','aço'),('45127-57','aço e IP preto, pulseira de couro com costura amarela'),('46857-37','aço, 20 ATM'),('46855-57','bicolor aço e IP preto, pulseira de silicone preta'),('46861-67','aço, bracelete maciço, 20 ATM'),('401483-57','cronógrafo de aço, mostrador preto'),('401487-47','aço, luneta marrom, 10 ATM'),('401489-67','cronógrafo IP dourado, mostrador verde'),('401491-57','cronógrafo de aço, luneta preta'),('401485-67','aço, mostrador verde, pulseira de silicone preta'),('401481-67','cronógrafo de aço, pulseira de silicone verde'),('401451-37','bicolor aço e IP preto, silicone, 20 ATM'),('401453-17','bicolor aço e IP rosé, 20 ATM'),('401455-57','bicolor aço e IP preto, silicone, 20 ATM'),('46787-06','aço, três ponteiros (coleção Switch)')]:
    a('Masculino',r,CA,V+d[0].upper()+d[1:]+'.')
for r,d in [('41173-37','luneta de cerâmica azul, 20 ATM'),('41175-17','luneta de cerâmica marrom/rosé'),('41177-57','luneta de cerâmica preta, pulseira de silicone')]:
    a('Ceramic Bezel',r,CS,V+'Aço, '+d+'.')
a('Atlético de Madrid','41155-06',CM,V+'Aço, pulseira de silicone azul. Licença do Atlético de Madrid.')
# infantis (página lida inteira, sem fotos no texto devolvido)
for r,d in [('401471-05','aço, bracelete e pulseira de couro azul trançada'),('401469-35','aço, pulseira de silicone azul'),('401461-34','aço, bracelete e pulseira de couro azul'),('401463-34','aço, pulseira de silicone azul'),('401465-04','aço e bracelete'),('401473-34','aço, pulseira de silicone azul'),('401475-04','aço, bracelete e pulseira de couro azul'),('401477-04','aço, bracelete, mostrador branco'),('401477-34','aço e bracelete'),('401423-04','aço, bracelete e couro azul'),('401349-04','aço, couro azul trançado'),('401349-34','aço, mostrador azul'),('401361-34','bracelete, mostrador azul'),('401355-04','multifunção, índices azuis'),('401363-34','mostrador azul e vermelho, algarismos romanos'),('401365-04','multifunção, índices pretos'),('401359-04','índices pretos')]:
    a('Infantil',r,CK,V+'Relógio infantil, '+d+'.')
for r,d in [('41125-55','conjunto com pulseira preta e bracelete de couro azul'),('401303-35','conjunto com malha milanesa e pulseira de atividade'),('401305-04','conjunto com bracelete de couro azul'),('41109-39','digital, pacote com pulseira de atividade')]:
    a('Next',r,CK,V+'Linha infantil Next, '+d+'.')
for r,d in [('41115-50','malha milanesa IP cinza, pulseira de silicone preta'),('41115-60','pulseira de silicone preta e pulseira camuflada verde')]:
    a('Smartpro infantil',r,CK,V+'Smartwatch infantil, '+d+'.')
for r,d in [('41158-74','couro branco e pulseira de prata com cordão rosa'),('41160-04','cordão rosa com corações'),('401318-05','luneta de alumínio, couro sintético branco'),('401320-05','luneta de alumínio rosé, bracelete de aço'),('401324-04','cordão rosa'),('401322-04','couro sintético branco'),('401328-05','cordão rosa'),('401330-75','couro sintético branco'),('401274-04','couro branco'),('401276-04','pulseira de prata com cordão rosa'),('401278-04','couro rosa'),('401280-04','pulseira de prata com cordão rosa'),('401286-04','pulseira de prata com cordão rosa')]:
    a('Infantil menina',r,CG,V+'Relógio de menina, aço, '+d+'.')
for r,d in [('401172-04','malha milanesa, números rosa'),('41106-04','conjunto com brincos de prata'),('41108-05','conjunto malha milanesa e brincos de prata'),('401116-00','digital, malha milanesa'),('461128-05','três ponteiros, pulseira rosa'),('401084-95','conjunto com brincos, malha milanesa tubular')]:
    a('Sweet',r,CG,V+'Linha infantil Sweet, '+d+'.')
# --- Relojería Roldán (páginas 1 e 4; sem foto no texto: link da ficha) ---
RL="https://relojeriaroldan.com/en/viceroy-watches/"
VR="Visto só em ficha de loja sem foto (link da página). "
for n,r,s,d in [
('Swiss Made','45135-07','24500-reloj-viceroy-bitono-brazalete-swiss-made','Bicolor, bracelete. Swiss Made.'),
('Swiss Made','45128-07','24497-reloj-viceroy-bitono-brazalete-swiss-made','Bicolor, bracelete. Swiss Made.'),
('Swiss Made','45121-83','19228-watch-viceroy-swiss-made-bracelet-steel-bicolor','Aço bicolor, bracelete. Swiss Made.'),
('Swiss Made','45120-83','19227-watch-viceroy-swiss-made-bracelet-steel-gold','Aço dourado, bracelete. Swiss Made.'),
('Swiss Made','45115-97','19216-watch-viceroy-swiss-made-bracelet-steel-gold','Aço dourado, bracelete. Swiss Made.'),
('Swiss Made','45114-97','19214-watch-viceroy-swiss-made-bracelet-steel-gold','Aço dourado, bracelete. Swiss Made.'),
('Swiss Made','45118-67','19220-watch-viceroy-swiss-made-bracelet-steel-gold','Aço dourado, bracelete. Swiss Made.'),
('Swiss Made','45115-67','19215-watch-viceroy-swiss-made-bracelet-steel','Aço, bracelete. Swiss Made.'),
('Swiss Made','45114-37','19212-watch-viceroy-swiss-made-bracelet-steel-sphere','Aço, bracelete. Swiss Made.'),
('Swiss Made','45119-87','19226-watch-viceroy-swiss-made-bracelet-steel-bicolor','Aço bicolor, bracelete. Swiss Made.'),
('Swiss Made','45118-87','19221-watch-viceroy-swiss-made-bracelet-steel-bicolor','Aço bicolor, bracelete. Swiss Made.'),
('Swiss Made','45133-17','24499-reloj-viceroy-caja-acero-bitono-swiss-made','Caixa de aço bicolor. Swiss Made.'),
('Swiss Made','45119-57','19224-watch-viceroy-swiss-made-bracelet-steel','Aço, bracelete. Swiss Made.'),
('Swiss Made','45119-37','19223-watch-viceroy-swiss-made-bracelet-steel','Aço, bracelete. Swiss Made.'),
('Swiss Made','45119-07','19222-watch-viceroy-swiss-made-bracelet-steel','Aço, bracelete. Swiss Made.'),
('Swiss Made','45118-07','19219-watch-viceroy-swiss-made-bracelet-steel','Aço, bracelete. Swiss Made.'),
('Swiss Made','45117-87','19218-watch-viceroy-swiss-made-steel-pink-leather-strap','Aço, pulseira de couro rosa. Swiss Made.'),
('Swiss Made','45117-07','19217-watch-viceroy-swiss-made-steel-black-skin-strap','Aço, pulseira de couro preta. Swiss Made.'),
('Penélope Cruz - cronógrafo feminino','471026-35','1923-reloj-viceroy-sra-crono-ip-rose-penelope-cruz','Cronógrafo, aço IP rosé. Coleção da atriz Penélope Cruz.'),
('Penélope Cruz','47890-95','1969-reloj-viceroy-sra-penelope-cruz-ace-armys-dtes','Aço, bracelete, diamantes. Coleção da atriz Penélope Cruz.'),
('Penélope Cruz - cronógrafo masculino','47891-95','1970-reloj-viceroy-cab-penelope-cruz-crono-armys-bic','Cronógrafo masculino bicolor. Coleção da atriz Penélope Cruz.'),
('Penélope Cruz','47888-95','1968-reloj-viceroy-sra-penelope-cruz-bicolor','Bicolor. Coleção da atriz Penélope Cruz.'),
('Penélope Cruz - multifunção','471056-45','1925-reloj-viceroy-sra-penelope-cruz-multifuncion-ipg','Multifunção, IP dourado. Coleção da atriz Penélope Cruz.'),
('Feminino com bandeira','47464-00','1958-reloj-viceroy-sra-bte-a-bander','Feminino, bracelete.'),
('Automático','47427-87','1957-reloj-viceroy-automatico-ace-ip-azul-brazalete-mal','Automático, aço IP azul, bracelete de malha.'),
('Feminino cerâmica','432040-20','1864-reloj-viceroy-sra-acero-cerami','Feminino, aço e cerâmica.'),
('Abraham Mateo','46869-47','',''),
('Armys feminino','461122-57','1891-reloj-viceroy-sra-acero-armys-ip-dorado-4-diamant','Feminino, aço IP dourado, bracelete, 4 diamantes.'),
('Magnum','401337-57','6304-watch-viceroy-magnum-box-steel-gold-ip-belt-n','Caixa de aço IP dourado, pulseira preta.'),
('Multifunção dourado','432252-15','1870-reloj-viceroy-multifuncion-ace-dorado','Multifunção, aço dourado.'),
('Chic','401268-23','1775-reloj-viceroy-chic-caja-y-brazalete-acero-ip-dorad','Caixa e bracelete de aço IP dourado.'),
('Chic','401206-85','6298-watch-viceroy-chic-box-and-bracelet-steel-ip-gold','Caixa e bracelete de aço IP dourado.'),
('Chic','401268-33','1776-reloj-viceroy-chic-caja-y-brazalete-bitono-acero','Caixa e bracelete de aço bicolor.'),
('Armys feminino','461078-50','24508-reloj-viceroy-sra-acero-armys-ip-rose-diamantes','Feminino, aço IP rosé, diamantes.'),
('Laura Escanes','45111-17','',''),
('Luneta verde','45005-65','10671-watch-viceroy-steel-with-bisel-ip-verde','Aço, luneta IP verde.'),
('Laura Escanes','45000-13','10549-watch-viceroy-collection-laura-escan-steel','Aço. Coleção Laura Escanes.'),
('Bicolor','46849-37','19229-watch-viceroy-bitono-steel','Aço bicolor.'),
('Grand','401151-05','20577-watch-viceroy-grand-3-needles-steel','Três ponteiros, aço.'),
('Grand','401072-05','20576-watch-viceroy-grand-3-needles','Três ponteiros.'),
('Grand','401207-05','5761-reloj-viceroy-grand-3-agujas-acero-y-correa-piel','Três ponteiros, aço, pulseira de couro.'),
('Dourado','41148-67','18353-watch-viceroy-brazalete-dorado','Bracelete dourado.'),
('Aço com bracelete','401288-67','18342-watch-viceroy-steel-with-brazalete','Aço, bracelete.'),
('Alumínio cáqui','401391-47','7659-watch-viceroy-aluminium-khaki-and-steel-ip-green-corr','Alumínio cáqui e aço IP verde, pulseira.'),
('Alumínio amarelo','401391-37','7658-watch-viceroy-yellow-aluminium-and-steel-ip-blue-co','Alumínio amarelo e aço IP azul, pulseira.'),
('Alumínio azul','401232-37','7654-watch-viceroy-blue-aluminium-and-steel-ip-blue-belt','Alumínio azul e aço IP azul, pulseira.'),
('Multifunção','41147-35','7576-watch-viceroy-multifunctional-steel-belt','Multifunção, aço, pulseira.'),
('Fernando Alonso','47822-47','1965-reloj-viceroy-sra-f-alonso','Coleção do piloto Fernando Alonso.'),
('KDT multifunção','432319-44','1872-reloj-viceroy-kdt-multifuncion-acero-armys','Multifunção, aço, bracelete.'),
('Sweet multifunção','401082-87','1746-reloj-viceroy-nina-sweet-multifunc-acero-armys','Linha infantil Sweet, multifunção, aço, bracelete.'),
('Infantil','46554-75','24512-reloj-viceroy-nia-armys-comun','Infantil, bracelete (comunhão).'),
('Aço com bracelete','41148-37','20071-watch-viceroy-bracelet-box-steel','Caixa de aço, bracelete.'),
('Real Madrid','41169-05','19207-watch-viceroy-real-madrid-steel-bracelet','Aço, bracelete. Licença do Real Madrid.'),
('Real Madrid','41154-35','19205-watch-viceroy-real-madrid-steel-bracelet','Aço, bracelete. Licença do Real Madrid.'),
('Real Madrid','41154-05','19204-watch-viceroy-real-madrid-steel-bracelet','Aço, bracelete. Licença do Real Madrid.'),
('Infantil','401174-75','17761-watch-viceroy-nia-steel-brazalete','Infantil, aço, bracelete.'),
('Pulseira de silicone','41159-37','17526-watch-viceroy-steel-correa-silicona','Aço, pulseira de silicone.'),
('Real Madrid','41127-35','5261-reloj-real-madrid-esfera-azul-brazalete-malla-mila','Mostrador azul, malha milanesa. Licença do Real Madrid.'),
('KDT','432233-55','1868-reloj-viceroy-kdt-acero-armys','Aço, bracelete.'),
('KDT Real Madrid','42296-07','1840-reloj-viceroy-kdt-real-madrid-acero-armys','Aço, bracelete. Licença do Real Madrid.'),
('KDT Real Madrid','40966-39','1800-reloj-viceroy-kdt-r-madrid-acero-ip-gunmetal-cor','Aço IP gunmetal, pulseira. Licença do Real Madrid.'),
('KDT Real Madrid','40966-17','1799-reloj-viceroy-kdt-real-madrid-acero-ip-gris-corr','Aço IP cinza, pulseira. Licença do Real Madrid.'),
('KDT Real Madrid','40966-07','24362-reloj-viceroy-kdt-real-madrid-acero-esf-blanca','Aço, mostrador branco. Licença do Real Madrid.'),
('Feminino','40688-99','1784-reloj-viceroy-sra-acero-corr','Feminino, aço, pulseira.'),
('Sweet','401012-70','1737-reloj-viceroy-acero-brazalete-nina-sweet-va','Linha infantil Sweet, aço, bracelete.'),
('Sweet','401010-00','1735-reloj-viceroy-acero-ip-dorado-correa-nina-sweet-va','Linha infantil Sweet, aço IP dourado, pulseira.'),
('Aço com bracelete','42231-04','18519-watch-viceroy-steel-brazalete','Aço, bracelete.'),
('Dourado','41145-83','7575-watch-viceroy-steel-ip-gold-bracelet','Aço IP dourado, bracelete.'),
('Dourado','41138-83','7574-watch-viceroy-steel-ip-gold-bracelet','Aço IP dourado, bracelete.'),
('Comunhão','432058-05','1865-reloj-viceroy-ace-armys-comuni','Aço, bracelete (linha de comunhão).'),
('Aço com bracelete','42220-04','24439-reloj-viceroy-acero-brazalete','Aço, bracelete.'),
('Malha milanesa','401332-05','20063-watch-viceroy-milanese-box-and-mesh-of-steel','Caixa e malha milanesa de aço.'),
('Next KDT anadigi','41101-34','18518-watch-viceroy-next-kdt-anadigit-steel-corr-lona','Analógico-digital, aço, pulseira de lona.'),
('Infantil','401417-34','17772-watch-viceroy-infantil-steel-and-aluminio-brazalete','Infantil, aço e alumínio, bracelete.'),
('Relógio de bolso','41153-92','17525-watch-de-bolsillo-viceroy-metal-ip-dorado-caja','Relógio de bolso, metal IP dourado. Não é de pulso.'),
]:
    if s: a(n,r,RL+s+'.html',VR+d)
# --- outras lojas ---
a('Cronógrafo submersível','42339-545','https://www.joyeriaonline.com/17248-large_default/reloj-viceroy-hombre.jpg','Caixa de aço de 41 × 11 mm, quartzo, cronógrafo com três submostradores, mostrador preto, 100 m, bracelete de aço. O endereço da loja cita 401161-34; a ficha diz 42339-545.')
a('Cronógrafo juvenil','401103-04','https://www.joyeriaonline.com/16709-large_default/reloj-viceroy-401103-04.jpg','Caixa de aço de 35 mm, quartzo, 5 ATM, mostrador prateado com três submostradores e data, malha de aço.')
a('Automático - edição limitada de 500 peças','471255-57','https://www.joyeriaonline.com/16558-large_default/reloj-viceroy-automatico-471255-57.jpg','Automático, caixa de aço e cerâmica de 43 × 12 mm, safira, fundo transparente, 5 ATM, bracelete de aço.')
a('Cronógrafo','471109-43','https://www.joyeriaonline.com/16622-large_default/reloj-viceroy-471109-43.jpg','Caixa de 42 × 11 mm, quartzo, cronógrafo, 100 m, pulseira de couro preta.')
Y="https://www.yopi.de/storage/app/resources/resize/400_400_fit/img_"
for n,r,h,d in [('Ceramic & Sapphire','47564-55','247a563dfd20849878c997cef37a6f6d',''),('Feminino','47550-55','13ba30af38069edc35df1693e2d777b9','Relógio feminino.'),('Collection','47627-75','d15aafc27853006af2fb3c165f8417cf',''),('Fun Colors','432049-35','108574fa9f70808cf229a9d9fb72c6aa',''),('Masculino','432101-05','e9fd2271b1f387c6c3c4403132375316','Relógio masculino.'),('Magnum Chronograph','432061-55','722b43ae8fefda161a918427a5031670','Cronógrafo.'),('Masculino','432142-35','d6424faa448c2b1ffec0394b8ad950da','Relógio masculino.'),('Strong Steel','40321-55','3b14fef68329f6b5a0dcbbedbbc6cc8f',''),('Magnum Chronograph','432055-95','a83811aaec46808aeee73ce504eda969','Cronógrafo.'),('Magnum','432061-95','fa1ce71ae8927d6c4169dca6b918dba2',''),('Fun Colors','432047-05','613e491fe5562746020e059ee8f51889',''),('Feminino','47564-95','9dd3cc1b789dad3949474b0d2fd85254','Relógio feminino.'),('Feminino','47548-05','196d2fcb9e2223fc4ae2b6cc074a9070','Relógio feminino.'),('Masculino','432047-99','79967af2ec258d0eb4f32d16bb03349a','Relógio masculino.'),('Masculino','432140-75','e3e3d425dd8acbcdc2c9239927dc5451','Relógio masculino.'),('Masculino','432140-25','b8df464748f986bf19e2ce7b7eab5f33','Relógio masculino.'),('Masculino','432140-35','eb107aa09677dbb95d3b0e2f7a52b317','Relógio masculino.'),('Masculino','47627-55','328a775fa069dccdae6343fb2083fca4','Relógio masculino.')]:
    a(n,r,Y+h+'.webp',d)
EB="https://i.ebayimg.com/images/g/"
a('Grand','401173-25',EB+'ie4AAOSwh-1gnO0-/s-l1600.jpg','Caixa de 41 mm de aço IP dourado, quartzo.')
a('Chic','401202-15',EB+'aG4AAOSw3P1lnYBi/s-l1600.jpg','Feminino, caixa de 38 mm de aço, IP rosé, quartzo.')
a('Cronógrafo','40421-57',EB+'1x8AAOSwLhFaMiN9/s-l1600.jpg','Aço, pulseira de borracha, cronógrafo e data.')
a('Heat','46807-55',EB+'yVEAAOSwq~Nf4yuO/s-l1600.jpg','Cronógrafo, caixa de 44 mm de aço, quartzo, pulseira de borracha vermelha.')
a('Heat multifunção','471159-79',EB+'qVkAAOSw8Ntf4zWF/s-l1600.jpg','Multifunção, caixa de 43 mm de alumínio IP vermelho, quartzo, malha milanesa de aço.')
a('Heat cronógrafo','46731-57',EB+'kGoAAOSwQlll6vwX/s-l1600.jpg','Cronógrafo, caixa de 41 mm de aço, quartzo, 100 m, pulseira de couro.')
a('Seleção Espanhola de Futebol','42341-35',EB+'26QAAOSwRdNmaIh5/s-l1600.jpg','Aço, quartzo. Coleção da seleção espanhola de futebol.')
a('Cronógrafo','42423-63','https://d.scdn.gr/images/sku_main_images/038286/38286843/20250529105329_viceroy_andriko_roloi_41mm_chronografos_mpatarias_me_asimi_metalliko_mprasele_42423_63.jpeg','Masculino, 41 mm, cronógrafo de quartzo, bracelete metálico prateado, 5 ATM.')
a('Masculino','46717-37','https://media.falabella.com/falabellaCO/3761538_1/public','Vidro mineral.')
a('Automatic Sapphire','471071-17','https://relojes-especiales.com/threads/viceroy-automatic-sapphire.487083/','Automático, vidro de safira, parada dos segundos. Visto só num tópico de fórum, sem foto oficial (link da página).')
a('Relógio de bolso','44091-02','https://relojes-especiales.com/attachments/img_2078-webp.457893/','Relógio de bolso mecânico de corda manual, tampa com janela (meio-caçador). Não é de pulso. Foto de dono num fórum.')
P1=len(R)
# --- passada 2 ---
a('KDT Real Madrid 2018 multifunção','42300-07','https://relojeriaroldan.com/2288-thickbox_default/reloj-viceroy-kdt-real-madrid-2018-multfun-acero.jpg','Multifunção, aço, 10 ATM. Licença do Real Madrid (2018).')
a('Real Madrid infantil multifunção','41129-05','https://relojeriaroldan.com/en/viceroy-watches/5262-reloj-real-madrid-mult-esfera-bicolor-y-correa-neg.html','Infantil, multifunção, 36 mm, caixa de aço com luneta de alumínio, pulseira de silicone preta, 100 m. Licença do Real Madrid. Visto só em ficha de loja sem foto (link da página).')
a('Real Madrid infantil','45000-99','https://shop.realmadrid.com/cdn/shop/files/rmcfjb0013-45000-99.jpg?width=1000','Infantil, bracelete de aço dourado e prateado. Loja oficial do Real Madrid (código da loja RMCFJB0013).')
for c,cor in [('RM2007-80','azul'),('RM2007-50','preta'),('RM2007-10','branca')]:
    a(f'Smartwatch Real Madrid - pulseira {cor}','',f'https://shop.realmadrid.com/cdn/shop/files/{c}.jpg?width=1000',f'Smartwatch. Loja oficial do Real Madrid (foto {c}).')
a('Real Madrid','43809','https://i.ebayimg.com/images/g/jGIAAeSwUdlpMsK5/s-l1600.jpg','Quartzo, 100 m, anos 2000. Licença do Real Madrid.')
a('Fernando Alonso cronógrafo','432021','https://i.ebayimg.com/images/g/8doAAOSwc9FoJH8H/s-l1600.jpg','Cronógrafo de quartzo. Coleção do piloto Fernando Alonso.')
a('Moon Phase','46249','https://relojes-especiales.com/attachments/img_2512-webp.249307/','Quartzo, calendário com fases da lua, caixa de 40 mm, mostrador preto e prateado, vidro mineral, pulseira de couro. Comprado em 2005 (foto de dono num fórum).')
a('Cronógrafo masculino','471143-07','https://media.falabella.com.co/falabellaCO/121403145_01/width=1200,height=1200,quality=90,format=jpg,fit=pad','Cor marrom.')
a('Cronógrafo masculino','42325-87','https://media.falabella.com.co/falabellaCO/130891949_01/width=1200,height=1200,quality=90,format=jpg,fit=pad','Prateado.')
a('Masculino verde militar','471141-57','https://media.falabella.com.co/falabellaCO/121402254_01/width=1200,height=1200,quality=90,format=jpg,fit=pad','Verde militar e preto.')
a('Chronograph Alarm','43359','https://i.ebayimg.com/images/g/hmsAAeSwCwVozXEZ/s-l1600.jpg','Cronógrafo com alarme, aço, mostrador azul, quartzo. Modelo antigo.')
a('F.C. Barcelona cronógrafo','43747','https://i.ebayimg.com/images/g/lx0AAeSw3aRo-MFL/s-l1600.jpg','Cronógrafo, aço, quartzo. Licença do F.C. Barcelona. Modelo antigo.')
a('Cronógrafo quadrado','47483','https://i.ebayimg.com/images/g/E6YAAOSwhddoS94~/s-l1600.jpg','Cronógrafo, caixa quadrada de aço, quartzo. Modelo antigo.')
a('Mécanique','','https://www.elcoleccionistaeclectico.com/resources/productos/img_3169_l.jpg','Automático, 28 rubis, caixa de aço de 40 × 9 mm, calendário, 50 m, pulseira de couro marrom. Cerca de 2012.')
a('Automatic - fundo transparente','','https://www.elcoleccionistaeclectico.com/resources/productos/img_3184_l.jpg','Automático, caixa de aço de 38 × 9 mm, mostrador preto, fundo transparente, 30 m, pulseira de couro preta.')
a('Antonio Banderas - edição especial','47467','https://relojes-especiales.com/attachments/pbbf0nn-webp.3220160/','Edição especial do ator Antonio Banderas. Cerca de 38 × 34 mm, quartzo, vidro mineral, mostrador preto e vermelho, pulseira de couro preta com costura vermelha. Por volta de 2007 (foto de dono num fórum).')
a('Diver','','https://cdna.relojes-especiales.com/data/attachments/427/427331-ff42cc7bf8cbbc5de573250578ddf690.jpg?hash=wogu6TCUZe','Mergulho, 46 mm, quartzo, vidro Hardlex, pulseira de borracha. Comprado em 2013 (foto de dono num fórum).')
a('Feminino','40950','https://cdn.wallapop.com/images/10420/hv/zu/__/c10420p1081665499/i5312038942.jpg?pictureSize=W640','Feminino, quartzo, fundo de aço. Por volta de 1997 (anúncio de usado).')
P2=len(R)
# --- passada 3 ---
D="https://dam.elcorteingles.es/producto/www-"
a('Chic','401156-73',D+'8431283571451-00.jpg','Feminino, caixa redonda de aço IP rosé, 8 mm de espessura, quartzo, 3 ATM, vidro mineral, mostrador rosé.')
a('Swiss Made','45120-53',D+'8431283595556-00.jpg','Feminino, caixa retangular de aço, 8 mm de espessura, movimento suíço, calendário, safira, mostrador preto.')
a('Chic','41146-37',D+'8431283591572-00.jpg','Feminino, caixa redonda de aço, 5 mm de espessura, quartzo, vidro mineral, mostrador azul.')
a('Heat cronógrafo','46841-57',D+'8431283585977-00.jpg','Cronógrafo, caixa de aço de 40–45 mm com luneta preta, 13 mm de espessura, quartzo, 20 ATM, vidro mineral, mostrador preto, bracelete de aço.')
a('Grand','401072-95','https://i.ebayimg.com/images/g/HtMAAOSwWc1eZzjO/s-l1600.jpg','Feminino, 34 mm, aço IP dourado, quartzo, 5 ATM, vidro mineral, mostrador prateado.')
a('Grand','471230-07','https://i.ebayimg.com/images/g/0SkAAOSwmxVd5ZUi/s-l1600.jpg','Feminino, 35 mm, titânio IP dourado, quartzo, 3 ATM, mostrador branco.')
a('Magnum','401295-33','https://i.ebayimg.com/images/g/q-IAAOSwUHdlL7uA/s-l1600.jpg','Masculino, 43 mm, aço, quartzo, 10 ATM, vidro mineral, luneta e mostrador azuis, data.')
a('Feminino','471132-07','https://www.falabella.com.co/falabella-co/product/3854730/Reloj-471132-07/3854730','Vidro mineral. Visto só em página de loja sem foto (link da página).')
