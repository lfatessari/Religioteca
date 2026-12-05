exec(open('master.py').read().replace("if __name__=='__main__'",'if False'))
E_={}
for f in ['upd1.py','upd2.py']:
    exec(open(f).read())
for k,(i,e) in list(U.items())+list(U2.items()):
    if k in M:
        if i: M[k][2]=i
        E_[k]=e
exec(open('upd3.py').read())
for k,(n,u,i) in NOVOS.items(): M[k]=[n,u,i,True]
for k,i in IMGS.items():
    if i: M[k][2]=i
exec(open('upd4.py').read())
for k,(n,u,i,e) in N4.items(): M[k]=[n,u,i,True]; E_[k]=e
for k,(u,i,e) in FIX.items():
    M[k][1]=u
    if i: M[k][2]=i
    E_[k]=e
