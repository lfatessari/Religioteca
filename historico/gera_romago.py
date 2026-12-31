import re
U='https://romago.ch/wp-content/uploads/'
COR={'SV':'prata','RG':'ouro rosé','GD':'dourado','BK':'preto','BU':'azul','WH':'branco','PK':'rosa','GR':'verde','RD':'vermelho','OR':'laranja','YE':'amarelo','BR':'marrom','PU':'roxo','GE':'verde'}
out=[]
def add(n,c,u,e=''): out.append((n,c,u,e))
raw='''
Wealthmatic Auto Date Classic Diamond;automático, diamantes;2019/01/;RM093-0601SS-SV-6-P1:prata RM093-0601SS-RG-6-P1:ouro rosé RM093-0601SS-GD-6-P1:dourado RM093-0601ST-RGBU-6-P1:azul RM093-0601ST-SVPK-6-P1:rosa RM093-0601ST-GDBK-6-P1:preto RM093-0601ST-RGWH-6-P1:branco
Wealthmatic Auto Date Classic;automático, data;2018/05/;RM062-0470SS-GD:dourado RM062-0470ST-SV:prata RM062-0470SS-RG:ouro rosé RM062-0470SS-SV:prata RM062-0470ST-GD:dourado RM062-0470ST-RG:ouro rosé
Wealthmatic Date Wiser Auto;automático, data;2018/05/;RM051-0420SS-SV-6:prata RM051-0420SS-RGWH-6:ouro rosé RM051-0420SS-RG-6:ouro rosé RM051-0420SS-BK-6:preto RM051-0420ST-RG-6:ouro rosé RM051-0420ST-BK-6:preto RM051-0420ST-SV-6:prata RM051-0420ST-RGWH-6:ouro rosé
Wealthmatic Auto Day-Date;automático, dia e data;2018/05/;RM090-0570ST-SV:prata RM090-0570ST-RG:ouro rosé RM090-0570ST-GD:dourado RM090-0570SS-SV-1:prata RM090-0570SS-SVGD:dourado RM090-0570SS-SVRG:ouro rosé
Grand Classic Open-heart Diamond;automático, coração aberto, dois diamantes às 12 horas;2018/04/;RM059-0468SS-SVBK-6:preto RM059-0468SS-SV-6:prata RM059-0468ST-RGBU-6:azul RM059-0468ST-SVWH-6:prata RM059-0468SS-SVRG-6:ouro rosé RM059-0468ST-RGGR-6:verde RM059-0468ST-SVBK-6:preto RM059-0468ST-RGWH-6:ouro rosé RM059-0468ST-GD-6:dourado
Grand Classic Open-heart Diamond Lux;automático, coração aberto, diamantes;2018/04/;RM073-0482ST-RDGD-6:vermelho RM073-0482SS-SV-6:prata RM073-0482SS-SVWH-6:prata RM073-0482ST-RD-6:vermelho RM073-0482ST-BK-6:preto RM073-0482ST-OR-6:laranja RM073-0482ST-BKGD-6:dourado RM073-0482ST-WH-6:branco
Grand Classic Skeleton;automático esqueleto;2018/04/;RM042-0421ST-BR-6:ouro rosé RM042-0421ST-BK-6:prata RM042-0421ST-BKBK-6:preto RM042-0421SS-RG-6:ouro rosé RM042-0421ST-SVGD-6:dourado RM042-0421SS-SVGD-6:dourado RM042-0421SS-SV-6:prata RM042-0421SS-BK-6:preto
Grand Classic Skeleton Diamond;automático esqueleto, diamantes;2018/04/;RM059-0447ST-GD-6:dourado RM059-0447ST-SV-6:prata RM059-0447ST-RG-6:ouro rosé RM059-0447SS-SVRG-6:ouro rosé RM059-0447SS-SV-6:prata RM059-0447SS-GD-6:dourado RM059-0447SS-SVGD-6:dourado
Grand Classic Skeleton Diamond 41 mm;automático esqueleto, diamantes, 41 mm;2018/05/;RM074-0494SS-SV-6:prata RM074-0494SS-BK-6:preto RM074-0494SS-SVGD-6:dourado RM074-0494SS-SVRG-6:ouro rosé
Grand Classic Skeleton Diamond 41 mm;automático esqueleto, diamantes, 41 mm;2018/04/;RM074-0494ST-GD-6:dourado RM074-0494ST-BK-6:preto RM074-0494ST-RG-6:ouro rosé RM074-0494ST-SV-6:prata
Adventurer Chrono Classic;cronógrafo flyback a quartzo, data;2018/04/;RM048-0380SS-BK-5:preto RM048-0380SS-BR-5:marrom RM048-0380SS-SVRG-5:ouro rosé RM048-0380SS-WH-5:branco RM048-0380SS-YE-5:amarelo RM048-0380ST-BK-5:preto RM048-0380ST-BR-5:marrom RM048-0380ST-RG-5:ouro rosé RM048-0380ST-WH-5:branco RM048-0380ST-RGBR-5:ouro rosé
Poetic Classic Date Quartz 33 mm;quartzo, data, 33 mm;2018/04/;RM031-0297SS-RGWH-5G:ouro rosé RM031-0297ST-BK-5G:preto RM031-0297SS-WH-5G:branco RM031-0297SS-BK-5G:preto RM031-0297ST-WH-5G:branco RM031-0297ST-RGWH-5G:ouro rosé RM031-0297ST-GDWH-5G:dourado
Poetic Classic Date Quartz 42 mm;quartzo, data, 42 mm;2018/04/;RM030-0297SS-WH-5B:branco RM030-0297SS-RGWH-5B:ouro rosé RM030-0297SS-BK-5B:preto RM030-0297ST-RGWH-5B:ouro rosé RM030-0297ST-BK-5B:preto RM030-0297ST-WH-5B:branco RM030-0297ST-GDWH-5B:dourado
Poetic Date Quartz 33 mm;quartzo, data, 33 mm;2018/04/;RM031-0297SS-RG-5G:ouro rosé RM031-0297ST-RGBR-5G:ouro rosé
Poetic Date Quartz 42 mm;quartzo, data, 42 mm;2018/04/;RM030-0297SS-RG-5B:ouro rosé RM030-0297ST-RGBR-5B:ouro rosé
Romance Poetic Classic Date Quartz 30 mm;quartzo, data, 30 mm;2018/04/;RM076-0492SS-SVGD-5G:dourado RM076-0492SS-RG-5G:ouro rosé RM076-0492SS-SVRG-5G:ouro rosé RM076-0492ST-SV-5G:prata RM076-0492ST-RG-5G:ouro rosé RM076-0492SS-SV-5G:prata RM076-0492ST-GD-5G:dourado
Romance Poetic Classic Date Quartz 40 mm;quartzo, data, 40 mm;2018/04/;RM076-0492SS-SVGD-5B:dourado RM076-0492SS-RG-5B:ouro rosé RM076-0492ST-GD-5B:dourado RM076-0492ST-RG-5B:ouro rosé RM076-0492ST-SV-5B:prata RM076-0492SS-SVRG-5B:ouro rosé RM076-0492SS-SV-5B:prata
Romance Poetic Quartz 28 mm;quartzo, 28 mm;2018/04/;RM060-0472SS-RG-5G:ouro rosé RM060-0472SS-GD-5G:dourado RM060-0472SS-SVWH-5G:branco RM060-0472SS-SVBK-5G:preto
Romance Poetic Quartz 36 mm;quartzo, 36 mm;2018/04/;RM060-0472SS-RG-5B:ouro rosé RM060-0472SS-GD-5B:dourado RM060-0472SS-SVBK-5B:preto RM060-0472SS-SVWH-5B:branco
Eminence Quartz Diamond;quartzo, diamantes;2019/01/;RM096-0642SS-SV-5G-P1:branco RM096-0642SS-GD-5G-P1:dourado RM096-0642SS-RG-5G-P1:ouro rosé
Eminence Classic Quartz Small Seconds;quartzo, pequenos segundos;2018/12/;RM091-0575SS-SVGD:dourado RM091-0575SS-SVRG:ouro rosé RM091-0575SS-BU:azul RM091-0575SS-SV:prata RM091-0575SS-PK:rosa
Eminence Classic Quartz Small Seconds;quartzo, pequenos segundos;2018/04/;RM034-0300ST-BK-5B:preto RM034-0300ST-SVRG-5B:prata RM034-0300ST-RG-5B:ouro rosé RM034-0300ST-SV-5B:prata
Eminence Quartz Small Seconds;quartzo, pequenos segundos;2018/04/;RM034-0300ST-RG-5A:ouro rosé RM034-0300ST-SVRG-5A:prata RM034-0300ST-BK-5A:preto
Eminence Ultra-Thin Quartz;quartzo ultrafino;2018/04/;RM037-0316ST-RGWH:ouro rosé RM037-0316ST-SV-5:prata RM037-0316ST-GD-5:dourado
Eminence Ultra-Thin Quartz Lux;quartzo ultrafino, aro com cristais;2018/04/;RM038-0317ST-GR-5:verde RM038-0317ST-SVWH-5:branco RM038-0317ST-GD-5:dourado RM038-0317ST-SV-5:prata RM038-0317ST-RGWH-5:ouro rosé
'''
clas=0
for l in raw.strip().split('\n'):
    n,e,d,its=l.split(';')
    for m in re.finditer(r'(RM\S+?):([^:]+?)(?= RM|$)',its):
        f,cor=m.groups(); c=f[:-3] if f.endswith('-P1') else f
        if c=='RM090-0570SS-SV-1': c='RM090-0570SS-SV'
        add(n,c,U+d+f+'.png',f'{cor[0].upper()+cor[1:]}. {e[0].upper()+e[1:]}.'); clas+=1
print('classicos',clas)
SK='Aço PVD de 46,5 mm, 16,5 mm, automático suíço esqueleto, 50 m.'
CF='Caixa de carbono de 46,5 mm, automático SW290, 50 m.'
LF='Caixa de fibra de carbono luminosa de 46,5 mm, automático suíço, 50 m.'
PQ='300 m, aro giratório, coroa rosqueada, pulseira intercambiável.'
DR='Aço de 46,5 mm, 13,6 mm, automático suíço esqueleto, 50 m.'
SF='Caixa de safira de 46,5 mm, turbilhão, 50 m.'
L300=' – edição limitada de 300 peças'
add('Royal Master Sapphire Tourbillon Taffy','RM095',U+'2026/11/粉.png','Rosa. '+SF)
add('Royal Master Sapphire Tourbillon Icy Blue','RM095',U+'2026/11/藍-1.png','Azul. '+SF)
add('Royal Master Sapphire Tourbillon Glacier White','RM095',U+'2026/11/白-1.png','Branco. '+SF)
add('Royal Master Sapphire Tourbillon – colaboração Hello Kitty','RM095','https://www.lpk.com.sg/collections/romago-swiss/products/romago-rm-095-hello-kitty','Turbilhão. 65.000 dólares de Singapura (LPK). Link da página do produto.')
add('Snoopy Astronaut – 75 anos do Snoopy','RM113-BK-SN',U+'2025/07/600x600px-1-1.jpg','Preto. Cerâmica, automático, luminescência em sete cores.')
add('Snoopy Astronaut – 75 anos do Snoopy – verde','RM113',U+'2025/07/600x600px-GR-1-1.jpg','Verde. Cerâmica, automático, luminescência em sete cores.')
for c,f,k in (('WH','WH-1','Branco'),('BK','BK-1','Preto'),('GR','GR-1-1','Verde'),('PK','PK-1','Rosa')):
    add('Light Bringer','RM113-'+c,U+f'2025/03/RM113-{f}.png',k+'. Caixa e pulseira de cerâmica, 41 mm.')
add('Pokémon Pikachu – colaboração Pokémon','RM112-YE',U+'2024/12/Pikachu-500x500-1.jpg','Amarelo. Fibra de carbono. Vendido só em Hong Kong e Macau, por 23.800 dólares de Hong Kong.')
add('Pokémon Snorlax – colaboração Pokémon','RM112-CY',U+'2024/12/Snorlax-500x500-1.jpg','Ciano. Fibra de carbono. Vendido só em Hong Kong e Macau, por 23.800 dólares de Hong Kong.')
add('Amuro Ray Edition – colaboração Gundam','RM112-BU',U+'2021/12/RM112-BU_P1_SOLD-OUT6.png','Azul, vermelho, amarelo e branco. Aço, 46,5 mm, automático suíço, 50 m. Edição numerada.')
add('E.F.S.F. Edition – colaboração Gundam – edição limitada de 100 peças','RM112-SD',U+'2021/12/RM112-SD_P1_SOLD-OUT5.png','Areia. Aço, 46,5 mm, mostrador semiesqueleto, automático suíço, reserva de 36 a 44 h, 50 m.')
add("Char's Zaku II – colaboração Gundam",'RM112-RD','https://azzamwatches.com/cdn/shop/files/600x600px_RM112-RD_Front_Final-1.png?v=1741346229&width=600','Vermelho. Edição numerada.')
add('Zaku II – colaboração Gundam','RM112-GR','https://azzamwatches.com/cdn/shop/files/600x600px_RM112-GR_Front_Final-1.png?v=1741346334&width=600','Verde. Edição numerada.')
add('Snoopy Aviation – edição limitada de 200 peças','RM112-REB','https://azzamwatches.com/cdn/shop/files/RM112-REB-Snoopy_Front_Stainless_Strap.jpg?v=1757187501&width=600','Azul ovo de sabiá. 46,5 mm, 16,75 mm, automático suíço, 50 m.')
add('LuminFusion Dragon – edição limitada de 200 peças','RM111-DG',U+'2024/02/600pxx600px_RM111DG.png',LF)
add('LuminFusion Carbon Gold – edição limitada de 100 peças','RM111-GD',U+'2022/07/RM111-18K-GOLD-Almost-Soldout.png','Carbono luminoso com ouro 18 quilates, 46,5 mm, automático suíço, 50 m.')
add('LuminFusion Carbon Sand','RM111-GR','https://azzamwatches.com/cdn/shop/files/RM111-GR-P1.png?v=1685560028&width=600','Areia e verde. '+LF)
add('LuminFusion Carbon White','RM111-BU','https://azzamwatches.com/cdn/shop/files/RM111-BU-P1.png?v=1685625608&width=600','Branco e azul. '+LF)
add('LuminFusion Carbon – colaboração AKOMA','RM111-BUAK','https://i.ebayimg.com/images/g/JGkAAeSwfEZqptWm/s-l500.jpg','Visto em anúncio no eBay.')
for c,d,s,k in (('BKBK','2019/12','-','Preto'),('SVBU','2019/12','-','Azul'),('SVGR','2019/12','-','Verde'),('RGBK','2019/12','-','Ouro rosé'),('BZBK','2020/10','-','Bronze'),('SVBURD','2020/10','-','Azul e vermelho'),('SVBUBK','2020/10','-','Preto e azul'),('SVPK','2020/10','-','Rosa'),('RBOW','2022/12','_','Arco-íris')):
    add('ProAquanaut 300','RM109-'+c,U+f'{d}/RM109-{c}{s}P1.png',k+'. '+PQ)
for c,k in (('BR','Marrom'),('RDBU','Azul e vermelho'),('BK','Preto'),('GR','Verde')):
    add('Aquanaut Bronze','RM106-'+c,U+f'2020/07/RM106-{c}.jpg',k+'. Bronze.')
L2=' – edição limitada de 200 peças'
add('Roulette Master II Skeleton Automatic'+L2,'RM085-0557PL-GR-6',U+'2024/07/RM085-GR.png','Verde. '+SK)
add('Roulette Master II Skeleton Automatic'+L2,'RM085-0557PL-REB-6','https://azzamwatches.com/cdn/shop/files/RM085-0557PL-REB-6_P1.png?v=1685557028&width=600','Azul ovo de sabiá. '+SK)
C2='Caixa de carbono de 46,5 mm, automático suíço ETA, 50 m. 8.050 dólares de Singapura (LPK).'
add('Roulette Master Carbon','RM085-0557PL-BKGR-6','https://cdn.store-assets.com/s/289449/i/100542806.jpeg','Preto e verde. '+C2)
add('Roulette Master Carbon','RM085-0557PL-BUBU-6','https://cdn.store-assets.com/s/289449/i/100542258.jpeg','Azul, caveira no fundo. '+C2)
R='Roulette Master Skeleton Automatic'
add(R,'RM085-RBOW','https://azzamwatches.com/cdn/shop/files/RM085-RBOW_front.png?v=1685558442&width=600','Multicolorido. '+SK)
add(R,'RM085-SP','https://azzamwatches.com/cdn/shop/files/RM085-SP_P1-1.png?v=1685559043&width=600','Caixa arco-íris. '+SK)
add(R+L2,'RM085-0557PL-SV-6',U+'2018/04/RM085-0557PL-SV_2.jpg','Prata. '+SK)
add(R,'RM085-0557PL-BU',U+'2019/05/RM085-0557PL-BU-1-300x300-1.png','Grafite. '+SK)
add(R,'RM085-BKBK',U+'2019/05/RM085-BKBK_P1_SOLD-OUT.png','Preto. '+SK)
add(R,'RM085-RG',U+'2018/04/RM085-RG_P1_SOLD-OUT.png','Ouro rosé. '+SK)
add(R,'RM085-GD',U+'2018/04/RM085-GD_P1_SOLD-OUT.png','Dourado. '+SK)
add(R+L2,'RM085-RG-B','https://cms.gphg.org/uploads/gphg2022_RM_085_RG_B_001_10f3a7f647.jpg','Preto e ouro rosé. 46,5 mm, 16,5 mm, aço preto, automático esqueleto, reserva de 44 h, 50 m. 2.739 francos suíços. GPHG 2022.')
for n,c,i,k in (('Victory Lap','WH','11479695','Branco'),('Volcanic Engine','RD','11479693','Vermelho'),('Free Style','BKBU','11479690','Preto e azul'),('Pulser','BKRD','11479691','Preto e vermelho'),('Tank','BKRG','11479692','Preto e ouro rosé')):
    add('Super Carbon X '+n+L300,'RM097-'+c,f'https://cdn.store-assets.com/s/289449/i/{i}.png',k+'. '+CF)
D='Double Racer Skeleton Automatic'; D2='Double Racer II Skeleton Automatic'
add(D,'RM077-RG',U+'2018/01/RM077-RG_P1_SOLD-OUT.png','Ouro rosé. Automático esqueleto.')
add(D,'RM077-SV',U+'2017/12/RM077-SV_P1_SOLD-OUT.png','Prata. Automático esqueleto.')
add(D,'RM077-RD',U+'2018/01/RM077-RD_P1_SOLD-OUT.png','Vermelho. Automático esqueleto.')
add(D,'RM077-0523ST-YE',U+'2022/07/RM077-0523ST-YE-Almost-Soldout.png','Dourado. Automático esqueleto.')
add(D2,'RM105-SP','https://azzamwatches.com/cdn/shop/files/RM105-SP-P1.png?v=1757187495&width=600','Arco-íris. '+DR)
add(D2,'RM105-YE',U+'2022/07/RM105-YE-P1-Ver2-Almost-Soldout.png','Amarelo. '+DR)
add(D2,'RM105-RG',U+'2022/07/RM105-RG-P1-Almost-Soldout.png','Ouro rosé. '+DR)
add(D2,'RM105-BK',U+'2019/09/RM105-BK-P1.png','Preto. '+DR)
add(D2,'RM105-BU',U+'2019/09/RM105-BU-P1.png','Azul. '+DR)
EM='Aço de 34,8 mm com diamantes, automático suíço esqueleto, 50 m.'
add('Elegant Me','RM107-KT',U+'2020/10/RM107-KT-P1-1.png','Ouro rosé. '+EM)
add('Elegant Me','RM107-REB','https://azzamwatches.com/cdn/shop/files/600x600_RM107-Reb_Front-with-Strap.png?v=1757187503&width=600','Azul ovo de sabiá. '+EM)
add('Elegant Me','RM107-PK','https://azzamwatches.com/cdn/shop/files/RM107_PK_WatchStrap.png?v=1757187502&width=600','Rosa. '+EM)
add('Joe Ma Watch – colaboração Joe Ma','RM110-GR','https://www.lpk.com.sg/collections/romago-swiss/products/romago-rm-110-gr','13.900 dólares de Singapura, só sob encomenda. Link da página do produto.')
add('Grand Classic Skeleton – colaboração Coronet – dourado','RM081',U+'2018/04/Rm085_GD_front.png','Dourado. Automático esqueleto, 0,221 quilate de diamantes.')
add('Grand Classic Skeleton – colaboração Coronet','RM081-0542SS-SV-6',U+'2018/04/RM081-0542SS-SV-6_front.png','Prata. Automático esqueleto, 0,221 quilate de diamantes.')
# --- Romago Design (linha antiga)
def cor(c):
    s=re.split('-',c); suf=s[-1]
    if suf in ('5','6'): suf=s[-2]
    ps=[suf[i:i+2] for i in range(0,len(suf),2)]
    if len(suf)%2 or any(p not in COR for p in ps): return ''
    v=[]
    for p in ps:
        if COR[p] not in v: v.append(COR[p])
    return f'Cor pelo sufixo do código: {" e ".join(v)}. '
KI='https://img1.kakaku.k-img.com/images/productimage/ll/'
kk='''RM002-0055SS-BK K0000788722 0
RM002-0055ST-BK K0000388918 1
RM002-0055ST-BRG K0000388919 1
RM002-0055ST-RG K0000929635 1
RM002-0055ST-SV K0000929636 1
RM003-1513SS-BK K0000368782 1
RM003-1513SS-SV K0000368783 1
RM006-0310ST-RD K0000779958 1
RM006-1477BK-WH K0000368794 1
RM006-1477GD-BU K0000368795 1
RM006-1477RG-PK K0000368796 1
RM006-1477SV-WH K0000368784 1
RM007-0053SS-BK K0000929639 1
RM007-0053SS-GD K0000929638 1
RM007-0053SS-RG K0000929637 1
RM007-0053SS-SV K0000929640 1
RM007-0053ST-BK K0000388920 1
RM007-0053ST-GR K0000788724 0
RM007-0053ST-LUBK K0000388922 1
RM007-0053ST-LUGR K0000788725 0
RM007-0053ST-LUOR K0000788726 0
RM007-0053ST-OR K0000788723 0
RM007-0053ST-RD K0000388921 1
RM007-0053ST-RG K0000368797 1
RM007-0053ST-SV K0000368785 1
RM011-1476BK-WH K0000368786 1
RM011-1476RG-RS K0000368787 1
RM011-1476ST-BU K0000788727 0
RM011-1476SV-BU K0000368798 1
RM011-1476SV-PU K0000788728 0
RM013-1607ST-PU K0000368788 1
RM013-1607ST-RD K0000788729 0
RM013-1607ST-WH K0000368789 1
RM014-0171PL-BK K0000861269 0
RM014-0171PL-GD K0000779959 0
RM014-0171PL-PK K0000861270 0
RM014-0171PL-SVBK K0000861271 0
RM015-0162PL-BKBK K0000963067 1
RM015-0162PL-BKRD K0000368790 1
RM015-0162PL-BKRG K0000368791 1
RM067-0162SS-BKRG K0000929731 0'''
SER={'RM002':('Flow','45 mm, aço, quartzo, 5 ATM.'),'RM003':('Harmony',''),'RM006':('Dazzle','Quartzo.'),'RM007':('Numeration','Quartzo, mostrador espelhado.'),'RM011':('Romago Design',''),'RM013':('Bubble','47 mm, aço, quartzo, aro com cristais, 3 ATM.'),'RM014':('Romago Design',''),'RM015':('Attraction','Quartzo, mostrador espelhado.'),'RM067':('Attraction','Mostrador espelhado.')}
SUB={'RM006-1477':'Quartzo, aro com cristais Swarovski, 5 ATM.','RM006-0310':'Quartzo.'}
LK='Link da página do produto (sem foto).'
for l in kk.split('\n'):
    c,k,f=l.split(); n,e=SER[c[:5]]; e=SUB.get(c[:10],e)
    add(n,c,KI+k+'.jpg' if f=='1' else f'https://kakaku.com/item/{k}/',(cor(c)+e+('' if f=='1' else ' '+LK)).strip())
add('Bubble','RM013-1607ST-BK','https://item.fril.jp/fc0e1e7486e5759893617362f6e1fb16','Preto. '+SER['RM013'][1]+' '+'Link do anúncio.')
W='https://item-shopping.c.yimg.jp/i/j/watch-lab_%s?resolution=2x'
for n,e,cs in (('Superleggera','Alumínio.','RM028-0287AL-PK RM029-0290AL-PK RM026-0288AL-GEPK RM029-0290AL-BU RM029-0290AL-BUPU RM029-0290AL-PKGR'),
               ('Trend','Quartzo.','RM025-0256PL-BKBK RM025-0256ST-GDBK RM025-0256ST-BKBK RM025-0256ST-RGBK'),
               ('Attraction','Quartzo, mostrador espelhado.','RM015-0162PL-GDGD RM015-0162SS-LUGR RM067-0162ST-GR RM067-0162ST-YE')):
    for c in cs.split(): add(n,c,W%c.lower(),cor(c)+e)
add('Attraction – colaboração Che Che New York','RM067-0512ST-RD',W%'rm067-0512st-rd','Feminino, mostrador espelhado.')
add('Superleggera','RM049-0371ST-BU','https://shopping.c.yimg.jp/lib/hstyle/rm049-0371st-bu.jpg','Azul. Alumínio, cerca de 45 mm, quartzo, calendário, pulseira de couro.')
add('Trend','RM025-0269PL-SVBK','https://shop.r10s.jp/auc-aecanap/cabinet/items/romago/trend_splendid/rm025-0269pl-svbk-1.jpg','Aço, quartzo, silicone, 3 ATM. Versão com cristais Swarovski.')
G='https://www.gressive.jp/sites/default/files/hotitem_seikidairiten_img/R0542/'
add('Attraction','RM015-0162PL-RGWH',G+'38583.jpg','Quartzo, mostrador espelhado.')
add('Attraction','RM015-0538PL-SVBU',G+'82822.jpg','45 mm, aço, quartzo, 5 ATM, pulseira de silicone.')
add('Attraction','RM015-0162PL-GDBK','https://ascii.jp/img/2018/03/14/655028/l/8e9d8f4cf6d2a7be.jpg','Dourado e preto. Quartzo, mostrador espelhado.')
add('Attraction','RM015-0162SS-SVWH','https://www.amazon.sg/Romago-Design-RM015-0162SS-SVWH-Wristwatch-Silver/dp/B01LZ3CK3D','Quartzo, mostrador espelhado, pulseira de metal. Visto no título (link da página).')
add('Fashion Code','RM052-0314ST-GDBK','https://item.fril.jp/e96ca5583b3f5aa3af134bb5d2e6a50c','Feminino, mostrador espelhado, pulseira de couro preta. Link do anúncio.')
T='https://item.rakuten.co.jp/cameron/'
for n,c,e in (('Romago Design','RM016-0293PL','Verde, borracha, quartzo, mostrador espelhado, 3 ATM.'),('Romago Design – edição limitada','RM067-0612ST','Feminino, couro, mostrador espelhado.'),('Romago Design – cronógrafo','RM027-0406AL','Alumínio, várias cores.'),('Romago Design tonneau','RM039-0306ST','Caixa tonneau, alumínio.'),('Vibrancy','RM047-0314','Unissex.'),('Superleggera','RM049-0427ST','Calendário.'),('Superleggera','RM049-0428ST','Calendário.'),('Superleggera','RM049-0429ST','Calendário.')):
    add(n,c,T+c.lower()+'/',e+' Link da página do produto (sem foto).')
add('Cool Series','RM018-0073','https://www.ebay.com/itm/820239341752','Quartzo, mostrador espelhado vermelho. Link do anúncio.')
add('Romago Design','RM019-0214-4','https://www.ebay.com/itm/407461025702','Quartzo. Link do anúncio.')
add('Romago Design','RM068-0053-4','https://www.ebay.com/itm/366891707298','Quartzo. Link do anúncio.')
add('Romago Design','RM022-0240','https://www.ebay.com/itm/820070179146?var=0','Quartzo, mostrador preto. Visto no título (link do anúncio).')
add('Romago Swiss','RM009','https://www.catawiki.com/en/l/105132449-romago-swiss-rm009-rm009-men-2026','Visto só no título do anúncio (link da página).')
add('No. 8 Dual Time – colaboração muta','','https://i.ebayimg.com/images/g/KXcAAeSwN~drH9-S/s-l500.jpg','Quartzo, digital e analógico, dois fusos.')
add('D21 – colaboração muta','','https://www.ebay.com/itm/820507772360','Link do anúncio.')
add('D22 – colaboração muta','','https://www.ebay.com/itm/820511529805','Link do anúncio.')
from collections import Counter
norm=lambda c:re.sub(r'[^A-Z0-9]','',c.upper())
print('dup codigo:',[k for k,v in Counter(norm(o[1]) for o in out if o[1]).items() if v>1])
print('dup url:',[k for k,v in Counter(o[2] for o in out).items() if v>1])
assert all('|' not in ''.join(o) for o in out)
open('dados_Romago.txt','w').write('\n'.join('|'.join(o) for o in out)+'\n'); print('total',len(out))
