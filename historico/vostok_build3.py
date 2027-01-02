import json,re
from novos import D,P,have
from urllib.parse import unquote
rows=[];nov={}
H={x for x in have}
FAM={'54':'Retro','55':'Retro','58':'Prestige','96':'Amphibia Neptune','88':'Amphibia','91':'Amphibia','34':'Komandirskie K-34','47':'Komandirskie K-34','35':'Komandirskie K-35','39':'Komandirskie K-39','49':'Especial'}
KOM={'02','03','18','21','28','43','48','53','65','72','81','92','95'}
SP=[('SUBMARINE','Comandante de submarino'),('NAVY','Marinha'),('VDV','Forças Aerotransportadas (VDV)'),('TANK','Comandante de tanque'),('KGB','KGB'),('гражданская','Ministério de Situações de Emergência (MChS)'),('Пограничные','Tropas de Fronteira'),
('ГРУ','GRU (inteligência militar)'),('КОСМОС','Forças Espaciais'),('химия','Tropas de proteção química'),('Архангельск','submarino Projeto 941 Akula "Arkhangelsk"')]
def nota(s): nov[s]=nov.get(s,0)+1
for k,d in D.items():
    alltxt=' '.join(d['tit'])+' '+' '.join(unquote(i) for i,_ in d['img'])
    tit=' '.join(d['tit']); src=d['src'][0]; cc=k[:2]
    am=bool(re.search('Амфибия|АМФИБИЯ|Amphibian',tit)); ko='омандирск' in tit or 'OMANDIRSK' in tit.upper()
    fam=FAM.get(cc)
    if ko and (fam is None): fam='Komandirskie'
    if fam is None: fam='Amphibia Classic' if am else '??'
    if cc=='48' and 'K-34' in tit: fam='Komandirskie K-34'
    if am and not fam.startswith('Amphibia'): fam='Amphibia Classic'
    ex=next((b for a,b in SP if a in alltxt),None)
    nome=fam
    if 'Scuba Dude' in tit: nome+=' Scuba Dude'
    elif 'Zissou' in tit: nome+=' Zissou'
    elif ex: nome+=' – '+ex
    cal=re.search(r'(24\d\d(?:\.\d+)?)\s*/',tit)
    if not cal:
        for s in d['src']:
            cal=re.search(r'(24\d\d(?:\.\d+)?)\s*/\s*'+re.escape(k),P[s])
            if cal: break
    e=[]
    if cal:
        c=cal[1]; b=c[:4]; e.append('Calibre '+c+(', corda manual' if b in('2401','2403','2409','2414','2424') else ', automático'))
    elif 'Mechanical' in tit: e.append('Corda manual')
    elif 'Auto-Self' in tit: e.append('Automático')
    if 'Mineral' in tit: e.append('Vidro mineral')
    if 'Transparent' in tit: e.append('Fundo transparente')
    if 'Super Lum' in tit: e.append('Super-Luminova')
    if 'TRITIUM' in tit: e.append('Iluminação de trítio')
    if re.search('24-?hr',tit): e.append('Indicação de 24 horas')
    if 'DUALTIME' in tit: e.append('Dois fusos')
    if 'Day&Night' in tit or 'day & night' in tit: e.append('Índice dia e noite')
    if re.search('Бронза',alltxt): e.append('Bronze')
    if d['img']: img=min(d['img'],key=lambda x:0 if 'buyvostok' in x[0] else 1)[0]
    else: img=d['link'][0]; e.append('Link da ficha do produto (sem foto na leitura)')
    rows.append((nome,k,img,'. '.join(e)+'.')); H.add(k); nota(src)
M='https://mroatman.wixsite.com/watches-of-the-ussr/'
fotos={}
def add(s,n,c,i,e):
    if c and c in H: 
        fotos.setdefault(c,i); return
    if any(r[0]==n and r[1]==c for r in rows): return
    if c: H.add(c)
    rows.append((n,c,i,e)); nota(s)
def ano(y): return re.sub(r'(\d{4})s',r'anos \1',y).replace('September 12, 1991','12 de setembro de 1991')
ja={}
for pg in('vostok','komandirskie','serjantskie','generalskie'):
    for t,i,d in re.findall(r'!\[([^\]]*)\]\((https://static\.wixstatic\.com/media/[^/\s)]+)[^)]*\)\s*\n+[^\n]*\n+(Caliber[^\n]*)',P[M+pg]):
        cal=re.search(r'Caliber: (\S+) \((\d+) jewels',d); mod=re.search(r'Model: (.*?) Year',d); mod=mod[1] if mod else ''
        y=re.search(r'Year: (.*?)(?: Water| Notes|$)',d)[1]; n=d.split('Notes:')[1]
        code=mod if re.fullmatch(r'\d{6,7}',mod) else ''
        c0=cal[1].replace('Б','B')
        if pg=='vostok':
            nome='Precision' if 'Precision' in t or 'Precision' in n or 'chronometer' in n else 'Exacta Wostok' if 'Exacta' in t else 'Vostok '+c0
            if 'III' in mod: nome='Precision TU 20G/4 (desenho III)'
            elif not code:
                if 'Class' in t: nome='Wostok Precision Class'
                else: continue
        elif pg=='komandirskie':
            nome='Komandirskie'
            if 'Rising Sun' in n: nome+=' Rising Sun'
            if 'Tankist' in n: nome+=' Tankist'
            if code=='283175': nome+=' – 50 anos'
            elif 'Firefighter' in n: nome+=' Bombeiros'
            elif '30 Year' in n: nome+=' – 30 anos (1975)'
            elif '40 Year' in n: nome+=' – 40 anos (1985)'
            elif 'БАМ' in t: nome+=' BAM – 10 anos da ferrovia Baikal-Amur (1974–1984)'
            elif '70 Year' in n: nome+=' – 70 anos'
            elif '1945-1990' in n: nome+=' – comemorativo 1945–1990'
            elif not code: continue
        elif pg=='serjantskie': nome='Serjantskie'
        else:
            nome='Generalskie Valentina Tereshkova' if 'Valentina' in t else 'Generalskie Scuba Dude' if 'Scuba' in t else 'Generalskie Radio Room' if 'Radio' in t else 'Generalskie'
            if nome=='Generalskie' and not code: continue
        # 781431/783430: mesmo código já visto -> só entra se comemorativo diferente
        if code and code in H:
            fotos.setdefault(code,i); continue
        e=('Anos 1990' if y.startswith('199') and y.endswith('s') else f'Soviético, {ano(y)}')+f'. Calibre {c0} ({cal[2]} rubis)'+(', automático' if c0.startswith('2416') else ', corda manual')+'.'
        if 'Export model' in n: e+=' Modelo de exportação'+(' (Suécia)' if 'Sweden' in n else '')+'.'
        if '100m' in d: e+=' 100 m.'
        add(M+pg,nome,code,i,e)
R='https://vintagewatchinc.com/ussr/vostok/radioroom/'; W='https://vintagewatchinc.com/wp-content/uploads/2020/11/'
add(R,'Amphibia Radio Room soviético (2ª série)','',W+'vostok-radioroom-second-series-wm.jpg','Calibre 2409A, corda manual. Mostrador com o logotipo da Vostok (B) sob "Albatros".')
add(R,'Amphibia Radio Room branco – colaboração Watchuseek × Orologiando, edição limitada de 200 peças','',W+'vostok-white-radioroom.png','2010. Mostrador branco.')
add(R,'Amphibia Radio Room – edição limitada Meranom','',W+'radioroom-le-meranom-han2er.jpg','2013–2014. Vendido em várias caixas e com variações de mostrador.')
S='https://sovietaly.it/gallery/vostok-watches/vostok-amphibia-watches/'
g=dict((b,a) for a,b in reversed(re.findall(r'\]\((https://sovietaly\.it/wp-content/\S+?)\)\s*\n+\*(.+?)\*',P[S])))
SW={'Amphibia SE Vostok 1 - 710AN1':'Vostok Amphibian SE 710AN1','Amphibia Ministério da Agricultura da Rússia - 710AH1-22':'Vostok amphibia Ministry of???','Amphibia Espiga de milho (sem referência publicada)':'Vostok Amphibia ear of corn','Amphibia 35 anos do espaço (sem referência publicada)':'Vostok Amphibia 35 years of space','Amphibia Titan - 627984':'Vostok Amphibia titan','Amphibia Cosmopolis (sem referência publicada)':'Vostok Amphibia Cosmopolis','Amphibia Albatross (sem referência publicada)':'Vostok Amphibia Albatross','Amphibia Paraquedista (VDV) (sem referência publicada)':'Vostok Amphibia Paratrooper','Amphibia tonneau - 1190100':'Vostok Amphibia tonneau'}
troca={k:g[v] for k,v in SW.items()}
troca['Amphibia Radio Room soviético - 470444']=[a for a,b in re.findall(r'\]\((https://sovietaly\.it/wp-content/\S+?)\)\s*\n+\*(.+?)\*',P[S]) if 'Radio Room' in b][1]
for l in open('/home/claude/religioteca/historico/dados_Vostok.txt'):
    n,c,i,e=l.rstrip('\n').split('|')
    if c in fotos and 'sovietaly.it/en/' in i: troca[f'{n} - {c}']=fotos[c]
json.dump(troca,open('troca.json','w'),ensure_ascii=False,indent=1)
from collections import Counter
print('novos',len(rows),'trocas',len(troca),'rep',[k for k,v in Counter((a,b) for a,b,_,_ in rows).items() if v>1]); print(Counter(r[0] for r in rows)); 
for r in rows[158:]: print(r)
for r in rows[::12]: print(r)
open('dados_Vostok3.txt','w').write(''.join('|'.join(z.replace('|','/') for z in r)+'\n' for r in rows))
old=json.load(open('/home/claude/religioteca/historico/marca_Vostok.json')); oldu={f['url'].rstrip('/') for f in old['fontes']}
ft=[dict(url=u,passada=3,novos=nov.get(u,0)) for u in P if u.rstrip('/') not in oldu]
print(len(ft),'fontes novas;',len(P),'abertas; nov',sum(nov.values()),'em fontes novas',sum(f['novos'] for f in ft))
json.dump(ft,open('fontes3.json','w'),ensure_ascii=False)
json.dump(dict(marca='Vostok',usa_codigos=True,logo='',site_bloqueado='',vermelho=True,grande=True,complemento=True,fontes=old['fontes']+ft,
observacoes=f'Complemento em 02/01/2027 (3ª passada): mais {len(rows)} relógios e {len(troca)} fotos trocadas no lugar de link de página. Segue vermelha: o arquivo do vostok-amfibia.ru (582 descontinuados) só abriu na 1ª página.'),open('marca_Vostok3.json','w'),ensure_ascii=False,indent=1)
