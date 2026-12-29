import json,re
from collections import Counter,defaultdict
m=json.load(open('/home/claude/trab/manifest.json')); H='/home/claude/religioteca/historico/alba_arquivo_2026-12-29/dados_Alba.txt'
O=[l.rstrip('\n').split('|') for l in open(H)]; ant=json.load(open('/home/claude/trab/ant44.json'))
def url(c): return f'https://www.albawatches.com/storage/product/{c}.PNG' if re.search(r'X\d$',c) else f'https://contents.seikowatches.com/products/{c}/{c}_600.PNG'
st=lambda u:'sem teste' if u not in m else 'ok' if 'f' in m[u] else re.sub(r'(https?:\S+|\(.*)','',m[u]['e'])[:60]
if __name__=='__main__':
    print(Counter(st(x[2]) for x in O)); print('44:',{c:st(url(c)) for c in ant})
    d=defaultdict(Counter)
    for x in O: d[re.match(r'[A-Z]+\d?',x[1]).group()][st(x[2])=='ok']+=1
    print({k:dict(v) for k,v in d.items()}); print([x[1] for x in O if st(x[2])!='ok'][:80])
