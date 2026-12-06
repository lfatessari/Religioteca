import re
exec(open('oslo_dados.py').read())   # R
exec(open('oslo_var.py').read())     # VAR, OF
def norm(c): return re.sub(r'[^A-Z0-9]','',c.upper())
OFFBASE='https://oslorelogios.com.br/relogio-'
CAT={'analogico':'Analógico','analogo':'Analógico','slim':'Slim','cronografo':'Cronógrafo','solar':'Solar','automatico':'Automático','multifuncao':'Multifunção','dual':'Dual Time'}
off={}  # base -> (gender, cat, color, url)
for fn in ('oslo_masc.txt','oslo_fem.txt'):
    for l in open(fn).read().split('\n'):
        path,_,ov=l.partition('|')
        m=re.search(r'(o[a-z]{2}[a-z0-9]{5}\d{3,4})-([a-z ]+)$',path)
        code=(ov or m.group(1)).upper(); cor=m.group(2)
        if len(code)==11: code=code[:8]+'0'+code[8:]
        g='Masculino' if 'masculino' in path or code[1] in 'MG' else 'Feminino'
        cw=next((CAT[w] for w in re.split('[-]',path) if w in CAT),'Cronógrafo')
        if code not in off: off[code]=(g,cw,cor,OFFBASE+path)
retail={}
for k,(nome,cod,foto,car) in R.items(): retail[norm(cod)]=(nome,cod.upper(),foto,car)
for cod,nome,foto,car in VAR: retail[norm(cod)]=(nome,cod.upper(),foto,car)
def fmt(c):
    n=norm(c); return n if len(n)<=12 else n[:12]+' '+n[12:]
def gen(code,nome):
    g='Masculino' if code[1] in 'MG' else 'Feminino'
    nome=re.sub(r'^(Feminino|Masculino|Unissex)\s*','',nome).strip()
    return (g+' '+nome).strip()
isfoto=lambda u: bool(re.search(r'\.(jpe?g|png|webp)(\?|$)',u.lower())) or 'vtexassets' in u
var={}; baseonly={}
for n,v in retail.items():
    (var.setdefault(n[:12],[]).append(v) if len(n)>12 else baseonly.__setitem__(n,v))
rows=[]
bases=list(off)+[b for b in list(var)+list(baseonly) if b not in off]
seen=set()
for b in bases:
    if b in seen: continue
    seen.add(b)
    if b in var:
        for nome,cod,foto,car in var[b]:
            rows.append((gen(b,nome),fmt(cod),foto,car))
        continue
    if b in OF:
        foto,car=OF[b]; g,cw,cor,u=off[b]; rows.append((g+' '+cw,b,foto,car)); continue
    if b in baseonly:
        nome,cod,foto,car=baseonly[b]
        if b in off and not isfoto(foto):
            g,cw,cor,u=off[b]; foto=u; car='Visto só na vitrine do site oficial (link da página do produto)'+('; '+car if car else '')
        rows.append((gen(b,nome) if b not in off else off[b][0]+' '+off[b][1], b, foto, car)); continue
    g,cw,cor,u=off[b]
    car='Visto só na vitrine do site oficial (link da página do produto)'+('' if cor=='xxx' else f'; cor indicada no site: {cor}')
    rows.append((g+' '+cw,b,u,car))
assert len({r[1] for r in rows})==len(rows)
with open('dados_Oslo_Watches.txt','w') as f:
    for n,c,u,e in rows:
        assert '|' not in n+c+u+e
        f.write(f'{n}|{c}|{u.replace(" ","%20")}|{e}\n')
fotos=sum(isfoto(r[2]) for r in rows)
print('linhas',len(rows),'com foto',fotos,'oficiais',len(off),'variantes',sum(len(v) for v in var.values()))
