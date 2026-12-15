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
            if (not o[2] or '/products/' in o[2] and '/media/' not in o[2] and 'lineup' in o[2]) and i and 'lineup' not in i: o[2]=i
            if len(c)>len(o[3]) and 'Visto só' not in c: o[3]=c
with open('dados_Seiko.txt','w') as o:
    for k in order:
        n,r,i,c=d[k]
        o.write(f'{n}|{r}|{i}|{c}\n')
print(len(order),'sem imagem:',sum(1 for k in order if not d[k][2]))
