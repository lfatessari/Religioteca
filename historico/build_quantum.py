import re, json
W = '/home/claude/trabalho/'
AK = {'A1':'https://www.akakce.com/kol-saati/quantum,10.html','A2':'https://www.akakce.com/kol-saati/quantum,11.html',
 'A3':'https://www.akakce.com/kol-saati/quantum,41.html','A4':'https://www.akakce.com/quantum,31.html',
 'A5':'https://www.akakce.com/kol-saati/quantum,12.html','A6':'https://www.akakce.com/kol-saati/quantum,13.html',
 'A7':'https://www.akakce.com/kol-saati/quantum,42.html','A8':'https://www.akakce.com/quantum,32.html',
 'A9':'https://www.akakce.com/quantum,33.html','B1':'https://www.akakce.com/quantum.html',
 'B2':'https://www.akakce.com/kol-saati/quantum-erkek,48.html','B3':'https://www.akakce.com/kol-saati/otomatik,48.html',
 'C2':'https://www.akakce.com/kol-saati/analog,42.html','C5':'https://www.akakce.com/kol-saati/jubile-kordon-saat,5.html',
 'C6':'https://www.akakce.com/kol-saati/open-heart,9.html','C7':'https://www.akakce.com/kol-saati/yesil,44.html',
 'C9':'https://www.akakce.com/kol-saati/quantum-erkek.html'}
TR = [('Koyu Kahverengi','marrom-escuro'),('Açık Kahverengi','marrom-claro'),('Koyu Yeşil','verde-escuro'),('Açık Gri','cinza-claro'),
 ('Açık mavi','azul-claro'),('Metalik Gri','cinza metálico'),('Rose Gold','rosé'),('Siyah','preto'),('Mavi','azul'),('Lacivert','azul-marinho'),
 ('Gümüş','prateado'),('Gri','cinza'),('Yeşil','verde'),('Kırmızı','vermelho'),('Altın','dourado'),('Kahverengi','marrom'),('Beyaz','branco'),
 ('Füme','fumê'),('Turuncu','laranja'),('Sarı','amarelo'),('Bej','bege'),('Turkuaz','turquesa'),('Bordo','bordô'),('Krem','creme'),('Bakır','cobre')]
def cores(w):
    found=[]
    s=w
    for t,p in TR:
        if t in s:
            found.append((s.index(t),p)); s=s.replace(t,'\0'*len(t))
    return [p for _,p in sorted(found)]
def norm(c): return re.sub(r'(\d)B\.', r'\1.', c.upper().replace(' ', ''))
def base(c): return norm(c).split('.')[0]
def colecao(code):
    c=norm(code)
    if c.startswith('BAR'): return 'Barracuda'
    if c.startswith('QMG1251'): return 'All Star Horizon'
    if c.startswith('QMG1244'): return 'Retro'
    if c.startswith('QMG1248'): return 'Q-Master Classics'
    if c.startswith('QMG1308'): return 'Adrenaline'
    if c.startswith('QMG1188'): return 'All Star'
    if c.startswith('QMG'): return 'Q-Master'
    if c.startswith('HNG1033'): return 'Hunter'
    if c.startswith('G877'): return 'Galatasaray (licenciado)'
    if c.startswith('F1089'): return 'Fenerbahçe torcedor (licenciado)'
    m=re.match(r'[A-Z]+',c)
    return 'Linha '+m.group(0) if m else 'Quantum'
def desc_akakce(w):
    parts=[]
    if 'Kadın' in w: parts.append('Feminino')
    elif 'Erkek' in w: parts.append('Masculino')
    cs=cores(w)
    if cs: parts.append('cores ' + ' e '.join(cs) if len(cs)>1 else 'cor ' + cs[0])
    extra=[]
    if 'Otomatik' in w: extra.append('automático')
    if 'Titanyum' in w: extra.append('titânio')
    if '47 mm' in w: extra.append('47 mm')
    if 'Kronolu' in w: extra.append('cronógrafo')
    if 'Slim Kasa' in w: extra.append('caixa fina')
    if 'Deri' in w: extra.append('pulseira de couro')
    if 'Çelik Kordon' in w: extra.append('bracelete de aço')
    if 'Hasır' in w: extra.append('pulseira de malha')
    if 'Metal kordon' in w or w.startswith('Metal'): extra.append('bracelete de metal')
    if 'Silikon' in w: extra.append('pulseira de silicone')
    if 'Safir' in w: extra.append('safira')
    if '10 ATM' in w: extra.append('10 ATM')
    if '43 mm' in w: extra.append('43 mm')
    if 'Quartz' in w: extra.append('quartzo')
    if 'kadran' in w: pass
    parts+=extra
    s=', '.join(parts)
    s=s[:1].upper()+s[1:] if s else ''
    return (s+' (título do anúncio na akakce)').strip() if s else 'Título do anúncio na akakce'

entries={}   # key -> dict
order=[]     # (tag, key) for novelty
def add(code,name,img,e,tag,src):
    k=norm(code)
    islink = not re.search(r'\.(jpe?g|png|webp)(\?|$)|fee_786_587_png|rukminim', img, re.I)
    if k in entries:
        old=entries[k]
        if old['islink'] and not islink:
            old['img']=img; old['islink']=False
            if not old['e'] or 'Visto só' in old['e']: old['e']=e
        return False
    entries[k]=dict(code=code.upper().replace(' ',''),name=name,img=img,e=e,islink=islink,src=src)
    order.append((src,k)); return True

# 1) Ocarat + Monochrome (parcial_Quantum_relogios.txt)
for l in open(W+'parcial_Quantum_relogios.txt',encoding='utf-8'):
    n,c,i,e=l.rstrip('\n').split('|')
    src='https://ocarat.com/en/quantum-watches/' if 'ocarat' in i else 'https://monochrome-watches.com/first-look-video-review-quantum-barracuda-bar1208b-miyota-8215-automatic-dive-watch-value-proposition-specs-price/'
    if 'ocarat' in i and not e: e='Automático. € 249 na Ocarat'
    add(c,colecao(c),i,e,'',src)
# 2) akakce files
for f in ['akakce1.txt','akakce2.txt','akakce3.txt','akakce4.txt']:
    for l in open(W+f,encoding='utf-8'):
        if not l.strip(): continue
        c,w,i,t=l.rstrip('\n').split('|')
        img='https://cdn.akakce.com/x/quantum/'+i[2:]+'.jpg' if i.startswith('S:') else i
        add(c,colecao(c),img,desc_akakce(w),t,AK[t])
# 3) extra1 (Centrepoint/Flipkart/Trendyol pages) and extra2
CPURL={}
for f in ['extra1.txt','extra2.txt']:
    for l in open(W+f,encoding='utf-8'):
        if not l.strip(): continue
        c,e,i,t=l.rstrip('\n').split('|')
        if t=='MM' and c in ('U251567','GNL69E450024','U251566','HA036UFS06'):
            nm={'U251567':'Galatasaray 5 Yıldızlı 25/D3','GNL69E450024':'Beşiktaş 25/D2','U251566':'Galatasaray 5 Yıldızlı 25/D2','HA036UFS06':'Fenerbahçe 25/D3'}[c]
            e=e.split(' — ',1)[1]; e=e[:1].upper()+e[1:]
        else: nm=colecao(c)
        if c=='PWG224': nm='Linha PWG'
        src={'CP':None,'CP2':'https://www.centrepointstores.com/qa/en/buy-quantum-mens-45mm-black-chronograph-silicone-strap-watch-pwg1102651/p/167949235',
             'FK':'https://www.flipkart.com/quantum-hunter-analog-watch-men/p/itma6131132e0c55','TY':i,
             'MM':'https://www.mediamarkt.com.tr/tr/product/_quantum-galatasaray-5-yildizli-25d3-u251567-deri-kayisli-43-mm-kol-saati-kahverengi-162144195.html' if c in ('U251567','U251566','HA036UFS06') else 'https://www.mediamarkt.com.tr/tr/product/_quantum-besiktas-25d2-gnl69e450024-deri-kayisli-43-mm-kol-saati-siyah-162144056.html',
             'CS':i if 'ciceksepeti' in i else ('https://www.ciceksepeti.com/quantum-pwg1008bs-390-erkek-kol-saati-kcm52375837' if 'PWG1008' in c else 'https://www.ciceksepeti.com/quantum-qmg1024350-erkek-kol-saati-kcm35868917'),
             'DH':'https://forum.donanimhaber.com/quantum-erkek-kol-saati-yardim--60879709'}[t]
        if t=='CP':
            src = i if 'centrepoint' in i else 'https://www.centrepointstores.com/qa/en/buy-quantum-mens-48-mm-silver-chronograph-metal-strap-watch-hng1062350/p/HNG1062-350CP30082024'
            if 'centrepoint' in i: e += '. Visto só na página da Centrepoint, sem foto extraída (link da página)'
        if t=='TY' and 'trendyol' in i: e += '. Foto não extraída (link da página da Trendyol)'
        if t=='MM': nm_full=nm
        add(c,nm,i,e[:1].upper()+e[1:],t,src)
# 4) listing-only codes (Trendyol/Namshi), Namshi UAE men codes only if corroborated
lists={}
for l in open(W+'pass2_codes.txt',encoding='utf-8'):
    t,u,codes=l.rstrip('\n').split('|'); lists[t]=(u,codes.split())
nuae=open(W+'namshi.txt').read().split()
corrob=set(lists['NSA'][1])|set(lists['NOU'][1])
for t in ['TY59','TY32','NSA','NOU']:
    u,codes=lists[t]
    site='Trendyol' if 'trendyol' in u else 'Namshi'
    for c in codes:
        add(c,colecao(c),u,f'Visto só na lista de produtos da {site}, sem foto (link da página)',t,u)
nam_drop=[]
for c in nuae:
    if c in corrob or norm(c) in entries: continue
    nam_drop.append(c)
# 5) Teknosa titles (search results only; not opened)
for l in open(W+'teknosa_titles.txt',encoding='utf-8'):
    c,u=l.rstrip('\n').split('|')
    e='Feminino. ' if c.startswith('IML') else 'Masculino. '
    add(c,colecao(c),u,e+'Visto só no título da página da Teknosa num resultado de busca (link da página; o site recusou a leitura)','TK','search')
# 6) Cumhuriyetin Saati
add('','Cumhuriyetin Saati – edição limitada do centenário da República Turca (2023)','https://ares.shiftdelete.net/2023/10/quantum-turkiye-cumhuriyeti-100-yil-ozel-saat-koleksiyonu-3.jpg',
    'Coleção com versões masculina, feminina (mostrador de madrepérola) e de bolso; automático Citizen-Miyota 8215 e 82S0, caixa e pulseira de aço 316L, safira; tiragem limitada sem número divulgado. Foto da matéria da ShiftDelete','CUM','https://shiftdelete.net/?p=923902')

# drop base codes (no suffix) when a variant exists
bases_with_var={base(k) for k in entries if '.' in k}
final=[v for k,v in entries.items() if not ('.' not in k and k and k in bases_with_var)]
dropped=[k for k in entries if '.' not in k and k and k in bases_with_var]
# novelty per source
nov={}
for src,k in order:
    if k in dropped: continue
    nov[src]=nov.get(src,0)+1
# sort: by collection then code
def sk(v): return (v['name'], v['code'])
final.sort(key=sk)
with open(W+'dados_Quantum.txt','w',encoding='utf-8') as f:
    for v in final:
        f.write(f"{v['name']}|{v['code']}|{v['img']}|{v['e'].replace('|','/')}\n")
json.dump(nov,open(W+'novos_Quantum.json','w'),indent=1)
print('relógios:',len(final),'| com link de página:',sum(v['islink'] for v in final),'| bases descartadas:',len(dropped),'| namshi sem confirmação:',len(nam_drop))
print(nam_drop)
from collections import Counter
print(Counter(v['name'] for v in final).most_common(40))
