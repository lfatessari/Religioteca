import json
R={}  # code -> (name, url, chars)
def add(code,name,url,ch=''):
    k=code.upper().replace('-','').replace(' ','')
    if k in R:
        n,u,c=R[k]
        # prefer image over page link
        if ('/cdn/' in url or url.lower().endswith(('.jpg','.png','.webp')) or 'modelImage' in url) and not ('/cdn/' in u or u.lower().split('?')[0].endswith(('.jpg','.png','.webp')) or 'modelImage' in u):
            R[k]=(n,url,c or ch)
        elif not c and ch: R[k]=(n,u,ch)
        return
    R[k]=(name.replace('|','/'),url,ch.replace('|','/'))
IP='https://www.ippojapanwatch.com/products/'
P4='https://www.ippojapanwatch.com/collections/tendence?page=4'
VP4='Visto só na lista da loja IPPO Japan Watch (link da página da coleção). '
# ippo page 4
for c,n,ch in [('TY460011','Gulliver 47','Unissex, pulseira de borracha.'),('TY430141','Glam 47','Feminino, rosa.'),('TY146003','Alutech Gulliver','Preto.'),('TY143102','Japan Icon Hokusai','Branco.'),('TY046016','Gulliver Round','Tamanho grande (oversized).'),('TY023011-BK-ELT','Kingdome','Preto, pulseira de silicone.'),('TY023005-RE-ELT','Kingdome','Preto.'),('TY023005','Kingdome','Pulseira de borracha.'),('TY023003','Kingdome','Unissex, pulseira de borracha.'),('TY016001','Dome','Caixa de aço inoxidável.'),('TY013002','Dome','Preto, quartzo.'),('TY013001','Dome','Caixa de aço inoxidável.'),('TG930113R','Gulliver Round Rainbow','Branco, 10 ATM.'),('TG036013-RB-ELT','Gulliver Round Chrono','Cronógrafo, pulseira de silicone.'),('TY532029','Flash – colaboração One Piece (Brook)',''),('TY532028','Flash – colaboração One Piece (Franky)',''),('TY532026','Flash – colaboração One Piece (Chopper)',''),('TY532024','Flash – colaboração One Piece (Sanji)',''),('TY532023','Flash – colaboração One Piece (Usopp)',''),('TY046019','Gulliver Round','Unissex, pulseira de borracha.')]:
    add(c,n,P4,VP4+ch)
pg=lambda s:IP+s
VP='Visto só na página da loja IPPO Japan Watch (link da página). '
L=[('TY933010','Flash – colaboração Final Fantasy X (Yuna), edição limitada','tendence-ty933010-final-fantasy-x-collaboration-yuna-model-limited-edition-water-resistant-2-year-warranty-unique-design',''),
('TY023008-P','Kingdome – colaboração One Piece (Revival), edição limitada','tendence-ty023008-p-one-piece-collaboration-revival-limited-edition-water-resistant-stylish-design-2-year-warranty',''),
('TY532027','Flash – colaboração One Piece (Robin)','tendence-ty532027-stylish-flash-collaboration-robin-watch-with-2-year-warranty-durable-design-and-unique-aesthetic',''),
('TY532021','Flash – colaboração One Piece (Luffy)','tendence-ty532021-luffy-collaboration-watch-with-2-year-warranty-bold-design-water-resistant-stylish-timepiece-for-any-occasion',''),
('TY146110','Alutech Gulliver – colaboração Final Fantasy X (Tidus), edição limitada','tendence-ty146110-final-fantasy-x-collaboration-tidus-model-limited-edition-2-year-warranty-unique-design-exclusive',''),
('TY230005','K9 Tourbillon','tendence-ty230005-luxury-k9-tourbillion-2-year-warranty-black-stylish-design-swiss-movement','Preto, turbilhão, movimento suíço. ¥495.000.'),
('TY023009-P','Kingdome – colaboração One Piece (Revival), edição limitada','tendence-ty023009-p-one-piece-collaboration-revival-model-waterproof-stylish-design-2-year-warranty-limited-edition',''),
('TY146008','Alutech Gulliver','tendence-ty146008-stylish-mens-rubber-strap-authentic-2-year-warranty-water-resistant-durable-design','Masculino, pulseira de borracha.'),
('TY046022','Gulliver','tendence-ty046022-stylish-mens-rubber-strap-authentic-2-year-warranty-water-resistant-fashionable-design','Masculino, pulseira de borracha.'),
('TY023019','Kingdome – colaboração Kamen Rider, 55º aniversário, edição limitada','tendence-ty023019-55th-anniversary-collaboration-limited-edition-kamen-rider-1-year-warranty-authentic-design',''),
('TY933001',"De'Color Medium Sky",'tendence-decolor-medium-ty933001-womens-quartz-watch','Feminino, quartzo.'),
('TY046025','Gulliver Attitude','tendence-gulliver-attitude-ty046025-quartz-mens-watch','Masculino, quartzo.'),
('TY562002','Flash','tendence-flash-ty562002-white-dial-quartz-watch','Mostrador branco, quartzo.'),
('TY930066','Crazy Medium','tendence-crazy-medium-ty930066-silver-quartz-womens-watch','Prata, feminino, quartzo.'),
('TG460011','Gulliver Round Chrono','tendence-gulliver-round-chrono-tg460011-mens-black-quartz-watch',''),
('TY023010','Kingdome','tendence-ty023010-stylish-mens-rubber-strap-authentic-2-year-warranty-water-resistant-unique-design','Masculino, pulseira de borracha.'),
('TY023020','Kingdome – colaboração Kamen Rider Kabuto, 20º aniversário, edição limitada','tendence-ty023020-kamen-rider-kabuto-20th-anniversary-collaboration-limited-edition-black-water-resistant-1-year','Preto.'),
('TY046023','Gulliver Chrono','tendence-ty046023-bold-design-swiss-quartz-movement-water-resistant-stylish-chronograph','Cronógrafo, quartzo suíço.'),
('TG046015','Gulliver Round – colaboração Kamen Rider Agito, 25º aniversário, edição limitada','tendence-tg046015-kamen-rider-agito-25th-anniversary-collaboration-limited-edition-stylish-black-design-1-year-warranty','Preto.'),
('TY046026','Gulliver','tendence-ty046026-mens-silicone-strap-authentic-2-year-warranty-stylish-design-durable-water-resistant','Masculino, pulseira de silicone.'),
('TY132010','Twinkle','tendence-ty132010-stylish-design-water-resistant-2-year-warranty-quartz-movement','Quartzo.'),
('TY146102',"De'Color",'tendence-ty146102-stylish-peachgray-design-water-resistant-2-year-warranty-high-quality-materials','Pêssego e cinza.'),
('TY532013','Flash Street','tendence-ty532013-unisex-rubber-strap-authentic-2-year-warranty-stylish-design-water-resistant','Mostrador preto e laranja, aro interno e caixa azul-claros.'),
('TY930065','Gulliver Medium','tendence-ty930065-stylish-womens-silicone-strap-water-resistant-2-year-warranty-elegant-design','Feminino, pulseira de silicone.'),
('TY046021','Gulliver','tendence-ty046021-mens-rubber-strap-authentic-timepiece-2-year-warranty-stylish-design-water-resistant','Masculino, pulseira de borracha.'),
('TY939002','Gulliver Medium','tendence-ty939002-unisex-rubber-strap-authentic-2-year-warranty-stylish-design-water-resistant','Unissex.'),
('TY132007','Twinkle','tendence-ty132007-stylish-womens-leather-strap-authentic-2-year-warranty-water-resistant-elegant-design','Feminino, pulseira de couro.'),
('TY023011','Kingdome','tendence-ty023011-mens-rubber-strap-authentic-2-year-warranty-stylish-design-water-resistant-durable-build',''),
('TY939003','Gulliver Medium','tendence-ty939003-unisex-rubber-strap-authentic-2-year-warranty-stylish-design-water-resistant','Unissex.'),
('TY132008','Twinkle','tendence-ty132008-womens-leather-strap-genuine-product-2-year-warranty-stylish-design-water-resistant','Feminino, pulseira de couro.'),
('TY932001','Gulliver Medium','tendence-ty932001-stylish-womens-watch-rubber-strap-authentic-2-year-warranty-water-resistant-elegant-design','Feminino, pulseira de borracha.'),
('TY046024','Gulliver','tendence-ty046024-stylish-mens-rubber-strap-authentic-2-year-warranty-water-resistant-durable-design','Masculino, pulseira de borracha.'),
('TY933003',"De'Color Medium Spring Sunset",'tendence-ty933003-stylish-silicone-strap-waterproof-lightweight-elegant-design-2-year-warranty','Exclusivo do Japão.'),
('TY023012','Kingdome','tendence-ty023012-mens-silicone-strap-authentic-2-year-warranty-water-resistant-stylish-design',''),
('TY132009','Twinkle','tendence-ty132009-stylish-leather-strap-elegant-design-water-resistant-2-year-warranty','Pulseira de couro.'),
('TY146103',"De'Color",'tendence-ty146103-stylish-rubber-strap-water-resistant-swiss-movement-2-year-warranty','Movimento suíço.'),
('TY146105',"De'Color",'tendence-ty146105-unisex-rubber-strap-authentic-2-year-warranty-stylish-design-water-resistant','Unissex.'),
('TY023004P','Kingdome','tendence-ty023004p-stylish-womens-watch-rubber-strap-2-year-warranty-water-resistant-elegant-design','Feminino.'),
('TY930064','Gulliver Medium','tendence-ty930064-stylish-silicone-strap-water-resistant-elegant-design-2-year-warranty',''),
('TY023007','Kingdome','tendence-ty023007-unisex-silicone-strap-authentic-2-year-warranty-water-resistant-stylish-design','Unissex.'),
('TY933002',"De'Color Medium Beach",'tendence-ty933002-stylish-womens-silicone-strap-authentic-2-year-warranty-water-resistant-lightweight-design','Feminino.'),
('TY562001','Flash','tendence-ty562001-stylish-mens-watch-rubber-strap-authentic-2-year-warranty-water-resistant-fashionable-design','Masculino.'),
('TY146101',"De'Color",'tendence-ty146101-stylish-mens-rubber-strap-authentic-2-year-warranty-water-resistant-lightweight-design','Masculino.'),
('TY939001','Gulliver Medium','tendence-ty939001-unisex-rubber-strap-authentic-2-year-warranty-water-resistant-stylish-design','Unissex.'),
('TG930060','Gulliver Medium','tendence-tg930060-stylish-silicone-strap-water-resistant-elegant-design-2-year-warranty',''),
('TY430143','Glam 47','tendence-ty430143-stylish-white-design-2-year-warranty-quartz-movement-water-resistant','Branco.'),
('TG046014','Gulliver Round Chrono','tendence-tg046014-stylish-chronograph-white-dial-2-year-warranty-water-resistant-elegant-design','Mostrador branco.'),
('TY930111S','Crazy Medium','tendence-ty930111s-stylish-pink-watch-crazy-design-2-year-warranty-unique-fashion-statement','Rosa.'),
('TG046013','Gulliver Round','tendence-tg046013-stylish-gulliver-round-design-durable-quartz-movement-water-resistant-unique-color-options',''),
('TG460010','Gulliver Round Chrono','tendence-tg460010-stylish-chronograph-black-design-durable-water-resistant-2-year-warranty','Preto.'),
('TY930110S','Crazy Medium','tendence-ty930110s-stylish-design-water-resistant-quartz-movement-colorful-dial-and-durable-construction','Mostrador colorido.'),
('TY046020','Gulliver – edição de 10 anos em titânio, limitada','tendence-ty046020-10-year-limited-titanium-edition-black-stylish-design-lightweight-construction-water-resistant-2-year','Titânio, preto.'),
('TY023006-NV','Kingdome','tendence-ty023006-nv-kingdome-bold-design-water-resistant-swiss-movement-stylish-timepiece','Azul-marinho.'),
('TY532003-GR-ELT','Flash','tendence-ty532003-gr-elt-mens-flash-silicone-strap-stylish-design-water-resistant-2-year-warranty','Verde.'),
('TY532001-WH-ELT','Flash','tendence-ty532001-wh-elt-flash-watch-2-year-warranty-greenwhite-elegant-design-durable-build-stylish-timepiece','Verde e branco.'),
('TY146002','Alutech Gulliver','tendence-ty146002-stylish-design-water-resistant-durable-materials-comfortable-fit',''),
('TY016005','Dome','tendence-ty016005-stylish-dome-design-water-resistant-swiss-movement-comfortable-silicone-strap','Pulseira de silicone.'),
('TY532019','Flash – colaboração Captain Tsubasa (Kojiro Hinata)','tendence-ty532019-captain-tsubasa-collaboration-watch-kojiro-hinata-model-2-year-warranty-black-stylish-design-durable','Preto.'),
('TY143103','Gulliver Round Japan Icon Sharaku','tendence-ty143103-japan-icon-sharaku-model-with-2-year-warranty-elegant-gold-finish-and-unique-artistic-design','Acabamento dourado.'),
('TY146001','Alutech Gulliver','tendence-ty146001-stylish-alutech-gulliver-watch-with-durable-construction-water-resistance-and-eye-catching-design',''),
('TY939004-SV-ELT','Gulliver Medium','tendence-ty939004-sv-elt-gulliver-medium-unisex-silicone-belt-watch-with-2-year-warranty-stylish-design-and-water-resistant-features','Unissex, pulseira de silicone.'),
('TY939002-SVBK-ELT','Gulliver Medium','tendence-ty939002-svbk-elt-gulliver-medium-unisex-silicone-belt-watch-with-2-year-warranty-stylish-design-and-durable-comfort','Unissex, pulseira de silicone.'),
('TY561006','Flash Multi','tendence-ty561006-flash-multi-navy-stylish-watch-with-2-year-warranty-durable-design-water-resistant-and-vibrant-colors','Azul-marinho.'),
('TY561002','Flash','tendence-ty561002-flash-stylish-watch-with-bold-design-water-resistant-feature-and-durable-materials-for-everyday-wear',''),
('TY532018','Flash – colaboração Captain Tsubasa (Tsubasa Ozora)','tendence-ty532018-captain-tsubasa-collaboration-watch-with-2-year-warranty-stylish-white-design-and-durable-build-for-fans-of-tsubasa-ozora','Branco.'),
('TY532017','Flash – colaboração DC (Batman)','tendence-ty532017-dc-batman-collection-stylish-blue-watch-with-2-year-warranty-genuine-product-perfect-for-collectors','Azul.'),
('TY532011','Flash – colaboração Harry Potter (Snape)','tendence-ty532011-harry-potter-collection-snape-model-with-2-year-warranty-stylish-black-design-and-genuine-quality','Preto.'),
('TY532004-WH-ELT','Flash','tendence-ty532004-wh-elt-stylish-mens-silicone-belt-with-adjustable-fit-durable-design-and-2-year-warranty-for-everyday-comfort','Branco, pulseira de silicone.'),
('TY532003-BU-ELT','Flash','tendence-ty532003-bu-elt-flash-mens-silicone-belt-with-2-year-warranty-flexible-comfort-stylish-design-and-durable-quality','Azul, pulseira de silicone.'),
('TY460614-WH-ELT','Gulliver Rainbow','tendence-ty460614-wh-elt-gulliver-rainbow-mens-silicone-belt-stylish-design-with-2-year-warranty-perfect-for-everyday-wear','Branco, pulseira de silicone.'),
('TY460614','Gulliver Rainbow','tendence-ty460614-unisex-rubber-belt-with-authentic-design-durable-comfort-and-2-year-warranty-for-everyday-style','Unissex.'),
]
for c,n,s,ch in L: add(c,n,pg(s),VP+ch)
SS='https://www.shadestation.co.uk/designer-watches/Tendence/'
SI='https://www.shadestation.co.uk/media/thumbs/1500x1500/media/product_images/'
VS='Visto só na página da loja Shade Station (link da página). '
for c,n,u,ch in [
('TT530001','Sport',SI+'TT530001fw1500fh1500.png','50 mm, aço banhado a ouro rosa, mostrador preto, data, pulseira de borracha preta, quartzo, 100 m.'),
('TT560004','Sport Chrono',SI+'TT560004fw1500fh1500.png','50 × 15 mm, aço com revestimento de carbono, mostrador preto com detalhes azuis, cronógrafo, data, pulseira de borracha, quartzo, 100 m.'),
('T0460409','Crazy',SI+'T0460409fw1500fh1500.jpg','52 × 16 mm, aço com corpo de Nytech TR90, mostrador multicolor, cronógrafo, data, pulseira laranja e preta, quartzo, 100 m.'),
('TE131001','Slim Classic',SS+'TE131001',VS+'47 × 11 mm, aço polido, mostrador branco e preto, data, pulseira de borracha preta, quartzo, 50 m.'),
('TS151002','Slim Classic',SS+'TS151002',VS+'47 × 10 mm, aço com revestimento de carbono, mostrador preto, data, quartzo, 50 m.'),
('02106001','Grand 52',SS+'2106001',VS+'52 × 15 mm, caixa toda de titânio, mostrador preto, cronógrafo, data, pulseira de borracha preta, quartzo, 100 m.'),
('02086003','Square Gulliver',SS+'02086003',VS+'47 × 15 mm, aço banhado a ouro rosa, cronógrafo, data, pulseira de couro marrom, quartzo, 100 m.'),
('T0460410','Crazy',SS+'T0460410',VS+'51 × 18 mm, aço com corpo de Nytech TR90, mostrador multicolor, cronógrafo, pulseira azul e verde, quartzo, 100 m.'),
('02046015','Gulliver',SS+'02046015',VS+'50 × 16 mm, aço com revestimento de carbono, mostrador creme de fibra, cronógrafo, data, pulseira de borracha preta, quartzo, 100 m.'),
('02049003','Gulliver',SI+'Tendence-Watches-02049003fw1500fh1500.png','50 × 16 mm, aço escovado, mostrador prata com detalhes pretos, pulseira de borracha preta, 100 m.'),
('02043015','Gulliver Glam',SS+'02043015',VS+'50 × 16 mm, aço banhado a ouro rosa, mostrador preto com strass no centro, pulseira de borracha preta, quartzo, 100 m.'),
('02046023','Gulliver',SS+'02046023',VS+'50 × 16 mm, aço e policarbonato, mostrador preto com detalhes laranja, cronógrafo, data, pulseira laranja, quartzo, 100 m.'),
('T0460407','Crazy',SS+'T0460407',VS+'50 mm, aço com corpo TR90, mostrador multicolor, cronógrafo, data, pulseira laranja e azul, quartzo, 100 m.'),
('T0330016','Gulliver Medium',SS+'T0330016',VS+'41 × 14 mm, aço e policarbonato, mostrador preto com caveira branca, pulseira de borracha preta, quartzo, 100 m.'),
('TG131005','Slim Pop',SS+'TG131005',VS+'47 × 13 mm, aço com corpo transparente TR90, mostrador azul, data, pulseira cinza, quartzo, 50 m.'),
('02103001','Grand 52',SS+'02103001',VS+'52 × 15 mm, caixa toda de titânio, mostrador cinza, cronógrafo, data, pulseira cinza, quartzo, 200 m.'),
('T0460405','Crazy',SS+'T0460405',VS+'52 × 16 mm, aço com corpo TR90, mostrador multicolor, cronógrafo, data, pulseira branca e rosa, quartzo, 100 m.'),
('02093015','Gulliver Medium',SS+'02093015',VS+'41 × 13 mm, aço banhado a ouro rosa, mostrador branco com strass, pulseira branca, quartzo.'),
('02013010','Rainbow',SS+'02013010',VS+'44 × 14 mm, caixa de policarbonato azul, pulseira de gel azul transparente, quartzo, 30 m.'),
('02043025','Gulliver',SI+'02043025fw1500fh1500.jpg','50 × 18 mm, aço e policarbonato, mostrador preto, data, pulseira de borracha azul, quartzo, 100 m.'),
]: add(c,n,u,ch)
AB='https://www.ablogtowatch.com/wp-content/uploads/2009/04/'
add('02037011','Round Gulliver Titanium',AB+'tendence-round-gulliver-titanium-02037011.jpg','Caixa de titânio, até 50 mm, quartzo.')
add('02043001N','Round Gulliver',AB+'tendence-round-gulliver-ref-02043001n-watch.jpg','')
add('MYSTERY','Gulliver Mystery – edição limitada',AB+'tendence-limited-edition-mystery-gulliver-watch.jpg','Linha Swiss Made, lançada em set/2008 (Europa Star).')
add('GLAMMED','Gulliver Medium Glam','https://usa.watchpro.com/2015/10/GullivenMEDIUM%20Glam%20web.jpg','41 mm, aço e policarbonato, pulseira de silicone, cristais Swarovski no aro e no mostrador (Watch of the Year 2012 WatchPro, categoria moda).')
add('TG046013R','Gulliver Rainbow','https://openers.jp/en/watch-and-jewelry/watch-and-jewelry_watch-news/927924','Visto só na matéria da Openers (link da página). Exclusivo do Japão, 2015; mostrador preto com índices coloridos, 50 mm.')
add('TG930107R','Gulliver Rainbow Medium','https://www.gressive.jp/sites/default/files/modelImage1/T8_06.jpg','41 mm, aço, TR90 e cristais Swarovski, 10 ATM, pulseira de silicone, quartzo Miyota OS20. Exclusivo do Japão, 2015.')
add('TE450002','Swiss Chrono','https://thecoolist.com/tendence-watches','Visto só na matéria do The Coolist (link da página). Preto e amarelo, pulseira de couro; US$ 499.')
SY='https://www.syohbido.co.jp/cdn/shop/files/'
add('TY023012','Kingdome',SY+'tendencety023012_c1c31b86-e274-42a2-b8c0-9cf9a12dd257.jpg','Cerca de 50 mm, caixa de poliamida, quartzo Miyota, 5 ATM, pulseira de silicone azul, índices 3D e mostrador giratório.')
add('TY532004','Flash',SY+'tendencety532004.jpg','Modelo 2018. 50 mm, aço e policarbonato, quartzo, LED de 7 cores no mostrador, 10 ATM, pulseira de silicone azul.')
add('TY532012','Flash Street',SY+'tendencety532012_d28fbea3-be77-4b9f-a269-48788d0f4a5b.jpg','2021, 5ª geração do Flash. 50 mm, caixa de náilon, LED de 7 cores, 10 ATM; mostrador azul-marinho e amarelo.')
add('TG036013','Gulliver Round Chrono',SY+'tendencetg036013.jpg','Também 02036013AA. 50 × 18 mm, aço e Nytech TR90, quartzo Miyota OS20, cronógrafo, 24 horas, 10 ATM, pulseira de silicone branca.')
add('TY532003','Flash','https://ec-image.gc-yukizaki.jp/700/ty532003-2.jpg','50 mm, náilon e aço, mostrador prata, LED de 7 cores, 10 ATM.')
add('TG460011','Gulliver Round Chrono','https://www.gressive.jp/sites/default/files/modelImage1/T8_11.jpg','50 × 17 mm, aço e Nytech TR90, 10 ATM, pulseira de silicone, quartzo Miyota OS20, cronógrafo de 60 min, 24 horas, data.')
add('TY023011','Kingdome','https://cdn-images.buyma.com/imgdata/item/220823/0086202913/478968740/org.jpg','50 × 50 × 20 mm, caixa de poliamida, mostrador verde, pulseira de silicone, quartzo, 50 m.')
for c,n in [('TY146010','Alutech Luxury'),('TY146009','Alutech Luxury')]:
    add(c,n,'https://www.syohbido.co.jp/en/products/tendencety532004','Visto só como produto relacionado na loja Syohbido (link da página). ¥71.500.')
add('TY930067','Crazy Medium – colaboração revista VERY','https://www.syohbido.co.jp/en/products/tendencety532004','Visto só como produto relacionado na loja Syohbido (link da página). ¥50.600.')
GY='https://gc-yukizaki.com/i/TY532003'
add('TY930069','Gulliver Medium – colaboração Harry Potter (Hogwarts), edição limitada de 300 peças',GY,'Visto só como produto relacionado na loja Gem Castle Yukizaki (link da página). ¥50.600.')
add('TY860003','Piramide Chrono',GY,'Visto só como produto relacionado na loja Gem Castle Yukizaki (link da página). ¥74.800.')
add('TY046028','Gulliver Skull',GY,'Visto só como produto relacionado na loja Gem Castle Yukizaki (link da página). ¥58.300.')
FB='https://fas-bee.com/cdn/shop/files/'
add('TG046012R','Gulliver Round Chrono',FB+'main_original_f2ab632c-c586-4bc6-b74d-2a0b87919c8f.jpg','51 × 51 × 16,5 mm, quartzo, 10 ATM, mostrador preto, pulseira de silicone preta.')
add('TG460010D','Gulliver Round',FB+'T05151DM00098_001.jpg','51 × 51 × 17 mm, aço e policarbonato, quartzo, 100 m, mostrador preto, pulseira de silicone preta.')
add('TY930068','Gulliver Medium Japan Icon',FB+'main_original_e1fc6cc5-129a-4c51-abf7-c3a9005a792c.jpg','41,5 × 14 mm, quartzo, 10 ATM, mostrador rosa perolado, pulseira de borracha. Feminino.')
add('TY146008','Alutech Gulliver',FB+'main_original_6158a1bb-3438-4389-a60a-1080ae8b2d68.jpg','Caixa de alumínio, 51 × 51 × 17 mm, quartzo, 10 ATM, mostrador azul-marinho, pulseira de silicone.')
add('TY023004','Kingdome',FB+'main_original_f895bf66-11d6-4d5e-be73-dc335e786712.jpg','50 × 50 × 20,5 mm, caixa de poliamida, quartzo, 5 ATM, mostrador prata, pulseira de silicone. Feminino.')
add('GULLAUTO','Gulliver Automatic Chronograph – edição limitada de 50 peças','https://www.europastar.com/local/cache-gd2/94/c0bc0575fa7c87365e846f553441e6.jpg','2011. Caixa grande redonda de titânio e policarbonato, movimento Valjoux, mostrador 3D, pulseira de silicone (Europa Star).')
add('62627311','Gulliver Hydrogen','https://content.propertyroom.com/listings/sellers/seller888888934/images/ttlimgs/tendence-mens-gulliver-hydrogen-stainless-steel-quartz-watch-888888934_233201713482103490.jpg','50 × 12 mm, aço, fundo rosqueado, quartzo, 50 m, mostrador preto e branco, pulseira branca; US$ 499.')
WC='https://en.webchronos.net/news/61749/'
add('TY532015','Flash Street',WC,'Visto só na matéria da webChronos (link da página). 2021. Mostrador preto e laranja, caixa bordô, pulseira azul, LED de 7 cores; ¥40.700.')
add('TY532014','Flash Street',WC,'Visto só na matéria da webChronos (link da página). 2021. Mostrador preto e branco, caixa cinza, pulseira verde, LED de 7 cores; ¥40.700.')
add('TY532013','Flash Street','https://www.webchronos.net/wp-content/uploads/2021/03/11-34.jpg','2021. Mostrador preto e laranja, aro interno e caixa azul-claros, pulseira preta, LED de 7 cores; ¥40.700.')
GR='https://www.gressive.jp/sites/default/files/modelImage1/'
for c,img in [('TY460010','T8_12'),('TY460013','T8_13'),('TY460014','T8_14'),('TY460015','T8_15')]:
    add(c,'Gulliver 47',GR+img+'.jpg','47 mm, aço e Nytech TR90, 10 ATM, pulseira de silicone, quartzo Miyota OS20, cronógrafo de 60 min, 24 horas, data.')
GH='https://www.gressive.jp/shop/'
for c,n,u,ch in [('TG460510','Gulliver Round','R0542/hotitem/80080',''),('TY146104',"De'Color",'R0542/hotitem/106497','¥63.800.'),('TG530006','Flash','R0542/hotitem/62913','¥38.500.'),('TY430626','Glam','R0542/hotitem/79935','¥42.900.'),('TG530002','Flash','R0542/hotitem/62910','¥38.500.'),('TY143102','Gulliver Round Japan Icon','R0647/hotitem/234985','¥56.100.'),('TY023015','Kingdome – colaboração Harry Potter (Golden Snitch)','R0647/hotitem/215253','¥64.900.'),('TG430010','Glam','R0542/hotitem/80086','¥40.700.'),('TG930064','Gulliver Medium','R0542/hotitem/67182','¥46.200.'),('TG530001','Flash','R0542/hotitem/62909',''),('TG930066','Gulliver Medium','R0542/hotitem/85998',''),('TG430011','Glam','R0542/hotitem/80085','¥42.900.'),('TG530008','Flash','R0542/hotitem/62916','¥38.500.'),('TY930060','Gulliver Medium','R0542/hotitem/86000','¥46.200.'),('TG930065','Gulliver Medium','R0542/hotitem/85999','¥46.200.'),('TY023003','Kingdome','R0659/hotitem/212983','¥60.500.'),('TY562005','Flash','R0647/hotitem/195117','¥53.900.'),('TY532002','Flash','R0647/hotitem/195114','¥42.900.'),('TY532005','Flash','R0647/hotitem/195111','¥40.700.'),('TY860001','Piramide','R0505/hotitem/294197','¥79.200.')]:
    add(c,n,GH+u,'Visto só na indicação de loja da revista Gressive (link da página). '+ch)
R['TY046023']=('Gulliver Round Camo','https://i.ebayimg.com/images/g/pnIAAOSwb0ZjFv2z/s-l1600.jpg','51 × 17 mm, aço e náilon, quartzo, mostrador camuflado azul, data, pulseira de silicone azul, 10 ATM.')
add('TY143102','Gulliver Round Japan Icon Hokusai – edição limitada 2020','https://i.ebayimg.com/images/g/kLQAAOSwHJpltObj/s-l500.jpg','Caixa de alumínio, 51 × 17 mm, quartzo, mostrador de ondas (Hokusai) azul e prata, 10 ATM.')
R['TY143102']=('Gulliver Round Japan Icon Hokusai – edição limitada 2020','https://i.ebayimg.com/images/g/kLQAAOSwHJpltObj/s-l500.jpg','Caixa de alumínio, 51 × 17 mm, quartzo, mostrador de ondas (Hokusai) azul e prata, 10 ATM.')
add('02043019','Gulliver Round Fiber','http://www.ashford.com/cdn/shop/files/02043019_F.jpg','50 mm, policarbonato e aço, quartzo Miyota 2115, mostrador preto, data, pulseira de silicone preta, 100 m.')
R['02046015']=('Gulliver','https://us.shadestation.com/media/thumbs/920x920/media/product_images/Tendence-Watches-02046015fw920fh920.png','50 × 16 mm, aço com revestimento de carbono, mostrador creme de fibra, cronógrafo, data, pulseira de borracha preta, quartzo, 100 m.')
add('02043011AA','Gulliver','https://nz.shadestation.com/media/thumbs/1500x1500/media/product_images/Tendence-Watches-02043011Afw1500fh1500.png','50 × 16 mm, aço com revestimento de carbono, mostrador preto com detalhes dourados, data, pulseira de borracha preta, quartzo, 100 m.')
add('02043017','Gulliver','https://us.shadestation.com/media/thumbs/920x920/media/product_images/02043017fw920fh920.jpg','50 × 16 mm, aço e policarbonato, mostrador marrom, data, pulseira marrom, quartzo, 100 m.')
add('02093019','Gulliver Medium','https://www.shadestation.co.uk/media/thumbs/1500x1500/media/product_images/02093019fw1500fh1500.jpg','41 × 14 mm, aço e policarbonato, mostrador branco, data, pulseira branca, quartzo, 100 m.')
add('02046016','Gulliver','https://sg.shadestation.com/media/thumbs/920x920/media/product_images/Tendence-Watches-02046016fw920fh920.png','50 × 18 mm, aço com revestimento de carbono, mostrador prata de fibra, cronógrafo, data, pulseira cinza, quartzo, 100 m.')
add('TG036013-BK-AM','Gulliver Round Chrono','https://i.ebayimg.com/images/g/l~kAAOSwf9NnDL-x/s-l500.jpg','Preto, cronógrafo.')
R['TY023011']=('Kingdome','https://i.ebayimg.com/images/g/JjMAAOSwPONjFv19/s-l1600.jpg','50 × 20 mm, caixa de poliamida verde, quartzo, mostrador preto, verde e vermelho, pulseira de silicone vermelha, 5 ATM.')
DX='https://www.dexerto.com/cdn-image/wp-content/uploads/2026/09/15/'
R['TY023009P']=('Kingdome Log Pose – colaboração One Piece (Nami), edição limitada de 300 peças',DX+'Namis-Log-Pose-watch.jpg','Reedição 2026 (Batch Nº2) do modelo de 2018. 50 mm, caixa de náilon, quartzo, vidro abaulado, agulha central que balança, 5 ATM; ¥64.900.')
add('EASTBLUE','Kingdome East Blue – colaboração One Piece, edição limitada de 200 peças',DX+'East-Blue-one-piece-watch.jpg','2026 (Batch Nº2). Timão giratório sobre mostrador de mapa, mostrador azul, pulseira branca, 50 mm, quartzo; ¥64.900.')
EJ='https://cdn.essential-japan.com/wp-content/uploads/2025/11/tendence-watches-one-piece-'
EJT='2025 (4ª colaboração, "The Straw Hat Pirates"). Base Flash: 50 mm, náilon e aço, LED de 7 cores, 10 ATM, quartzo; ¥45.100. '
for i,(p,d) in enumerate([('Luffy','Mostrador vermelho com a cicatriz do peito.'),('Zoro','Mostrador verde, ponteiros em forma das três espadas.'),('Nami','Mostrador laranja com bússola.'),('Usopp','Mostrador amarelo com o estilingue Kuro Kabuto.'),('Sanji','Mostrador azul, ponteiro de segundos em forma de sobrancelha.'),('Chopper','Mostrador rosa com o chapéu no centro.'),('Robin','Mostrador lilás e branco.'),('Franky','Mostrador azul e vermelho.'),('Brook','Mostrador preto e dourado.'),('Jinbe','Mostrador preto e dourado com o timão do Thousand Sunny.')]):
    add('OP25'+p.upper(),f'Flash – colaboração One Piece "The Straw Hat Pirates" ({p}, 2025)',EJ+f'{i+3}-1024x1024.webp',EJT+d)
add('FILMREDSHANKS','Flash – colaboração One Piece Film Red (Shanks), edição limitada de 250 peças','https://www.animenewsnetwork.com/interest/2022-08-17/time-is-ticking-on-limited-edition-one-piece-watches/.188738','Visto só na matéria da Anime News Network (link da página). 2022, tema vermelho; ¥49.500.')
add('FILMREDLUFFY','Flash – colaboração One Piece Film Red (Luffy), edição limitada de 300 peças','https://www.animenewsnetwork.com/interest/2022-08-17/time-is-ticking-on-limited-edition-one-piece-watches/.188738','Visto só na matéria da Anime News Network (link da página). 2022; ¥49.500.')
add('CKBUNKER','Bunker 3H – colaboração Culture Kings, edição limitada','https://cdn.shopify.com/s/files/1/1023/3455/files/CK_x_Tendence_Watch_1024x1024.jpg','2017. 50 mm, aço com pulseira de aço, mostrador branco-gelo com detalhes dourados, Miyota 2115, 10 ATM, fundo gravado.')
add('TG470080','Titanium Sport Gulliver – edição limitada de 100 peças','https://cms.gphg.org/uploads/gphg2013_010713_tendence_01_d7075e26d7.jpg','Baselworld 2013 (GPHG). Caixa e pulseira de titânio, 57 × 51,5 × 14 mm, cronógrafo Ronda 5030, data, mostrador colmeia com faixa vermelha, 100 m; CHF 1.389.')
MH='https://i0.wp.com/masterhorologer.com/wp-content/uploads/2019/09/Tendence-Limited-Edition-%E2%80%9CDay-Date%E2%80%9D-Gulliver-with-Automatic-Chronograph-or-3-Hands-Movement-'
add('DAYDATECHR','Gulliver Day Date Automatic Chronograph – edição limitada de 50 peças',MH+'1.jpg','2010. Titânio e policarbonato, 50 mm, ETA 7750, safira, fundo transparente, Swiss Made, 10 ATM.')
add('DAYDATE3H','Gulliver Day Date 3 ponteiros automático – edição limitada de 50 peças',MH+'2.jpg','2010. Titânio e policarbonato, 50 mm, ETA 2834, safira, fundo transparente, Swiss Made, 10 ATM.')
R['TY023008P']=('Kingdome East Blue – colaboração One Piece (Revival), edição limitada de 200 peças',DX+'East-Blue-one-piece-watch.jpg','Reedição 2026 (Batch Nº2). Timão giratório sobre mostrador de mapa, mostrador azul, pulseira branca, 50 mm, caixa de náilon, quartzo, 5 ATM; ¥64.900.')
R.pop('EASTBLUE',None)
add('TY860002','Piramide Chrono','https://i.ebayimg.com/images/g/Y2cAAOSwgRRjFv8x/s-l1600.jpg','Caixa tonneau de 52 × 43,5 × 16,5 mm, aço e náilon, quartzo, cronógrafo, data, mostrador vermelho, pulseira de silicone preta, 5 ATM; ¥79.200.')
add('TY860005K','Piramide Chrono','https://fas-bee.com/cdn/shop/files/T05151DM000387_001.jpg','52 × 44 × 17 mm, aço e náilon, quartzo, cronógrafo, mostrador preto, pulseira de silicone; ¥79.200.')
add('TY860005','Piramide Chrono','https://www.syohbido.co.jp/cdn/shop/files/tendencety860005_fccc52de-f3d6-4236-8882-4d21bebf54eb.jpg','Caixa tonneau de 43,5 mm, quartzo, cronógrafo com data, preto com detalhes dourados, pulseira de silicone; ¥79.200.')
add('TY860002-BK','Piramide Chrono','https://www.syohbido.co.jp/cdn/shop/files/tendencety860002-bk_7ea8c102-7b92-40a2-ad20-0a8945d65af5.jpg','45,5 mm, aço e náilon, quartzo, cronógrafo com data, peças em cor gunmetal, mostrador vermelho transparente, pulseira preta, 5 ATM; ¥79.200.')
add('TY860004K','Piramide Chrono','https://fas-bee.com/cdn/shop/files/T05151DM00106_001.jpg','52 × 44 × 17 mm, aço e náilon, quartzo, cronógrafo, mostrador branco, pulseira de silicone; ¥69.300.')
R['TY860003']=('Piramide Chrono','https://www.syohbido.co.jp/cdn/shop/files/tendencety860003_edae7568-6f27-4a24-a39a-0e21f116ed83.jpg','43,5 mm, caixa de náilon cinza-escuro, mostrador de madrepérola, cronógrafo com data, pulseira de silicone cinza translúcida, quartzo; ¥74.800.')
add('TY532015','Flash Street','https://i.ebayimg.com/images/g/Z8MAAOSwl9FjFv8J/s-l1600.jpg','')
R['TY532015']=('Flash Street','https://i.ebayimg.com/images/g/Z8MAAOSwl9FjFv8J/s-l1600.jpg','2021. 50 mm, caixa de náilon, mostrador preto e laranja, pulseira azul, LED de 7 cores, quartzo, 10 ATM; ¥40.700.')
R['TY930067']=('Crazy Medium – colaboração revista VERY','https://i.ebayimg.com/images/g/XPYAAOSwDCxjFv-F/s-l1600.jpg','42 × 14 mm, mostrador multicolor com oncinha rosa, pulseira rosa e branca, quartzo, 10 ATM. Feminino; ¥50.600.')
R['TY046025']=('Gulliver Attitude','https://ec-image.gc-yukizaki.jp/1200/90266-1.jpg','50 mm, aço e náilon, quartzo, cronógrafo com data, mostrador cinza, 100 m; ¥58.300.')
R['TY046026']=('Gulliver Attitude',R['TY046026'][1],R['TY046026'][2]+' Preto (Gem Castle Yukizaki).')
add('TY430405','Flash – colaboração One Piece (Luffy)','https://gc-yukizaki.com/i/TY046025','Visto só como produto relacionado na loja Gem Castle Yukizaki (link da página).')
R['TY013002']=('Dome','https://tendence.itembox.cloud/product/002/000000000216/000000000216-01.jpg?size=l&w=ODAw&t=20210706164925','Cerca de 47 mm, aço inoxidável, vidro mineral abaulado, numerais 3D, quartzo; ¥50.600 (site japonês tendence.jp).')
R['TG046014']=('Gulliver Round Chrono','https://www.gressive.jp/sites/default/files/modelImage1/T8_10.jpg','50 × 17 mm, aço e Nytech TR90, 10 ATM, pulseira de silicone, quartzo Miyota OS20, cronógrafo de 60 min, 24 horas, data; mostrador branco.')
R['TG046012R']=('Gulliver Round Chrono','https://www.syohbido.co.jp/cdn/shop/files/00006tendencetg046012r-1200-1.jpg?v=1749693135','50 mm, aço com Nytech TR90, mostrador preto com ouro rosa, pulseira de borracha preta, quartzo Miyota OS20, cronógrafo, 24 horas, data, 10 ATM; ¥56.100.')
R['TG930060']=('Crazy Medium','http://fas-bee.com/cdn/shop/files/T05151DW00056_001.jpg?v=1781831513','42,5 × 14 mm, aço e policarbonato, mostrador amarelo e azul-claro, pulseira de silicone, quartzo, 10 ATM. Feminino.')
SYV='https://www.syohbido.co.jp/cdn/shop/files/'
R['TY933002']=("De'Color Medium Beach",'http://fas-bee.com/cdn/shop/files/main_original_2ad0c21a-01a6-4d2f-9876-3c42d9fbe8d6.jpg?v=1788271899','42 × 14 mm, caixa de alumínio, mostrador laranja e verde-esmeralda, pulseira de silicone, quartzo, 10 ATM; ¥46.200.')
R['TY023004P']=('Kingdome','http://fas-bee.com/cdn/shop/files/T05151DW00105_001.jpg?v=1758651214','50 × 20,5 mm, caixa de poliamida, mostrador prata, pulseira de silicone, quartzo, 5 ATM; ¥60.500. Feminino.')
R['TY146010']=('Alutech Luxury',SYV+'tendencety146010.jpg?v=1749693924','¥71.500.')
R['TY146009']=('Alutech Luxury',SYV+'tendencety146009.jpg?v=1749693912','¥71.500.')
R['TY930067']=(R['TY930067'][0],R['TY930067'][1],R['TY930067'][2])
R['TY933003']=("De'Color Medium Spring Sunset",SYV+'tendencety933003.jpg?v=1749693733','Exclusivo do Japão; ¥48.400.')
R['TY933001']=("De'Color Medium Sky",SYV+'tendencety933001.jpg?v=1749693705','Feminino, quartzo; ¥46.200.')
R['TG460010']=('Gulliver Round Chrono','https://image.biccamera.com/img/00000003381909_A01.jpg','51 × 17 mm, aço e policarbonato, mostrador preto, quartzo, cronógrafo, pulseira de silicone, 10 ATM; ¥55.880.')
add('TY046032','Gulliver Freeze','https://c.imgz.jp/433/85732433/85732433b_68_d_500.jpg','Mostrador transparente, 51 × 17 mm, quartzo, pulseira de resina/silicone, 10 ATM; ¥63.800.')
add('TY046027','Gulliver Gold','https://www.gressive.jp/sites/default/files/hotitem_seikidairiten_img/R0505/TY046027.jpg','Mostrador dourado com índices pretos, 50 mm, náilon e aço, pulseira de silicone preta, quartzo, 10 ATM; ¥56.100.')
R['TY860001']=('Piramide Chrono',R['TY860001'][1],R['TY860001'][2])
AM='http://stat.ameba.jp/user_images/'
add('T0430061','Crazy 3 ponteiros',AM+'20150416/11/tendence-world/b0/cf/j/o0800053013277651648.jpg','')
add('T0460408','Crazy',AM+'20150413/22/tendence-world/2d/d0/j/o0500050013275432923.jpg','Amarelo e azul, com pedras.')
add('TG632004','Fantasy Full O',AM+'20150414/18/tendence-world/e5/e5/j/o0500050013276104575.jpg','Azul, pulseira de borracha.')
add('TE132001','Slim 41','https://ameblo.jp/tendence-world/','Visto só no blog da loja Tendence World (link da página).')
add('TG930116','Gulliver Round Medium','https://ameblo.jp/tendence-world/','Visto só no blog da loja Tendence World (link da página). 41 mm, também 02093016.')
add('02046014','Gulliver Round','https://ameblo.jp/tendence-world/','Visto só no blog da loja Tendence World (link da página).')
add('02046011AA','Gulliver Round',AM+'20150317/14/tendence-world/bd/49/j/o0400040013247446454.jpg','Preto e dourado.')
R['TG430010']=('Gulliver Round',R['TG430010'][1],R['TG430010'][2]+' Todo preto, 50 mm; também 02033010AA (blog Tendence World).')
add('TY933004',"De'Color Medium – colaboração Ultraman (Ultraman Zero)",'https://fas-bee.com/cdn/shop/files/T05151DU00024_001.jpg?v=1790673085','42 × 14,5 mm, caixa de alumínio, mostrador azul e vermelho, pulseira de silicone, quartzo, 10 ATM; ¥50.600.')
add('TY532010','Flash – colaboração Ultraman (1ª geração), edição limitada de 300 peças','https://i.ebayimg.com/images/g/MMsAAOSwc0JoFsxL/s-l1600.png','Quartzo; ¥47.300.')
R['TY532002']=('Flash','https://fas-bee.com/cdn/shop/files/main_original_07f4cb8e-a878-4db8-8fce-ae62bc09d8e2.jpg?v=1791339071','51,5 × 18 mm, aço e policarbonato, mostrador laranja e preto, LED, pulseira de silicone, quartzo, 10 ATM; ¥42.900.')
add('05023012','Gulliver Skull','https://www.shadestation.co.uk/media/thumbs/1500x1500/media/product_images/05023012fw1500fh1500.jpg','50 × 16 mm, aço e policarbonato, mostrador preto com caveira branca, pulseira de borracha preta, quartzo, 100 m.')
R['TY930069']=('Gulliver Medium – colaboração Harry Potter (Hogwarts), edição limitada de 300 peças','https://www.tendence.jp/wp-content/uploads/2020/11/31c7207c093ea2fb171421028aafb471.jpg','41 mm, aro com cristais Swarovski, data, 10 ATM, caixa de náilon, quartzo; ¥50.600 (2021).')
R['TY023015']=('Kingdome – colaboração Harry Potter (Golden Snitch)','https://www.tendence.jp/wp-content/uploads/2020/11/5fdf916883550d57e801f783e1bf84b2.jpg','50 mm, 5 ATM, pomo de ouro giratório no centro do mostrador, símbolos das casas de Hogwarts; ¥64.900.')
add('BATSIGNAL','Flash – colaboração Batman (Bat Signal)','https://jumpichiban.com/it/products/batman-x-tendence-collaboration-bat-signal-model','Visto só na página da loja Jump Ichiban (link da página). 51 mm, caixa de náilon azul metálico, LED no centro (sinal do Batman), quartzo, 5 ATM.')
R['TY023020']=('Kingdome – colaboração Kamen Rider Kabuto, 20º aniversário, edição limitada de 175 peças','https://animeanime.jp/imgs/zoom/882757.jpg','2026. Base Kingdome: 50 mm, caixa de náilon, símbolo ZECT giratório, quartzo, 5 ATM, numerado no fundo; ¥66.000.')
R['TG046015']=('Gulliver Round Chrono – colaboração Kamen Rider Agito, 25º aniversário, edição limitada de 125 peças','https://news.denfaminicogamer.jp/wp-content/uploads/2026/04/tdc-tg046015-01.jpg','2026. 50 mm, náilon e aço, cronógrafo de quartzo, preto e dourado, 10 ATM, numerado; ¥61.600.')
R['TY023019']=('Kingdome – colaboração Kamen Rider 1, 55º aniversário, edição limitada de 255 peças','https://img.toy-people.com/member/178178179232.png','2026. Mostrador em forma do cinto Typhoon, que gira com o movimento do braço; 50 mm, náilon, quartzo, 5 ATM, numerado; ¥66.000.')
add('TY939010','Gulliver Medium – colaboração Brandalised/Banksy (Balloon Girl)','https://research.image.itmedia.co.jp/fav/articles/2412/09/gsu_banksywa001_h500.jpg','2024. 41 mm, mostrador com impressão UV que aparece ao sol, quartzo, 10 ATM; ¥39.600.')
add('TY430413','Gulliver Round – colaboração Brandalised/Banksy (Hip Hop Rat)','https://dime.jp/wp-content/uploads/2024/12/7-22.jpg','2024. 50 mm, mostrador com impressão UV, quartzo, 10 ATM; ¥49.500.')
add('TY930075','Gulliver Medium – colaboração Brandalised/Banksy (Balloon Girl Crystal)','https://dime.jp/wp-content/uploads/2024/12/9-12.jpg','2024, só na loja on-line oficial. 41 mm, cristais, quartzo, 10 ATM; ¥49.500.')
add('KUUGA25','Kingdome – colaboração Kamen Rider Kuuga, 25º aniversário, edição limitada de 200 peças','https://news.denfaminicogamer.jp/news/260422r','Visto só citado na matéria da Denfaminicogamer (link da página). 2025.')
add('OP2018LOG','Kingdome Log Pose – colaboração One Piece (1ª, 2018), edição limitada de 250 peças','https://media.wwdjapan.com/wp-content/uploads/2018/07/24115131/TENDENCE_ONEPIECE_3.jpg','11/08/2018. Base Kingdome; ¥59.000.')
add('OP2018EB','Kingdome East Blue – colaboração One Piece (1ª, 2018), edição limitada de 250 peças','https://media.wwdjapan.com/wp-content/uploads/2018/07/24115138/TENDENCE_ONEPIECE_8.jpg','11/08/2018. Base Kingdome; ¥59.000.')
add('OP2019','Flash – colaboração One Piece (2ª, 2019, 20 anos do anime)','https://media.wwdjapan.com/wp-content/uploads/2019/07/29182758/0804_TENDENSE03.jpg','24/09/2019. Base Flash com mostrador que acende; três desenhos, um deles preto só na loja on-line (20 peças); ¥41.000–43.000.')
R['TY132008']=('Twinkle','https://fas-bee.com/cdn/shop/files/main_original_400ef2be-5bc7-4218-b3c2-c6f985700363.jpg?v=1787976690','41 × 41,5 × 13 mm, aço ouro rosa, pulseira de couro de bezerro, quartzo, 5 ATM. Feminino.')
names={'LUFFY':'TY532021','ZORO':'TY532022','USOPP':'TY532023','SANJI':'TY532024','NAMI':'TY532025','CHOPPER':'TY532026','ROBIN':'TY532027','FRANKY':'TY532028','BROOK':'TY532029','JINBE':'TY532030'}
for p,c in names.items():
    n,u,ch=R.pop('OP25'+p)
    R.pop(c,None)
    R[c]=(n,u,ch)
R['TY532021']=('Flash – colaboração One Piece "The Straw Hat Pirates" (Luffy, 2025)','https://ic4-a.wowma.net/mis/gr/135/image.wowma.jp/58026724/item/ty532021.jpg',EJT+'Mostrador vermelho com a cicatriz do peito; 50 × 18 mm, 87 g.')
R['TY023020']=(R['TY023020'][0],'https://ic4-a.wowma.net/mis/gr/135/image.wowma.jp/58026724/item/ty023020.jpg',R['TY023020'][2]+' Venda em 19/06/2026.')
add('TY230001','Mirror Sky Imperial Gold – automático','https://dime.jp/wp-content/uploads/2024/11/1-60-770x513.jpg','2024. Miyota 8N24 automático, 50 × 50 mm, caixa desmontável, mostrador esqueleto, fundo transparente, vidro K1, 5 ATM; ¥176.000. Também em Solid Black e Ash Green.')
add('MIRRORBLK','Mirror Sky Solid Black – automático','https://dime.jp/genre/1884730/','Visto só citado na matéria da DIME (link da página). 2024, Miyota 8N24; ¥176.000.')
add('MIRRORGRN','Mirror Sky Ash Green – automático','https://dime.jp/genre/1884730/','Visto só citado na matéria da DIME (link da página). 2024, Miyota 8N24; ¥176.000.')
R['TY146104']=("De'Color Sunset",'https://cdn-images.buyma.com/imgdata/item/260709/0134531706/805431198/428.jpg','51 mm, caixa de alumínio, quartzo, cronógrafo, data, mostrador e pulseira laranja, 10 ATM.')
R['TY046020']=('Gulliver – edição de 10 anos em titânio, limitada','https://cdn-images.buyma.com/imgdata/item/230316/0093009175/527674297/428.jpg','Caixa de titânio, mostrador preto, pulseira de couro, quartzo, 100 m, 60 × 17,5 mm (segundo a loja).')
add('TY430411','Gulliver Round – colaboração Brandalised/Banksy (Flower Bomber)','https://ic4-a.wowma.net/mis/gr/135/image.wowma.jp/58026724/item/ty430411.jpg','21/02/2025. 50 × 16,5 mm, náilon e aço, mostrador com impressão UV que aparece ao sol, quartzo, 10 ATM; ¥49.500.')
for c in ('TY939011','TY430412'):
    add(c,'Gulliver – colaboração Brandalised/Banksy','https://wowma.jp/item/725701561','Visto só como produto relacionado na loja Wowma (link da página).')
FR='https://img.fril.jp/img/'
add('TY146107',"De'Color – colaboração Yomiuri Giants (400 home runs de Shinnosuke Abe)",FR+'872741796/m/3038325053.jpg?1797676056','Visto em anúncio de usado no Rakuma.')
add('02083002','Square Gulliver',FR+'872716434/m/3038152644.jpg?1797669894','Cerca de 46 mm (anúncio de usado no Rakuma).')
add('GIANTSABE','Flash – colaboração Yomiuri Giants (2.000 rebatidas de Shinnosuke Abe)',FR+'872001783/m/3033732664.jpg?1797504313','Visto em anúncio de usado no Rakuma.')
add('KDPHONE','Kingdome Vintage Phone',FR+'869961359/m/3023306303.jpg?1796810129','Visto em anúncio de usado no Rakuma.')
add('KDBLACKJACK','Kingdome Blackjack',FR+'862398508/m/2991244018.jpg?1793615989','Visto em anúncio de usado no Rakuma.')
add('CASINO','Casino',FR+'859349260/m/2977725601.jpg?1792250320','Pulseira de borracha (anúncio de usado no Rakuma).')
add('HYDROSKULL','Hydrogen Skull',FR+'872926110/m/3039239461.jpg?1797733205','Preto (anúncio de usado no Rakuma).')
add('TG430407','Gulliver Round',FR+'861641672/m/2987819892.jpg?1793260729','Data, mostrador preto (anúncio de usado no Rakuma).')
add('02033013AA','Gulliver Round',FR+'859874509/m/2979970674.jpg?1792484252','Data, mostrador branco (anúncio de usado no Rakuma).')
def rn(k,n):
    if k in R: R[k]=(n,R[k][1],R[k][2])
rn('KUUGA25','Kamen Rider Kuuga, 25º aniversário – colaboração, edição limitada de 200 peças')
for k in ('TY939011','TY430412'): rn(k,'Colaboração Brandalised/Banksy')
rn('TY430405','Colaboração One Piece (Luffy)')
rn('TY933010','Colaboração Final Fantasy X (Yuna), edição limitada')
rn('TY146110','Colaboração Final Fantasy X (Tidus), edição limitada')
for k in ('TY930064','TY930065','TY932001','TG930064','TG930065','TG930066','TY930060'): rn(k,'Medium 41 mm')
for k in ('TG430011','TY430626'): rn(k,'Gulliver Round')
