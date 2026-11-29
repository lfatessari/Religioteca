import re,collections
COLL={'epoqu':'Époque','bienne':'Bienne','iconic':'Iconic','leman':'Léman','montreux':'Montreux','heritage':'Heritage','madame':'Madame','garcon':'Garçon','charme':'Charme','retro':'Retrò','precieux':'Précieux','aurorae':'Aurorae','avenue':'Avenue','iconic-lady':'Iconic Lady','mademoiselle':'Mademoiselle','epoque':'Époque'}
def norm(r): return re.sub(r'[^0-9A-Z]','',r.upper())
items=collections.OrderedDict()
# parcial (gioiapura etc.)
par=[l.rstrip('\n').split('|') for l in open('parcial_Lucien Rochat_relogios.txt',encoding='utf-8') if l.strip()]
rename={'R0453114505':'Madame','R0453114506':'Madame','R0453115509':'Charme','R0453105509':'Reims','R0453105506':'Reims','R0453105507':'Reims','R0453105503':'Reims','R0453105504':'Reims','R0451110505':'Lunel','R0453110505':'Lunel','R0453110502':'Lunel','R0453110501':'Lunel','R0453110506':'Lunel','R0451110501':'Lunel','R0451110504':'Lunel','R0453122508':'Avenue','R0451115502':'Charme','R0453115001':'Montreux','R0453122504':'Avenue','R0423124002':'Bienne','R0423114002':'Léman','R0423114004':'Léman'}
for n,c,i,e in par:
    k=norm(c) if c else 'N:'+n
    if c in rename: n=rename[c]
    items[k]=dict(n=n,c=c,i=i,e=e)
# official
off={}
for l in open('oficial.txt'):
    s,r,p,pr=l.split(); off[r]=(s,p,pr)
gag={}
for l in open('gagliano.txt',encoding='utf-8'):
    r,s,img,f=l.rstrip('\n').split('|'); gag[r]=('https://www.gaglianogioielli.com/public/catalogo-min/'+img,f)
chi={}
for l in open('chiara.txt',encoding='utf-8'):
    r,nm,slug,f=l.rstrip('\n').split('|'); chi[r]=(nm,'https://www.chiaragioielleria.com/vendita/orologi/lucien-rochat/'+slug+'/',f)
special_img={'R0421116007':'https://cdn.lucienrochat.it/i/huge/482/orologio-lucien-rochat-iconic-r0421116007.jpg',
 'R0423116005':'https://www.chiaragioielleria.com/wp-content/uploads/Orologio-Uomo-Automatico-Verde-Lucien-Rochat-R0423116005-500x500.webp.pagespeed.ce.QDGicUcl6m.webp'}
special_e={'R0421116007':'Masculino automático (NH70A), aço polido, 42 mm, 12,3 mm, mostrador esqueletizado prateado com detalhes rosé, safira, 3 ATM, couro preto com padrão de crocodilo e fecho desdobrável. Coleção Iconic 2023/2024.'}
def add_off(r):
    s,p,pr=off[r]
    url=f'https://www.lucienrochat.it/orologio-lucien-rochat-{s}-{r.lower()}-P{p}.htm'
    preco=f'Preço oficial € {pr} (lucienrochat.it, 2026).'
    k=norm(r)
    if k in items:
        it=items[k]; it['n']=COLL[s]
        if 'link da página' in it['e'] and r in gag:
            it['i']=gag[r][0]; it['e']=it['e'].replace(' Visto só na página do produto (link da página).','')
        if r in special_img: it['i']=special_img[r]
        it['e']=(it['e']+' '+preco).strip(); return
    if r in special_img: img=special_img[r]; e=special_e.get(r,'')
    elif r in gag: img,e=gag[r]; e+='.'
    else: img=url; e='Visto só no catálogo oficial (link da página do produto).'
    items[k]=dict(n=COLL[s],c=r,i=img,e=(e+' '+preco).strip())
for r in off: add_off(r)
for r,(img,f) in gag.items():
    k=norm(r)
    if k not in items: items[k]=dict(n=COLL[[s for rr,s,*_ in [l.split('|') for l in open('gagliano.txt',encoding='utf-8')] if rr==r][0]],c=r,i=img,e=f+'. Loja Gagliano Gioielli.')
for r,(nm,url,f) in chi.items():
    k=norm(r)
    if k not in items: items[k]=dict(n=nm,c=r,i=url,e=f+'. Visto só na loja Chiara Gioielleria, esgotado (link da página).')
extra=[('Montreux','R0453115003','https://www.ebay.de/itm/357923629290','Masculino, aço dourado, mostrador branco. Visto só no título do anúncio do eBay (link da página).'),
('Charme','R0453115508','https://www.ebay.de/itm/356750782749','Feminino bicolor com mostrador de madrepérola. Visto só no título do anúncio do eBay (link da página).'),
('Léman','R0451114001','https://www.ebay.de/itm/287119225852','Masculino de quartzo com data, couro marrom, detalhes rosé. Visto só no título do anúncio do eBay (link da página).'),
('Krab Chrono','R0471603007','https://www.ebay.de/itm/254556411034','Cronógrafo masculino. Visto só no título do anúncio do eBay (link da página).'),
('Krab Automatic Chrono','0423521022','https://www.ebay.com/itm/303179148098','Cronógrafo automático com data, Swiss Made. Visto só no título do anúncio do eBay (link da página).'),
('Automatic','21.152.034','https://www.ebay.de/itm/157466969999','Masculino automático, aço. Modelo antigo. Visto só no título do anúncio do eBay (link da página).')]
for n,c,i,e in extra:
    k=norm(c)
    if k not in items: items[k]=dict(n=n,c=c,i=i,e=e)
# fix chiara price lines dup check names
out=open('dados_Lucien Rochat.txt','w',encoding='utf-8')
names=collections.Counter()
for k,it in items.items():
    for f in ('n','c','i','e'): assert '|' not in it[f]
    out.write(f"{it['n']}|{it['c']}|{it['i']}|{it['e']}\n"); names[(it['n'],it['c'])]+=1
out.close()
print(len(items), [x for x,v in names.items() if v>1])
