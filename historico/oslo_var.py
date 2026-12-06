# variantes com sufixo vistas nas lojas: código | nome curto | foto-ou-link | características | 
V=r"""
OMBSSCVD0001 P1SX|Slim Cronógrafo|https://d13p5wuxy0ioj8.cloudfront.net/Custom/Content/Products/99/45/994552_re12805relgiomasculinooslo_l5_636413227550252159.webp|Mostrador preto, vidro de safira, 30 m, caixa de aço, 42 mm, cronógrafo
OMTKKCYM0001 B1BX|Cronógrafo Cerâmica|https://d13p5wuxy0ioj8.cloudfront.net/Custom/Content/Products/10/64/1064775_relogio-oslo-omtkkcym0001-b1bxpre15190_l2_638519728643164994.webp|Caixa de aço e cerâmica branca com rosé, pulseira de cerâmica branca, 42 mm, mostrador branco, vidro de safira, 30 m, cronógrafo com calendário
OMPSSCVD0004 P1PX|Cronógrafo|https://d13p5wuxy0ioj8.cloudfront.net/Custom/Content/Products/10/27/1027977_relogio-oslo-masculino-ompsscvd0004-p1px-preta-re13415_l1_637540167104629805.webp|Mostrador preto, vidro de safira, 30 m, caixa de aço, 41 mm, cronógrafo
OMPSCMVD0002 G1MX|Multifunção|https://d13p5wuxy0ioj8.cloudfront.net/Custom/Content/Products/10/30/1030146_relogio-oslo-masculino-ompscmvd0002-g1mx-gun-re14387_l3_637901083190418389.webp|Mostrador cinza, vidro de safira, 30 m, caixa de aço, 42 mm, multifunção
OFTSSSVS0001 B1SX|Feminino Solar|https://d13p5wuxy0ioj8.cloudfront.net/Custom/Content/Products/11/43/1143501_relogio-oslo-feminino-solar-oftsssvs0001-b1sxip346574-145227_l1_637884007693945341.webp|Mostrador de madrepérola branca, vidro de safira, 30 m, caixa de aço rosé, pulseira mesh, 32 mm, energia solar
OMPKKCYM0001 P1PX|Cronógrafo Cerâmica|https://d13p5wuxy0ioj8.cloudfront.net/Custom/Content/Products/11/04/1104825_relogio-pulso-oslo-ompkkcym0001-p1pxip336219-140226_l1_637679156414420216.webp|Caixa de aço e cerâmica preta, pulseira de cerâmica preta, 42 mm, mostrador preto, vidro de safira, 30 m, cronógrafo com calendário
OMGSSS9U0005 S1KX|Slim|https://d13p5wuxy0ioj8.cloudfront.net/Custom/Content/Products/11/46/1146269_relogio-oslo-slim-masculino-omgsss9u0005-s1kxpre12824_l1_637922680935233817.webp|Caixa de aço dourado, vidro de safira, 30 m, 42 mm, calendário
OMBSSS9U0002 S2SX|Slim|https://d13p5wuxy0ioj8.cloudfront.net/Custom/Content/Products/10/12/1012027_relogio-masculino-oslo-re12809_l2_637915804996440758.webp|Mostrador prata, vidro de safira, 30 m, caixa de aço, pulseira mesh, 40 mm, calendário
OFGSSS9T0032 P2KX|Feminino Slim|https://images.tcdn.com.br/img/img_prod/489488/relogio_oslo_feminino_ref_ofgsss9t0032_p2kx_slim_dourado_33365_1_3453263c617742299a6f30bbc3feaced.jpg|Caixa e pulseira de aço dourado, 32 mm, 7 mm de espessura, mostrador preto com todos os números, vidro de safira, 30 m, quartzo
OFRSSS9T0012 R1RX|Feminino|https://cdn.awsli.com.br/600x450/2291/2291954/produto/325046611/ofrsss9t0012-r1rx-ayd0ho6roc.jpg|Aço com banho rosé, mostrador rosé
OFGSSS9T0002 B1KX|Feminino Slim|https://cdn.awsli.com.br/600x1000/2088/2088979/produto/228022930e9ac15f967.jpg|
OMTSSCVD0021 P1GX|Slim Cronógrafo|https://bigben.vtexassets.com/arquivos/ids/369135/Relogio-Oslo-Slim-Cronografo.jpg|Bicolor, 43 mm, quartzo com cronógrafo
OMPSSCVD0003 P1PX|Slim Cronógrafo|https://bigben.vtexassets.com/arquivos/ids/350480/Relogio-Oslo-Slim-Cronografo.jpg|Caixa e pulseira de aço preto, mostrador preto, vidro de safira, 30 m, cronógrafo
OMPSSCVD0008|Slim Cronógrafo|https://simaraindustriaede.bwimg.com.br/simaraindustriaede/produtos/relogio-oslo-slim-cronografo-masculino-1783017261.5362.png|Caixa de aço de cerca de 43 mm, pulseira mesh, vidro de safira, 30 m, quartzo com cronógrafo
OMBSSCYM0002 P1SX|Cronógrafo|https://www.oticaprigol.com.br/rel-gio-oslo-masculino---ombsscym0002-p1sx|Visto só como produto relacionado na Ótica Prigol (link do produto)
OFTSSS9T0028 I1GX|Feminino|https://www.oticaprigol.com.br/produto/relogio-oslo-feminino-oftsss9t0028-i1gx.html|Visto só como produto relacionado na Ótica Prigol (link do produto)
OMBSSCVD0009 S1SX|Slim Cronógrafo|https://www.justinoribas.com.br/relogio-oslo-masculino-slim-cronografo-prateado-ombsscvd0009-s1sx|Prateado; visto só como produto relacionado na Justino Ribas (link do produto)
OMBSSS9U0001 S2SX|Slim|https://www.relogioswebshop.com.br/relogio-de-pulso/masculino/oslo/relogio-oslo-masculino-ref-ombsss9u0001-s2sx-slim|Visto só na lista da Relógios Web Shop (link do produto)
OFBSSS9T0002 B1SX|Feminino Slim|https://www.relogioswebshop.com.br/relogio-de-pulso/feminino/oslo/copia-relogio-oslo-feminino-ref-ofbsss9t0002-b1sx-slim|Visto só na lista da Relógios Web Shop (link do produto)
OMBSSS9U0019 A2SX|Slim|https://www.relogioswebshop.com.br/oslomasculinos/relogio-oslo-masculino-ref-ombsss9u0019-a2sx-slim-prateado|Prateado; visto só na lista da Relógios Web Shop (link do produto)
OMBSSS9U0019 P2SX|Slim|https://www.coliseu.com.br/relogio-oslo-slim-masculino-ombsss9u0019-p2sx-pretoip457055-180341-p2287003|Mostrador preto; R$ 998 na Bigben; visto só nas listas das lojas (link do produto na Coliseu)
OMBSSS9U0018 P2SX|Slim|https://www.coliseu.com.br/relogio-oslo-slim-masculino-ombsss9u0018-p2sx-pretoip457041-180326-p2283215|Mostrador preto; visto só nas listas das lojas (link do produto na Coliseu)
OMBSSS9U0018 D2SX|Slim|https://www.coliseu.com.br/relogio-oslo-slim-masculino-ombsss9u0018-d2sx-azulip457035-180320-p2283199|Mostrador azul; visto só nas listas das lojas (link do produto na Coliseu)
OMBSSS9U0018 S2SX|Slim|https://www.coliseu.com.br/relogio-oslo-slim-masculino-ombsss9u0018-s2sx-brancoip457053-180338-p2283220|Mostrador branco; visto só nas listas das lojas (link do produto na Coliseu)
OMBSSCYM0003 P2SX|Slim Cronógrafo|https://www.coliseu.com.br/relogio-oslo-cronografo-masculino-ombsscym0003-p2sx-pretoip457024-180309-p2289022|Mostrador preto; visto só nas listas das lojas (link do produto na Coliseu)
OMBSSCYM0003 S2SX|Slim Cronógrafo|https://www.coliseu.com.br/relogio-oslo-cronografo-masculino-ombsscym0003-s2sx-prataip457033-180318-p2289040|Mostrador prata; visto só nas listas das lojas (link do produto na Coliseu)
OMBSSCYM0003 E2SX|Slim Cronógrafo|https://www.coliseu.com.br/relogio-oslo-cronografo-masculino-ombsscym0003-e2sx-verdeip457014-180299-p2288284|Mostrador verde; visto só na lista da Coliseu (link do produto)
OMGSSS9U0010 S2KX|Slim|https://www.coliseu.com.br/relogio-oslo-slim-masculino-omgsss9u0010-s2kx-brancoip457056-180342-p2287037|Mostrador branco; visto só nas listas das lojas (link do produto na Coliseu)
OMYSSS9U0003 G2GX|Slim|https://www.coliseu.com.br/relogio-oslo-slim-masculino-omysss9u0003-g2gx-cinzaip457057-180343-p2287043|Mostrador cinza; visto só nas listas das lojas (link do produto na Coliseu)
OMTSSS9U0022 P2SX|Slim|https://www.relogioswebshop.com.br/oslomasculinos/relogio-oslo-masculino-ref-omtsss9u0022-p2sx-slim-bicolor|Bicolor; visto só nas listas das lojas (link do produto na Relógios Web Shop)
OMTSSCYM0003 P2SX|Slim Cronógrafo|https://www.relogioswebshop.com.br/oslomasculinos/relogio-oslo-masculino-ref-omtsscym0003-p2sx-slim-cronografo-bicolor|Bicolor; visto só na lista da Relógios Web Shop (link do produto)
OMTSSCYM0002 D2SX|Slim Cronógrafo|https://www.relogioswebshop.com.br/oslomasculinos/relogio-oslo-masculino-ref-omtsscym0002-d2sx-slim-cronografo-bicolor|Bicolor; visto só nas listas das lojas (link do produto na Relógios Web Shop)
OFGSSS9T0038 C1KX|Feminino Slim|https://www.relogioswebshop.com.br/oslofemininos/relogio-oslo-feminino-ref-ofgsss9t0038-c1kx-slim-dourado|Dourado; visto só na lista da Relógios Web Shop (link do produto)
OFGSSS9T0038 S1KX|Feminino Slim|https://www.coliseu.com.br/relogio-oslo-slim-feminino-ofgsss9t0038-s1kx-brancoip456993-180276-p2283179|Mostrador branco; visto só na lista da Coliseu (link do produto)
OFBSSS9T0034 A2SX|Feminino Slim Mesh|https://www.relogioswebshop.com.br/oslofemininos/relogio-oslo-feminino-ref-ofbsss9t0034-a2sx-slim-mesh-prateado|Prateado; visto só na lista da Relógios Web Shop (link do produto)
OMPSSMVD0002 P1PX|Slim Mesh|https://www.relogioswebshop.com.br/oslomasculinos/relogio-oslo-masculino-ref-ompssmvd0002-p1px-slim-mesh-black|Preto; visto só na lista da Relógios Web Shop (link do produto)
OFGSSS9T0024 E1KX|Feminino Slim|https://www.relogioswebshop.com.br/oslofemininos/relogio-oslo-feminino-ref-ofgsss9t0024-e1kx-slim-dourado|Dourado; visto só na lista da Relógios Web Shop (link do produto)
OMTSSS9T0024 D1DX|Slim Mesh|https://www.relogioswebshop.com.br/oslomasculinos/relogio-oslo-masculino-ref-omtsss9t0024-d1dx-slim-mesh-bicolor|Bicolor; visto só na lista da Relógios Web Shop (link do produto)
OMTSSS9T0025 P1PX|Slim Mesh|https://www.relogioswebshop.com.br/oslomasculinos/relogio-oslo-masculino-ref-omtsss9t0025-p1px-slim-mesh-bicolor|Bicolor; visto só na lista da Relógios Web Shop (link do produto)
OMTSSS9T0022 P1GX|Slim Mesh|https://www.relogioswebshop.com.br/oslomasculinos/relogio-oslo-masculino-ref-omtsss9t0022-p1gx-slim-mesh-bicolor|Bicolor; visto só na lista da Relógios Web Shop (link do produto)
OMTSSS9U0020 P1PX|Slim Mesh|https://www.relogioswebshop.com.br/oslomasculinos/relogio-oslo-masculino-ref-omtsss9u0020-p1px-slim-mesh-bicolor|Bicolor; visto só na lista da Relógios Web Shop (link do produto)
OMTSSS9U0019 P1SX|Slim Mesh|https://www.relogioswebshop.com.br/oslomasculinos/relogio-oslo-masculino-ref-omtsss9u0019-p1sx-slim-mesh-black|Visto só na lista da Relógios Web Shop (link do produto)
OMPSSS9U0010 E1PX|Slim Mesh|https://www.relogioswebshop.com.br/oslomasculinos/relogio-oslo-masculino-ref-ompsss9u0010-e1px-slim-mesh-black|Preto; visto só na lista da Relógios Web Shop (link do produto)
OMTSSS9U0021 D1DX|Slim Mesh|https://www.relogioswebshop.com.br/oslomasculinos/relogio-oslo-masculino-ref-omtsss9u0021-d1dx-slim-mesh-azul|Azul; visto só na lista da Relógios Web Shop (link do produto)
OMTSSMVD0003 N1NX|Slim Mesh|https://www.relogioswebshop.com.br/oslomasculinos/relogio-oslo-masculino-ref-omtssmvd0003-n1nx-slim-mesh-bicolor|Bicolor; visto só na lista da Relógios Web Shop (link do produto)
OFTSSS9T0078 D1KX|Feminino Slim Mesh|https://www.relogioswebshop.com.br/oslofemininos/relogio-oslo-feminino-ref-oftsss9t0078-d1kx-slim-mesh-dourado|Dourado; visto só na lista da Relógios Web Shop (link do produto)
OLTSKS9T0007 P1KP|Feminino Slim Retangular Cerâmica|https://www.relogioswebshop.com.br/oslofemininos/relogio-oslo-feminino-ref-oltsks9t0007-p1kp-slim-retangular-ceramica-dourado|Caixa retangular, cerâmica e dourado; visto só na lista da Relógios Web Shop (link do produto)
OFTSSS9T0081 P1PX|Feminino Slim Mesh|https://www.relogioswebshop.com.br/oslofemininos/relogio-oslo-feminino-ref-oftsss9t0081-p1px-slim-mesh-bicolor|Bicolor; visto só na lista da Relógios Web Shop (link do produto)
OFBSSS9T0033 B1SX|Feminino Slim Mesh|https://www.relogioswebshop.com.br/oslofemininos/relogio-oslo-feminino-ref-ofbsss9t0033-b1sx-slim-mesh-prateado|Prateado; visto só na lista da Relógios Web Shop (link do produto)
OFBSSSVX0001 E2SX|Feminino Slim|https://www.relogioswebshop.com.br/oslofemininos/relogio-oslo-feminino-ref-ofbsssvx0001-e2sx-slim-prateado|Prateado; visto só na lista da Relógios Web Shop (link do produto)
OLBSSSVX0001 E1SX|Feminino Slim Retangular|https://www.relogioswebshop.com.br/oslofemininos/relogio-oslo-feminino-ref-olbsssvx0001-e1sx-slim-prateado-retangular|Caixa retangular prateada; visto só na lista da Relógios Web Shop (link do produto)
OFGSSSVX0001 D2KX|Feminino Slim|https://www.relogioswebshop.com.br/oslofemininos/relogio-oslo-feminino-ref-ofgsssvx0001-d2kx-slim-dourado|Dourado; visto só na lista da Relógios Web Shop (link do produto)
OFGSSSVS0003 B1KX|Feminino Slim Solar|https://www.relogioswebshop.com.br/oslofemininos/relogio-oslo-feminino-ref-ofgsssvs0003-b1kx-slim-solar-dourado|Dourado, energia solar; visto só na lista da Relógios Web Shop (link do produto)
OFBSSS9T0032 D2SX|Feminino Slim|https://www.relogioswebshop.com.br/relogio-de-pulso/feminino/oslo/relogio-oslo-feminino-ref-ofbsss9t0032-d2sx-slim-prateado|Prateado; visto só na lista da Relógios Web Shop (link do produto)
OFBSSS9T0031 M1SX|Feminino Slim|https://www.relogioswebshop.com.br/relogio-de-pulso/feminino/oslo/relogio-oslo-feminino-ref-ofbsss9t0031-m1sx-slim-prateado|Prateado; visto só na lista da Relógios Web Shop (link do produto)
OFGSSS9T0034 P1KX|Feminino Slim|https://www.relogioswebshop.com.br/relogio-de-pulso/feminino/oslo/relogio-oslo-feminino-ref-ofgsss9t0034-p1kx-slim-dourado|Dourado; visto só na lista da Relógios Web Shop (link do produto)
OFTSSS9T0075 S1SX|Feminino Slim|https://www.relogioswebshop.com.br/relogio-de-pulso/feminino/oslo/relogio-oslo-feminino-ref-oftsss9t0075-s1sx-slim-bicolor|Bicolor; visto só na lista da Relógios Web Shop (link do produto)
OFBSSS9T0001 S1SX|Feminino Slim Mesh|https://relojoariasato.com.br/produtos/relogio-oslo-feminino-slim-ofbsss9t0001-s1sx-mesh-prata/|Prata, pulseira mesh; visto só nas listas das lojas (link do produto na Relojoaria Sato)
OFBSSS9T0007 B1SX|Feminino Slim|https://www.relogioswebshop.com.br/relogio-de-pulso/feminino/oslo/relogio-oslo-feminino-ref-ofbsss9t0007-b1sx-slim-prateado|Prateado; visto só na lista da Relógios Web Shop (link do produto)
OFBSSS9T0029 S2SX|Feminino Slim|https://www.relogioswebshop.com.br/relogio-de-pulso/feminino/oslo/relogio-oslo-feminino-ref-ofbsss9t0029-s2sx-slim-prateado|Prateado; visto só na lista da Relógios Web Shop (link do produto)
OFBSSS9T0019 E1SX|Feminino Mesh|https://relojoariasato.com.br/produtos/relogio-oslo-feminino-ofbsss9t0019-e1sx-mesh-prata/|Prata, pulseira mesh; visto só na lista da Relojoaria Sato (link do produto)
OFGSSS9T0021 E1KX|Feminino Slim|https://relojoariasato.com.br/produtos/relogio-oslo-feminino-slim-ofgsss9t0021-e1kx-dourado/|Dourado; visto só na lista da Relojoaria Sato (link do produto)
OFGSSS9T0019 B1KX|Feminino Mesh|https://relojoariasato.com.br/produtos/relogio-oslo-feminino-ofgsss9t0019-b1kx-mesh-dourado/|Dourado, pulseira mesh; visto só na lista da Relojoaria Sato (link do produto)
OFBSSS9T0022 M1SX|Feminino Slim Mesh|https://relojoariasato.com.br/produtos/relogio-oslo-feminino-slim-ofbsss9t0022-m1sx-pulseira-mesh/|Pulseira mesh; visto só na lista da Relojoaria Sato (link do produto)
OFTSSS9T0004 B1SX|Feminino Slim|https://relojoariasato.com.br/produtos/relogio-oslo-feminino-slim-oftsss9t0004-b1sx-pulseira-prata/|Pulseira prata; visto só na lista da Relojoaria Sato (link do produto)
OFTSSS9T0027 D1DX|Feminino Slim Mesh|https://relojoariasato.com.br/produtos/relogio-oslo-feminino-slim-oftsss9t0027-d1dx-pulseira-mesh-azul/|Pulseira mesh azul; visto só na lista da Relojoaria Sato (link do produto)
OFTSSS9T0011 D1DX|Feminino Slim|https://relojoariasato.com.br/produtos/relogio-oslo-feminino-slim-oftsss9t0011-d1dx-azul/|Azul; visto só na lista da Relojoaria Sato (link do produto)
OFGSSS9T0013 G2KX|Feminino Slim|https://relojoariasato.com.br/produtos/relogio-oslo-feminino-slim-ofgsss9t0013-g2kx-dourado/|Dourado; visto só na lista da Relojoaria Sato (link do produto)
OGBSSS9U0002 G1SX|Slim|https://www.coliseu.com.br/relogio-oslo-slim-masculino-ogbsss9u0002-g1sx-pretoip457006-180291-p2297128|Visto só na lista da Coliseu (link do produto)
OGBSSS9U0002 A1SX|Slim|https://www.coliseu.com.br/relogio-oslo-slim-masculino-ogbsss9u0002-a1sx-azulip456996-180280-p2288061|Mostrador azul; visto só na lista da Coliseu (link do produto)
OLBSSSVX0002 G1SX|Feminino Slim|https://www.coliseu.com.br/relogio-oslo-slim-feminino-olbsssvx0002-g1sx-cinzaip456235-180099-p2289272|Mostrador cinza; visto só na lista da Coliseu (link do produto)
OFBSSS9T0035 D1SX|Feminino Slim|https://www.coliseu.com.br/relogio-oslo-slim-feminino-ofbsss9t0035-d1sx-madreperolaip456986-180268-p2289238|Mostrador de madrepérola; visto só na lista da Coliseu (link do produto)
OLBSSSVX0004 R1SX|Feminino Slim|https://www.coliseu.com.br/relogio-oslo-slim-feminino-olbsssvx0004-r1sx-rosaip457008-180293-p2289230|Mostrador rosa; visto só na lista da Coliseu (link do produto)
OLBSSSVX0004 A1SX|Feminino Slim|https://www.coliseu.com.br/relogio-oslo-slim-feminino-olbsssvx0004-a1sx-azulip457007-180292-p2289226|Mostrador azul; visto só na lista da Coliseu (link do produto)
OFRSSS9T0021 A1RX|Feminino Slim|https://www.coliseu.com.br/relogio-oslo-slim-feminino-ofrsss9t0021-a1rx-azulip456990-180272-p2289212|Mostrador azul; visto só na lista da Coliseu (link do produto)
OLGSSSVX0005 C1KX|Feminino Slim|https://www.coliseu.com.br/relogio-oslo-slim-feminino-olgsssvx0005-c1kx-champanheip457011-180296-p2288264|Mostrador champanhe; visto só na lista da Coliseu (link do produto)
OLGSSSVX0005 S1KX|Feminino Slim|https://www.coliseu.com.br/relogio-oslo-slim-feminino-olgsssvx0005-s1kx-brancoip457012-180297-p2287140|Mostrador branco; visto só na lista da Coliseu (link do produto)
OLGSSSVX0004 S1KX|Feminino Slim|https://www.coliseu.com.br/relogio-oslo-slim-feminino-olgsssvx0004-s1kx-brancoip457010-180295-p2288242|Mostrador branco; visto só na lista da Coliseu (link do produto)
OLGSSSVX0004 C1KX|Feminino Slim|https://www.coliseu.com.br/relogio-oslo-slim-feminino-olgsssvx0004-c1kx-champanheip457009-180294-p2288071|Mostrador champanhe; visto só na lista da Coliseu (link do produto)
OFTSKS9T0003 P1KP|Feminino Slim Cerâmica|https://www.coliseu.com.br/relogio-oslo-slim-ceramica-feminino-oftsks9t0003-p1kp-bicolorip456991-180273-p2288039|Bicolor com cerâmica; visto só na lista da Coliseu (link do produto)
OFGSSS9T0036 G2KX|Feminino Slim|https://www.coliseu.com.br/relogio-oslo-slim-feminino-ofgsss9t0036-g2kx-cinzaip456987-180269-p2287063|Mostrador cinza; visto só na lista da Coliseu (link do produto)
"""
VAR=[l.split('|') for l in V.strip().split('\n')]
# fotos/características confirmadas em fichas do site oficial (código base)
OF={'OMTKKCYM0001':('https://oslorelogios.com.br/picts/uploads/zoom/OMTKKCYM0001-BRANCO.jpg','Caixa de cerâmica, aço e acabamento rosé, pulseira de cerâmica, 42 mm, mostrador branco, vidro de safira, 30 m, cronógrafo com calendário'),
'OFBSSS9T0004':('https://oslorelogios.com.br/picts/uploads/zoom/OFBSSS9T0004-PRATA.jpg','Caixa e pulseira mesh de aço, 32 mm, mostrador azul, vidro de safira, 30 m'),
'OGTSSS9U0002':('https://oslorelogios.com.br/picts/uploads/zoom/OGTSSS9U0002-MISTO.jpg','Caixa de aço dourado, pulseira mesh de aço, 34 mm, mostrador cinza, vidro de safira, 30 m, calendário'),
'OLTSKS9T0006':('https://oslorelogios.com.br/picts/uploads/zoom/OLTSKS9T0006-ROSEGOLD.jpg','Caixa e pulseira de aço rosé com cerâmica, 22 mm, mostrador branco, vidro de safira, 30 m'),
'OLBSSSVX0004':('https://oslorelogios.com.br/picts/uploads/zoom/OLBSSSVX0004-PRATA.jpg','Caixa de aço e pulseira mesh, 19 mm, mostrador rosa ou azul, vidro de safira, 30 m'),
'OMTSSS9U0014':('https://www.orientrelogios.com.br/picts/uploads/OMTSSS9U0014-G1GX.jpg','Caixa de aço rosé, pulseira mesh preta, 42 mm, mostrador cinza, vidro de safira, 30 m, calendário'),
'OFGSCS9T0004':('https://oslorelogios.com.br/picts/uploads/zoom/OFGSCS9T0004-DOURADO.jpg','Caixa de aço dourado, pulseira de couro, 32 mm, mostrador cinza, vidro de safira, 30 m'),
'OMTSSS9U0007':('https://oslorelogios.com.br/picts/uploads/zoom/OMTSSS9U0007-AZUL.jpg','Caixa de aço dourado, pulseira mesh azul, 41 mm, mostrador azul, vidro de safira, 30 m, calendário'),
'OMTSSSVS0003':('https://oslorelogios.com.br/picts/uploads/zoom/OMTSSSVS0003-MISTO.jpg','Caixa de aço rosé, pulseira mesh, 40 mm, mostrador verde, vidro de safira, 30 m, energia solar'),
'OMTSSS9U0004':('https://oslorelogios.com.br/picts/uploads/zoom/OMTSSS9U0004-PRETO.jpg','Caixa de aço rosé, pulseira mesh preta, 43 mm, mostrador cinza, vidro de safira, 30 m, calendário'),
'OMGSSS9T0002':('https://oslorelogios.com.br/picts/uploads/zoom/OMGSSS9T0002-Dourado.jpg','Caixa e pulseira de aço dourado, 40 mm, mostrador preto, vidro de safira, 30 m'),
'OMYSSS9U0001':('https://oslorelogios.com.br/picts/uploads/zoom/OMYSSS9U0001-CINZA.jpg','Caixa de aço preto, pulseira mesh preta, 40 mm, mostrador cinza, vidro de safira, 30 m, calendário'),
'OMTSSS9T0021':('https://oslorelogios.com.br/picts/uploads/zoom/OMTSSS9T0021-Misto.jpg','Caixa e pulseira de aço rosé, 40 mm, mostrador preto, vidro de safira, 30 m'),
'OMGSSSVS0002':('https://oslorelogios.com.br/picts/uploads/zoom/OMGSSSVS0002-DOURADO.jpg','Caixa de aço dourado, pulseira mesh dourada, 40 mm, mostrador prata, vidro de safira, 30 m, energia solar'),
'OMYSSM6P0001':('https://www.orientrelogios.com.br/picts/uploads/OMYSSM6P0001-P1PX.jpg','Caixa e pulseira de aço preto, 42 mm, mostrador preto, vidro de safira, 30 m, fases da lua'),
}
