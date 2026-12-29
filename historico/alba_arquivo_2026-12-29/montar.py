import pickle,re,glob,json
from collections import Counter,defaultdict
novos,tit,fonte=pickle.load(open('/home/claude/trab/novos.pkl','rb')); T,IMG,LINK=pickle.load(open('/home/claude/trab/tit.pkl','rb')); cal=pickle.load(open('/home/claude/trab/cal.pkl','rb'))
import openpyxl
A=[r for r in openpyxl.load_workbook(glob.glob('/home/claude/religioteca/planilha/*.xlsx')[0],read_only=True)['Relógios'].iter_rows(max_col=5,values_only=True) if r[0]=='Alba']
tem={re.sub(r'X\d?$','',r[1].rsplit(' - ',1)[-1].strip().upper()) for r in A}
pre=lambda c:re.match(r'[A-Z]+\d?',c).group()
serp=defaultdict(Counter)
for r in A:
    c=r[1].rsplit(' - ',1)[-1].strip().upper()
    if re.fullmatch(r'[A-Z0-9]{5,9}',c): serp[pre(c)][re.split(r' [–-] ',r[1])[0]]+=1
if __name__=='__main__':
    for k in ('AL4','AU4','A3','AEGK4','AHJD4','AEFJ4','AEFK4','AHJK4','ARX1','AP6','AM3','AT3','AG8','AH8','AN8','AV3','AZ5'): print(k,serp[k].most_common(6))
S=['Prestige','Active','Fashion','Signa','Mechanical','Fusion','Tokyo Neon']
AUTO={'Y676','Y675','NH36'}; CR={'VD53','VD57','VK64','VK68','VK73'}; SOL={'V117','V137','V157'}
COR=[('mother of pearl','de madrepérola'),('mop','de madrepérola'),('silver white','branco-prateado'),('silver-white','branco-prateado'),('light blue','azul-claro'),('ice blue','azul-gelo'),('light green','verde-claro'),('wine red','vinho'),('light champagne','champanhe-claro'),('pink gold','ouro rosé'),('rose gold','ouro rosé'),('full luminous','todo luminoso'),('luminous','luminoso'),('champagne','champanhe'),('silver','prateado'),('white','branco'),('black','preto'),('blue','azul'),('navy','azul-marinho'),('green','verde'),('teal','verde-azulado'),('red','vermelho'),('burgundy','bordô'),('maroon','bordô'),('pink','rosa'),('gold','dourado'),('grey','cinza'),('gray','cinza'),('brown','marrom'),('beige','bege'),('cream','creme'),('ivory','marfim'),('yellow','amarelo'),('orange','laranja'),('purple','roxo'),('salmon','salmão'),('turquoise','turquesa'),('violet','violeta')]
def cor(t):
    m=re.search(r"([a-z \-/&]+?)\s*(?:colou?r(?:ed)?\s*)?dial",t.lower())
    if not m: return None
    s=' '+m.group(1).split(' watch ')[-1]+' '; out=[]
    if re.search(r'[&/]| and ',s): return None
    for k,v in COR:
        if re.search(r'(?<![a-z])'+k+r'(?![a-z])',s): out.append(v); s=s.replace(k,' ')
    if not out: return None
    if 'de madrepérola' in out: out.remove('de madrepérola'); return (out[0]+' ' if out else '')+'de madrepérola'
    return out[0] if len(out)==1 else None
PUL=[(r'silicone','de silicone'),(r'leather','de couro'),(r'stainless|steel bracelet|metal','de aço'),(r'nylon','de nylon'),(r'rubber','de borracha')]
LOJA={'albawatches.ph':'loja oficial das Filipinas (albawatches.ph)','thongsia.com.my':'distribuidor oficial da Malásia (Thong Sia)','watchempires.com':'Watch Empires (Malásia)','watches.ae':'watches.ae (Emirados)','annywatchtime.com':'Anny Watch Time (Tailândia)','goodsandraw.com':'Goods and Raw (Tailândia)','jumia.com.eg':'Jumia (Egito)','carolinawatch.id':'Carolina Watch (Indonésia)','fathyibrahim.com':'Fathy Ibrahim (Egito)','albawatches.com.au':'loja oficial da Austrália (albawatches.com.au)','albawatches.co.nz':'loja oficial da Nova Zelândia (albawatches.co.nz)','tajperf.com':'TAJ Brand','krishnawatch.com':'Krishna Watch (Índia)','eg.pricena.com':'comparador Pricena (Egito)','watchesqatar.com':'Watches Qatar','azzamwatches.com':'Azzam Watches','central.co.th':'Central (Tailândia)','tgtluxe.com':'TGT Luxe (Índia)','lwcthewatchboutique.com':'LWC (Índia)','wristbear.com':'Wristbear (Emirados)','watchfactory.in':'Watch Factory (Índia)','albathailand.com':'Alba Tailândia (albathailand.com)','alba-watches.co.in':'loja oficial da Índia (alba-watches.co.in)','rameshwatch.com':'Ramesh Watch (Índia)','klangnalika.com':'Klang Nalika (Tailândia)','satujam.online':'Satujam (Indonésia)','shopwatchdirect.com':'Watch Direct (Austrália)','justintime.in':'Just In Time (Índia)'}
ORD=list(LOJA); OFI=['albawatches.ph','thongsia.com.my','albawatches.com.au','albawatches.co.nz','alba-watches.co.in','albathailand.com']
def linha(b,suf='X1'):
    ts=[(d,re.sub(r'\s+',' ',a),s) for d,a,s in T.get(b+'X',[])]+[(d,re.sub(r'\s+',' ',a),s) for d,a,s in T.get(b+suf,[])]
    ts.sort(key=lambda x:(ORD.index(x[0]) if x[0] in ORD else 99,-len(x[1]) if len(x[1])<100 else 0))
    alltx=' | '.join(a for _,a,_ in ts).lower(); c=cal.get(b,'')
    ser=next((s for _,_,s in ts if s),None) or next((s for _,a,_ in ts for s in S if re.search(r'(?<![a-z])'+s.lower()+r'(?![a-z])',a.lower())),None)
    auto=bool(re.search(r'automat|mechanical',alltx)); cro=bool(re.search(r'chronograph',alltx)); qz='quartz' in alltx
    if c in AUTO and qz and not auto: c=''
    if not c and pre(b) in('AL4','AU4'): auto=True
    if c in AUTO: mov=f'Automático {c}'
    elif c in CR: mov=f'Cronógrafo a quartzo {c}'
    elif c=='VR42': mov='Cronógrafo solar VR42'
    elif c in SOL: mov=f'Quartzo solar {c}'
    elif c: mov=f'Quartzo {c}'
    else: mov='Cronógrafo a quartzo' if cro and qz else 'Cronógrafo' if cro else 'Automático' if auto else 'Quartzo' if qz else ''
    if mov.startswith('Automático') and not ser: ser='Mechanical'
    gen='Feminino' if re.search(r"\b(women|woman|ladies|lady)\b",alltx) else ''
    if re.search(r"\b(men|man|gents|mens)\b",alltx): gen='' if gen else 'Masculino'
    mm=co=pu=None
    for d,a,_ in ts:
        m=re.search(r'(\d{2}(?:\.\d)?)\s?mm',a,re.I)
        if m and 18<=float(m.group(1))<=50: mm=mm or m.group(1).replace('.',',')
        co=co or cor(a); pu=pu or next((v for k,v in PUL if re.search(k,a.lower())),None)
    ds=[]
    for d,_,_ in ts:
        if d not in ds: ds.append(d)
    ds2={u.split('/')[2].replace('www.','') for f in ('X','X1',suf) for u in fonte.get(b+f,[]) if 'theseikoguy' not in u}
    ds+= [d for d in ds2 if d not in ds]
    p=[x for x in (mov,f'{mm} mm' if mm else None,f'mostrador {co}' if co else None,f'pulseira {pu}' if pu else None) if x]
    e=(gen+'. ' if gen else '')+(', '.join(p)[:1].upper()+', '.join(p)[1:]+'. ' if p else '')
    if ds: e+='Fonte: '+LOJA.get(ds[0],ds[0])+'.'
    if b in cal: e+=' Catálogo TheSeikoGuy.' if ds else 'Fonte: catálogo TheSeikoGuy.'
    return ser,e.strip(),ds
if __name__=='__main__':
    U=sorted({re.sub(r'X$','',b) if b.endswith('X') else b for b in novos}|(set(cal)-tem)); print(len(U))
    R={b:linha(b) for b in U}; print(Counter(r[0] for r in R.values())); print('sem mov',sum(not re.search('Quartzo|Auto|Cron',r[1]) for r in R.values()))
    import random; random.seed(3)
    for b in random.sample(U,28): print(b,R[b])
    print([b for b in U if not re.fullmatch(r'[A-Z0-9]{6}|ARX\d{3}|[A-Z]{4}\d{3}',b)])
