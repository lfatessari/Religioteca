import json,re
d=json.load(open('/home/claude/religioteca/historico/praesidus_loja_oficial_2026-12-08.json'))
EXC=re.compile(r'Strap|Bracelet|NATO|Roll|Coin|Manual|Kit|VIGIL|Clicker|Lighter|Collector.s Box$|Commemorative Box|Bud & Diz - Collector',re.I)
rows=[]
REN={'a-11-type-44-watch-observer':'Praesidus x T.W.O. A-11 Type 44 – colaboração The Watch Observer, edição limitada de 250 peças','c-47-a-11-skytrain-aluminum-patina':'C-47 D-DAY - Aluminum Patina – edição limitada de 500 peças','c-47-d-day-aluminum-gray':'C-47 D-DAY - Aluminum Gray – edição limitada de 500 peças','c-47-d-day-olive-green':'C-47 D-DAY - Olive Green – edição limitada de 500 peças','round-canopy-parachute-team-usa':'A-11 RCPT USA – colaboração Round Canopy Parachute Team USA, edição limitada de 50 peças','82nd-airborne-a-11-gift-set':'82nd Airborne A-11 Christmas Gift Set – edição limitada de 200 conjuntos numerados','tom-rice-hand-painted-dial-edition':'Tom Rice Hand-Painted Dial Edition – 5º aniversário, edição limitada de 120 peças','americana-pipedream':'Americana Pipedream x Praesidus (Rec Spec) – colaboração Americana Pipedream','a-11-marston-mat-1':'A-11 Marston Mat – edição limitada (D-Day)','a-11-psy-war':'A-11 PSYWAR (Mk.1) – edição limitada para os grupos de PsyOp do Exército dos EUA'}
def code(skus):
    s=[x for x in skus if x]
    if not s: return ''
    s=list(dict.fromkeys(s))
    if len(s)==1: return s[0]
    toks=[x.split('-') for x in s]
    pre=[]
    for z in zip(*toks):
        if len(set(z))==1: pre.append(z[0])
        else: break
    if len(pre)>=4: return '-'.join(pre)
    return s[0]
for x in d:
    if x['tipo'] not in ('Watch','','Chronograph','Dive Watch'): continue
    t=x['titulo']
    if EXC.search(t) and 'Vince Speranza' not in t: continue
    if x['handle'] in('a-11-lmuv-raw-steel-copy',): continue
    nome=t.replace('Praesidus MONTAR','MONTAR').replace('  ',' ').strip()
    nome=REN.get(x['handle'],nome)
    c=code(x['skus'])
    pr=x['preco']
    e=f"Preço na loja oficial: US$ {pr}." if pr and pr!='0.00' else ''
    sk=[s for s in dict.fromkeys(x['skus']) if s]
    if len(sk)>1: e+=f" Variantes (pulseira/tamanho): {', '.join(sk)}."
    e+=f" Página: praesidus.com/products/{x['handle']} (lançada na loja em {x['criado']})."
    rows.append([nome,c,x['imagem'],e.strip()])
import sys
extra=open('/home/claude/trabalho/extras_praesidus.txt').read().splitlines() if len(sys.argv)>1 else []
out=open('/home/claude/trabalho/dados_Praesidus.txt','w')
for r in rows: out.write('|'.join(v.replace('|','/') for v in r)+'\n')
for l in extra:
    if l.strip(): out.write(l+'\n')
print(len(rows),'da loja;',len(extra),'extras')
