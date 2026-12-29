import pickle,re
from collections import defaultdict,Counter
novos,tit,fonte=pickle.load(open('/home/claude/trab/novos.pkl','rb')); pg=pickle.load(open('/home/claude/trab/paginas.pkl','rb'))
COD=re.compile(r'(?<![A-Z0-9])(A[A-Z0-9]{5}X\d?|ARX\d{3}X\d?)(?![A-Z0-9])'); base=lambda c:re.sub(r'X1?$','X',c)
T=defaultdict(list); IMG=defaultdict(list); LINK=defaultdict(list)
for u,t in pg.items():
    d=u.split('/')[2].replace('www.','')
    ser=None
    m=re.search(r'thongsia.*series/(\d+)',u)
    if m: ser={'10':'Signa','11':'Fashion','12':'Prestige','13':'Active','34':'Mechanical'}.get(m.group(1))
    for m in re.finditer(r'!\[([^\]]*)\]\((https?:[^\s)]+)',t):
        alt,src=m.groups()
        cs={base(c) for c in COD.findall(alt.upper())}|{base(c) for c in COD.findall(src.upper().split('/')[-1].replace('_',' ').replace('-',' ').replace('.',' '))}
        if len(cs)==1:
            c=cs.pop()
            if c in novos: IMG[c].append((d,src)); T[c].append((d,alt,ser))
    for m in re.finditer(r'\[((?:[^\[\]]|!\[[^\]]*\]\([^)]*\))*)\]\((https?:[^\s)]+)',t):
        tx=re.sub(r'!\[[^\]]*\]\([^)]*\)','',m.group(1)).strip(); cs={base(c) for c in COD.findall((tx+' '+m.group(2).split('/')[-1].replace('-',' ')).upper())}
        if len(cs)==1:
            c=cs.pop()
            if c in novos: LINK[c].append((d,m.group(2))); T[c].append((d,tx,ser))
    for l in t.split('\n'):
        cs={base(c) for c in COD.findall(l.upper())}
        if len(cs)==1 and len(l)<220 and 'http' not in l:
            c=next(iter(cs))
            if c in novos: T[c].append((d,l.strip(),ser))
pickle.dump((dict(T),dict(IMG),dict(LINK)),open('/home/claude/trab/tit.pkl','wb'))
if __name__=='__main__':
    print('com título',len(T),'com imagem',len(IMG),'com link',len(LINK),'de',len(novos)); print('sem nada',[b for b in novos if b not in T][:20])
    vis=Counter()
    for c in T:
        for d,a,s in T[c]:
            if vis[d]<4 and len(a)>9: vis[d]+=1; print(d,'|',c,'|',a[:130],'|',s)
    print(Counter(IMG[c][0][0] for c in IMG)); 
    v=Counter()
    for c in IMG:
        for d,s in IMG[c]:
            if v[d]<2: v[d]+=1; print(d,s[:150])
