import sys,re,json,pickle; sys.path.insert(0,'/home/claude/trab'); sys.dont_write_bytecode=True
from montar import *
from checar import m,st,O,ant,url
pg=pickle.load(open('/home/claude/trab/paginas.pkl','rb'))
RUIM=re.compile(r'pricenacdn|supabase|/t\.png|logo|icon|placeholder|no-image',re.I)
def reserva(cod):
    b=re.sub(r'X\d$','',cod) if len(cod)>6 else cod; I=IMG.get(b+'X',[])+IMG.get(cod,[]); L=LINK.get(b+'X',[])+LINK.get(cod,[])
    I=sorted([(d,u) for d,u in I if not RUIM.search(u)],key=lambda x:ORD.index(x[0]) if x[0] in ORD else 99)
    L=sorted([(d,u) for d,u in L if not re.search(r'\.(png|jpe?g|webp)',u)],key=lambda x:ORD.index(x[0]) if x[0] in ORD else 99)
    return (re.sub(r'&width=\d+','',I[0][1]) if I else None, L[0][1] if L else None)
fim=[];fora=[];foto=Counter()
for n,c,u,e in O:
    if re.fullmatch(r'A[A-Z0-9]{3}X\d',c):   # AH7AX3 -> AH7AX3X1
        s,e,ds=linha(c); c2=c+'X1'; n=s or 'Linha internacional'; u=url(c2); fim.append((n,c2,u,e)); foto['corrigido, a testar']+=1; continue
    if st(u)=='ok': fim.append((n,c,u,e)); foto['oficial']+=1; continue
    a,l=reserva(c)
    if a: fim.append((n,c,a,e)); foto['loja']+=1
    else: fora.append((n,c,l or '',e)); foto['fora: '+('só link de loja' if l else 'só catálogo ou resumo')]+=1
# 44 linhas antigas sem foto
import collections
def ph(c):
    for u,t in pg.items():
        if 'albawatches.ph' in u:
            x=re.search(r'https://albawatches\.ph/cdn/shop/files/'+c+r'[^\s)&"]*',t)
            if x: return x.group(0)
r44={}
for c in ant:
    if st(url(c))=='ok': r44[c]=url(c)
    else:
        x=ph(c)
        if x: r44[c]=x
if __name__=='__main__':
    print(foto); print(Counter(x[2].split('/')[2] for x in fim)); print('44 resolvidas',len(r44),{c:u for c,u in r44.items() if 'ph/' in u}); print('restam',[c for c in ant if c not in r44])
    print('nomes repetidos',[k for k,v in Counter((x[0],x[1]) for x in fim).items() if v>1],'códigos',[k for k,v in Counter(x[1] for x in fim).items() if v>1])
    print(fora[:6],[x[1] for x in fora][:40]); print([x for x in fim if x[2].split('/')[2] not in('www.albawatches.com','albawatches.ph','www.thongsia.com.my')][:12])
