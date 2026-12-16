import importlib, json
for m in ['d1','d2','d3','d4','d5','d6','d7','d8']: importlib.import_module(m)
from base_spin import R
linhas=[]; semimg=0
for k,v in R.items():
    nome,img,car=v[0],v[1],v[2]
    if not img and len(v)>3:
        img=v[3]; car=(car+' ' if car else '')+'Foto: link da página da Long Island Watch.'; semimg+=1
    assert img, k
    code='' if k.startswith('#') else k.split(' ')[0]
    for s in (nome,code,img,car): assert '|' not in s
    linhas.append(f'{nome}|{code}|{img}|{car}')
nomes=[l.split('|')[0]+' - '+l.split('|')[1] for l in linhas]
assert len(nomes)==len(set(nomes)), [n for n in nomes if nomes.count(n)>1]
open('dados_Spinnaker.txt','w').write('\n'.join(linhas)+'\n')
fontes=[]
for fn in ['fontes1.txt','fontes2.txt','fontes3.txt']:
    for l in open(fn):
        p,u,n=l.strip().split('|'); fontes.append({'url':u,'passada':int(p),'novos':int(n)})
obs=("Relógios: 3 passadas, %d fontes (Firecrawl sem créditos; site oficial spinnaker-watches.com deu PROVENANCE_REQUIRED no acesso direto — abertas só páginas internas que vieram das buscas). "
 "Vermelha: a marca existe desde 2013 com centenas de referências (SP-5023 a SP-5195), e várias antigas (SP-5025 a SP-5054, SP-5061, SP-5076–5080, SP-5090–5095, SP-5103–5117, SP-5126–5132 etc.) não apareceram em nenhuma fonte; a 2ª página da Serious Watches (PROVENANCE) e a WatchCharts (erro) não abriram; 10 modelos da Wolf & Badger (Amalfi Lapis Blue, Boettger Midnight Blue/Tropical Orange/Obsidian Black, Fleuss Midnight Black/Monsoon Brown/Royal Blue, Hull Riviera Eclipse Black, Hass Sable Black, Croft Ombre Green) ficaram de fora por não terem referência. "
 "%d linhas usam o link da página da loja/matéria no lugar da foto. "
 "Dona da marca: Dartmouth Brands Ltd, constituída em 19/06/2013, sede registrada em Hertford, Inglaterra (Companies House 08576415); Time+Tide (2020) chama a Spinnaker de 'Hong Kong-based' e a Kibble Watches diz que os relógios são feitos pela Solar Time Ltd de Hong Kong. "
 "Ainda a verificar: I diz 'movimentos automáticos japoneses (Seiko/Miyota)', mas a Tesei Bronze usa o suíço Sellita SW200 (site oficial e Long Island Watch); I termina com '[⚠️ verificar dados atuais]'.")%(len({f['url'] for f in fontes}), sum(1 for l in linhas if '/products/' in l.split('|')[2] and 'cdn' not in l.split('|')[2] or 'Foto: link' in l))
cfg={"marca":"Spinnaker","usa_codigos":True,"logo":"","site_bloqueado":"","vermelho":True,"grande":True,"complemento":False,
     "observacoes":obs,"fontes":fontes}
json.dump(cfg,open('marca_Spinnaker.json','w'),ensure_ascii=False,indent=1)
lote={"data":"2026-12-16","prefixo":"Passada única","celulas":{"Spinnaker":{"C":"Hong Kong",
 "M":"C: Hong Kong — Time+Tide ('The Hong Kong-based watchmaker', timeandtidewatches.com/spinnaker-watches-review-2020) e Kibble Watches (relógios feitos pela Solar Time Ltd de Hong Kong, kibblewatches.co.uk/pages/brand-directory-spinnaker); bate com B. A dona, Dartmouth Brands Ltd, tem sede registrada em Hertford, Inglaterra (Companies House 08576415), por isso B diz 'design britânico'."}}}
json.dump(lote,open('/home/claude/trab/lote_1322.json','w'),ensure_ascii=False,indent=1)
print(len(linhas),'relógios', semimg,'com link LIW', len(fontes),'fontes')
from collections import Counter; print(Counter(f['passada'] for f in fontes))
