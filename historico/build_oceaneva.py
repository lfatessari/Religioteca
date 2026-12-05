import json
C='https://cdn.shopify.com/s/files/1/0074/5432/6835/files/'
R=[]  # (nome, codigo, img, carac)
def add(n,c,i,e): R.append([n,c,i,e])
# watches.com 10-atm oembed (verbatim SKUs/thumbs)
oe = """Deep Marine Explorer GMT Automatic 1250M Pro Diver – preto e azul|BK.RD.NH.BL.GMT.ST|oceaneva-deep-marine-explorer-gmt-automatic-black-blue-bkrdnhblgmtst-288664.jpg?v=1749275386|GMT1
Deep Marine Explorer GMT Automatic 1250M Pro Diver – laranja e preto|BK.BL.NH.OY.GMT.ST|oceaneva-deep-marine-explorer-gmt-automatic-1250m-pro-diver-orange-blue-bkblnhoygmtst-144626.jpg?v=1749275364|GMT1
Deep Marine Explorer GMT Automatic 1250M Pro Diver – verde e preto|BK.GR.NH.BK.GMT.ST|oceaneva-deep-marine-explorer-gmt-automatic-1250m-pro-diver-green-black-bkgrnhbkgmtst-202100.jpg?v=1749275376|GMT1
Deep Marine Explorer GMT Automatic 1250M Pro Diver – azul e vermelho|BL.RD.NH.BL.GMT.ST|oceaneva-deep-marine-explorer-gmt-automatic-1250m-pro-diver-blue-red-blrdnhblgmtst-539356.jpg?v=1749275372|GMT1
Deep Marine Explorer GMT Automatic 1250M Pro Diver – azul e laranja|BL.BL.NH.OY.GMT.ST|oceaneva-deep-marine-explorer-gmt-automatic-1250m-pro-diver-blue-orange-blblnhoygmtst-903871.jpg?v=1749275368|GMT1
Deep Marine Explorer GMT Automatic 1250M Pro Diver – azul|BL.BL.NH.BK.GMT.ST|oceaneva-deep-marine-explorer-gmt-automatic-1250m-pro-diver-blue-blblnhbkgmtst-272946.jpg?v=1749275360|GMT1
Deep Marine Explorer II 1250M Pro Diver Black Dial Black IP – edição limitada|BKIIB-BKIP|oceaneva-deep-marine-explorer-ii-automatic-1250m-pro-diver-black-dial-black-ip-limited-edition-bkiib-bkip-353962.jpg?v=1749275402|II
Deep Marine Explorer II 1250M Pro Diver Black Brown – edição limitada|BKII200BRST|oceaneva-deep-marine-explorer-ii-automatic-1250m-pro-diver-black-brown-limited-edition-bkii200brst-336958.jpg?v=1749275399|II
Deep Marine Explorer II 1250M Pro Diver Brown Black – edição limitada|BRII200BKST|oceaneva-deep-marine-explorer-ii-automatic-1250m-pro-diver-brown-black-limited-edition-brii200bkst-283853.jpg?v=1749275419|II
Deep Marine Explorer II 1250M Pro Diver Gray – edição limitada|BKII200SVST|oceaneva-deep-marine-explorer-ii-automatic-1250m-pro-diver-gray-limited-edition-bkii200svst-721202.jpg?v=1749275436|II
Deep Marine Explorer II 1250M Pro Diver Gray Black IP – edição limitada|BKIIGMG-BKIP|oceaneva-deep-marine-explorer-ii-automatic-1250m-pro-diver-gray-black-ip-limited-edition-bkiigmg-bkip-265962.jpg?v=1749275429|II
Titanium Deep Marine Explorer GMT Automatic 1250M Black (luneta de cerâmica, GMT branco)|BK.BK.NHCR.WH.GMT.TT|oceaneva-titanium-deep-marine-explorer-gmt-automatic-1250m-black-bkbknhcrwhgmttt-792992.jpg?v=1749275612|GMTTI
Titanium Deep Marine Explorer II Red – edição limitada|BKII200RDMOPTT|oceaneva-titanium-deep-marine-explorer-ii-automatic-red-limited-edition-bkii200rdmoptt-996783.jpg?v=1749275769|IITI
Titanium Deep Marine Explorer II Copper – edição limitada|BKII200SLSTT|oceaneva-titanium-deep-marine-explorer-ii-automatic-copper-limited-edition-bkii200slstt-526904.jpg?v=1749275489|IITI
Titanium Deep Marine Explorer GMT Automatic 1250M Black Blue|BK.BK.NHCR.BL.GMT.TT|oceaneva-titanium-deep-marine-explorer-gmt-automatic-1250m-black-blue-bkbknhcrblgmttt-335728.jpg?v=1749275606|GMTTI
Titanium Deep Marine Explorer II Pro Diver Light Gray – edição limitada|BKII200SVTT|oceaneva-titanium-deep-marine-explorer-ii-pro-diver-light-gray-limited-edition-bkii200svtt-120873.jpg?v=1749275497|IITI
Titanium Deep Marine Explorer II Blue – edição limitada|BKII200BLMOPTT|oceaneva-titanium-deep-marine-explorer-ii-automatic-blue-limited-edition-bkii200blmoptt-787122.jpg?v=1749275506|IITI
Titanium Deep Marine Explorer II Mother of Pearl – edição limitada|BKII200WHMOPTT|oceaneva-titanium-deep-marine-explorer-ii-automatic-mother-of-pearl-limited-edition-bkii200whmoptt-357563.jpg?v=1749275510|IITI
Titanium Deep Marine Explorer II White Blue – edição limitada|BLIIBK200WHTT|oceaneva-titanium-deep-marine-explorer-ii-automatic-white-blue-limited-edition-bliibk200whtt-227989.jpg?v=1749275502|IITI
Titanium Deep Marine Explorer II 1250M Blue Black|BKIIHBLBTT|oceaneva-titanium-deep-marine-explorer-ii-automatic-1250m-blue-black-bkiihblbtt-690542.jpg?v=1749275456|IITI
Deep Marine Explorer II 1250M Pro Diver Gunmetal Gray – edição limitada|BKII200GMGST|oceaneva-deep-marine-explorer-ii-automatic-1250m-pro-diver-gunmetal-gray-limited-edition-bkii200gmgst-526759.jpg?v=1749275773|II
Titanium Deep Marine Explorer II 1250M Aquamarine Mother of Pearl – edição limitada|BKII200AQMOPTT|oceaneva-titanium-deep-marine-explorer-ii-automatic-1250m-aquamarine-mother-of-pearl-limited-edition-bkii200aqmoptt-890620.jpg?v=1749275449|IITI
Titanium Deep Marine Explorer II 1250M Black Green – edição limitada|GRII200BKTT|oceaneva-titanium-deep-marine-explorer-ii-automatic-1250m-black-green-limited-edition-grii200bktt-216016.jpg?v=1749275453|IITI
Titanium Deep Marine Explorer II 1250M All Blue – edição limitada|BLII200BLTT|oceaneva-titanium-deep-marine-explorer-ii-automatic-1250m-all-blue-limited-edition-blii200bltt-299959.jpg?v=1749275462|IITI
Titanium Deep Marine Explorer II 1250M Navy – edição limitada|BKII200NBLTT|oceaneva-titanium-deep-marine-explorer-ii-automatic-1250m-navy-limited-edition-bkii200nbltt-757627.jpg?v=1749275468|IITI
Titanium Deep Marine Explorer II 1250M Yellow – edição limitada|BKII200YLTT|oceaneva-titanium-deep-marine-explorer-ii-automatic-1250m-yellow-limited-edition-bkii200yltt-383399.jpg?v=1749275480|IITI
Deep Marine Explorer II 1250M Pro Diver Brown – edição limitada|BRII200BRST|oceaneva-deep-marine-explorer-ii-automatic-1250m-pro-diver-brown-limited-edition-brii200brst-860294.jpg?v=1749275392|II
Deep Marine Explorer III 3000M Pro Diver Black – edição limitada|STIIIBK200ST|oceaneva-deep-marine-explorer-iii-automatic-3000m-pro-diver-black-limited-edition-stiiibk200st-779572.jpg?v=1749275523|III
Deep Marine Explorer III 3000M Pro Diver Rose Gold – edição limitada|RGIIIBK200ST|oceaneva-deep-marine-explorer-iii-automatic-3000m-pro-diver-rose-gold-limited-edition-rgiiibk200st-501144.jpg?v=1749275573|III
Deep Marine Explorer III 3000M Pro Diver Black Mother of Pearl – edição limitada|BKIIIBKMP200BK|oceaneva-deep-marine-explorer-iii-automatic-3000m-pro-diver-black-mother-of-pearl-limited-edition-bkiiibkmp200bk-733463.jpg?v=1749275527|III
Deep Marine Explorer III 3000M Pro Diver Green Mother of Pearl – edição limitada|STIIIGRMP200ST|oceaneva-deep-marine-explorer-iii-automatic-3000m-pro-diver-green-mother-of-pearl-limited-edition-stiiigrmp200st-444497.jpg?v=1749275556|III
Deep Marine Explorer III 3000M Pro Diver Black Green Mother of Pearl – edição limitada|BKIIIGRMP200BK|oceaneva-deep-marine-explorer-iii-automatic-3000m-pro-diver-black-green-mother-of-pearl-limited-edition-bkiiigrmp200bk-503855.jpg?v=1749275519|III
Deep Marine Explorer III 3000M Pro Diver Black Gray Mother of Pearl – edição limitada|BKIIIGMMP200BK|oceaneva-deep-marine-explorer-iii-automatic-3000m-pro-diver-black-gray-mother-of-pearl-limited-edition-bkiiigmmp200bk-932087.jpg?v=1749275569|III
Deep Marine Explorer III 3000M Pro Diver Navy Mother of Pearl – edição limitada|STIIINBMP200ST|oceaneva-deep-marine-explorer-iii-automatic-3000m-pro-diver-navy-mother-of-pearl-limited-edition-stiiinbmp200st-153272.jpg?v=1749275780|III
Deep Marine Explorer III 3000M Pro Diver Black Navy Mother of Pearl – edição limitada|BKIIINBMP200BK|oceaneva-deep-marine-explorer-iii-automatic-3000m-pro-diver-black-navy-mother-of-pearl-limited-edition-bkiiinbmp200bk-334243.jpg?v=1749275531|III
Deep Marine Explorer III 3000M Pro Diver White Mother of Pearl – edição limitada|STIIIWMP200ST|oceaneva-deep-marine-explorer-iii-automatic-3000m-pro-diver-white-mother-of-pearl-limited-edition-stiiiwmp200st-354359.jpg?v=1749275577|III
Deep Marine Explorer III 3000M Pro Diver Black White Mother of Pearl – edição limitada|BKIIIWMP200BK|oceaneva-deep-marine-explorer-iii-automatic-3000m-pro-diver-black-white-mother-of-pearl-limited-edition-bkiiiwmp200bk-484238.jpg?v=1749275538|III
Deep Marine Explorer GMT 1250M Pro Diver Black Silver (quartzo)|SL.BK.RH.BK.GMT.ST|oceaneva-deep-marine-explorer-gmt-1250m-pro-diver-black-silver-slbkrhbkgmtst-924648.jpg?v=1749275580|GMTQ
Deep Marine Explorer GMT 1250M Pro Diver Red Black (quartzo)|SL.RD.RH.BK.GMT.ST|oceaneva-deep-marine-explorer-gmt-1250m-pro-diver-red-black-slrdrhbkgmtst-553697.jpg?v=1749275590|GMTQ
Titanium Deep Marine Explorer GMT 1250M Black Gray|BK.BK.NHCR.GMT.TT|oceaneva-titanium-deep-marine-explorer-gmt-automatic-1250m-black-gray-bkbknhcrgmttt-409444.jpg?v=1749275620|GMTTI
Titanium Deep Marine Explorer GMT 1250M Black Green|BK.GR.NHCR.BK.GMT.TT|oceaneva-titanium-deep-marine-explorer-gmt-automatic-1250m-black-green-bkgrnhcrbkgmttt-798584.jpg?v=1749275624|GMTTI
Titanium Deep Marine Explorer GMT 1250M All Blue|BL.WH.NHCR.BL.GMT.TT|oceaneva-titanium-deep-marine-explorer-gmt-automatic-1250m-all-blue-blwhnhcrblgmttt-303502.jpg?v=1749275628|GMTTI
Titanium Deep Marine Explorer GMT 1250M White Black|WH.BK.NHCR.WH.GMT.TT|oceaneva-titanium-deep-marine-explorer-gmt-automatic-1250m-white-black-whbknhcrwhgmttt-145614.jpg?v=1749275633|GMTTI
Titanium Deep Marine Explorer GMT 1250M White Blue|WH.WH.NHCR.BL.GMT.TT|oceaneva-titanium-deep-marine-explorer-gmt-automatic-1250m-white-blue-whwhnhcrblgmttt-973471.jpg?v=1749275637|GMTTI
Titanium Deep Marine Explorer GMT 1250M All White|WH.WH.NHCR.GMT.TT|oceaneva-titanium-deep-marine-explorer-gmt-automatic-1250m-all-white-whwhnhcrgmttt-718381.jpg?v=1749275616|GMTTI
OceanTrek GMT 200m Blue|OTBL200M34NH|oceaneva-oceantrek-gmt-200m-automatic-blue-otbl200m34nh-496327.jpg?v=1749275718|OT
OceanTrek GMT 200m Silver – pulseira marrom|OTSV200M34NH|oceaneva-oceantrek-gmt-200m-automatic-silver-brown-otsv200m34nh-brown-strap-718741.jpg?v=1749275766|OT
OceanTrek GMT 200m Gray – pulseira preta|OTGRY200M34NH|oceaneva-oceantrek-gmt-200m-automatic-gray-black-otgry200m34nh-black-strap-178603.jpg?v=1749275727|OT"""
CAR={'GMT1':'Aço 316L; automático com GMT (NH34/NH); 1250 m. US$ 749 na watches.com.',
'II':'Aço 316L, 42 mm, 14,8 mm; Sellita SW200-1 automático; 1250 m; luneta de cerâmica; edição limitada (1.000 peças segundo a watches.com).',
'GMTTI':'Titânio; automático NH34 com GMT; luneta de cerâmica; 1250 m.',
'IITI':'Titânio; Sellita SW200-1 automático; 1250 m; edição limitada.',
'III':'Aço 316L, 42 mm; Sellita SW200-1 automático; 3000 m; edição limitada.',
'GMTQ':'Aço 316L; quartzo suíço Ronda com GMT; 1250 m. US$ 449,99 na watches.com.',
'OT':'Aço; automático NH34 com GMT; 200 m. US$ 349 na watches.com.'}
for l in oe.splitlines():
    n,c,i,k=l.split('|'); add(n,c,C+i,CAR[k])
# variante OceanTrek silver preta / gray marrom = mesma referência; manter só as já acima (diferença de pulseira não vira linha extra)
json.dump(R,open('oceaneva_R.json','w'),ensure_ascii=False,indent=0)
print(len(R))
