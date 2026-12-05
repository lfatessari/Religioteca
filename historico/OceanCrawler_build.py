import json,re
pub=json.load(open('oc_items.json'))   # (handle,title,img,price)
hid=json.load(open('agent_hid.json'))
extra2=json.load(open('agent2.json')) if __import__('os').path.exists('agent2.json') else []
CODES={'ocean-crawler-paladino-wavemaker-v2-yellow':'OC-PL-V2-YL','ocean-crawler-paladino-wavemaker-v2-blue':'OC-PL-V2-BL',
 'ocean-crawler-paladino-wavemaker-v2-full-lume':'OC-PL-V2-FL','ocean-crawler-paladino-wavemaker-green':'CD-1333'}
ENOTE={'ocean-crawler-champion-diver-fordite-type-b':'Códigos de lojas: OC-CD-FRAB (Long Island Watch) e CMP-FRTB (Watch Gang). ',
 'ocean-crawler-core-diver-v4-orange-bezel':'A Long Island Watch vendeu um "Core Diver V4 with Blue Dial" OC-CR-V4-BO que pode ser este modelo. '}
SKIP=re.compile(r'(sample|prototype-ultra-black|champion-le-prototype|bolt-prototype|dct-|esoteric|custom-made|lume-rush-diver-v2-blue-sample|core-diver-2024-.*-sample|black-mother-of-pearl-carbon-fiber-bezel-2-straps-included-preorder-copy)',re.I)
KEEP_SAMPLE=re.compile(r'fordite-sample|v3-black-textured|v3-blackout|champion-diver-fordite-unique-piece-sample')
def clean(t):
    t=t.replace('\\|','-').replace('|','-')
    t=re.sub(r'^Ocean Crawler\s+','',t)
    t=re.sub(r'\s*-\s*Ocean Crawler Watch Co\.?','',t)
    for pat in [r'\s*-\s*Preorder',r'\s*-\s*2 Straps Included!?',r'\s*-\s*Store Sample',r'\s*-\s*New$',r'\s*-\s*Used Sample']:
        t=re.sub(pat,'',t,flags=re.I)
    t=re.sub(r'\s*–\s*Limited Edition Titanium Automatic Dive Watch',' – Titanium',t)
    t=re.sub(r'\s+',' ',t).strip(' -')
    return t
rows=[];seen={}
def add(h,title,img,e,code=''):
    uniq=bool(re.search(r'unique[ -]piece',title+' '+h,re.I)) or 'fordite-sample' in h
    t=clean(title)
    t=re.sub(r'\s*-\s*Unique [Pp]iece\s*-\s*',' - ',t); t=re.sub(r'\s*-\s*Unique [Pp]iece$','',t)
    t=re.sub(r'\s*-\s*Sample #(\d)',r' - amostra nº \1',t)
    t=re.sub(r'\s*-?\s*\bLE\b$',' – edição limitada',t); t=re.sub(r'\s*-\s*LE\s*-',' – edição limitada -',t)
    t=t.replace(' - Limited Edition',' – edição limitada').replace('| Limited Edition','– edição limitada')
    if uniq: e='Peça única. '+e
    k=t.lower()
    if k in seen:
        t=t+' ('+('2025' if '2025' in h else 'outra edição')+')'
    seen[t.lower()]=1
    rows.append((t,code,img,e.strip()))
for h,t,img,p in pub:
    if SKIP.search(h) and not KEEP_SAMPLE.search(h): continue
    if 'the-last-dive' in h: pass
    e=ENOTE.get(h,'')
    m=re.search(r'(\d\d)mm',p) 
    add(h,t,img,e,CODES.get(h,''))
for x in hid+extra2:
    h=x['url'].split('/products/')[-1]
    if SKIP.search(h) and not KEEP_SAMPLE.search(h): continue
    parts=[]
    if x.get('diameter'): parts.append(x['diameter'].replace('mm',' mm'))
    if x.get('movement'): parts.append(x['movement'].replace('Swiss Made ',''))
    if x.get('limited'): parts.append('tiragem: '+x['limited'])
    e=ENOTE.get(h,'')+(', '.join(parts)+'.' if parts else '')
    img=re.sub(r'_large(\.\w+\?)',r'\1',x.get('image',''))
    if not img: img=x['url']
    t2=x['title']
    m=re.search(r'(?:only|of|to)\s+(\d+)\s+(?:units|per color|dials)',x.get('limited') or '')
    if m and 'unique' not in t2.lower():
        n=m.group(1)
        if re.search(r'\bLE\b|Limited Edition',t2): t2=re.sub(r'\s*-?\s*(\bLE\b|Limited Edition)','',t2)
        t2=t2+' – edição limitada de '+n+' peças'
    add(h,t2,img,e,CODES.get(h,''))
for l in open('extras.txt'):
    if l.strip():
        n,c,i,e=l.rstrip('\n').split('|'); 
        if n.lower() in seen: print('DUP extra',n); continue
        seen[n.lower()]=1; rows.append((n,c,i,e))
REN={'Core Diver - Blue/Orange (outra edição)':'Core Diver - Blue/Orange (1ª série)','Core Diver - Mandarinfish – edição limitada (outra edição)':'Core Diver - Mandarinfish – edição limitada (1ª edição)','Core Diver - Mandarinfish – edição limitada':'Core Diver - Mandarinfish – edição limitada (2025)'}
rows=[(REN.get(r[0],r[0]),)+tuple(r[1:]) for r in rows]
with open('dados_OceanCrawler.txt','w') as f:
    for r in rows: f.write('|'.join(r)+'\n')
print(len(rows))
