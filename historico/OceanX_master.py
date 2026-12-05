# ref -> [nome, url_pagina, imagem, fonte_url_busca(True/False)]
S='https://www.seriouswatches.com/products/'
M={}
def a(nome,ref,slug=None,img='',busca=True):
    M[ref]=[nome,(S+slug) if slug and not slug.startswith('http') else (slug or ''),img,busca]
CDN='https://cdn.shopify.com/s/files/1/2097/0921/'
# bronze stones (coleção p1)
for r,st in [('SMB551','Black Gold Sand Stone'),('SMB552','Lapis Lazuli Stone'),('SMB553','Malachite Stone'),('SMB554','Tiger Iron Stone'),('SMB555','Turquoise Stone'),('SMB556','Blood Stone')]:
    a(f'Sharkmaster Bronze {st}',r,f'oceanx-sharkmaster-bronze-{r.lower()}-'+st.lower().replace(' ','-')+'-limited-edition',busca=False)
M['SMB551'][2]='https://www.seriouswatches.com/cdn/shop/files/OX304OceanXSharkmasterBronzeSMB551BlackGoldSandStoneLimitedEdition1.png?v=1791493959'
for r,st in [('SMTi1001','Black Gold Sand Stone'),('SMTi1002','Lapis Lazuli Stone'),('SMTi1003','Malachite Stone'),('SMTi1004','Tiger Iron Stone'),('SMTi1005','Turquoise Stone'),('SMTi1006','Blood Stone')]:
    a(f'Sharkmaster 1000 Titanium {st}',r,f'oceanx-sharkmaster-1000-titanium-{r.lower()}-'+st.lower().replace(' ','-')+'-limited-edition',busca=False)
a('Sharkmaster 300+ Damascus Bronze','SMS332','oceanx-sharkmaster-300-damascus-bronze-sms332-limited-edition')
a('Sharkmaster 300+ Damascus Bronze','SMS331','oceanx-sharkmaster-300-damascus-bronze-sms331-limited-edition')
a('Sharkmaster 300+ Damascus','SMS324','oceanx-sharkmaster-300-sms324-limited-edition','https://images.ocarat.com/511282-home_default/watch-sharkmaster-300-swiss-made-sms324-oceanx.jpg')
a('Sharkmaster 300+ Damascus','SMS325','oceanx-sharkmaster-300-sms325-limited-edition')
a('Sharkmaster 300+','SMSB321','oceanx-sharkmaster-300-smsb321')
a('Sharkmaster 300+','SMS322','oceanx-sharkmaster-300-sms322')
a('Sharkmaster 300','SMS311','oceanx-sharkmaster-300-sms311')
a('Sharkmaster 1000 Titanium','SMTi1022','oceanx-sharkmaster-1000-titanium-smti1022-limited-edition',busca=False)
a('Sharkmaster 1000 Meteorite','SMS1002M','oceanx-sharkmaster-1000-meteorite-sms1002m',CDN+'products/OX188SMS1002M.png?v=1667205627',busca=False)
a('Sharkmaster 1000 Meteorite','SMS1001M','oceanx-sharkmaster-1000-meteorite-sms1001m',busca=False)
a('Sharkmaster Bronze Onyx','SMB541','oceanx-sharkmaster-bronze-smb541-onyx-limited-edition',busca=False)
a('Sharkmaster Bronze Tiger Iron','SMB544','oceanx-sharkmaster-bronze-smb544-tiger-iron-limited-edition',busca=False)
for r,le in [('SMS1111M9',1),('SMS1112M9',1),('SMS1151M9',1),('SMS1161M9',1),('SMS1121M9',1),('SMS1122M9',1),('SMS1011M9',0),('SMS1012M9',0),('SMS1021M9',0),('SMS1022M9',0),('SMS1031M9',0),('SMS1032M9',0),('SMS1041M9',1),('SMS1042M9',1),('SMS1043M9',1)]:
    a('Sharkmaster 1000 M9',r,f'oceanx-sharkmaster-1000-m9-{r.lower()}'+('-limited-edition' if le else ''),busca=False)
for r in ['SMS1011M9','SMS1012M9','SMS1032M9']: M[r][3]=True
sm1000={'SMS1005':CDN+'products/SMS1005PNG.png?v=1619294860','SMS1010':'','SMS1011':CDN+'files/sms1011.png?v=1683292876','SMS1012':'','SMS1013':CDN+'products/SMS1013.png?v=1616438466','SMS1014':CDN+'products/SMS1014_1.png?v=1529666074','SMS1015':CDN+'products/SMS1015_1.png?v=1560267829','SMS1017':CDN+'products/SMS10171.png?v=1605340245','SMS1019':'','SMS1021':CDN+'products/SMS1021.png?v=1616438506','SMS1022':'','SMS1023':'','SMS1024':'','SMS1025':'','SMS1026':'','SMS1027':'','SMS1028':'','SMS1033':CDN+'products/OX177SMS1033.png?v=1658739783','SMS1042':'','SMS1049':CDN+'products/SMS1049.png?v=1656591296','SMS1053':CDN+'products/SMS1053.png?v=1623404817','SMS1061B':CDN+'products/SMS1061B_1.png?v=1575054149','SMS1063':'','SMS1066B':'','SMS1067':CDN+'products/OX192SMS1067.png?v=1672828496','SMS1071':'','SMS1081B':'','SMS1084':'','SMS1088':'','SMS1089':'','SMS1131':'','SMS1132':'','SMS1133':'','SMS1134':'','SMS1135':'','SMS1151':'','SMS1161':'','SMS1162':''}
for r,i in sm1000.items(): a('Sharkmaster 1000',r,'oceanx-sharkmaster-1000-'+r.lower(),i)
for r in ['SMS1010','SMS1063','SMS1066B']: M[r][1]='https://feeltime.com.ua/ua/products/ocean-x-sharkmaster-1000-'+r.lower(); M[r][3]=False
for r in ['SMS600-12','SMS600-32','SMS611','SMS612','SMS613','SMS615','SMS622','SMS624','SMS625','SMS631','SMS632','SMS641','SMS642','SMS643']:
    a('Sharkmaster 600',r,'oceanx-sharkmaster-600-'+r.lower())
a('Sharkmaster 600','SMS600-21','https://feeltime.com.ua/ua/products/ocean-x-sharkmaster-600-sms600-21',busca=False)
vi={'VSMS521':CDN+'products/VSMS521_1.png?v=1560925183','VSMS522':CDN+'products/VSMS522.png?v=1578682239','VSMS513':CDN+'products/VSMS513.png?v=1586512308','VSMS571':CDN+'products/VSMS5711.png?v=1596267496'}
for r in ['VSMS513','VSMS521','VSMS522','VSMS527','VSMS531','VSMS533','VSMS541','VSMS542','VSMS551','VSMS553','VSMS571','VSMS591']:
    a('Sharkmaster-V',r,'oceanx-sharkmaster-v-'+r.lower(),vi.get(r,''))
for r in ['VSMS541','VSMS542','VSMS553']: M[r][1]='https://feeltime.com.ua/ua/products/ocean-x-sharkmaster-v-'+r.lower(); M[r][3]=False
a('Sharkmaster-V2','V2SMS-0512','oceanx-sharkmaster-v2-v2sms-0512')
a('Sharkmaster-V2','V2SMS-0515','oceanx-sharkmaster-v2-v2sms-0515')
a('Sharkmaster-V2 40 mm','V2SMS-0522','https://ocarat.com/en/sharkmaster-v2-40mm-watch-v2sms-0522-oceanx-125876.html','https://images.ocarat.com/568068-home_default/sharkmaster-v2-40mm-watch-v2sms-0522-oceanx.jpg',busca=False)
a('Sharkmaster-V2','V2SMS532','oceanx-sharkmaster-v2-v2sms532')
a('Sharkmaster-V2','V2SMS521','https://feeltime.com.ua/ua/products/ocean-x-sharkmaster-v2-v2sms521',busca=False)
a('Sharkmaster-V2','V2SMS511','https://feeltime.com.ua/ua/products/ocean-x-sharkmaster-v2-v2sms511',busca=False)
a('Sharkmaster GMT','SMS-GMT-501','oceanx-sharkmaster-gmt-automatic-sms-gmt-501',CDN+'products/OX185SMS-GMT-5011.png?v=1661158284')
a('Sharkmaster GMT','SMS-GMT-502','oceanx-sharkmaster-gmt-automatic-sms-gmt-502')
a('Sharkmaster GMT','SMS-GMT-521','',CDN+'products/OX187SMS-GMT-521.png?v=1666360166',busca=False)
a('Sharkmaster GMT','SMS-GMT-522','',busca=False)
a('Sharkmaster GMT 40 mm','SMS-GMT-0502','oceanx-sharkmaster-gmt-automatic-sms-gmt-0502')
a('Sharkmaster GMT 40 mm','SMS-GMT-0511','oceanx-sharkmaster-gmt-automatic-sms-gmt-0511')
a('Sharkmaster GMT 40 mm','SMS-GMT-0521','https://ocarat.com/en/oceanx-sharkmaster-gmt-40mm-watch-sms-gmt-0521-125880.html','https://images.ocarat.com/568023-home_default/oceanx-sharkmaster-gmt-40mm-watch-sms-gmt-0521.jpg',busca=False)
a('Sharkmaster GMT II','SMS-GMT-0212','oceanx-sharkmaster-gmt-sms-gmt-0212')
a('Sharkmaster GMT II','SMS-GMT-0223','oceanx-sharkmaster-gmt-sms-gmt-0223')
for r in ['NVS311','NVS312','NVS321','NVS322','NVS323','NVS331','NVS332','NVS341','NVS342','NVS343','NVS352']:
    a('Navigator',r,'oceanx-navigator-'+r.lower())
for r in ['SRS111','SRS112','SRS113','SRS114','SRS115']: a('Speed Racer Chronograph',r,'oceanx-speed-racer-chronograph-'+r.lower())
for r in ['SRS211','SRS212','SRS233']: a('Speed Racer II Chronograph',r,'oceanx-speed-racer-ii-chronograph-'+r.lower())
M['SRS211'][2]=CDN+'products/SRS2111.png?v=1596016689'; M['SRS212'][2]='https://images.ocarat.com/271457-home_default/speed-racer-ii-chronograph-watch-srs212-oceanx.jpg'
a('Speed Racer II Chronograph','SRS232','https://www.watchia.com/world/oceanx-speed-racer-ii-chronograph-srs232.html')
a('Speed Racer III Chronograph','SRS321','https://www.watchia.com/world/oceanx-speed-racer-iii-chronograph-srs321.html')
a('Hawkmaster','HMS111','oceanx-hawkmaster-hms111','https://images.ocarat.com/560158-home_default/hawkmaster-white-ref1-watch.jpg')
a('Hawkmaster','HMS112','oceanx-hawkmaster-hms112','https://images.ocarat.com/560160-home_default/hawkmaster-blue-black-hms112-oceanx.jpg')
a('Hawkmaster','HMS311','oceanx-hawkmaster-hms311')
a('Hawkmaster II','HMS2111','oceanx-hawkmaster-hms2111','https://images.ocarat.com/563455-home_default/hawkmaster-ii-black-watch.jpg')
a('Hawkmaster II','HMS2112','oceanx-hawkmaster-hms2112','https://images.ocarat.com/563459-home_default/hawkmaster-ii-blue-watch-hms2112-oceanx.jpg')
a('Hawkmaster II','HMS2121','oceanx-hawkmaster-ii-hms2121')
a('Hawkmaster II','HMS2102','oceanx-hawkmaster-ii-hms2102','https://images.ocarat.com/565650-home_default/hawkmaster-ii-blue-watch-hms2102-oceanx.jpg')
if __name__=='__main__':
    print(len(M),'com imagem:',sum(1 for v in M.values() if v[2]))
# --- rodada 2 (buscas §2c) ---
X='https://www.seriouswatches.com/'
def b(nome,ref,url,img=''): M[ref]=[nome,url,img,True]
b('Sharkmaster 1000 Titanium','SMTi1011','https://www.seriouswatches.com/products/oceanx-sharkmaster-1000-titanium-smti1011-limited-edition')
b('Sharkmaster 1000 Titanium','SMTi1012','https://seriouswatches.com/products/oceanx-sharkmaster-1000-titanium-smti1012-limited-edition')
b('Sharkmaster 1000 Titanium','SMTi1021','https://seriouswatches.com/products/oceanx-sharkmaster-1000-titanium-smti1021-limited-edition')
b('Sharkmaster 1000','SMS1003','https://www.seriouswatches.com/collections/chrono24/products/oceanx-sharkmaster-1000-sms1003')
b('Sharkmaster 1000','SMS1004','https://www.seriouswatches.com/products/oceanx-sharkmaster-1000-sms1004')
b('Sharkmaster 1000','SMS1083','https://seriouswatches.com/products/oceanx-sharkmaster-1000-sms1083')
b('Sharkmaster 1000','SMS1051B','https://www.seriouswatches.com/products/oceanx-sharkmaster-1000-sms1051b-pre-owned')
b('Sharkmaster 1000','SMS1055','https://www.ebay.com/itm/226455538067','https://i.ebayimg.com/images/g/kFgAAOSwE3dnO5d8/s-l1600.jpg')
b('Sharkmaster 1000 M9','SMS1002M9','https://seriouswatches.com/products/oceanx-sharkmaster-1000-sms1002m9')
b('Sharkmaster 1000 M9','SMS1003M9','https://www.seriouswatches.com/products/oceanx-sharkmaster-1000-sms1003m9')
b('Sharkmaster 1000 M9','SMS1004M9','https://www.seriouswatches.com/products/oceanx-sharkmaster-1000-sms1004m9')
b('Sharkmaster Bronze M9','SMB531','https://seriouswatches.com/products/oceanx-sharkmaster-bronze-m9-smb531')
b('Sharkmaster Bronze M9','SMB532SW','https://seriouswatches.com/products/oceanx-sharkmaster-bronze-m9-smb532sw-limited-edition')
b('Sharkmaster Bronze M9','SMB533','https://www.seriouswatches.com/products/oceanx-sharkmaster-bronze-m9-smb533')
b('Sharkmaster Bronze Malachite','SMB543','https://www.seriouswatches.com/collections/all-watches/products/oceanx-sharkmaster-bronze-smb543-malachite-limited-edition')
# urls exatas de busca para os que falharam
F={'SMB553':X+'collections/all-products/products/oceanx-sharkmaster-bronze-smb553-malachite-stone-limited-edition',
'SMB554':X+'collections/diving-watches/products/oceanx-sharkmaster-bronze-smb554-tiger-iron-stone-limited-edition',
'SMTi1005':X+'products/oceanx-sharkmaster-1000-titanium-smti1005-turquoise-stone-limited-edition',
'SMTi1001':X+'collections/all-products/products/oceanx-sharkmaster-1000-titanium-smti1001-black-gold-sand-stone-limited-edition',
'SMTi1022':X+'products/oceanx-sharkmaster-1000-titanium-smti1022-limited-edition',
'SMB541':X+'collections/bronze-watches/products/oceanx-sharkmaster-bronze-smb541-onyx-limited-edition',
'SMB544':X+'collections/micro-brands/products/oceanx-sharkmaster-bronze-smb544-tiger-iron-limited-edition',
'SMS1111M9':X+'collections/diving-watches/products/oceanx-sharkmaster-1000-m9-sms1111m9-limited-edition'.replace('sms1111m9','sms1112m9') if False else X+'collections/limited-editions/products/oceanx-sharkmaster-1000-m9-sms1111m9-limited-edition',
'SMS1112M9':X+'collections/diving-watches/products/oceanx-sharkmaster-1000-m9-sms1112m9-limited-edition',
'SMS1151M9':X+'collections/diving-watches/products/oceanx-sharkmaster-1000-m9-sms1151m9-limited-edition',
'SMS1161M9':X+'collections/diving-watches/products/oceanx-sharkmaster-1000-m9-sms1161m9-limited-edition',
'SMS1121M9':X+'collections/diving-watches/products/oceanx-sharkmaster-1000-m9-sms1121m9-limited-edition',
'SMS1122M9':X+'collections/diving-watches/products/oceanx-sharkmaster-1000-m9-sms1122m9-limited-edition',
'SMS1011M9':'https://seriouswatches.com/products/oceanx-sharkmaster-1000-m9-sms1011m9',
'SMS1012M9':X+'collections/b-stock/products/oceanx-sharkmaster-1000-m9-sms1012m9-pre-owned',
'SMS1022M9':X+'collections/all-watches/products/oceanx-sharkmaster-1000-m9-sms1022m9',
'SMS1043M9':X+'collections/summer-watches/products/oceanx-sharkmaster-1000-m9-sms1043m9-limited-edition',
'SMS1011':X+'collections/diving-watches/products/oceanx-sharkmaster-1000-sms1011',
'SMS1028':X+'collections/oceanx/products/oceanx-sharkmaster-1000-sms1028',
'SMS1084':'https://seriouswatches.com/collections/oceanx/products/oceanx-sharkmaster-1000-sms1084',
'SMS1089':X+'collections/mechanical-watches/products/oceanx-sharkmaster-1000-sms1089',
'SMS1151':X+'collections/micro-brands/products/oceanx-sharkmaster-1000-sms1151',
'SMS613':X+'collections/categories/products/oceanx-sharkmaster-600-sms613',
'SMS622':X+'collections/categories/products/oceanx-sharkmaster-600-sms622',
'SMS642':X+'collections/oceanx/products/oceanx-sharkmaster-600-sms642',
'SMS322':X+'collections/categories/products/oceanx-sharkmaster-300-sms322',
'SMS-GMT-502':X+'collections/oceanx/products/oceanx-sharkmaster-gmt-automatic-sms-gmt-502',
'SMS-GMT-0502':X+'collections/gmt-watches/products/oceanx-sharkmaster-gmt-automatic-sms-gmt-0502',
'SMS-GMT-0511':X+'collections/all-products/products/oceanx-sharkmaster-gmt-automatic-sms-gmt-0511',
'SMS-GMT-0223':X+'collections/all-watches/products/oceanx-sharkmaster-gmt-sms-gmt-0223',
'NVS312':X+'collections/micro-brands/products/oceanx-navigator-nvs312',
'NVS322':X+'collections/oceanx/products/oceanx-navigator-nvs322',
'NVS331':X+'collections/oceanx/products/oceanx-navigator-nvs331',
'SRS233':X+'collections/oceanx/products/oceanx-speed-racer-ii-chronograph-srs233',
'VSMS527':'https://seriouswatches.com/products/oceanx-sharkmaster-v-vsms527',
'VSMS533':X+'products/oceanx-sharkmaster-v-vsms533',
'V2SMS-0515':X+'products/oceanx-sharkmaster-v2-v2sms-0515',
}
for k,u in F.items(): M[k][1]=u; M[k][3]=True
M['VSMS541'][1]='https://thewatchpreserve.com/products/43mm-oceanx-vsms-541-0113-sharkmaster-v-diver-mens-automatic-wristwatch-steel'; M['VSMS541'][2]='https://thewatchpreserve.com/cdn/shop/files/43mm-oceanx-vsms-541-0113-sharkmaster-v-diver-mens-sn0j5hba.jpg?v=1792960782'
M['V2SMS521'][1]='https://www.watchpatrol.net/listing/2135821/'; M['V2SMS521'][2]='https://img.watchpatrol.net/DXBbe0Vltd5ijGo0_0sm6UaX-hxk7J6GwOfOsV2jaIM/rs:fill:600:600/plain/img/full/cf2ba50fce3e5f1cea383703d339fdc2b47349a5.jpg'
M['SMS-GMT-521'][1]='https://www.ebay.de/itm/226055451283'
M['SMTi1022'][2]='https://i.ebayimg.com/images/g/doUAAOSwMyhnkWXh/s-l1600.jpg'
M['SMS1012M9'][2]='https://i.ebayimg.com/images/g/OHMAAOSwYlRmRNiF/s-l1600.jpg'
M['SMS600-12'][1]='https://www.newegg.com/p/00I-04JZ-00002'
