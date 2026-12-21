import json,sys,html,re
# shop.py arquivo.json saida.tsv base_url [vendors_excluir]
d=json.load(open(sys.argv[1])); raw=d.get('rawHtml') or d.get('markdown')
i=raw.find('{'); j=raw.rfind('}'); p=json.loads(html.unescape(raw[i:j+1]))['products']
base=sys.argv[3]; exc=set((sys.argv[4] if len(sys.argv)>4 else 'Fastrack,Sonata').split(','))
n=0
with open(sys.argv[2],'w') as f:
    for x in p:
        if x['vendor'] in exc: continue
        if not re.search(r'watch|relógio|titan|raga|edge|nebula',x['title']+x['product_type'],re.I): continue
        sku=(x['variants'][0].get('sku') or '').strip().upper()
        img=x['images'][0]['src'] if x['images'] else ''
        f.write('\t'.join([sku,x['title'].replace('\t',' '),base+'/products/'+x['handle'],img,'','Visto na loja oficial '+(sys.argv[5] if len(sys.argv)>5 else 'dos Emirados (titanwatches.ae)')+'.'])+'\n'); n+=1
print(len(p),'produtos,',n,'gravados')
