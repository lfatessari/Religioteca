# (nome, codigo, imagem, caracteristicas)
FCW='https://www.firstclasswatches.co.uk/'
CP='https://cdn.media.amplience.net/i/lmg/'
TS='https://www.timeshop24.com/media/catalog/product/cache/7515488ee36aa02c24c88d4e14f4b103/'
OF='https://tsarbomba.com/cdn/shop/files/'
pg=' Foto: só o link da página do produto na First Class Watches.'
I=[]
def a(n,c,i,e): I.append((n,c,i,e))
# Elemental Quartz Calendar TB8204Q (43,5 mm)
for c,d,u in [("TB8204Q-35","mostrador preto, pulseira de silicone preta","tsar-bomba-elemental-series-quartz-calendar-435mm-black-dial-black-silicone-strap-tb8204q-35-p-161210/"),
("TB8204Q-14","mostrador preto, pulseira de silicone azul","tsar-bomba-elemental-series-quartz-calendar-435mm-black-dial-blue-silicone-strap-tb8204q-14-p-161243/"),
("TB8204Q-37","mostrador preto, pulseira de silicone vermelha","tsar-bomba-elemental-series-quartz-calendar-435mm-black-dial-red-silicone-strap-tb8204q-37-p-161225/"),
("TB8204Q-12","mostrador preto, pulseira de silicone laranja","tsar-bomba-elemental-series-quartz-calendar-435mm-black-dial-orange-silicone-strap-tb8204q-12-p-161234/"),
("TB8204Q-11","mostrador preto, pulseira de silicone laranja","tsar-bomba-elemental-series-quartz-calendar-435mm-black-dial-orange-silicone-strap-tb8204q-11-p-161228/"),
("TB8204Q-13","mostrador preto, caixa prateada, pulseira de silicone preta","tsar-bomba-elemental-series-quartz-calendar-435mm-black-dial-black-silicone-strap-tb8204q-13-p-161237/"),
("TB8204Q-15","mostrador preto, pulseira de silicone vermelha","tsar-bomba-elemental-series-quartz-calendar-435mm-black-dial-red-silicone-strap-tb8204q-15-p-161249/"),
("TB8204Q-09","mostrador vermelho, pulseira de silicone vermelha","tsar-bomba-elemental-series-quartz-calendar-435mm-red-dial-red-silicone-strap-tb8204q-09-p-161222/"),
("TB8204Q-36","mostrador preto, pulseira de silicone azul (Elite Blue)","tsar-bomba-elemental-series-quartz-calendar-435mm-black-dial-elite-blue-silicone-strap-tb8204q-36-p-161255/")]:
    a("Elemental Quartz Calendar",c,FCW+u,f"Quartzo com calendário, caixa tonneau de 43,5 mm, {d}."+pg)
a("Elemental Quartz Calendar","TB8204Q-33","https://azfinetime.com/collections/tsar-bomba/products/tsar-bomba-tb8204q-33-elemental-calendar-version-quartz-silver-red","Quartzo com calendário, caixa prateada com detalhes vermelhos. Foto: só o link da página na Arizona Fine Time.")
a("Elemental Bioceramic Calendar","TB8204B-01","https://azfinetime.com/collections/tsar-bomba/products/tsar-bomba-tb8204b-01-elemental-bioceramic-date-white-accents-quartz","Quartzo com data, caixa de biocerâmica branca. Foto: só o link da página na Arizona Fine Time.")
a("Elemental Bioceramic Calendar","TB8204B-02",TS+"8/2/8204b-02light-blue-_2_.jpg","Quartzo com data, caixa de biocerâmica branca com detalhes azuis, vidro de safira, 5 ATM.")
a("Elemental Bioceramic Calendar (numerais arábicos)","TB8204QA-03","https://azfinetime.com/collections/tsar-bomba/products/tsar-bomba-tb8204qa-03-elemental-bioceramic-date-arabic-numerals-olive-green-quartz","Quartzo com data, biocerâmica verde-oliva, numerais arábicos. Foto: só o link da página na Arizona Fine Time.")
# Elemental Automatic TB8208A
for c,d,u in [("TB8208A-40","mostrador esqueleto laranja, pulseira de silicone laranja","tsar-bomba-elemental-series-automatic-435mm-orange-skeleton-dial-orange-silicone-strap-tb8208a-40-p-161291/"),
("TB8208A-45","mostrador esqueleto preto, pulseira de silicone preta","tsar-bomba-elemental-series-automatic-435mm-black-skeleton-dial-black-silicone-strap-watch-tb8208a-45-p-161306/"),
("TB8208A-41","","tsar-bomba-elemental-series-automatic-watch-tb8208a-41-p-200585/"),
("TB8208A-46","mostrador esqueleto ouro rosé, pulseira de silicone preta","tsar-bomba-elemental-series-automatic-43mm-rose-gold-skeleton-dial-black-silicone-strap-watch-tb8208a-46-p-198027/")]:
    a("Elemental Automatic",c,FCW+u,("Automático, caixa tonneau de aço de 43,5 mm, "+d+"." if d else "Automático, caixa tonneau de aço.")+pg)
a("Elemental Automatic","TB8208A-08","https://azfinetime.com/collections/tsar-bomba/products/tsar-bomba-tb8208a-08-elemental-automatic-rose-gold-blue-accents","Automático, caixa ouro rosé com detalhes azuis. Foto: só o link da página na Arizona Fine Time.")
# Elemental Ceramic TB8208C
for c,d,u in [("TB8208C-07","aro de cerâmica branca, mostrador esqueleto preto, pulseira FKM branca","tsar-bomba-elemental-series-ceramic-automatic-435mm-black-dial-white-fkm-rubber-strap-tb8208c-07-p-161315/")]:
    a("Elemental Ceramic Automatic",c,FCW+u,"Automático Miyota 82S0, caixa tonneau de aço 316L de 43,5 × 15,5 mm, 50,5 mm entre as pontas das alças, "+d+". Safira, fundo transparente, 50 m."+pg)
a("Elemental Ceramic Automatic","TB8208C-06",CP+"168608980-168608980-LS18110825_01-2100.jpg","Automático Miyota 82S0, 43,5 × 50,5 mm, mostrador preto, pulseira FKM azul-clara, 50 m.")
# Elemental Carbon Fiber TB8208CF
for c,d in [("TB8208CF-38","mostrador esqueleto preto, pulseira FKM preta"),("TB8208CF-39","mostrador esqueleto preto, pulseira de silicone vermelha (Passion Red)"),("TB8208CF-40","mostrador esqueleto preto, pulseira branca"),("TB8208CF-41","pulseira azul-clara")]:
    a("Elemental Carbon Fiber",c,TS+f"t/b/{c.lower()}_2.jpg","Automático, caixa de 43 mm com aro de fibra de carbono, "+d+", 5 ATM.")
a("Elemental Carbon Fiber","TB8208CF-35",FCW+"tsar-bomba-elemental-series-carbon-fiber-automatic-43mm-black-skeleton-dial-elite-white-silicone-strap-tb8208cf-35-p-198030/","Automático, 43 mm, aro de fibra de carbono, mostrador esqueleto preto, pulseira de silicone branca (Elite White)."+pg)
# Elemental Crystal TB8208D
for c,d,u in [("TB8208D-11","mostrador esqueleto branco, pulseira FKM branca","tsar-bomba-elemental-series-crystal-automatic-43mm-white-skeleton-dial-white-fkm-rubber-strap-tb8208d-11-p-224470/"),
("TB8208D-06","mostrador esqueleto preto, pulseira FKM preta","tsar-bomba-elemental-series-crystal-automatic-435mm-black-skeleton-dial-black-fkm-rubber-strap-tb8208d-06-p-161345/"),
("TB8208D-07","mostrador esqueleto preto, pulseira FKM vermelha","tsar-bomba-elemental-series-crystal-automatic-435mm-black-skeleton-dial-red-fkm-rubber-strap-tb8208d-07-p-161348/")]:
    a("Elemental Crystal Automatic",c,FCW+u,"Automático, 43,5 mm, aro cravejado de zircônias, "+d+"."+pg)
# Elemental Titanium TB8208T
for c,d,u in [("TB8208T-01","mostrador esqueleto preto, pulseira de silicone preta","tsar-bomba-elemental-series-titanium-automatic-435mm-black-skeleton-dial-black-silicone-strap-tb8208t-01-p-161351/"),
("TB8208T-03","mostrador esqueleto preto, pulseira de silicone azul-clara","tsar-bomba-elemental-series-titanium-automatic-435mm-black-skeleton-dial-light-blue-silicone-strap-tb8208t-03-p-161357/")]:
    a("Elemental Titanium Automatic",c,FCW+u,"Automático, caixa de titânio de 43,5 mm, "+d+"."+pg)
# TB8207
a("Elemental Carbon Fiber Automatic","TB8207CF-01",FCW+"tsar-bomba-elemental-series-carbon-fiber-automatic-435mm-black-skeleton-dial-black-silicone-strap-tb8207cf-01-p-161288/","Automático, 43,5 mm, fibra de carbono, mostrador esqueleto preto, pulseira de silicone preta."+pg)
a("Elemental Automatic Butterfly","TB8207A-02",FCW+"tsar-bomba-elemental-series-automatic-435mm-black-butterfly-dial-black-silicone-strap-tb8207a-02-p-161282/","Automático, 43,5 mm, mostrador preto 'butterfly', pulseira de silicone preta."+pg)
# TB8209
a("Elemental Automatic","TB8209A-03",CP+"168446234-TB8209A-03CP16062025_01-2100.jpg","Automático, caixa tonneau de 43 mm, mostrador esqueleto azul, pulseira de silicone azul, 50 m.")
for c,d,u in [("TB8209C-03","pulseira FKM preta","tsar-bomba-elemental-series-ceramic-automatic-435mm-black-skeleton-dial-black-fkm-rubber-strap-tb8209c-03-p-161375/"),
("TB8209C-02","pulseira FKM branca","tsar-bomba-elemental-series-ceramic-automatic-435mm-black-skeleton-dial-white-fkm-rubber-strap-tb8209c-02-p-161372/"),
("TB8209C-04","pulseira FKM azul","tsar-bomba-elemental-series-ceramic-automatic-435mm-black-skeleton-dial-blue-fkm-rubber-strap-tb8209c-04-p-161378/"),
("TB8209C-01","pulseira FKM vermelha","tsar-bomba-elemental-series-ceramic-automatic-435mm-black-skeleton-dial-red-fkm-rubber-strap-tb8209c-01-p-161369/")]:
    a("Elemental Ceramic Automatic",c,FCW+u,"Automático, 43,5 mm, aro de cerâmica, mostrador esqueleto preto, "+d+"."+pg)
a("Elemental Crystal Automatic","TB8209D-02",FCW+"tsar-bomba-elemental-series-crystal-automatic-435mm-black-skeleton-dial-black-fkm-rubber-strap-tb8209d-02-p-161405/","Automático, 43,5 mm, aro cravejado, mostrador esqueleto preto, pulseira FKM preta."+pg)
a("Elemental Carbon Fiber Automatic","TB8209CF-06","https://www.montredo.com/products/tsar-bomba-elemental-series-automatic-skeleton-50-54024","Automático Citizen Miyota 82S0, caixa de aço, mostrador esqueleto, safira, 50 m. Foto: só o link da página na Montredo (sem foto).")
# TB8210
a("Elemental Carbon Fiber II","TB8210CFII-03",FCW+"tsar-bomba-elemental-series-carbon-fiber-automatic-455mm-black-skeleton-dial-red-fkm-rubber-strap-tb8210cfii-03-p-215868/","Automático, 45,5 mm, fibra de carbono, mostrador esqueleto preto, pulseira FKM vermelha."+pg)
a("Elemental Carbon Fiber II","TB8210CFII-02",FCW+"tsar-bomba-elemental-series-carbon-fiber-automatic-446mm-black-skeleton-dial-white-fkm-rubber-strap-watch-tb8210cfii-02-p-221267/","Automático, 44,6 mm, fibra de carbono, mostrador esqueleto preto, pulseira FKM branca."+pg)
a("Elemental Carbon Fiber II","TB8210CFII-01","https://www.jamtangan.com/p/tsar-bomba-elemental-tb8210cfii01-automatic-carfon-fiber-bezel-skeleton-dial-black-rubber-strap-724591","Automático, aro de fibra de carbono, mostrador esqueleto, pulseira de borracha preta. Foto: só o link da página na Jamtangan.")
for cor,img in [("Silver Black","Silver_Black-1.png?v=1762849281"),("Gold Black","Gold_Black-2.png?v=1762849292"),("Black","Black-1_49ca3284-56e0-47c1-b360-9d25fa787104.png?v=1762849281"),("Silver Red","Red-1_2a1e631f-2817-4ab1-ab56-ec8988835228.png?v=1762849281"),("Black Orange","Black_Orange-1.png?v=1762849281")]:
    a(f"Elemental Automatic TB8210A {cor}","",OF+img,"Automático Seiko Epson com indicador de reserva de marcha, caixa tonneau e aro de aço, mostrador esqueleto.")
# TB8211Q
for c,d,u in [("TB8211Q-03","mostrador azul, pulseira FKM azul","tsar-bomba-elemental-series-quartz-chronograph-446mm-blue-dial-blue-fkm-rubber-strap-tb8211q-03-p-161429/"),
("TB8211Q-01","mostrador preto, pulseira FKM preta","tsar-bomba-elemental-series-quartz-chronograph-446mm-black-dial-black-fkm-rubber-strap-tb8211q-01-p-161423/"),
("TB8211Q-04","mostrador preto, pulseira FKM preta","tsar-bomba-elemental-series-quartz-chronograph-446mm-black-dial-black-fkm-rubber-strap-tb8211q-04-p-161432/"),
("TB8211Q-05","caixa ouro rosé, mostrador azul, pulseira FKM preta","tsar-bomba-elemental-series-quartz-chronograph-446mm-blue-dial-black-fkm-rubber-strap-tb8211q-05-p-161435/")]:
    a("Elemental Quartz Chronograph",c,FCW+u,"Cronógrafo de quartzo, 44,6 mm, "+d+"."+pg)
a("Elemental Quartz Chronograph","TB8211Q-06","https://azfinetime.com/collections/tsar-bomba/products/tsar-bomba-tb8211q-06-elemental-quartz-yellow-chronograph-sapphire-fkm","Cronógrafo de quartzo amarelo, safira, pulseira FKM. Foto: só o link da página na Arizona Fine Time.")
for c,d,u in [("TB8211QII-07","mostrador preto, pulseira de silicone preta","https://www.jamtangan.com/p/tsar-bomba-elemental-tb8211qii07-chronograph-quartz-black-dial-black-silicone-strap-724621"),
("TB8211QII-09","azul, pulseira FKM, safira","https://azfinetime.com/collections/tsar-bomba/products/tsar-bomba-tb8211qii-09-elemental-quartz-blue-chronograph-fkm-sapphire"),
("TB8211QII-10","mostrador azul, pulseira de silicone azul","https://www.jamtangan.com/p/tsar-bomba-elemental-tb8211qii10-chronograph-quartz-blue-dial-blue-silicone-strap-724671"),
("TB8211QII-11","mostrador preto, pulseira de silicone verde","https://www.jamtangan.com/p/tsar-bomba-elemental-tb8211qii11-chronograph-quartz-black-dial-green-silicone-strap-724681")]:
    a("Elemental Quartz Chronograph II",c,u,"Cronógrafo de quartzo, "+d+". Foto: só o link da página da loja.")
# TB8212
for cor,img in [("Black","8212-2.webp?v=1792055752"),("White","8212-4.png?v=1762238292"),("Red","8212-1.png?v=1763548068")]:
    a(f"Elemental Ceramic TB8212C {cor}","",OF+img,"Automático Epson, caixa de cerâmica de 42,5 × 50,5 × 13,5 mm, 120 g, safira, 5 ATM, pulseira de fluorborracha.")
a("Elemental Carbon Fiber","TB8212CF-02","https://www.centrepointstores.com/ae/en/buy-tsar-bomba-mens-43mm-red-automatic-silicone-strap-watch-tb8212cf02/p/168446242","Automático, 43 mm, pulseira de silicone vermelha. Foto: só o link da página na Centrepoint (visto só no título da busca).")
a("Elemental Ceramic Energy Display","TB8212C-04","https://www.jamtangan.com/p/tsar-bomba-tb8212c04-ceramic-automatic-energy-display-ceramic-analog-dial-black-rubber-strap-697201","Automático com indicador de energia, cerâmica, pulseira de borracha preta. Foto: só o link da página na Jamtangan (visto só no título da busca).")
a("Elemental Ceramic II","TB8212CII-01",TS+"t/s/tsar-bomba-tb8212cii-01-herrenuhr-elemental-automatik-weiss-schwarz-front.jpg","Automático, 43 mm, branco e preto, 5 ATM.")
# Reactor TB8213
R="Automático Citizen Miyota 8215, caixa de aço 316L de 44 × 13 mm, 52 mm entre as pontas das alças, safira, pulseira FKM; aro, coroa e pulseira trocáveis (Quick Release)."
for c,d,u in [("TB8213A-04","mostrador prata e vermelho, pulseira vermelha","tsar-bomba-reactor-series-automatic-44mm-silver-red-dial-red-fkm-rubber-strap-tb8213a-04-p-161477/"),
("TB8213A-07","mostrador ouro rosé, pulseira preta","tsar-bomba-reactor-series-automatic-44mm-rose-gold-dial-black-fkm-rubber-strap-tb8213a-07-p-161486/"),
("TB8213A-06","mostrador de carbono preto, pulseira preta","tsar-bomba-reactor-series-automatic-44mm-carbon-black-dial-black-fkm-rubber-strap-tb8213a-06-p-161483/"),
("TB8213A-02","mostrador prata e preto, pulseira preta","tsar-bomba-reactor-series-automatic-44mm-silver-black-dial-black-fkm-rubber-strap-tb8213a-02-p-161471/"),
("TB8213A-03","mostrador prata e azul, pulseira azul","tsar-bomba-reactor-series-automatic-44mm-silver-blue-dial-blue-fkm-rubber-strap-tb8213a-03-p-161474/"),
("TB8213A-05","mostrador prata e amarelo, pulseira amarela","tsar-bomba-reactor-series-automatic-44mm-silver-yellow-dial-yellow-fkm-rubber-strap-tb8213a-05-p-161480/")]:
    a("Reactor",c,FCW+u,R+" "+d.capitalize()+"."+pg)
for c,d,u in [("TB8213A-06(1+2)SET","carbono preto","tsar-bomba-reactor-series-automatic-interchangeable-set-44mm-carbon-black-dial-black-fkm-rubber-strap-tb8213a-0612set-p-161513/"),
("TB8213A-01(1+2)SET","prata e laranja","tsar-bomba-reactor-series-automatic-interchangeable-set-44mm-silver-orange-dial-orange-fkm-rubber-strap-tb8213a-0112set-p-161498/"),
("TB8213A-05(1+2)SET","prata e amarelo","tsar-bomba-reactor-series-automatic-interchangeable-set-44mm-silver-yellow-dial-yellow-fkm-rubber-strap-tb8213a-0512set-p-161510/"),
("TB8213A-07(1+2)SET","ouro rosé","tsar-bomba-reactor-series-automatic-interchangeable-set-44mm-rose-gold-dial-black-fkm-rubber-strap-tb8213a-0712set-p-161516/"),
("TB8213A-04(1+2)SET","prata e vermelho","tsar-bomba-reactor-series-automatic-interchangeable-set-44mm-silver-red-dial-red-fkm-rubber-strap-tb8213a-0412set-p-161507/")]:
    a("Reactor Interchangeable Set",c,FCW+u,R+" Conjunto com aro e pulseira extras; mostrador "+d+"."+pg)
a("Reactor Interchangeable Set","TB8213A-03(1+2)SET",CP+"168608991-168608991-LS18110825_01-2100.jpg",R+" Conjunto com aro e pulseira extras; mostrador azul, 100 m.")
a("Reactor Interchangeable Set","TB8213A-02(1+2)SET",TS+"t/b/tb8213a-02_1_2_set_2.jpg",R+" Conjunto com aro e pulseira extras; mostrador prata e preto.")
a("Reactor (1+1)","TB8213A(1+1)-08",TS+"t/b/tb8213a_1_1_-08_2.jpg","Automático, 44 mm, 10 ATM, conjunto com um aro extra.")
for cor,img in [("Gold Black","8213GBK.png?v=1769075674"),("White Black","2_865b691c-4e16-4462-a27b-5dd741f4c74f.png?v=1780370174"),("White Silver","2_8cdd5fc6-fd52-407c-9733-247e6b69571d.png?v=1780370180")]:
    a(f"Reactor TB8213 {cor}","",OF+img,"Automático japonês, caixa de aço 316L de 44 × 52 × 13 mm, safira, 10 ATM; aro, coroa e pulseira trocáveis.")
# Core Decay, Parallax, Electron, etc. from timeshop
for c in ["TB8227-02","TB8227-03","TB8227-04"]:
    a("Reactor Core Decay",c,TS+f"t/b/{c.lower()}_"+("2" if c=="TB8227-02" else "3")+".jpg","Automático, 42 mm, 5 ATM.")
a("Parallax","TB8229C-01",TS+"t/b/tb8229-01-01.jpg","Automático Miyota 9100 com dia, mês e 24 horas em arcos, caixa de aço preta fosca de 43,2 × 14,1 mm, aro de cerâmica, safira, 50 m.")
a("Parallax","TB8229C-02",TS+"t/b/tb8229-02-01.jpg","Automático Miyota 9100 com dia, mês e 24 horas em arcos, caixa de aço preta fosca de 43,2 × 14,1 mm, aro de cerâmica, safira, 50 m.")
a("Parallax","TB8229CF-01",TS+"t/b/tb8229cf-01-06.jpg","Automático Miyota 9100 com dia, mês e 24 horas em arcos, caixa de aço preta fosca de 43,2 × 14,1 mm, aro de fibra de carbono, safira, 50 m.")
for c in ["TB8230-01","TB8230-02","TB8230-03","TB8230-05"]:
    a("Electron Carbon X II",c,TS+f"t/b/{c.lower()}-3.jpg","Automático, 45 mm, fibra de carbono, 10 ATM.")
a("Elemental Automatic","TB8228A-02",TS+"t/b/tb8228a-02-01.jpg","Automático, 45 mm, 5 ATM.")
a("Lumina (feminino)","TB8233LG-01",TS+"t/s/tsar-bomba-tb8233lg-01-damenuhr-lumina-automatik-silber-front.jpg","Automático, 35 mm, 5 ATM.")
a("Skunk Works T1 (1+2)","SWT1(1+2)WH/BK",TS+"s/w/swt1_1_2_whbk_2.jpg","Automático esqueletizado, caixa em forma de bolha de 44 mm, 5 ATM, com aro e pulseira extras.")
a("Skunk Works T1 (1+2)","SWT1(1+2)LK/BK",TS+"s/w/swt1_1_2_lkbk_2.jpg","Automático esqueletizado, caixa em forma de bolha de 44 mm, 5 ATM, com aro e pulseira extras.")
# Electron TB8401CF
for c,img in [("TB8401CF-01","TB8401CF-01-01_b8cabfb1-63c8-4654-87ee-a5179f353883.webp?v=1791963076"),("TB8401CF-02","TB8401CF-02-01_ebd3de6f-3047-41e7-8386-b457f00c0866.png?v=1758092297"),("TB8401CF-03","TB8401CF-03-01_c57783c8-98f5-42a4-9605-5762d2f14f27.png?v=1758092297")]:
    cor={"01":"verde","02":"preto","03":"azul"}[c[-2:]]
    a("Electron Full Carbon Fiber",c,OF+img+"&width=1500",f"Automático Miyota, caixa, aro e mostrador esqueleto de fibra de carbono de 42,7 × 42,7 × 14 mm, 100 g, safira, 10 ATM, pulseira de fluorborracha; cor {cor}.")
# Neutron TB8216
for c,cor,u in [("TB8216TF-01","Black","tsar-bomba-neutron-automatic-titanium-limited-edition-46mm-black-dial-black-fkm-rubber-strap-tb8216tf-01-p-161489/"),("TB8216TF-02","Red","tsar-bomba-neutron-automatic-titanium-limited-edition-46mm-red-dial-red-fkm-rubber-strap-tb8216tf-02-p-161492/"),("TB8216TF-04","Blue","tsar-bomba-neutron-automatic-titanium-limited-edition-46mm-black-dial-blue-fkm-rubber-strap-watch-tb8216tf-04-p-161495/")]:
    a("Neutron - edição limitada de 300 peças",c,OF+f"TB8216-{cor}-1.webp?v=1793960105","Automático Epson com reserva de marcha, caixa de titânio de 46 × 50,7 × 14,3 mm, aro de fibra de carbono, mostrador esqueleto, safira, 5 ATM, pulseira FKM.")
# Atomic
a("Atomic Full Carbon Fiber SuperCar Edition (5-in-1) - edição limitada de 500 peças","TB8218CF",OF+"TB8218CF-1.webp?v=1794476521&width=1500","Automático Miyota, caixa de fibra de carbono de 45 × 50,4 × 13,55 mm, 135–140 g, safira, 10 ATM; conjunto com 5 aros, 5 coroas e 5 pulseiras; número da edição gravado no fundo.")
a("Atomic SuperCar Edition (5-in-1)","TB8218SCM","https://azfinetime.com/cdn/shop/files/inskeep-038b4df65e4d6113c091581b.png?v=1795471098","Automático, caixa de fibra de carbono de 45 × 50,4 × 13,55 mm, aro de fibra de carbono/fluorborracha, safira, 10 ATM.")
for c,d,u in [("TB8218(1+2)CF-03RD/BK","preto + vermelho","tsar-bomba-atomic-series-carbon-fibre-interchangeable-set-445mm-black-skeleton-dial-black-red-set-tb821812-cf-03rdbk-p-161540/"),
("TB8218(1+2)CF-03BK/BU","preto + azul","tsar-bomba-atomic-series-carbon-fibre-interchangeable-set-445mm-black-skeleton-dial-black-blue-set-tb821812-cf-03bkbu-p-161552/")]:
    a("Atomic Carbon Fibre Interchangeable Set",c,FCW+u,"Automático Miyota 82S0, caixa de aço 316L de 44,5 × 13,5 mm, aros de fibra de carbono, mostrador esqueleto preto, safira, 100 m; conjunto "+d+"."+pg)
for c,img in [("TB8218(1+1)FKM-03YE","t/s/tsar-bomba-tb8218-1-fkm-03ye-herrenuhr-atomic-automatik-schwarz-front.jpg"),("TB8218(1+1)CF-03BK/RD","t/s/tsar-bomba-tb8218-1-cf-03bk-rd-herrenuhr-atomic-automatik-schwarz-front.jpg"),("TB8218(1+1)CF-01WH","t/s/tsar-bomba-tb8218-1-cf-01wh-herrenuhr-atomic-automatik-silber-front.jpg"),("TB8218(1+1)DFKM-03YE","t/b/tb8218_1_1_dfkm-03ye.jpg"),("TB8218(1+1)FKM-02PK","t/b/tb8218_1_1_fkm-02pk_3.jpg"),("TB8218(1+1)FKM-03NGN","t/b/tb8218_1_1_fkm-03ngn.jpg"),("TB8218(1+2)FKM-03WH/LTBU","t/b/tb8218_1_2_fkm-03whltbu_2.jpg"),("TB8218(1+2)FKM-01PK/LTBU","5/3/538a0524-b75d-4fe6-94cd-6d1c725e20ae.jpg"),("TB8218(1+2)CF/FKM-01RD/RD","t/b/tb8218_1_2_cffkm-01rdrd_3215.jpg"),("TB8218(1+7)CF-03","t/b/tb8218_1_7_cf-03_1_1.jpg"),("TB8218(1+5)2C3CF","t/b/tb8218_1_5_2c3cf.jpg")]:
    k=c.split(')')[0]+')'
    a(f"Atomic Set {k}",c,TS+img,"Automático, caixa tonneau de 45 mm, 10 ATM; conjunto com aros, coroas e pulseiras trocáveis.")
for c,d,u in [("TB8218(1+2)FKM-03BK/BU","aros de fluorborracha","https://www.jamtangan.com/p/tsar-bomba-tb8218(1+2)fkm03bk/bu-atomic-collection-interchangeable-watch-set-647791"),
("TB8218(1+7)FKM-06","7 aros de fluorborracha","https://www.jamtangan.com/p/tsar-bomba-tb8218-1-7-fkm06-atomic-collection-interchangeable-watch-set-647651"),
("TB8218(1+2)D-D01","aro de zircônias","https://www.jamtangan.com/p/tsar-bomba-tb8218(1+2)dd01-ziconia-bezel-atomic-collection-interchangeable-watch-set-647611"),
("TB8218(1+2)CF-06WH/B","aros de fibra de carbono","https://www.jamtangan.com/p/tsar-bomba-tb8218-1-2-cf06wh-b-carbon-bezel-atomic-collection-interchangeable-watch-set-647521"),
("TB8218(1+2)FKM-03BK/RD","aros de fluorborracha","https://www.jamtangan.com/p/tsar-bomba-tb8218(1+2)fkm03bk/rd-atomic-collection-interchangeable-watch-set-647721"),
("TB8218(1+2)CF-01WH/GLD","aros de fibra de carbono","https://www.jamtangan.com/p/tsar-bomba-tb8218(1+2)cf01wh/gld-carbon-bezel-atomic-collection-interchangeable-watch-set-647551"),
("TB8218(1+2)CF-01WH/BK","aros de fibra de carbono","https://www.jamtangan.com/p/tsar-bomba-tb8218(1+2)cf01wh/bk-carbon-bezel-atomic-collection-interchangeable-watch-set-647851")]:
    a("Atomic Interchangeable Set",c,u,"Automático Miyota 82S0, 44,5 mm, "+d+". Foto: só o link da página na Jamtangan (visto no título da busca).")
a("Atomic Interchangeable Set Fluoro Rubber Black","",OF+"TSAR-BOMBA-Atomic-TB8218-7-in-1-_Set-Mixed-Material_7-colors-of-bezel_crown_and-strap-black.webp?v=1791616610&width=1500","Automático Citizen Miyota 82S0, caixa de aço 316L de 45 × 50,4 × 13,55 mm, safira, 10 ATM; 7 aros, 7 coroas e 7 pulseiras de fluorborracha.")
# Atomic Calendar TB8214
a("Atomic Interchangeable Calendar","TB8214W","https://azfinetime.com/cdn/shop/files/3_09164565-af40-466e-ad15-7468264a1d66.png?v=1756362016","Cronógrafo de quartzo com calendário, caixa tonneau de aço 316L, safira, 10 ATM; aros de fibra de carbono, zircônias, fluorborracha ou aço (30 combinações de cor).")
a("Atomic Interchangeable Calendar","8214A","https://www.allumandsidaway.co.uk/cdn/shop/files/Tsarbomba_Stainless_Steel_Atomic-Interchangeable_Calendar_Watch.jpg?v=1775682638","Quartzo, caixa de aço de 45 × 50,5 × 13,5 mm, mostrador preto, 100 m.")
# Atomic Full Ceramic TB8222C
AZ='https://azfinetime.com/collections/tsar-bomba/products/'
a("Atomic Full Ceramic Edition","TB8222C",AZ+"tsar-bomba-tb8222c-atomic-full-ceramic-edition-automatic-brown","Automático, caixa toda de cerâmica, marrom. Foto: só o link da página na Arizona Fine Time.")
a("Atomic Full Ceramic Edition","TB8222C-02",AZ+"tsar-bomba-tb8222c-02-atomic-full-ceramic-edition-blue-automatic","Automático, caixa toda de cerâmica, azul. Foto: só o link da página na Arizona Fine Time.")
a("Atomic Full Ceramic Edition","TB8222C-03",AZ+"tsar-bomba-tb8222c-03-atomic-full-ceramic-edition-automatic","Automático, caixa toda de cerâmica. Foto: só o link da página na Arizona Fine Time.")
a("Atomic TB8226C","TB8226C","https://tsarbomba.com/pages/hong-kong-watch-clock-fair-2025","Visto só na página da feira de Hong Kong 2025 do site oficial (US$ 3.500).")
# Light Matter TB8223
a("Light Matter (Chronite) Revolution White","TB8223",AZ+"tsar-bomba-tb8223-all-sapphire-crystal-revolution-white-automatic","Automático japonês com turbilhão voador às 9 h, caixa de Chronite e safira transparente. Foto: só o link da página na Arizona Fine Time.")
a("Light Matter (Chronite) Ghost Grey","TB8223-02",AZ+"tsar-bomba-tb8223-02-light-matter-sapphire-crystal-chronite-ghost-grey-strap","Automático japonês com turbilhão voador às 9 h, caixa de Chronite e safira transparente, pulseira cinza. Foto: só o link da página na Arizona Fine Time.")
# Dark Matter
DM="Automático Miyota 82S7, caixa tonneau de aço 316L de 42,8 × 13,7 mm, 53,5 mm entre as pontas das alças, aro de fibra de carbono, safira, fundo transparente, 50 m."
a("Dark Matter 1 Interchangeable Set","TB8601-01","https://images.firstclasswatches.co.uk/nIpdJ7GOpA6dhGC4xAec7KcF9sCdgj2909wBS57_CKs/rs:fit:0:1000/bg:fffcfa/bG9jYWw6Ly8vaW1hZ2VzL3Byb2R1Y3RzL3Byb2R1Y3QxNjE1OTEtMjQyNF9jcm9wcGVkLnBuZw.jpg",DM+" Mostrador preto, pulseiras FKM preta e vermelha e aro extra de aço preto.")
a("Dark Matter 1 Interchangeable Set","TB8601-02","https://www.firstclasswatches.co.uk/tsar-bomba-dark-matter-automatic-interchangeable-set-428mm-black-dial-white-blue-fkm-rubber-straps-tb8601-02-p-161594/",DM+" Mostrador preto, pulseiras FKM branca e azul. Foto: só o link da página na First Class Watches.")
a("Dark Matter 1 Interchangeable Set","TB8601-03","https://www.uhrinstinkt.de/en/products/tsar-bomba-dark-matter-interchangeable-automatic-watch-tb8601-03","Automático Miyota 82S7, 42,8 mm, aço 316L em tom ouro rosé, mostrador transparente. Foto: só o link da página na Uhrinstinkt.")
for cor,img in [("Black Set","8601B-box.webp?v=1791964049"),("White Set","8601W-box.jpg?v=1757489541"),("Orange Set","8601O-box.jpg?v=1757489541")]:
    a(f"Dark Matter 1 {cor}","",OF+img,"Automático Miyota, caixa de aço 316L de 43 × 53,5 × 14,5 mm, aro de fibra de carbono/aço, safira, 5 ATM; conjunto com aros, coroas e pulseiras trocáveis.")
a("Dark Matter 1","TB860101","https://www.elpalaciodehierro.com/dw/image/v2/BDKB_PRD/on/demandware.static/-/Sites-palacio-master-catalog/default/dw70de4dd3/images/45132865/large/45132865_x1.jpg?sw=2200&sh=2500","Automático, caixa de aço de 43 × 53,5 mm, aro de fibra de carbono, mostrador preto, safira, 50 m, pulseira de borracha.")
a("Dark Matter 2 Interchangeable","TB8602-01","https://www.jamtangan.com/p/tsar-bomba-dark-matter-2-tb860201-interchangeable-automatic-titanium-skeleton-dial-rubber-strap-724701","Automático Seiko Epson, cerca de 50 h de reserva, titânio, mostrador esqueleto, 100 m. Foto: só o link da página na Jamtangan.")
a("Dark Matter 3","TB8603","https://tsarbomba.com/pages/hong-kong-watch-clock-fair-2025","Visto só na página da feira de Hong Kong 2025 do site oficial (US$ 2.000); códigos TB8603-01 e TB8603-02 aparecem em links de loja que não abriram.")
a("Dark Matter 4 - edição limitada","TB8604",OF+"TB8604-B2.webp?v=1791883437","Automático suíço Sellita, caixa de fibra de carbono e titânio de 43 × 53,5 × 14,5 mm, 100 g, aro de fibra de carbono, safira, 10 ATM; conjunto com 4 pulseiras, 4 aros e 4 coroas.")
for c,d,u in [("TB8605-01","mostrador esqueleto, pulseira de borracha vermelha","https://www.jamtangan.com/p/tsar-bomba-dark-matter-5-tb860501-automatic-carbon-fiber-bezel-skeleton-dial-red-rubber-strap-724691"),
("TB8605-02","mostrador esqueleto, pulseira de borracha azul","https://www.jamtangan.com/p/tsar-bomba-dark-matter-5-tb860502-automatic-carbon-fiber-bezel-skeleton-dial-blue-rubber-strap-724721"),
("TB8605-04","mostrador esqueleto, pulseira de borracha preta","https://www.jamtangan.com/p/tsar-bomba-dark-matter-5-tb860504-automatic-carbon-fiber-bezel-skeleton-dial-black-rubber-strap-724731")]:
    a("Dark Matter 5",c,u,"Automático Citizen Miyota, aro de fibra de carbono, "+d+", 50 m. Foto: só o link da página na Jamtangan.")
a("Dark Matter 5","TB8605A-02","https://www.uhrinstinkt.de/en/products/tsar-bomba-dark-matter-automatic-watch-tb8605a-02","Automático Miyota, caixa de aço de 53 mm (medida da loja), mostrador esqueleto transparente, safira, 50 m. Foto: só o link da página na Uhrinstinkt.")
# Nucleus Femme
NF="Quartzo suíço Ronda, caixa tonneau de 35 × 39,5 × 11 mm, 45 g, mostrador de madrepérola, safira, 3 ATM, pulseira de fluorborracha."
for cor,img in [("Verde","TSAR-BOMBA-Nucleus-Femme-02-Mother-of-Pearl-Transparent-quartz-tonneau-Women-Watch-green-Left_three-quarter-angled-view-2.webp?v=1790145512"),
("Branco e azul","TSAR-BOMBA-Nucleus-Femme-02-Mother-of-Pearl-Transparent-quartz-tonneau-Women-Watch-White-Blue-Left_three-quarter-angled-view.webp?v=1790143656"),
("Rosa","TSAR-BOMBA-Nucleus-Femme-02-Mother-of-Pearl-Transparent-quartz-tonneau-Women-Watch-pink-Left_three-quarter-angled-view.webp?v=1790143656"),
("Branco e verde","TSAR-BOMBA-Nucleus-Femme-02-Mother-of-Pearl-Transparent-quartz-tonneau-Women-Watch-White-green-Left_three-quarter-angled-view-2.webp?v=1790146424"),
("Azul-céu","TSAR-BOMBA-Nucleus-Femme-02-Mother-of-Pearl-Transparent-quartz-tonneau-Women-Watch-sky-blue-Left_three-quarter-angled-view.webp?v=1790143656"),
("Numerais arábicos verde","TSAR-BOMBA-Nucleus-Femme-02-Mother-of-Pearl-Transparent-quartz-tonneau-Women-Watch-green-Left_three-quarter-angled-view2.webp?v=1790143656"),
("Numerais arábicos branco","TSAR-BOMBA-Nucleus-Femme-02-Mother-of-Pearl-Transparent-quartz-tonneau-Women-Watch-White-green-Left_three-quarter-angled-view.webp?v=1790143657")]:
    a(f"Nucleus Femme 02 {cor} (feminino)","",OF+img,NF)
a("Nucleus Femme 02 Cinza (feminino)","TB8219L-06","https://azfinetime.com/cdn/shop/files/TB8219L-06.png?v=1756353128",NF)
a("Nucleus Femme 02 Branco e azul (feminino)","TB8219L-03","https://azfinetime.com/collections/watches-by-brand/products/tb8219l-03","Quartzo, mostrador de madrepérola. Foto: só o link da página na Arizona Fine Time (visto no título da busca).")
a("Nucleus Femme 02 Árabe branco (feminino)","TB8219LA-02","https://azfinetime.com/products/tb8219la-02","Quartzo, mostrador de madrepérola com numerais arábicos. Foto: só o link da página na Arizona Fine Time (visto no título da busca).")
a("Nucleus Femme 03 (feminino)","TB8220L","https://tsarbomba.com/pages/hong-kong-watch-clock-fair-2025","Quartzo suíço Ronda, caixa tonneau de cerâmica, cerca de 60 g. Visto só na página da feira de Hong Kong 2025 do site oficial (US$ 1.200).")
a("Elemental Bioceramic Chronograph","TB8224B-04","https://www.firstclasswatches.co.uk/tsar-bomba-mens-stainless-steel-elemental-bioceramic-chronograph-45mm-tb8224b-04-p-222341/","Cronógrafo, caixa de aço e biocerâmica de 45 mm. Foto: só o link da página na First Class Watches.")
