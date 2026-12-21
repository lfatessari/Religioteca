# junta os tsv na ordem de fontes.txt; calcula novos por fonte; escreve dados e parcial
import re,json
def norm(c): return re.sub(r'[^A-Z0-9]','',c.upper()).replace('O','0')
seen={};fontes=[];linhas=[]
for l in open('fontes.txt'):
    if not l.strip(): continue
    p,url,arq=l.strip().split('|')
    novos=0
    if arq!='-':
        for r in open(arq):
            f=r.rstrip('\n').split('\t')
            while len(f)<6: f.append('')
            code,name,purl,img,price,extra=f[:6]
            k=norm(code) if code else norm(name)
            if k in seen: continue
            seen[k]=1; novos+=1; linhas.append((code,name,purl,img,price,extra))
    fontes.append({'url':url,'passada':int(p),'novos':novos})
def nome(n):
    n=re.sub(r'^Titan\s+','',n.strip()); n=n.replace('|','/')
    return n[:1].upper()+n[1:]
with open('../dados_Titan.txt','w') as f:
    nomes=set()
    for code,name,purl,img,price,extra in linhas:
        nm=nome(name)
        e=[]
        if extra: e.append(extra)
        if not img:
            img=purl
            if 'coluna C' not in extra: e.append('Sem foto na fonte; a coluna C traz o link da página do produto.')
        if price and purl.startswith('https://www.titan.co.in'): e.append(f'Preço no site oficial em dez/2026: ₹ {price}.')
        f.write(f"{nm}|{code}|{img}|{' '.join(e)}\n")
json.dump(fontes,open('fontes.json','w'),indent=0)
for x in fontes: print(x['passada'],x['novos'],x['url'][:110])
print('total',len(linhas))
