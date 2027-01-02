import json,glob,re
def paginas():
    out={}
    for f in sorted(glob.glob('/root/.claude/projects/-home-claude-religioteca/*/subagents/*.jsonl')):
        for l in open(f):
            try: d=json.loads(l)
            except: continue
            c=d.get('message',{}).get('content')
            if not isinstance(c,list): continue
            for b in c:
                if b.get('type')!='tool_result': continue
                x=b.get('content')
                if isinstance(x,list): x=''.join(y.get('text','') for y in x if isinstance(y,dict))
                if not isinstance(x,str): continue
                m=re.match(r'Fetched (\S+) from',x)
                if m: out[m.group(1)]=x
    return out
