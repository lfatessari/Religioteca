import json,re,sys
sys.path.insert(0,'.')
from fichas import FICHA
CATN={'Sports':'Sports','Dress':'Dress','Women':'Women','Classic':'Classic','Kids':'Kids'}
GEN={'M':'masculino','W':'feminino','G':'infantil (menina)','B':'infantil (menino)'}
def tipo(t):
    t=t.lower()
    if 'cronógrafo' in t and 'digital' not in t and 'solar' in t: return 'Cronógrafo solar'
    if 'cronógrafo' in t and 'digital' not in t and 'analógico-digital' not in t: return 'Cronógrafo'
    if 'analógico-digital' in t or 'duo display' in t: return 'Analógico-digital'
    if 'digital' in t: return 'Digital'
    if 'automático' in t: return 'Automático'
    if 'solar' in t: return 'Solar'
    if 'fob' in t or 'lapela' in t: return 'Relógio de lapela'
    return 'Quartzo'
rows=[];seen=set()
def add(nome,cod,img,e):
    k=re.sub(r'[^A-Z0-9]','',cod.upper()) if cod else nome
    if k in seen: return False
    seen.add(k); rows.append(f'{nome}|{cod}|{img}|{e}'); return True
OFI='https://www.loruswatches.com/storage/product/%s.PNG'
for l in open('oficial.txt'):
    cat,items=l.strip().split('|')
    for it in items.split(','):
        ref,g=it.split()
        if ref in FICHA:
            e=FICHA[ref]+'. Coleção '+cat+' do site oficial.'
        else:
            e=f'Coleção {cat} do site oficial, {GEN[g]}; ficha não lida (o site limitou as leituras); foto pelo padrão das fotos oficiais.'
        t=tipo(FICHA.get(ref,'')) if ref in FICHA else ('Digital' if ref.startswith('R23') else 'Quartzo')
        if cat=='Kids' and not t.startswith('Digital'): t='Infantil'
        add(f'{cat} {t.lower() if t!="Infantil" else "infantil"}'.replace(f'{cat} infantil','Kids infantil'),ref,OFI%ref,e[0].upper()+e[1:])
for ref,cat in [('R2333QX9','Sports'),('R2331QX9','Sports'),('R2329QX9','Sports'),('R2327QX9','Sports'),('RL413CX9','Sports'),('RT399KX9','Classic'),('RX397AX9','Classic')]:
    if ref in FICHA: e=FICHA[ref]+'. Destaque da página inicial do site oficial (fora das listas de coleção).'
    else: e='Destaque/relacionado no site oficial (fora das listas de coleção); ficha não lida (limite do site); foto pelo padrão das fotos oficiais.'
    add(f'{cat} {tipo(FICHA.get(ref,"digital" if ref.startswith("R23") else "")).lower()}',ref,OFI%ref,e)
for ref in 'RL409CX9 RL411CX9 RL415CX9 RL416CX9 RL417CX9 RT301LX9 RT302LX9 RT304LX9 RT305LX9 RT395KX9 RT397KX9'.split():
    t='automático' if ref.startswith('RL') else 'cronógrafo'
    add(f'Sports {t}' if ref.startswith('RL') else f'Classic {t}',ref,OFI%ref,f'Modelo relacionado mostrado nas fichas oficiais da RL413CX9/RT399KX9 (fora das listas de coleção); ficha não aberta; foto pelo padrão das fotos oficiais. Tipo deduzido da família ({t}), a confirmar.')
nofi=len(rows)
for f in ['externos.txt','externos2.txt','passada2.txt','passada3.txt']:
    for l in open(f):
        if not l.strip(): continue
        ref,d,img=l.rstrip('\n').split('|')
        e=d
        if not re.search(r'\.(jpe?g|png|webp|avif)',img,re.I):
            e+='. Visto só na página da loja (link da página na coluna C)'
        add(tipo(d),ref,img,e[0].upper()+e[1:]+('' if e.endswith('.') else '.'))
for l in open('vintage.txt'):
    n,c,img,e=l.rstrip('\n').split('|'); add(n.split(' - ')[0],c,img,e)
add('Quartzo','RXN063L9','https://watch.co.uk/historical-rxn063l9.htm','Modelo descontinuado visto só no título da página histórica da watch.co.uk (link da página).')
open('dados_Lorus.txt','w').write('\n'.join(rows)+'\n')
print('oficiais',nofi,'total',len(rows))
