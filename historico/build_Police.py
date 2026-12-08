import re,json
exec(open('base.py').read())
def norm(r): return re.sub(r'[^A-Z0-9]','',r.upper().replace('PL.','').replace('POPEWJH','PEWJH')).lstrip('PL') if r else ''
urls={}
for f in ('urls_mit.txt','lyst.txt'):
    for l in open(f):
        if l.strip(): r,u=l.split(); urls[norm(r)]=u
for l in open('urls_wa.txt'):
    u=l.strip()
    if u:
        m=re.findall(r'(pew[a-z]{2}\d{5}[0-9x]{2}(?:-set)?|peiun\d{5}x\d)',u)
        if m: urls.setdefault(norm(m[-1]),u)
EXTRA_URL['PL.14378JSU/13P']='https://www.mastersintime.com/historical-pl-14378jsu-13p.htm'
for k,v in EXTRA_URL.items():
    if v: urls.setdefault(norm(k) if k!='Batman v Superman' else 'BVS',v)
LISTING={'mastersintime':'https://www.mastersintime.com/police/','watchard':'https://watchard.com/police-watches','lyst':'https://www.lyst.co.uk/shop/mens-police-watches/','uhrcenter':'https://www.uhrcenter.de/en/watches/police/','namshi':'https://www.namshi.com/uae-en/men-accessories-watches/police/','firstclass':'https://firstclasswatches.co.uk/police-watches-c-224','busca':'https://www.uhrcenter.de/en/product/police-herrenuhr-huntley-dualzeit-pewja0022001/'}
out={};order=[]
for blk,p in ((R,1),(R2,2),(R3,3)):
    for l in [x for x in blk.strip().split('\n') if x.strip()]:
        ref,nome,img,sp,orig=l.split('|')
        if nome in('__DUP__','__PULSEIRA__'): continue
        k=norm(ref) or nome
        if k in out:
            o=out[k]
            if not o['img'] and img: o['img']=img
            if not o['sp'] and sp: o['sp']=sp
            continue
        out[k]=dict(ref=ref,nome=nome,img=img,sp=sp,orig=orig,p=p);order.append(k)
lines=[];semfoto=0;nfoto=0;porp={1:0,2:0,3:0}
for k in order:
    o=out[k];r=o['ref']
    img=IMG_FIX.get(r) or o['img']; sp=SPEC_FIX.get(r) or o['sp']; nome=NAME_FIX.get(r,o['nome'])
    if nome.startswith('Chronograph Multifunction'): nome='Rebel'
    if not img:
        u=urls.get(k) or (urls.get('BVS') if 'Batman v Superman' in nome else None)
        txt='Sem foto avulsa na fonte: link da página do produto'
        if not u:
            u=LISTING.get(o['orig']); txt='Visto só na lista de produtos da loja, sem foto avulsa: link da lista'
        assert u,(r,nome,o['orig'])
        img=u; semfoto+=1
        sp=(sp+'. ' if sp else '')+txt
    else: nfoto+=1
    sp=sp.strip()
    if sp and not sp.endswith('.') and not sp.endswith('produto'): pass
    code=r.replace('PL.','PL.') 
    if code.startswith('PEW') or code.startswith('PEI'): code=code
    lines.append(f"{nome}|{code}|{img}|{sp[0].upper()+sp[1:] if sp else ''}")
    porp[o['p']]+=1
assert all('|' not in x for l in lines for x in [l.split('|',3)[3]])
open('dados_Police.txt','w').write('\n'.join(lines)+'\n')
print(len(lines),'com foto',nfoto,'link página',semfoto,porp)
