import re
CASE={'silver':'prateada','gold':'dourada','rose-gold':'rosé','gun':'gun metal','black':'preta'}
DIAL={'white':'branco','black':'preto','blue':'azul','navy':'azul-marinho','pearl':'de madrepérola','gold':'dourado','rose-gold':'rosé','gun':'gun metal escovado','silver':'prateado escovado','green':'verde','silver-rose-gold':'prateado e rosé','rose':'rosé','latte':'latte','ice-blue':'azul-gelo'}
STRAPMAT={'leather':'de couro','mesh':'de malha (mesh)','link':'de elos','3-link':'de 3 elos','5-link':'de 5 elos','nylon':'de nylon','vegan-leather':'de couro vegano'}
COL={'brown':'marrom','black':'preta','silver':'prateada','gold':'dourada','rose-gold':'rosé','gun-metal':'gun metal','green':'verde','olive-green':'verde-oliva','navy':'azul-marinho','pink':'rosa','grey':'cinza','dove-grey':'cinza-pombo','turquoise':'turquesa','bright-red':'vermelha','silver-gold':'prateada e dourada','silver-rose-gold':'prateada e rosé','sliver':'prateada'}
MOD={'native':'Native','philosopher':'Philosopher','pioneer':'Pioneer','infinity':'Infinity','unika':'Unika','guardian':'Guardian Automatic','allure':'Allure','succession':'Succession'}
EXTRA={'pioneer':' Cronógrafo de quartzo (Miyota 6S21-6H), 10 ATM.','guardian':' Automático (Miyota 9039), 10 ATM.','allure':' Quartzo Miyota GL22, 5,9 mm de espessura, 5 ATM.','infinity':' Caixa sem alças (lug-less).'}
out=[];seen=set()
for l in open('ng_raw.txt'):
    sku,h,img=l.strip().split('|')
    if sku in seen: continue
    seen.add(sku)
    m=re.match(r'([a-z]+)-(\d+)mm-(.+?)-(?:automatic-)?watch-with-(.+)-dial-and-(.+)-strap$',h)
    assert m,h
    mod,size,case,dial,strap=m.groups()
    sm=None
    for k in sorted(STRAPMAT,key=len,reverse=True):
        if strap.endswith(k): sm=k;break
    assert sm,h
    col=strap[:-len(sm)].rstrip('-')
    if col.endswith('-3') or col.endswith('-5'): sm=col[-1]+'-link';col=col[:-2]
    if col=='gun': col='gun-metal'
    cc=COL.get(col,col) if col else ''
    if sm=='link' and sku[6:8] in ('3L','5L'): sm=sku[6]+'-link'
    if sm=='link' and sku[6:8]=='HL': sm='hlink'
    smt='de elos em H' if sm=='hlink' else STRAPMAT[sm]
    e=f"Caixa {CASE[case]} de {size} mm, mostrador {DIAL.get(dial,dial)}, pulseira {smt} {cc}".strip()+'.'
    e+=EXTRA.get(mod,'')
    url=img if img.startswith('http') else 'https://cdn.shopify.com/s/files/1/0927/1240/3287/files/'+img
    out.append(f"{MOD[mod]} {size}mm|{sku}|{url}|{e}")
for f in ('ng_extra.txt','ng_extra2.txt','ng_extra3.txt'):
    for l in open(f):
        c,n,u,e=l.rstrip('\n').split('|')
        if c and c in seen: continue
        if c: seen.add(c)
        out.append(f"{n}|{c}|{u}|{e}")
open('dados_Nordgreen.txt','w').write('\n'.join(out)+'\n')
print(len(out))
