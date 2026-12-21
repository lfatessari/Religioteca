import json,re,sys
# uso: parse.py arquivo.json saida.tsv
d=json.load(open(sys.argv[1])); md=d['markdown']
out={}
# cada bloco termina em ](https://www.titan.co.in/product/....html?...)
for m in re.finditer(r'\*\*([^*\n]+)\*\*(.*?)\]\((https://www\.titan\.co\.in/product/([^)\s?]+?)\.html)[^)]*\)',md,re.S):
    name=m.group(1).strip(); url=m.group(3); slug=m.group(4)
    code=slug.rsplit('-',1)[-1].upper()
    pr=re.search(r'₹\s*([\d,]+)',m.group(2)); price=pr.group(1) if pr else ''
    if code in out: continue
    # imagem: procurar _1.jpg do código antes do bloco
    start=max(0,m.start()-20000); seg=md[start:m.start()]
    im=re.findall(r'(https://www\.titan\.co\.in/dw/image/v2/[^)\s]*?/'+re.escape(code)+r'_1\.jpg)',seg,re.I)
    if not im: im=re.findall(r'(https://www\.titan\.co\.in/dw/image/v2/[^)\s]*?/'+re.escape(code)+r'_\d\.jpg)',seg,re.I)
    out[code]=(name,url,im[-1] if im else '',price)
with open(sys.argv[2],'w') as f:
    for c,(n,u,i,p) in out.items(): f.write('\t'.join([c,n,u,i,p])+'\n')
print(len(out),'produtos; sem imagem:',sum(1 for v in out.values() if not v[2]))
