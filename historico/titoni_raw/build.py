import json,re,collections
def n(r): return re.sub(r'[^A-Z0-9]','',r.upper()).replace('O','0')
def usd(p): 
    v=p.strip('$').split('.')[0]; return 'US$ '+v.replace(',','.')
L=json.load(open('raw/int.json'));pr=json.load(open('raw/us_prices.json'))
items=collections.OrderedDict()
for o in L:
    k=n(o['ref'])
    if k in items: continue
    g='feminino' if '/ladies-watches/' in o['url'] else 'masculino'
    e=f"Relógio {g}, caixa de {o['size'].replace('.',',')}."
    if o['ref'] in pr: e+=f" Preço no site oficial dos EUA: {usd(pr[o['ref']])} (dez/2026)."
    items[k]=dict(nome=o['col'],ref=o['ref'],img=o['img'],e=e,src='OFF',p=1)
passada=1
def ispage(u): return not re.search(r'\.(jpe?g|png|webp)(\?|$)|/images/g/|img\.watchcrunch|cache-gd2',u,re.I)
for l in open('extras.txt'):
    if l.startswith('# PASSADA 2'): passada=2
    if l.startswith('# PASSADA 3'): passada=3
    if l.startswith('#') or not l.strip(): continue
    nome,ref,img,tail=l.rstrip('\n').split('|',3)
    tag,_,e=tail.partition(':')
    k=n(ref) if ref else 'X'+nome
    if k in items:
        it=items[k]
        if it['src']!='OFF' and ispage(it['img']) and not ispage(img): it['img']=img
        if it['src']!='OFF' and e and len(e)>len(it['e']): it['e']=e
        continue
    if e and re.search(r'^CHF|^US\$',e): e='Preço: '+e+' (loja).'
    items[k]=dict(nome=nome,ref=ref,img=img,e=e,src=tag,p=passada)
out=[]
for k,it in items.items():
    out.append(f"{it['nome']}|{it['ref']}|{it['img']}|{it['e']}")
open('dados_Titoni.txt','w').write('\n'.join(out)+'\n')
c=collections.Counter((it['p'],it['src']) for it in items.values())
print(len(items),sorted(c.items()))
json.dump({k:[v['p'],v['src']] for k,v in items.items()},open('origem.json','w'))
