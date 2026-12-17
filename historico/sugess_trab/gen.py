import re
rows=[];order=[]
def norm(s): return re.sub(r'[^A-Z0-9]','',s.upper()).replace('O','0')
def add(name,code,img,page,e):
    rows.append([name.strip(),code.strip(),img.strip(),page.strip(),e.strip()])
for l in open('raw1.txt'):
    if l.strip(): n,c,i,e=l.rstrip('\n').split('|'); add(n,c,i,'',e)
for f in ('src1.txt','src2.txt','src3.txt'):
    for l in open(f):
        if not l.strip(): continue
        p=l.rstrip('\n').split('|'); add(*p)
fotos=[r for r in rows if r[4]=='=FOTO']; rows=[r for r in rows if r[4]!='=FOTO']
excl=lambda c: c.startswith(('S462','S430','S436-2')) or c=='418-2 Ice Panda'
rows=[r for r in rows if not excl(r[1]) and 'Ice Panda' not in r[0]]
out=[];seen={}
for n,c,i,pg,e in rows:
    base=c.split('/')[0].split(' ')[0]
    nm=re.sub(r'\s*\b'+re.escape(base)+r'\b','',n).strip() if base else n
    nm=re.sub(r'\s{2,}',' ',nm).strip(' –-') or n
    k=norm(c)+'|'+norm(nm) if c in('S465','S457','S388','S419-2','S423','S389-2','S426','S395-2','S437','SU1963BN','SU1963S','S429','S442','S2528') else norm(c)
    if k in seen: continue
    if not e.startswith('='):
        e=(f'US$ {e} (site oficial sugessofficial.com)' if e else 'Site oficial sugessofficial.com')
    else: e=e[1:]
    seen[k]=len(out); out.append([nm,c,i,pg,e])
for n,c,i,pg,e in fotos:
    for r in out:
        if norm(r[1])==norm(c) and not r[2]: r[2]=i; break
lines=[]
for nm,c,i,pg,e in out:
    if not i:
        i=pg; e='Foto não disponível na leitura automática da loja (só miniatura); link da página do produto. '+e
    assert i, (nm,c)
    for x in (nm,c,i,e): assert '|' not in x
    lines.append(f'{nm}|{c}|{i}|{e}')
names=[l.split('|')[0]+' - '+l.split('|')[1] for l in lines]
import collections; d=[k for k,v in collections.Counter(names).items() if v>1]
print('dups',d)
open('dados_Sugess.txt','w').write('\n'.join(lines)+'\n')
print(len(lines),'relógios;', sum(1 for l in lines if '/products/' in l.split('|')[2] or '/itm/' in l.split('|')[2] or 'jwlraddicts.com/sugess' in l.split('|')[2]),'com link de página')
