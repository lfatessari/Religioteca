import json,re,glob,pickle
from collections import defaultdict,Counter
P='/root/.claude/projects/-home-claude-religioteca/21174e69-26b2-59ba-a6e7-06e75ee0e9a6/subagents/agent-*.jsonl'
pg={}
for f in glob.glob(P):
    url={}
    for x in open(f):
        o=json.loads(x); c=(o.get('message') or {}).get('content')
        if not isinstance(c,list): continue
        for b in c:
            if b.get('type')=='tool_use': url[b['id']]=b['input'].get('url')
            if b.get('type')=='tool_result':
                t=b['content'] if isinstance(b['content'],str) else ' '.join(y.get('text','') for y in b['content'])
                u=url.get(b['tool_use_id'])
                if u and 'PROVENANCE_REQUIRED' not in t[:400]: 
                    tl=re.sub(r'\[The verbatim page text stops here.*?(?=</fetched-web-content>|$)','',t,flags=re.S)
                    if len(tl)<len(t): tl+='\n'
                    pg[u]=pg.get(u,'')+'\n'+tl
pickle.dump(pg,open('/home/claude/trab/paginas.pkl','wb'))
COD=re.compile(r'\b(A[A-Z0-9]{5}X\d?|ARX\d{3}X\d?)\b')
base=lambda c:re.sub(r'X1?$','X',c)
tit=defaultdict(set); fonte=defaultdict(set)
for u,t in pg.items():
    if not re.search('alba|watchempires|krishna|justintime|tgtluxe|lwc|wristbear|monawatch|watches.ae|jammay',u): continue
    for l in t.split('\n'):
        for c in COD.findall(l.upper()):
            if re.search(r'\d',c): fonte[c].add(u)
        for m in re.finditer(r'\[([^\[\]]*?)\]\(',l):
            for c in COD.findall(m.group(1).upper()): tit[c].add((m.group(1).strip()[:120],u.split('/')[2]))
import openpyxl
wb=openpyxl.load_workbook(glob.glob('/home/claude/religioteca/planilha/*.xlsx')[0],read_only=True)
A=[r for r in wb['Relógios'].iter_rows(max_col=5,values_only=True) if r[0]=='Alba']
tem={base(r[1].rsplit(' - ',1)[-1].strip().upper()) for r in A}
cods=defaultdict(set)
for c in fonte: cods[base(c)].add(c)
novos={b:v for b,v in cods.items() if b not in tem}
print('páginas',len(pg),'códigos vistos',len(cods),'já na planilha',len(cods)-len(novos),'novos',len(novos))
print(Counter(next(iter({u.split('/')[2] for c in v for u in fonte[c]})) for v in novos.values()))


pickle.dump((novos,dict(tit),dict(fonte)),open('/home/claude/trab/novos.pkl','wb'))
