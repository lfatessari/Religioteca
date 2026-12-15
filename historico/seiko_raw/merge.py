import glob,re
d={}
order=[]
for f in sorted(glob.glob('raw*.txt')):
    for l in open(f):
        l=l.rstrip('\n')
        if not l.strip(): continue
        r,n,i,c=l.split('|')
        k=re.sub(r'[^A-Z0-9]','',r.upper())
        if k not in d: d[k]=[n,r,i,c]; order.append(k)
        else:
            o=d[k]
            def img(u): return bool(re.search(r'\.(jpg|jpeg|png|webp)', u, re.I)) or 'watchcharts' in u or '_next/image' in u
            if i and img(i) and (not o[2] or not img(o[2])): o[2]=i
            elif i and not o[2]: o[2]=i
            if len(c)>len(o[3]) and 'Visto só' not in c: o[3]=c
with open('dados_Seiko.txt','w') as o:
    for k in order:
        n,r,i,c=d[k]
        o.write(f'{n}|{r}|{i}|{c}\n')
print(len(order),'sem imagem:',sum(1 for k in order if not d[k][2]))
