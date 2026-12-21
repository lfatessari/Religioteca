import re,sys
def norm(c): return re.sub(r'[^A-Z0-9]','',c.upper()).replace('O','0')
have=set()
for l in open('../dados_Titan.txt'): have.add(norm(l.split('|')[1]))
out=[];seen=set()
for u in open(sys.argv[1]):
    u=u.strip()
    if not u: continue
    s=u.rsplit('/',1)[1].replace('.html','')
    code=s.rsplit('-',1)[-1].upper()
    c2=re.sub(r'_P$','',code)
    if norm(c2) in have or norm(c2) in seen: continue
    seen.add(norm(c2))
    name=re.sub(r'-'+re.escape(code.lower())+r'$','',s).replace('---',' – ').replace('-',' ').strip()
    name=re.sub(r'^titan ','',name); name=name[:1].upper()+name[1:]
    out.append('\t'.join([c2,name,u,'','','Página oculta do site oficial vista em resultado de busca (§2c); a coluna C traz o link da página.']))
open(sys.argv[2],'w').write('\n'.join(out)+('\n' if out else ''));print(len(out));[print(o.split('\t')[0],o.split('\t')[1][:70]) for o in out]
