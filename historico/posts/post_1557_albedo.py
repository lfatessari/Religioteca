"""v1557 (pedido do usuário, 29/12/2026: "deixe tudo redondinho com a planilha, com a lista de pendências"):
itens 172 a 176 do post da Albedo Watches (I, J, F, L e M na aba Marcas; coluna E das 4 linhas na aba Relógios).
Uso: python3 historico/posts/post_1557_albedo.py ENTRADA SAIDA"""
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
ENT,SAI=sys.argv[1:3]; t0=time.time(); N='Albedo Watches'
I="""O primeiro relógio do criador da Albedo foi um Orient Bambino rosé, de números romanos. Ele guarda a peça até hoje, mas lembra bem do que deu errado: o vidro de acrílico riscou fácil e a pulseira de couro se gastou cedo. Ficou a pergunta: por que um relógio acessível precisa ser descartável? Em 2022, em Horst, na Holanda, ele resolveu responder com uma marca própria. Logo depois, o irmão, Sarkis, e o melhor amigo, Qais, entraram no projeto.

O primeiro ano foi dedicado ao desenho do Albedo 1901, um cronógrafo de estilo antigo, com números romanos e um ponteiro azul. Em 2023 veio a escolha do coração do relógio: o ST-1901, um movimento de corda manual com um regulador dourado em forma de pescoço de cisne. Para as pulseiras, a marca procurou artesãos italianos. Antes de ficar pronto, o 1901 ainda passou por testes de uso no dia a dia.

Em 2026 chegou a Solaris, mais esportiva: um cronógrafo de aço de 39 mm, com resistência de 100 metros, em azul, prata e preto. O movimento é meca-quartzo, que junta a precisão da bateria ao toque de um cronógrafo mecânico. E aquele vidro que riscava ficou para trás: nos dois modelos, a Albedo usa safira."""
J="""Albedo 1901 Chronograph (A1901) — cronógrafo mecânico de corda manual ST-1901, 40 mm, 50 m; 499,99 €

Solaris Black, Blue e Silver (SOL150BLK, SOL150B, SOL150SL) — meca-quartzo VK63, 39 mm, 100 m; 249,99 € com pulseira de aço, couro ou microfibra, 229,99 € com borracha e 349,99 € no conjunto"""
L='Não – albedowatches.com abriu normalmente no navegador (Chrome) em 29/12/2026, inclusive products.json'
M=" | Atualizado a partir do post publicado em 29/12/2026: Post da Albedo publicado em 29/12/2026 (instagram.com/p/Dhh3s65Fg0a); I = história do post, 3 parágrafos. Fontes: página About us, loja e products.json de albedowatches.com e os 73 posts do @albedowatches. O 'lançado em 2024' do Albedo 1901 saiu: o site diz só que 2024 foi o ano dos testes, e a pré-venda aparece em 2025 no uhrforum.de; ano de lançamento a confirmar. Fundação 2022 pelo site (o Microbrand Atlas diz 2021). Preços de 29/12/2026: o site mostra 15% menos para o Brasil (424,99 € no 1901; Solaris 212,49, 195,49 e 297,49 €); J traz os preços cheios e F os do Brasil (média de 265,62 € × 6,05). Pulseira de aço da Solaris esgotada nas três cores em 29/12/2026. K continua vazia: o site escreve o nome em texto e o logo (símbolo + ALBEDO, prata sobre preto) só existe na foto de perfil do Instagram, cujo endereço expira. Catálogo conferido: os 4 relógios da loja são os da aba Relógios."
S='Lançado em março de 2026; 229,99 € a 349,99 € conforme a pulseira.'
T={'Albedo 1901 Chronograph - A1901':'Cronógrafo mecânico de corda manual Seagull ST-1901 (roda de colunas) com regulador pescoço de cisne dourado, reserva de 48 h. Caixa de aço 316L polido de 40 mm, 50 mm entre as alças, safira abaulada, fundo de vidro, 50 m. Mostrador preto texturizado com algarismos romanos em BGW9. Primeiro modelo da marca; 499,99 €.',
'Solaris Black - SOL150BLK':'Cronógrafo meca-quartzo VK63. Caixa de aço 316L de 39 mm, luneta escovada com taquímetro, safira, 100 m, BGW9. Mostrador preto. '+S,
'Solaris Blue - SOL150B':'Cronógrafo meca-quartzo VK63. Caixa de aço 316L de 39 mm, safira, 100 m, BGW9. Mostrador azul raiado (sunburst) com submostradores azurados. '+S,
'Solaris Silver - SOL150SL':'Cronógrafo meca-quartzo VK63. Caixa de aço 316L de 39 mm, safira, 100 m, BGW9. Mostrador prateado raiado. '+S}
def snap(p):
    wb=openpyxl.load_workbook(p,read_only=True); o={}
    for ws in wb.worksheets:
        n={'Marcas':13,'Relógios':5}.get(ws.title,12)
        o[ws.title]=[tuple(r) for r in ws.iter_rows(max_col=n,values_only=True)]
    wb.close(); return o
def links(ws): return {c.coordinate:c.hyperlink.target for c in ws._cells.values() if c.hyperlink is not None}
s0=snap(ENT); wb=openpyxl.load_workbook(ENT); m=wb['Marcas']; w=wb['Relógios']; lk0=[links(m),links(w)]
la=[i for i,r in enumerate(s0['Marcas'],1) if r[0]==N]; assert len(la)==1; la=la[0]
v=s0['Marcas'][la-1]; assert v[5]==2227 and v[4]==2 and v[8].startswith('"Honest Horology') and not v[11],v
m.cell(la,9).value=I; m.cell(la,10).value=J; m.cell(la,6).value=1607
c=m.cell(la,12); c.value=L; c._style=copy.copy(m.cell(la,11)._style)
m.cell(la,13).value=v[12]+M
prev={('Marcas',la,k) for k in 'FIJLM'}; n=0
for i,r in enumerate(s0['Relógios'],1):
    if r[0]==N: w.cell(i,5).value=T[r[1]]; prev.add(('Relógios',i,'E')); n+=1
assert n==4,n
for ws in (m,w):
    for c in ws._cells.values():
        if c.hyperlink is not None: c.hyperlink.ref=c.coordinate
wb.save(SAI); del wb,m,w
s1=snap(SAI); ok=list(s0)==list(s1); dif=set()
for t in s0:
    ok&=len(s0[t])==len(s1[t])
    dif|={(t,i+1,'ABCDEFGHIJKLM'[j]) for i,(a,b) in enumerate(zip(s0[t],s1[t])) if a!=b for j in range(len(a)) if a[j]!=b[j]}
ok&=dif==prev
wb=openpyxl.load_workbook(SAI); ok&=lk0==[links(wb['Marcas']),links(wb['Relógios'])]
print('células mudadas:',sorted(dif)); print('RESULTADO:','OK' if ok else 'FALHOU',round(time.time()-t0),'s')
