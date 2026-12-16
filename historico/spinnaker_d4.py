from base_spin import *
WP='https://www.watchpilot.com/cdn/shop/products/'
L='https://longislandwatch.com/cdn/shop/files/'
E='https://i.ebayimg.com/images/g/'
EB1='https://www.ebay.com/b/Spinnaker-Mechanical-Automatic-Wristwatches/31387/bn_7117101428'
EB2='https://www.ebay.com/b/Spinnaker-Men-Wristwatches/31387/bn_84077923'
add('SP-5086-11','Hydrofoil Chronograph Black',WP+'chronograph-watch-spinnaker-men-s-black-hydrofoil-watch-sp-5086-11-3_1200x1200.jpg?v=1642623754','Cronógrafo de quartzo, 43 mm, 14 mm, 200 m.')
add('SP-5086-22','Hydrofoil Chronograph Blue',WP+'chronograph-watch-spinnaker-men-s-blue-hydrofoil-watch-sp-5086-22-3_1200x1200.jpg?v=1642623764','Cronógrafo de quartzo, 43 mm, 14 mm, 200 m.')
add('SP-5058-22','Croft Black (aço)',WP+'automatic-watch-spinnaker-men-s-black-croft-watch-sp-5058-22-3_1200x1200.jpg?v=1642623313','Automático japonês, 43 mm, pulseira de aço, 150 m.')
add('SP-5083-05','Boettger Tropical Orange',WP+'automatic-watch-spinnaker-tropical-orange-automatic-watch-sp-5083-05-3_1200x1200.jpeg?v=1642644040','Miyota 9015, 42 mm, 13 mm, safira, 300 m, pulseira integrada de borracha laranja.')
add('SP-5083-02','Boettger Midnight Blue',WP+'automatic-watch-spinnaker-midnight-blue-automatic-watch-sp-5083-02-3_1200x1200.jpeg?v=1642644032','Miyota 9015, 42 mm, 13 mm, safira, 300 m, pulseira integrada azul.')
add('SP-5083-01','Boettger Obsidian Black',WP+'automatic-watch-spinnaker-obsidian-black-automatic-watch-sp-5083-01-3_1200x1200.jpeg?v=1642644021','Automático, 42 mm, 300 m, pulseira integrada de borracha preta.')
add('SP-5083-33','Boettger Grey',WP+'automatic-watch-spinnaker-men-s-grey-boettger-watch-sp-5083-33-3_1200x1200.jpg?v=1642623736','Automático, 42 mm, 13 mm, 300 m, pulseira de aço.')
add('SP-5083-22','Boettger Blue',L+'apicurauw__13597.1619741899.1280.1280_1200x1600.jpg?v=1779790725','Miyota 9015 (alta frequência), 42 mm, 13 mm, safira, 300 m, pulseira de aço integrada.')
add('SP-5083-11','Boettger Black',L+'apikgoz09__75956.1619742775.1280.1280_1200x1600.jpg?v=1779790793','Miyota 9015 (alta frequência), 42 mm, 13 mm, safira, 300 m, pulseira de aço integrada.')
HB='Miyota 9015 (alta frequência), 42 mm, 13 mm, 300 m, pulseira de aço e pulseira extra.'
for r,n,f in [('SP-5083-AA','Boettger Hi-Beat Coral Orange – edição limitada','SP-5083-AA-01__54752.1667854202.1280.1280_1200x1200.jpg?v=1779791239'),
 ('SP-5083-99','Boettger Hi-Beat Azure Blue – edição limitada','SP-5083-99-01__29845.1667853890.1280.1280_1200x1200.jpg?v=1779791233'),
 ('SP-5083-BB','Boettger Hi-Beat Lemon Yellow – edição limitada','SP-5083-BB-01__46365.1667854334.1280.1280_1200x1200.jpg?v=1779791236'),
 ('SP-5083-EE','Boettger Hi-Beat Forest Shadow','SP-5083-EE-01__80874.1683902623.1280.1280_1200x1200.jpg?v=1779791281'),
 ('SP-5083-DD','Boettger Hi-Beat Midnight Navy – edição limitada','SP-5083-DD-01__39814.1683902681.1280.1280_1200x1200.jpg?v=1779791291'),
 ('SP-5083-CC','Boettger Hi-Beat Blizzard White – edição limitada de 150 peças','SP-5083-CC-01__96993.1667854479.1280.1280_1200x1200.jpg?v=1779791234'),
 ('SP-5083-FF','','SP-5083-FF-01__78550.1683902568.1280.1280_1200x1200.jpg?v=1779791288')]:
    add(r,n,L+f,HB)
R['SP-5083-FF'][1]=L+'SP-5083-FF-01__78550.1683902568.1280.1280_1200x1200.jpg?v=1779791288'
R['SP-5083-DD'][2]=HB+' Site oficial: edição limitada de 630 peças.'
add('SP-5081-66','Dumas Blue','https://www.watchpilot.com/products/blue-dumas-stainless-steel-automatic-spinnaker-watch-sp-5081-66','Automático. Visto só na lista da Watch Pilot (link da página).')
# eBay (títulos lidos verbatim)
add('SP-5150','Bradner GMT – edição limitada de 1.000 peças',E+'xD0AAeSwgfVrIL1O/s-l1200.webp','GMT, 42 mm. Visto em anúncio do eBay (nº 49/1000).')
add('SP-5056','Fleuss 150M Sapphire',E+'8vQAAeSw~SRrHwZ1/s-l1200.webp','Automático, 150 m, safira. Visto em anúncio do eBay.')
add('SP-5102','Sapphire 200M Automatic (modelo não identificado)',E+'4F0AAeSwuLprG2dH/s-l1200.webp','Automático, 200 m, safira. Visto em anúncio do eBay; nome do modelo não informado.')
add('SP-5136-55','Croft Pioneer Saxe Blue',E+'ujEAAeSwNYprHYer/s-l1200.webp','Automático, 42 mm.')
add('SP-5138-44','Hass Mr. Krabs Red – edição limitada SpongeBob SquarePants 25 anos',E+'KpMAAeSwcEtrGfB7/s-l1200.webp','Mergulho automático.')
add('SP-5147-01','Hull Diver Yellow – edição limitada SpongeBob SquarePants',E+'i2MAAeSweo5q2-9m/s-l1200.webp','Automático.')
add('SP-5147-03','Hull Diver Green Squidward – edição limitada SpongeBob SquarePants',E+'UeIAAeSw4Qlq2~-Y/s-l1200.webp','Automático.')
add('SP-5089-22','Wreck Rust Brown',E+'by8AAeSwRb5q4BdA/s-l1200.webp','Automático, 44 mm, 200 m, safira.')
add('SP-5088-99','Hull Diver Benthic Blue – edição limitada de 50 peças',E+'LOoAAeSwan9qa-KW/s-l1600.jpg','Automático, 42 mm, 300 m, safira. Visto em anúncio do eBay (nº 35/50).')
add('SP-5101','Hass – edição limitada de 200 peças',E+'5L4AAOSwyidjnre2/s-l1600.jpg','43 mm, 16 mm, 300 m, safira. Visto em anúncio do eBay (nº 90/200).')
add('SP-5088-04','Hull Diver Brown','https://www.ebay.com/itm/197231831036','Automático, 42 mm, 300 m, safira. Visto só em anúncio do eBay (link do anúncio).')
add('SP-5060-0B','Tesei Bronze Green','https://www.ebay.com/p/19087614412','Bronze, bezel de cerâmica, mostrador verde. Visto só em anúncio do eBay (link do anúncio).')
for r,n,c,pg in [('SP-5136-44','Croft Pioneer (44)','Automático, 42 mm.',EB1),('SP-5084-22','Tesei Titanium Full Lume','Titânio, mostrador todo luminoso.',EB1),
 ('SP-5186-03','Fleuss 40 Breezy Cocoa – edição limitada Peanuts (Snoopy), 750 peças','Automático, 40 mm.',EB1),('SP-5120-88','Fleuss GMT Midnight Wave','GMT automático.',EB1),
 ('SP-5081-HH','Dumas Regatta White','Automático, 300 m.',EB1),('SP-5096-02','Cahill 300 Cobalt Blue','Mergulho automático, 43 mm, 300 m.',EB2),
 ('SP-5160-05','Fleuss Shell Mates Mr. Krabs Blue – edição limitada SpongeBob SquarePants','Automático.',EB2),('SP-5055-03','Fleuss Black (03)','Automático, 43 mm.',EB2),
 ('SP-5074-44','Amalfi FDS','Automático, 44 mm.',EB2),('SP-5133-33','Fleuss 40 Blue & Gold – edição limitada','Automático, 40 mm.',EB2),
 ('SP-5186-01','Fleuss 40 (01) – edição limitada Peanuts (Snoopy), 750 peças','Automático, 40 mm.',EB2),('SP-5165-11','Fleuss 40 Razzle Dazzle','Automático, 40 mm.',EB2)]:
    add(r,n,pg,c+' Visto só em anúncio do eBay (link da página de busca do eBay).')
