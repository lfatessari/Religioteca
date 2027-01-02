import json,re
from paginas import paginas
from collections import OrderedDict
P=paginas()
T={'А':'A','Б':'B','В':'B','Г':'G','Д':'D','Е':'E','Р':'P','Т':'T','П':'P','С':'C','К':'K','М':'M','Н':'H'}
have={re.sub(r'\W','',l.split('|')[1]) for l in open('/home/claude/religioteca/historico/dados_Vostok.txt')}-{''}
D=OrderedDict(); skip=[]
for n,i,u,s in json.load(open('items.json')):
    n=n.replace('\xa0',' ')
    c0=re.sub(r'24\d\d(\.\d+)?[A-ZА-Я]?\s*/\s*','',n); c0=re.sub(r'\b\d{3}/450','',c0)
    m=re.search(r'(?<![\dA-Za-zА-Я])(\d{6}|\d{5}[A-DА-ДGГ]|\d{3}[A-ZА-Я]{1,2}\d{1,2})(?![\d])',c0)
    if not m: skip.append((n,s)); continue
    k=''.join(T.get(x,x) for x in m[1])
    if k in have: continue
    d=D.setdefault(k,dict(tit=[],img=[],link=[],src=[]))
    d['tit'].append(n); d['link'].append(u); d['src'].append(s)
    if i: d['img'].append((i,s))
if __name__=='__main__':
    print(len(D))
    for k,d in D.items(): print(k,'|',d['tit'][0][:110],'|',(d['img'][0][0][:90] if d['img'] else '-'),'|',d['src'][0][-38:])
    print({x for x in skip})
