import glob,re
P={'':'https://cdn.shopify.com/s/files/1/0573/1198/5747/files/','C:':'https://cdn.shopify.com/s/files/1/0608/0505/4564/files/','U:':'https://cdn.shopify.com/s/files/1/0663/2842/8761/files/','W:':'https://cdn.shopify.com/s/files/1/0712/8570/2900/files/','E:':'https://cdn.shopify.com/s/files/1/0570/9771/5766/files/','I:':'https://cdn.shopify.com/s/files/1/0787/5375/9521/','N:':'https://cdn.shopify.com/s/files/1/0951/3720/2517/files/'}
seen={};order=[];stats=[]
for f in sorted(glob.glob('/home/claude/trabalho/raw/r*.txt')):
    n=0
    for l in open(f):
        l=l.strip()
        if not l or l.count('|')<2: continue
        c,t,i=l.split('|',2)
        if i.startswith('http'): url=i
        else:
            m=re.match(r'^([A-Z]:)',i); pre=m.group(1) if m else ''
            url=P[pre]+i[len(pre):] if i else ''
        k=re.sub(r'[^A-Z0-9]','',c.upper()) or t
        if k in seen:
            if not seen[k][2] and url: seen[k][2]=url
            continue
        seen[k]=[c,t,url];order.append(k);n+=1
    stats.append((f.split('/')[-1],n))
print(stats,len(order))
with open('/home/claude/trabalho/parcial_Timex_relogios.txt','w') as o:
    for k in order:
        c,t,u=seen[k]; o.write(f'{t}|{c}|{u}|\n')
