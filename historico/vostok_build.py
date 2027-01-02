import json,re
from paginas import paginas
from collections import OrderedDict
items=json.load(open('items.json')); P=paginas()
TR={'А':'A','Б':'B','В':'B','Г':'G','Д':'D','Е':'E','Р':'P','Т':'T','П':'P','С':'C','К':'K','М':'M','Н':'H'}
P2=['case/100','case/110','case/190','case/200','case/670','case/780','case/880','korpus/','/610/','/13/','muzhskaja-140','sovietinparis','mroatman','sovietaly','vintagewatchinc']
def passada(u): return 2 if any(k in u for k in P2) else 1
def prio(u): return 0 if 'buyvostok' in u else 1 if 'online.vostokinc' in u else 2 if 'vostok-amfibia' in u else 3 if 'meranom' in u else 4
FAM={'04':'AMFIBIA Red Sea','07':'AMFIBIA Scuba','08':'AMFIBIA Reef','23':'AMFIBIA Turbina','44':'AMFIBIA Black Sea','05':'Amphibia feminino','45':'Feminino','51':'Feminino','54':'Retro','55':'Retro','58':'Prestige','25':'Partner','29':'Partner','30':'Partner','31':'Partner','75':'Megapolis','79':'Megapolis','96':'Amphibia Neptune','19':'Amphibia 1967','88':'Amphibia','34':'Komandirskie K-34','47':'Komandirskie K-34','35':'Komandirskie K-35','68':'Komandirskie 1965'}
KOM={'02','03','18','21','28','43','65','92','95','81','53','86'}
ZOD={'ДЕВА':'Virgem','ВЕСЫ':'Libra','СКОРПИОН':'Escorpião','СТРЕЛЕЦ':'Sagitário','КОЗЕРОГ':'Capricórnio','ВОДОЛЕЙ':'Aquário','РЫБА':'Peixes','ОВЕН':'Áries','ТЕЛЕЦ':'Touro','БЛИЗНЕЦЫ':'Gêmeos','РАК':'Câncer','ЛЕВ':'Leão'}
SP=[('Scuba Dude','Scuba Dude'),('SCUBA DUDE','Scuba Dude'),('Signal Troops','Tropas de Comunicações'),('Naval Aviation','Aviação Naval'),('Navy','Marinha'),('Submarine','Submarino'),('Airborne','Forças Aerotransportadas (VDV)'),('Aerospace','Forças Aeroespaciais'),('GRU','GRU (inteligência militar)'),(' Tank','Tanque'),('Zissou','Zissou'),('Luna Dude','Luna Dude 2.0'),('Elbrus','Monte Elbrus'),('Desert Shield','Operation Desert Shield'),(' GMT','GMT'),('Special Edition','edição especial'),
('Нептун','Planetas do Sistema Solar: Netuno'),('Венера','Planetas do Sistema Solar: Vênus'),('Луна','Planetas do Sistema Solar: Lua'),('Земля','Planetas do Sistema Solar: Terra'),('Архангельск','submarino Projeto 941 Akula "Arkhangelsk"'),('Северсталь','submarino Projeto 941 Akula "Severstal"')]
CAL=re.compile(r'(24\d\d(?:\.\d+)?)\s*/')
D=OrderedDict(); novos={}; ruins=[]
orig={}
for n,i,u,src in items:
    s=n.replace('\xa0',' ')
    if ' MOD ' in s: continue
    c0=re.sub(r'24\d\d(\.\d+)?\s*/\s*','',s)
    c0=re.sub(r'\b\d{3}/450','',c0)
    m=re.search(r'(?<![\dA-Za-zА-Я])(\d{6}|\d{5}[A-DА-Д GГ]|\d{3}[A-ZА-Я]{1,2}\d{1,2})(?![\d])',c0)
    if not m:
        if re.search(r'\d{4}',s): ruins.append(s)
        continue
    raw=m.group(1).strip(); code=''.join(TR.get(ch,ch) for ch in raw)
    orig.setdefault(code,set()).add(raw)
    if code not in D: D[code]=dict(img={},link={},tit=[],cal=None); novos[src]=novos.get(src,0)+1
    d=D[code]; p=prio(src)
    strap=bool(re.search(r'ZULU|Strap|Bracelet|strap|РЕМЕНЬ|ремень|Ремень',s))
    if i: d['img'].setdefault((p,strap),i)
    d['link'].setdefault(p,u); d['tit'].append(s)
    k=CAL.search(s)
    if k and not d['cal']: d['cal']=k.group(1)
x=P['https://www.vostok-watches24.com/catalog/e-amphibia/']
for c,co in re.findall(r'(24\d\d(?:\.\d+)?) ?/ ?(\d{6})',x):
    if co in D and not D[co]['cal']: D[co]['cal']=c
print('ruins',set(ruins)); print('colisões Б/В',{k:v for k,v in orig.items() if len({('Б' in z,'В' in z) for z in v if re.search('[БВ]',z)})>1})
rows=[];
for code,d in D.items():
    T=' ; '.join(d['tit']); cc=code[:2]
    fam=FAM.get(cc) or ('Komandirskie' if cc in KOM else 'Amphibia Classic')
    if code in('710AT2','710AE2'): fam='Amphibia Classic'
    extra=[]
    for a,b in SP:
        if a in T and b not in extra:
            if a=='Navy' and 'Naval' in T: continue
            if a=='Нептун' and cc!='14': continue
            extra.append(b)
    for a,b in ZOD.items():
        if f'({a})' in T.upper(): extra.append('Zodíaco: '+b)
    nome=fam
    if code in('55828B','55829B','55830B'): nome='Retro 1943 bronze – série de aniversário, edição limitada de 450 peças'; extra=[]
    if extra: nome+=' '+extra[0] if extra[0] in('Scuba Dude','Zissou','GMT','Luna Dude 2.0') else ' – '+' – '.join(extra)
    e=[]
    cal=d['cal']
    if cal: e.append('Calibre '+cal+(', corda manual' if cal[:4] in('2403','2409','2414') else ', automático'))
    elif 'Mechanical' in T: e.append('Corda manual')
    elif 'Auto-Self' in T: e.append('Automático')
    if re.search('lume',T,re.I): e.append('Mostrador e ponteiros luminosos')
    if 'Super-Lum' in T: e.append('Super-Luminova')
    if 'Mineral' in T: e.append('Vidro mineral')
    if 'Sapphire' in T: e.append('Bronze, vidro de safira')
    if 'Transparent' in T: e.append('Fundo transparente')
    if 'Снято' in T: e.append('Descontinuado')
    if d['img']: img=d['img'][min(d['img'])]
    else: img=d['link'][min(d['link'])]; e.append('Link da ficha do produto (sem foto na fonte)')
    rows.append((nome,code,img,'. '.join(e)+('.' if e else '')))
n1=len(rows); print('com código das lojas',n1,'sem foto',sum('sem foto' in r[3] for r in rows))
have=set(D)
# --- soviéticos: mroatman
M='https://mroatman.wixsite.com/watches-of-the-ussr/stainless-steel'; x=P[M]
nm={'350194':'Amphibia Swing Lugs','350193':'Amphibia Swing Lugs','9370204':'Amphibia Neptune soviético','9370059':'Amphibia Scuba Dude soviético','1190820':'Amphibia tonneau','1190728':'Amphibia tonneau','1190046':'Amphibia tonneau','470304':'Amphibia antimagnético mostrador cobre','320228':'Amphibia Banana','320199':'Amphibia Sniper','020677S':'Amphibia SE','710696':'Amphibia Old Ministry'}
def add(src,nome,code,img,e):
    if code and code in have: return
    if any(r[0]==nome and r[1]==code for r in rows): return
    if code: have.add(code)
    rows.append((nome,code,img,e)); novos[src]=novos.get(src,0)+1
for t,img,cal,mod,ano in re.findall(r'!\[([^\]]*)\]\((https://static\.wixstatic\.com/media/[^/\s]+)[^)]*\)\s*\n+[^\n]*\n+Caliber: ([^\n]*?) Model: (\S+) Year: (.+?)(?: Water| Notes|\n)',x):
    if 'ostok' not in t and mod!='1190046': continue
    e=f'Soviético, {ano.replace("early 1970s","início dos anos 1970").replace("1980s","anos 1980").replace("1960s","anos 1960")}. Calibre {cal.replace("jewels","rubis")}.'
    if re.search('x',mod,re.I): continue
    if 'НВЧ' in mod or 'NVC' in mod.upper(): add(M,'Amphibia 300 m','NVCh-30',img,e+' Resistente a 300 m, feito para a Marinha.'); continue
    if mod=='020677S': e='Calibre 2416B (31 rubis). 2016. 200 m.'
    add(M,nm.get(mod,'Amphibia antimagnético'),mod,img,e)
add(M,'Amphibia 300 m','NVCh-30','https://static.wixstatic.com/media/594bb0_d82b3f6f34764c2b8a94ad7201f5d76a~mv2_d_1283_1360_s_2.jpg','Soviético, 1969. Calibre 2209. Resistente a 300 m, feito para a Marinha.')
i=re.search(r'!\[Wostok[^\]]*\]\((https://static[^/]+/media/[^/]+)',x)
add(M,'Wostok de exportação 2209','',i.group(1),'Soviético, anos 1960. Calibre 2209 (18 rubis). Fábrica de Chistopol.')
print('mroatman',len(rows)-n1); n2=len(rows)
# --- sovietaly (página única, sem fotos por relógio)
S='https://sovietaly.it/en/vostok-%D0%B2%D0%BE%D1%81%D1%82%D0%BE%D0%BA-en/'
NOTA=' Visto na coleção Sovietaly (link da página, sem foto individual).'
CO=[('Amphibia','153048',None)]
L='''Vostok 2209|153048|2209|anos 1960
Vostok 2605|361380|2605|anos 1970
Precision KGB||2809|1968
Murmansk 75 anos||2403|1991
Metelitsa (equipe polar feminina)||2409|anos 1980
Buran Aviação Polar||2409|anos 1980
Buran Sputnik||2409|anos 1980
Polar||2409|anos 1980
Gorbachev 1989||2409|1989
Gagarin 30 anos do primeiro voo espacial||2403|1991
KGB 2403||2403|anos 1980
Motorist (caixa plástica assimétrica)||2409|anos 1980
Ansaldo Genova||2409|anos 1980
Kadett Blue Marine|461342|2409|anos 1980
Kadett KGB||2409|anos 1980
Kadett Liebknecht||2409|1991
Kadett Carnations (1945-1995)||2409|1995
Kadett Russia||2409|anos 1990
Generalskie Cosmonaut||2414|anos 1980
Generalskie Vostok 1||2416B|anos 1980
Generalskie KGB||2416B|anos 1980
Generalskie Rising Sun||2416B|anos 1990
Generalskie Paraquedista||2416B|anos 1980
Generalskie Forças Espaciais Russas||2416B|anos 1990
Komandirskie Chistopol||2214|anos 1960
Komandirskie Ratnik|6E4-1|2416B (31 rubis)|2015
Komandirskie Ratnik|6E4-2|2416B (31 rubis)|2019
Amphibia SE Vostok 1|710AN1|2416B|2021
Amphibia Ministério da Agricultura da Rússia|710AH1-22|2416B|2021
Amphibia Espiga de milho||2409|anos 1990
Amphibia 35 anos do espaço||2409|1992
Amphibia Radio Room soviético|470444|2409|anos 1980
Amphibia Titan|627984|2416B|1993
Amphibia Cosmopolis||2409|1990-91
Amphibia Albatross||2409|anos 1980
Amphibia Paraquedista (VDV)||2414|anos 1990
Amphibia tonneau|1190100|2209|anos 1980
Amphibia Força Espacial Russa||2416B|anos 1990
Amphibia Bandeira russa|020717|2409|anos 1990
Amphibia Red Star||2409|anos 1980
Amphibia Gagarin "red 12"||2409|anos 1990
Amphibia Gagarin 1961-1991||2409|1991
Amphibia Veleiro|020683|2409|anos 1990
Amphibia porta-aviões Admiral Kuznetsov||2416B|anos 1990
Amphibia LADA||2409|anos 1980
Amphibia KGB||2416B|anos 1990
Amphibia Valentina Tereshkova||2409|anos 1990
Amphibia SE Bronze 1967|196500|2415|2017
Amphibia SE Rising Banana|SE 67B48RE|2415.01|2020
Amphibia SE Scylla||2416B|2015
Amphibia SE|420B34|2415|2019
Komandirskie SE 60 anos do Centro Espacial Titov|350X14-22|2416B|2017
Komandirskie 300 anos da Marinha Russa||2414|1996
Komandirskie anos 1980/90|341200|2414|anos 1980/1990
Komandirskie anos 1980/90|341226|2414|anos 1980/1990
Komandirskie anos 1980|341357|2414|anos 1980
Komandirskie anos 1990|341180|2414|anos 1990
Komandirskie Paraquedista|341307|2414|anos 1980/1990
Komandirskie Tanque / Submarino|341248|2414|anos 1980
Komandirskie Aurora|341290|2414|1987
Komandirskie Rising Star|341270|2414|anos 1980
Komandirskie Submarino mostrador em relevo|341334|2414|anos 1980
Komandirskie Grande Guerra Patriótica|341432|2414|anos 1980
Komandirskie Emblema da Força Aérea Soviética|341402|2414|anos 1980
Komandirskie Emblema da Marinha Soviética|341401|2414|anos 1980
Komandirskie Forças Espaciais Russas|431958|2414|anos 2010
Komandirskie 2234|1391045|2234 (18 rubis)|anos 1980
Komandirskie Sistema de alerta||2414|anos 1990
Komandirskie porta-aviões Admiral Kuznetsov||2414|anos 1990
Komandirskie Cosmódromo de Plesetsk||2414|anos 2000
Komandirskie MiG-29||2414|anos 1990
Komandirskie Treptower Park||2414|anos 2000
Komandirskie Apollo-Soyuz||2414|anos 1990
Komandirskie Ponte da Amizade Afeganistão-Uzbequistão||2414|1992
Komandirskie Tropas de Mísseis||2414|anos 1980
Komandirskie Centro de Voo Chkalov||2414|anos 2000
Komandirskie Kamov Ka-52||2414|anos 2000
Komandirskie Kamov Ka-50||2414|anos 1990
Komandirskie S-300 PM||2414|anos 2000
Komandirskie Armejskie||2414|anos 1990
Komandirskie Ferrovia Gorkovsky||2414|anos 1990
Komandirskie Pedro I||2414|anos 1990
Komandirskie Hospital Central de Aviação||2414|anos 1990
Komandirskie Centro de Aviação de Lipetsk||2414|anos 1990
Komandirskie Il-62||2414|anos 1990
Komandirskie 16º Exército Aéreo||2414|anos 1990
Komandirskie Mina Heróis do Espaço||2414|1999
Komandirskie BM-30 Smerch||2414|anos 2000
Komandirskie Escola de Engenharia de Aviação de Tambov||2414|anos 1990
Komandirskie Ministério da Defesa da Rússia||2414|anos 1990
Komandirskie 1º Regimento de Guardas de Fuzileiros Motorizados||2414|1998
Komandirskie A Mãe-Pátria Chama||2414|1995
Komandirskie Tupolev Tu-160||2414|anos 1990
Komandirskie Tupolev Tu-95||2414|anos 1990
Komandirskie Khopyor-Invest||2414|anos 1990
Komandirskie Rota Marítima do Norte||2414|anos 1990
Komandirskie História dos tanques||2414|anos 1990
Komandirskie Mendeleevsk||2414|anos 1990
Komandirskie Chuvashia||2414|anos 1990
Komandirskie Operation Desert Shield soviético||2414|anos 1980
Komandirskie Aeródromo de Spassk-Dalny||2414|anos 1990
Komandirskie Boris Gromov||2414|anos 1990
Komandirskie Sukhoi Su-47||2414|anos 1990
Komandirskie Sukhoi Su-30||2414|anos 1990
Komandirskie Sukhoi Su-27||2414|anos 1990
Komandirskie Túmulo do Soldado Desconhecido||2414|anos 1990
Komandirskie Kapustin Yar||2414|2001
Komandirskie 18ª Divisão de submarinos||2414|anos 1990
Komandirskie cruzador classe Kirov||2414|anos 1990
Komandirskie 70 anos das Forças Aerotransportadas||2414|anos 2000
Komandirskie Comandante da VDV||2414|anos 1990
Komandirskie 50 anos da Escola de Pilotos de Teste||2414|anos 1990
Komandirskie Região de Novosibirsk||2414|anos 1990
Komandirskie 200 anos do Departamento Florestal||2414|anos 1990
Komandirskie Medbioextrem||2414|anos 1990
Komandirskie MATI||2414|anos 1990
Komandirskie BMP-2||2414|anos 1990
Komandirskie Aquarius||2414|anos 1990
Komandirskie Direção Geral de Comunicações||2414|anos 1990
Komandirskie 50 anos da Unidade 3272||2414|1997
Komandirskie B-2||2414|anos 1990
Komandirskie submarino classe Oscar||2414|anos 1990
Komandirskie Gagarin – 40 anos da NPO Energomash||2414|2001
Komandirskie EMERCOM 10 anos||2414|anos 1990
Komandirskie Tropas de Proteção Nuclear, Biológica e Química||2414|anos 1990
Komandirskie Mi-28N||2414|anos 1990
Komandirskie Moscou 850 anos||2414|1997
Komandirskie ZIL-131||2414|anos 1990
Komandirskie Zhukov||2414|anos 1990
Komandirskie MVD 200 anos||2414|2002
Komandirskie Usina Nuclear de Kursk||2414|anos 1990/2000
Komandirskie 45 anos da Unidade Militar 3375||2414|1991'''
for l in L.split('\n'):
    n,c,cal,a=l.split('|'); add(S,n,c,S,f'Calibre {cal}. {a[0].upper()+a[1:]}.'+NOTA)
print('sovietaly',len(rows)-n2); n3=len(rows)
I='https://sovietinparis.com/en/product-category/montres-horloges/montres/vostok/'; B='https://sovietinparis.com/en/shop/'
for n,u,a in [('Komandirskie Desert Shield Desert Storm','montre-vostok-komandirskie-desert-shield-desert-storm-n008536/',''),
('Buran Globo terrestre','montre-vostok-buran-globe-terrestre-cadran-noir-urss/','Mostrador preto'),
('Komandirskie KGB automático mostrador verde','montre-vostok-komandirskie-kgb-2416b-cadran-vert-automatique/','Calibre 2416B, automático'),
('Komandirskie KGB automático azul','vostok-komandirskie-kgb-automatique-bleue-nuit-74/','Automático'),
('Vostok 2403 pequenos segundos','montre-vostok-calibre-2403-cadran-vert-petite-seconde-n798422/','Calibre 2403. Mostrador verde'),
('Komandirskie Vitória 1945','montre-vostok-komandirskie-victoire-1945-etui-et-notice-nos-n043443/',''),
('Komandirskie porta-aviões mostrador branco','montre-vostok-komandirskie-porte-avions-cadran-blanc-nos-set-complet/',''),
('Amphibia America','montre-vostok-amphibia-america-cadran-vert-drapeau-us-n122/','Mostrador verde com a bandeira dos EUA'),
('Buran Urso polar e pinguim','montre-vostok-buran-ours-polaire-et-manchot-nos-avec-boite/',''),
('Amphibia KGB Operational – edição limitada','montre-vostok-amphibia-kgb-operational-edition-limitee-nos-n98-1999/',''),
('Vostok 2209 mostrador preto','montre-vostok-2209-cadran-noir-18-rubis/','Calibre 2209, 18 rubis'),
('Komandirskie Zakaz MO mostrador preto','montre-vostok-komandirskie-zakaz-mo-cadran-noir-n006725/',''),
('Komandirskie Estrela Vermelha mostrador branco Zakaz MO','montre-vostok-komandirskie-cadran-blanc-etoile-rouge/',''),
('70 anos da Revolução de Outubro (Aurora)','montre-vostok-70-ans-revolution-octobre-aurora-1987/','1987'),
('Komandirskie Peace March 1991','montre-vostok-komandirskie-peace-march-1991-191111/','1991'),
('Generalskie KGB automático 41 mm','montre-vostok-generalskie-kgb-automatique-41mm-n0087/','Automático'),
('Amphibia Spider Dial','montre-vostok-amphibia-cadran-spider-dial-bezel-bakelite-n493043/','Aro de baquelite'),
('Amphibia Vitória 1945','vostok-amphibia-victoire-1945-lunette-bakelite/','Aro de baquelite'),
('Amphibia Emblema da Força Aérea da URSS','vostok-amphibia-041445-insigne-armee-air-urss/','')]:
    assert B+u in P[I],u
    add(I,n,'',B+u,(a+'. ' if a else '')+'Link da ficha da loja Soviet in Paris (sem foto na leitura).')
print('sip',len(rows)-n3,'TOTAL',len(rows))
from collections import Counter
k=Counter((a+' - '+b if b else a) for a,b,_,_ in rows); print('rep',[x for x,v in k.items() if v>1])
open('/home/claude/trabalho/dados_Vostok.txt','w').write(''.join('|'.join(z.replace('|','/') for z in r)+'\n' for r in rows))
fontes=[dict(url=u,passada=passada(u),novos=novos.get(u,0)) for u in P if u not in('https://www.vostok-watches24.com/catalog/',)]
fontes.sort(key=lambda f:f['passada'])
json.dump(dict(marca='Vostok',usa_codigos=True,logo='https://online.vostokinc.ru/image/myImage/logo.svg',site_bloqueado='Site bloqueado – vostok-inc.com (robots, em 14/11/2026); revisitar com navegador',vermelho=True,grande=True,complemento=False,fontes=fontes,
observacoes='Passada única em 01/01/2027: K preenchido com o logo da loja oficial online da fábrica (online.vostokinc.ru). Catálogo enorme (só o vostok-amfibia.ru lista 765 relógios atuais e 582 descontinuados): gravada a primeira parte; falta completar. A loja oficial online da fábrica é online.vostokinc.ru.'),open('/home/claude/trabalho/marca_Vostok.json','w'),ensure_ascii=False,indent=1)
for p in(1,2): print(p,len([f for f in fontes if f['passada']==p]),sum(f['novos'] for f in fontes if f['passada']==p))
