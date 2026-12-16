from base_spin import *
WR='https://www.watchreviewblog.com/wp-content/uploads/'
R.pop('SP-5056',None)
add('SP-5056-03','Fleuss (5056-03)','https://www.watchreviewblog.com/spinnaker-hull-automatic-sp-5059-02-watch-review/','Citado como comparação na matéria da Watch Review Blog (link da matéria).')
add('SP-5067','Sorrento',WR+'2019/09/Spinnaker-Sorrento-SP-5067-Automatic-Watch-Review.jpg','Miyota 8218, 43 mm, 13,6 mm, bezel de jacarandá, safira, 100 m. Três combinações de mostrador/pulseira (2019).')
add('SP-5070-02','Dumas Blue (2019)',WR+'2019/02/Spinnaker-Dumas-Review.jpg','NH35, 44 mm, 15 mm, 300 m, safira, bezel e mostrador azuis.')
add('SP-5063-03','Spence Matte Black',WR+'2019/02/Spinnaker-Spence-SP-5063-03.jpg','Automático japonês com data, caixa preta fosca, 200 m, vidro mineral.')
add('SP-5039-05','Spence (5039-05)','https://www.watchreviewblog.com/spinnaker-spence-sp-5063-03-watch-review/','Citado como modelo anterior na matéria da Watch Review Blog (link da matéria).')
add('SP-5058-03','Croft Matte Black',WR+'2018/09/Spinnaker-Croft-SP-5058-03-1.jpg','Miyota 8218, 43 mm, 12 mm, 150 m, mostrador preto fosco texturizado.')
add('SP-5057-01','Bradner Black (2018)',WR+'2018/07/Spinnaker-Bradner-SP-5057-01-Watch.jpg','NH35, 42 mm, 14 mm, bezel interno giratório, safira.')
add('SP-5059-02','Hull Brown Fumée (2018)',WR+'2018/05/Spinnaker-Hull-Automatic-SP-5059-02-Watch-Review-1024x683.jpg','NH35, caixa almofadada de 42 mm, 12 mm, vidro mineral abaulado.')
AB='https://www.ablogtowatch.com/wp-content/uploads/'
add('SP-5146','Fleuss 40 Fifty Phantoms Magenta Classic – edição limitada Seconde/Seconde/ 2024 (888 peças)',AB+'2024/10/Spinnaker-Fleuss-40-Automatic-Seconde-Seconde-Classic-50-Phantoms-2024-watch-16.jpg','Miyota 9039, 40 mm, 11 mm, 150 m, safira abaulada.')
R['SP-5146 NA']=['Fleuss 40 Fifty Phantoms Magenta No Apparitions – edição limitada Seconde/Seconde/ 2024 (888 peças)','https://www.gearpatrol.com/wp-content/uploads/sites/2/2024/10/spinnaker-fifty-phantoms-lead-jpg.webp','Miyota 9039, 40 mm, 150 m. Mostrador sem os fantasmas.']
add('SP-5136-77','Croft Pioneer Sunset Yellow',AB+'2024/11/Spinnaker-Croft-Pioneer-Automatic-Watch-scaled.jpg','NH35, 42 mm, 12 mm, 100 m, bezel de 12 horas.')
add('SP-5135-22','Piccard Skeleton Mist Green',AB+'2024/08/Spinnaker-Piccard-Skeleton-Automatic-Watch-8.jpg','Seiko NH70, 45 mm, 21 mm, 550 m, mostrador esqueletizado.')
R['SP-5135-11'][2]='Seiko NH70, 45 mm, 21 mm, 550 m, mostrador esqueletizado.'
add('SP-5123','Hass Green Sea Turtle – edição limitada MCS (Marine Conservation Society)','https://ablogtowatch.com/hands-on-debut-spinnaker-cahill-300-automatic-mcs-limited-edition-watch','Mergulho automático. Citado na matéria da aBlogtoWatch sobre a série MCS (link da matéria).')
add('SP-5124','Spence 300 Blue Whale – edição limitada MCS (Marine Conservation Society)','https://ablogtowatch.com/hands-on-debut-spinnaker-cahill-300-automatic-mcs-limited-edition-watch','Mergulho automático, 300 m. Citado na matéria da aBlogtoWatch sobre a série MCS (link da matéria).')
# sem referência publicada (chave começa com '#')
MHP='https://masterhorologer.com/wp-content/uploads/2023/11/Spinnaker-Fleuss-Fifty-Phantoms-Blue-Edition-4.jpg'
R['#1']=['Fleuss Fifty Phantoms – edição limitada Seconde/Seconde/ 2023 (670 peças)','https://www.ablogtowatch.com/hands-on-debut-the-spooktacular-spinnaker-fleuss-seconde-seconde-fifty-phantoms/','43 mm. Primeira edição Fifty Phantoms (out/2023). Foto: link da matéria da aBlogtoWatch.']
R['#2']=['Fleuss Fifty Phantoms Phantom Blue – edição Seconde/Seconde/ 2023',MHP,'NH38, 43 mm, 12 mm, 150 m, safira, mostrador azul.']
R['#3']=['Fleuss Fifty Phantoms Phantom Mist – edição Seconde/Seconde/ 2023',MHP,'NH38, 43 mm, 150 m, mostrador azul; difere do Phantom Blue pela cor do bezel. Foto: a mesma da matéria (mostra os dois).']
HS=AB+'2024/06/Spinnaker-SpongeBob-Limited-Edition-Dive-Watch-2.jpeg'
for i,(n,c) in enumerate([('Hass SpongeBob Yellow','amarelo'),('Hass Patrick Pink','rosa'),('Hass Squidward Green','verde')]):
    R['#h%d'%i]=[n+' – edição limitada SpongeBob SquarePants 25 anos (300 peças)',HS,'NH35, 43 mm, 14 mm, 300 m, safira, pulseira de silicone '+c+'. Foto: a da matéria da aBlogtoWatch (mostra os quatro).']
R['SP-5138-44'][0]='Hass Mr. Krabs Red – edição limitada SpongeBob SquarePants 25 anos (300 peças)'
R['SP-5158-11'][0]='Bradner Pearl Diver Emerald Tide – edição limitada de 300 peças'
R['SP-5158-22'][0]='Bradner Pearl Diver Pearl Essence – edição limitada de 250 peças'
R['SP-5158-33'][0]='Bradner Pearl Diver Indigo Mirage – edição limitada de 350 peças'
