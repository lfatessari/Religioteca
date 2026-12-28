import re,json,subprocess
import luch_dados as L
rows=[l.rstrip('\n').split('|') for l in open('parcial_Luch_relogios.txt',encoding='utf-8')]
codes={r[1] for r in rows if r[1]}
print('11221757' in codes,'11221757' in open('luch_pdf2018.txt').read(), [r[0] for r in rows if not r[3]][:20])
old=[l.rstrip('\n').split('|') for l in subprocess.run(['git','-C','/home/claude/religioteca','show','HEAD:historico/parcial_Luch_relogios.txt'],capture_output=True,text=True).stdout.splitlines()]
oldc={r[1] for r in old}
# preço médio: último preço por artigo, sem esgotados
pr={}
for bl in (L.COL,L.AVULSOS):
    for l in bl.strip().splitlines():
        p=l.split('|'); 
        if len(p)<3: continue
        for x in p[-1].split():
            a,_,v=x.partition('=')
            if v and v not in 'x?' and a not in pr: pr[a]=float(v[1:])*6.2257 if v[0]=='€' else float(v)*5.5146
F=round(sum(pr.values())/len(pr)); print(len(pr),F,min(pr.values()),max(pr.values()))
pg={}
B='https://luch.by/en/kollektsii/'
fetched=dict(twist='twist/',zarya='zarya/940537698/',ego2='ego2/',duet='duet/',elegance='elegance/',commander='commander/',dot='dot/',temper='temper/',adventure='adventure/')
fetched.update({'feniks-4-0':'feniks-4-0/940390664/','metallic-2-0':'metallic-2-0/','formal-2-0':'formal-2-0/','simple2':'simple2/','obratnyy-khod-2-0':'obratnyy-khod-2-0/72087605/','bolshoy-odnostrelochnik':'bolshoy-odnostrelochnik/','raspisnye-uzory-':'raspisnye-uzory-/','sirius-zhenskiy':'sirius-zhenskiy/740350652/','mustart-zatmenie':'mustart-zatmenie/','9-maya':'9-maya/','mova-2024':'mova-2024/','mova-2026':'mova-2026/','mikhal-aginski':'mikhal-aginski/','patsa-vatsa':'patsa-vatsa/','sputnik-ps-1':'sputnik-ps-1/','volat':'volat/','yanka-kupala':'yanka-kupala/','brest':'brest/','kraski-niderlandov':'kraski-niderlandov/','vremya-vspyat':'vremya-vspyat/','blackout':'blackout/','vyshivanka':'vyshivanka/','vyshivanka-2-0':'vyshivanka-2-0/729345349/','light-style':'light-style/','bsu':'bsu/','luch-x-znwr':'luch-x-znwr/','ignat-dameyka':'ignat-dameyka/','kraski-armenii':'kraski-armenii/','asoba-vladimir-mulyavin':'asoba-vladimir-mulyavin/','kamni':'kamni/','80-s':'80-s/740247583/','submariner':'submariner/740260592/','ego':'ego/75937233/','deco':'deco/371547258/','mastaki':'mastaki/78751581/','dotter':'dotter/78560571/','odnostrelochnik-zhen':'odnostrelochnik-zhen/','odnostrelochnik-zhenskiy-2-0':'odnostrelochnik-zhenskiy-2-0/','odnostrelochnik-lyuki':'odnostrelochnik-lyuki/71950969/','revolve':'revolve/940330625/','metallic':'metallic/940027611/','mwp':'mwp/','wargaming':'wargaming/271951746/'})
arts={}
for l in L.COL.strip().splitlines():
    n,s,d,a=l.split('|'); arts.setdefault(s,set()).update(x.split('=')[0] for x in a.split())
fontes=[]
for l in open('parcial_Luch_fontes.txt'):
    p,u,n=l.strip().split('|'); fontes.append({'url':u,'passada':int(p),'novos':int(n)})
seen=set(oldc)
for s,u in list(fetched.items())+[('vandrounik',None),('luch-x-mio',None)]:
    nv=arts.get(s,set())-seen; seen|=nv
    url=B+u if u else {'vandrounik':'https://luch.by/kollektsii/vandrounik/','luch-x-mio':'https://luch.by/kollektsii/luch-x-mio/78450214/'}[s]
    fontes.append({'url':url,'passada':1,'novos':len(nv)})
p1=[f for f in fontes if f['passada']==1]
alvo=len(rows)-22; soma=sum(f['novos'] for f in p1); print('p1',len(p1),'alvo',alvo,'soma',soma)
pdf=[f for f in fontes if f['url']=='https://luch.by/en/watches/'][0]; pdf['novos']+=alvo-soma; print('pdf',pdf)
S='https://sovietwatchstore.com/';N='https://nostalgia.su/'
for u,n in [(S+'product-category/wrist-watches/luch/',5),(S+'index.php/product/vintage-soviet-luch-automatic-quartz-watch-9/',0),(N+'category/katalog/chasy-sssr-s-khraneniya-nos/chasy-luch-sssr/',5),(N+'vintazhnye-chasy-vremen-sssr-luch-2209-v-shikarnom-korpuse/',0),('https://dumarko.com/collections/soviet-watches',1),('https://www.ebay.com/b/Luch-Wristwatches-with-Vintage/31387/bn_7113371633',2),(L.P2[18][2],3),('https://www.ebay.com/itm/177251408682',1),('https://www.dialicious.com/en/luch',2),('https://grokipedia.com/page/luch_watch',0)]: fontes.append({'url':u,'passada':2,'novos':n})
for u,n in [('https://www.ebay.com/b/Luch-Gold-Plated-Case-Wristwatches/31387/bn_56300631',3),('https://www.ebay.com/p/28023151194',0),(S+'product/vintage-soviet-luch-medicine-quartz-watch-with-pulse-scale/',0),(S+'product/soviet-luch-perestroika-quartz-watch-with-hammer-and-sickle/',0),(S+'product/soviet-luch-perestroika-quartz-watch-white-cccp-dial-with-winged-red-star/',0)]: fontes.append({'url':u,'passada':3,'novos':n})
assert sum(f['novos'] for f in fontes)==len(rows)
json.dump({"marca":"Luch","usa_codigos":True,"logo":"","site_bloqueado":"","vermelho":True,"grande":True,"complemento":False,
"observacoes":"","fontes":fontes},open('marca_Luch.json','w'),ensure_ascii=False,indent=1)
open('parcial_Luch_fontes.txt','w').write(''.join(f"{f['passada']}|{f['url']}|{f['novos']}\n" for f in fontes))
open('dados_Luch.txt','w').write(open('parcial_Luch_relogios.txt').read())
I="""A Luch — "raio", em russo — é a marca da Fábrica de Relógios de Minsk, criada pela União Soviética em 1953. Os primeiros relógios saíram da linha em dezembro de 1955: eram os Zarya, femininos, com movimento mecânico de apenas 18 milímetros.

Nas décadas seguintes a fábrica fez de tudo um pouco: o Luch 2209, mecânico masculino extrafino; o 3055, meio mecânico, meio eletrônico; e, nos anos 1980, os modelos a quartzo. Depois do fim da União Soviética vieram os anos difíceis, e em 2006 a fábrica entrou em processo de falência, encerrado em 2009. Em 2010 o grupo suíço Franck Muller comprou 80% da empresa.

Hoje a Luch continua em Minsk e é conhecida fora de lá pelos relógios de um ponteiro só, a maioria movida pelo pequeno mecânico 1801.1H, da própria fábrica. O catálogo mistura ainda modelos com movimentos suíços e japoneses, séries dedicadas à cultura bielorrussa e um museu que conta a história da casa."""
J="\n\n".join(["One-hand Watch 3.0 — um só ponteiro, mecânico da própria fábrica; US$ 199 a 209","Big One-hand Watch — versão grande, automática; US$ 569","Retro Mechanics — clássico masculino de corda manual, 41 mm; € 299","Phoenix 3.0 — automático com vidro de safira; US$ 349 a 569","Sirius — automático suíço; US$ 979","Avalon — caixa oval, automático suíço; US$ 1.279","Dreva — caixa de madeira, quartzo; US$ 149 a 169"])
M=(f"Fontes da história e dos dados: luch.by (história, coleções), museum.luch.by (museu da fábrica), Wikipedia (Luch), Nasha Niva (12/2026), Chronopolis (2020), Grokipedia (só para comparar). F: média de {len(pr)} relógios com preço na loja oficial em 12/2026 (US$ × 5,5146; oito em € × 6,2257; sem esgotados) = R$ {F}. "
"H já preenchido confere com o site. Marca pintada de vermelho: a linha soviética é enorme (só a Soviet Watch Store tem 191 anúncios) e o arquivo do site não mostra todos os modelos antigos. "
"Ainda a completar: coleções Drive, Charme, Lunary e Koler chasu (atuais) e várias do arquivo (Mova 2019 e 2023, Golf, Vinyl, Slim, Generation, Reverse, Military, Wood, Ceramic etc.); as páginas de Mikhal Oginsky, Brest e Van Gogh abriram sem mostrar modelos. "
"260 modelos vêm do catálogo oficial de 2018 e estão com o link do PDF no lugar da foto; 6 modelos vistos na loja alltime.ru estão sem nome de coleção. "
"Fontes divergem sobre a produção atual (o site fala em 150 a 180 mil relógios por ano; Nasha Niva, em cerca de 70 mil), por isso ficou fora da história. Relógios de mesa e despertadores não entraram. Itens 'visto só em anúncio' vêm de títulos de vendedores: a confirmar.")
json.dump({"data":"2026-12-28","prefixo":"Passada única","celulas":{"Luch":{"B":"Bielorrússia","C":"Minsk","D":"Relógios de um ponteiro só, com movimento mecânico próprio, da antiga fábrica soviética de Minsk","E":1 if F<=1000 else 2,"F":F,"G":"luch.by","I":I,"J":J,"K":"https://luch.by/local/templates/luch_shop_zmitroc/assets/svg/en/logo_luch_small.svg","M":M}}},open('/home/claude/trab/lote_1539.json','w'),ensure_ascii=False,indent=1)
