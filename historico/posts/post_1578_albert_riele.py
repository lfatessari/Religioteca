"""v1578 (item 5 da tarefa agendada, pendências 177 a 183 do post da Albert Riele, 30/12/2026):
D, E, F, I e M na aba Marcas; 45 relógios novos logo abaixo do bloco da marca e 1 nome mudado na aba Relógios.
Uso: python3 historico/posts/post_1578_albert_riele.py ENTRADA SAIDA"""
import sys,time,copy,openpyxl
from openpyxl.packaging.relationship import RelationshipList as _RL
_g=_RL.get
def _r(self,k):
    d=self.__dict__.get('_idx')
    if d is None or len(d)!=len(self):
        d={}
        for r in self: d.setdefault(r.Id,r)
        self.__dict__['_idx']=d
    return d[k] if k in d else _g(self,k)
_RL.get=_r
ENT,SAI=sys.argv[1:3]; t0=time.time(); N='Albert Riele'
D="Marca suíça registrada em 1881 e relançada em 2013 pelos donos da rede polonesa de joalherias Apart, com relógios clássicos Swiss Made, movimentos Ronda, ETA e Sellita e preços acessíveis"
I="""Rudolf Albert German Riehle nasceu em 1839, em Reichenbach, no sul da Alemanha. No início da década de 1860, mudou-se para La Chaux-de-Fonds, na Suíça, onde trabalhou como relojoeiro e, mais tarde, deu aulas na escola de relojoaria da cidade por mais de 25 anos. Em setembro de 1881, registrou como marca de relógios de bolso o nome que já usava em francês: R. Albert Rielé.

Em 1886, foi um dos poucos produtores premiados numa exposição de relógios em La Chaux-de-Fonds, e seus movimentos receberam certificados de primeira classe nos testes de precisão da época. Em 1903, aos 64 anos, Albert entregou a empresa ao filho Julien, que a levou para Genebra. Mas a produção em massa mudou o mercado, e a fabricação acabou interrompida.

O nome voltou em 2013, pelas mãos dos donos da Apart, a maior rede de joalherias da Polônia. Em 2016, a marca festejou 135 anos, o mesmo número de peças da edição limitada de relógios de bolso Family 1881. E a família segue presente nas coleções: Concerto, Premiere e Gala têm nomes inspirados na paixão pela música de Louisa, a filha pianista de Albert."""
M="Post publicado em 30/12/2026 (instagram.com/p/DhkUbumlU9W). Fontes: albertriele.ch/en/p/brand (história), apart.eu/world/company/company-history (relançamento em 2013 pelos donos da Apart; a versão antiga citava o grupo R2 Trade, sem fonte), apart.eu/watches/albert-riele (loja oficial, 138 relógios, preços em euros). A coluna C fica com La Chaux-de-Fonds, a cidade de origem; o endereço no Instagram da marca é Sarnen. O Instagram mostra um cronógrafo Premiere preto com ouro rosé que não está na loja em 30/12/2026: possível novidade, a confirmar."
REL="""18629 | Premiere automático masculino - 143GA04-SC22I-RB | 1209
18047 | Concerto automático masculino - 148GA04-SM22I-SM | 1269
18045 | Concerto automático masculino - 148GA04-SP66I-LN | 1189
18048 | Concerto automático masculino - 148GA04-SS11I-SS | 1209
18046 | Concerto automático masculino - 148GA04-SY99I-SY | 1299
17632 | Premiere quartzo masculino - 260GQ33-SP63I-LT | 809
17633 | Premiere quartzo masculino - 260GQ33-SS13I-SS | 839
17634 | Premiere quartzo masculino - 360GQ05-SP63I-LN | 849
17635 | Premiere quartzo masculino - 360GQ05-SS09I-LB | 799
17636 | Premiere quartzo masculino - 360GQ15-SM63I-SS | 899
17637 | Premiere quartzo masculino - 360GQ15-SS13I-LB | 799
17638 | Premiere quartzo masculino - 735GQ07-SS21I-SS | 1049
17639 | Premiere quartzo masculino - 735GQ07-SY33I-SY | 1129
14850 | Concerto quartzo masculino - 255GQ02-SP22I-LN | 539
14851 | Concerto quartzo masculino - 255GQ02-SS08I-SS | 539
14852 | Concerto quartzo masculino - 255GQ02-SS09I-LB | 479
14853 | Concerto quartzo masculino - 255GQ02-SS33I-SS | 539
14854 | Concerto quartzo masculino - 255GQ02-SS66I-LB | 479
14855 | Concerto quartzo masculino - 255GQ02-SY99I-SY | 619
14856 | Concerto quartzo feminino - 255LQ30-SS08I-SS | 539
14857 | Concerto quartzo feminino - 255LQ30-SS33I-SS | 539
14858 | Concerto quartzo feminino - 255LQ30-SS55I-SS | 539
14859 | Concerto quartzo feminino - 255LQ30-SY55I-SY | 619
14860 | Concerto quartzo feminino - 255LQ30-SY99I-SY | 619
14206 | Gala quartzo feminino - 059LQ29-SM33D-SM | 749
14207 | Gala quartzo feminino - 059LQ29-SS33D-SS | 699
14242 | Gala quartzo feminino - 059LQ29-SS55D-SS | 699
14209 | Gala quartzo feminino - 059LQ29-SS66D-SS | 699
14210 | Gala quartzo feminino - 059LQ29-SY33D-SY | 779
14243 | Gala quartzo feminino - 059LQ29-SY62D-SY | 779
13864 | Premiere quartzo masculino - 735GQ07-SP77I-LN | 1019
13351 | Family 1881 automático masculino - 247GA04-SS11M-KZ | 1109
4530 | Concerto quartzo unissex - 018UQ19-SS33I-SS | 659
4870 | Family 1881 quartzo masculino - 321GQ13-SY33R-LN | 709
4146 | Family 1881 automático masculino - 522GA14-SS11A-LB-K1 | 3739
4147 | Family 1881 automático masculino - 522GA14-SS33A-LB-K1 | 3739
3313 | Premiere quartzo masculino - 505GQ06-SB11A-CB-K1 | 929
3538 | Premiere quartzo masculino - 302GQ05-SB13I-LB-K1 | 899
5345 | Premiere quartzo masculino - 302GQ05-SS23I-LB-K1 | 849
4142 | Premiere quartzo feminino - 513LQ03-SS11D-TB-K1 | 1479
3257 | Concerto quartzo feminino - 206LQ02-SS22I-LB | 439
4023 | Gala quartzo feminino - 014LQ08-SS88D-TN | 669
4133 | Gala quartzo feminino - 128LQ16-SSD33D-TT | 2389
4123 | Gala quartzo feminino - 125LQ16-SS11M-LB | 539
4898 | Challenger quartzo masculino - 533GQ21-SS1RI-RR | 1349"""
V="Challenger automático masculino - 343GA23-SS66I-RT-K1"
NV="Challenger GMT automático masculino – edição limitada - 343GA23-SS66I-RT-K1"
def snap(p):
    wb=openpyxl.load_workbook(p,read_only=True); o={}
    for ws in wb.worksheets:
        o[ws.title]=[tuple(r) for r in ws.iter_rows(max_col={'Marcas':13,'Relógios':5}.get(ws.title,12),values_only=True)]
    wb.close(); return o
def links(ws): return {(c.row,c.column):c.hyperlink.target for c in ws._cells.values() if c.hyperlink is not None}
s0=snap(ENT); wb=openpyxl.load_workbook(ENT); m=wb['Marcas']; w=wb['Relógios']; lk0=[links(m),links(w)]
print('mescladas',len(w.merged_cells.ranges),'CF',len(w.conditional_formatting),'DV',len(w.data_validations.dataValidation),'tabelas',len(w.tables),'filtro',w.auto_filter.ref,'alturas',len(w.row_dimensions))
la=[i for i,r in enumerate(s0['Marcas'],1) if r[0]==N]; assert la==[79],la; la=79
v=s0['Marcas'][la-1]; assert v[4]==2 and v[5]==3000 and not v[12],v
for col,val in ((4,D),(5,3),(6,6000),(9,I),(13,M)): m.cell(la,col).value=val
m.cell(la,13)._style=copy.copy(m.cell(la,11)._style)
linhas=[i for i,r in enumerate(s0['Relógios'],1) if r[0]==N]; ult=max(linhas)
refs={(s0['Relógios'][i-1][1] or '').split(' - ')[-1].strip() for i in linhas}
novas=[]
for l in REL.splitlines():
    num,nome,pr=[x.strip() for x in l.split(' | ')]; ref=nome.split(' - ')[-1]
    if ref in refs: print('já existe, pulada:',ref); continue
    refs.add(ref); novas.append((N,nome,f'https://s1.apart.pl/products/watches/packshot/{num}/apart-{ref.lower()}--0.jpg',None,f'Preço cheio na loja oficial Apart: {pr} euros (30/12/2026).'))
k=len(novas); print('novas',k,'depois da linha',ult)
iv=[i for i in linhas if s0['Relógios'][i-1][1]==V]; assert len(iv)==1; w.cell(iv[0],2).value=NV
# desce k linhas tudo o que está abaixo do bloco (células inteiras, com estilo e link)
desce=sorted((x for x in w._cells if x[0]>ult),reverse=True); tmp={}
for x in desce:
    c=w._cells.pop(x); c.row+=k; tmp[(c.row,c.column)]=c
w._cells.update(tmp)
alt={r:d for r,d in w.row_dimensions.items() if r>ult}
for r in alt: del w.row_dimensions[r]
for r,d in alt.items():
    d.index=r+k; w.row_dimensions[r+k]=d
st=[copy.copy(w._cells[(ult,c)]._style) for c in (1,2,3)]
for j,l in enumerate(novas,ult+1):
    for col,val in enumerate(l,1):
        if val is None: continue
        c=w.cell(j,col); c.value=val; c._style=copy.copy(st[min(col,3)-1] if col<4 else st[1])
        if col==3: c.hyperlink=val
w._cells=dict(sorted(w._cells.items()))
for ws in (m,w):
    for c in ws._cells.values():
        if c.hyperlink is not None: c.hyperlink.ref=c.coordinate
wb.save(SAI); del wb,m,w
s1=snap(SAI)
e=dict(s0); mm=list(s0['Marcas']); l=list(mm[la-1]); l[3],l[4],l[5],l[8],l[12]=D,3,6000,I,M; mm[la-1]=tuple(l); e['Marcas']=mm
rr=list(s0['Relógios']); l=list(rr[iv[0]-1]); l[1]=NV; rr[iv[0]-1]=tuple(l); e['Relógios']=rr[:ult]+novas+rr[ult:]
ok=True
for t in s0:
    ig=len(e[t])==len(s1[t]) and all(a==b for a,b in zip(e[t],s1[t])); print(t,'como esperado:',ig); ok&=ig
esp={((r+k) if r>ult else r,c):u for (r,c),u in lk0[1].items()}; esp.update({(ult+1+j,3):n[2] for j,n in enumerate(novas)})
wb=openpyxl.load_workbook(SAI); a,b=links(wb['Marcas'])==lk0[0],links(wb['Relógios'])==esp; print('links',a,b); ok&=a and b
print('linhas da marca agora',sum(r[0]==N for r in s1['Relógios'])); print('RESULTADO:','OK' if ok else 'FALHOU',round(time.time()-t0),'s')
