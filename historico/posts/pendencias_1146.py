import sys, openpyxl, time
ENT, SAI = sys.argv[1:3]
t0=time.time(); P=' | Atualizado a partir do post publicado em 06/12/2026: '
MARCA='Airain'
E=5; F=20571
D="Marca francesa de 1934 que equipava pilotos militares com o cronógrafo flyback Type 20, de volta desde 2020"
I_raw="""A Airain foi fundada em 1934 pela família Dodane. Nos anos 1950 e 1960, esteve entre os poucos fornecedores, ao lado da Breguet e da própria Dodane, do Type 20, a especificação do Ministério da Defesa francês para os cronógrafos dos pilotos. O segredo era a função flyback: com um único toque, o piloto zerava e reiniciava a contagem, sem perder tempo. O Type 20 original tinha caixa de 38 mm, mostrador preto luminoso e corda manual, e precisava aguentar mais de 300 reinícios sem falhar. Em 1956, o ministério pediu uma versão mais resistente e fácil de manter, o Type 21, e em 1962 a marca mergulhou com o Sous-Marine e sua coroa Parmentier. ¶ Depois de relançar a Lebois & Co em 2014, a equipe atual comprou a Airain de um empresário francês e voltou a juntar as duas marcas, como em 1934. A volta veio em 2020, com o Type 20, fiel ao modelo dos anos 1950: cronógrafo de corda manual com roda de colunas, flyback e luneta de contagem. O Type 21 moderno nasceu de um exemplar dos anos 1960 que reapareceu num leilão da Sotheby's em 2021. A marca também voltou ao pulso dos pilotos do exército francês, com uma peça feita para o esquadrão de helicópteros EHRA 3. ¶ Hoje a família inclui o Type 20 em várias versões, como o ACE, o Furtivité e o "Up in the Air", e o novo Type 20 70 Ans, de mostrador azul e fundo transparente, cujo primeiro lote esgotou. O Sous-Marine voltou com coroa Parmentier, 200 metros de resistência à água e luneta de mergulho, inclusive na versão Lollipop, criada junto com a comunidade de fãs. O Voyageur GMT teve 320 peças. Na loja, os preços vão de 2.250 euros, no Sous-Marine, a 4.650 euros, no Type 20 70 Ans."""
I="\n\n".join(p.strip() for p in I_raw.split('¶'))
M102="E e F refeitos com os preços do site oficial (Store API da loja airain.com, lida em 06/12/2026, em euros): Type 20 70 Ans 4.650; Type 20 ACE, Type 20 Furtivité e Type 20 'Up in the Air' 4.400; Type 20 e Type 21 4.150; Sous-Marine Ocean Green, Tropical, Faded Black e Deep Blue e Sous-Marine Re-Edition DNA Strand e Lollipop 2.250 cada; Voyageur GMT 721.432 e 721.419 esgotados e sem preço, fora da média. Média de 12 modelos = € 3.304,17 × 6,2257 = R$ 20.571, faixa 5. A F antiga (R$ 16.602, faixa 4) usava preços do revendedor Chronofactum, de quando o site não mostrava preços. O post publicado em 06/12/2026 saiu com faixa 5, aprovada pelo usuário."
M103="D igual ao ⭐ do post publicado em 06/12/2026 (instagram.com/p/DgnbnIBkZEA)."
M104="I igual à história do post publicado em 06/12/2026 (instagram.com/p/DgnbnIBkZEA), com fatos do site oficial airain.com (história da marca e páginas de produto, lidas no navegador em 06/12/2026) e do Instagram oficial @airain. Saem da I antiga três pontos que o site e o Instagram oficiais não confirmam: Auricoste e Vixa como fornecedoras do Type 20 (o site cita a Breguet e a Dodane), o nome do dono atual (Tom van Wijlick) e o movimento da Manufacture AMT."
M105="Aba Relógios: foto de 'Type 20 70 Ans - 421.702' trocada (antes .../2025/10/Type-20-70-ANS-421.702-soldier-website.jpg) pela foto que o site oficial usa desde outubro de 2026, a do post."
MOD='Type 20 70 Ans - 421.702'
OLD='https://www.airain.com/wp-content/uploads/2025/10/Type-20-70-ANS-421.702-soldier-website.jpg'
NEW='https://www.airain.com/wp-content/uploads/2026/10/Type-20-70-ANS-soldier.jpg'
def snap(p):
    wb=openpyxl.load_workbook(p,read_only=True)
    a=[list(r) for r in wb['Marcas'].iter_rows(max_col=13,values_only=True)]
    b=[list(r) for r in wb['Relógios'].iter_rows(max_col=5,values_only=True)]
    wb.close(); return a,b
m0,r0=snap(ENT); print('snap',round(time.time()-t0),flush=True)
wb=openpyxl.load_workbook(ENT); m=wb['Marcas']; w=wb['Relógios']; print('load',round(time.time()-t0),flush=True)
l=[c.row for c in m._cells.values() if c.column==1 and c.value==MARCA]; assert len(l)==1; la=l[0]
assert m.cell(la-1,1).value=='Aion Watch'
assert m.cell(la,5).value==4 and m.cell(la,6).value==16602
m.cell(la,5).value=E; m.cell(la,6).value=F; m.cell(la,4).value=D; m.cell(la,9).value=I
m.cell(la,13).value=(m.cell(la,13).value or '')+P+M102+P+M103+P+M104+P+M105
rows=[c.row for c in w._cells.values() if c.column==1 and c.value==MARCA and w.cell(c.row,2).value==MOD]
assert len(rows)==1,rows; ro=rows[0]
assert w.cell(ro,3).value==OLD, w.cell(ro,3).value
w.cell(ro,3).value=NEW
if w.cell(ro,3).hyperlink is not None: w.cell(ro,3).hyperlink.target=NEW
for c in w._cells.values():
    if c.hyperlink is not None: c.hyperlink.ref=c.coordinate
wb.save(SAI); del wb
m1,r1=snap(SAI)
dm=[(i,j) for i,(a,b) in enumerate(zip(m0,m1)) for j in range(13) if a[j]!=b[j]]
dr=[(i,j) for i,(a,b) in enumerate(zip(r0,r1)) for j in range(5) if a[j]!=b[j]]
print(la,ro,dm,dr)
ok=len(m0)==len(m1) and len(r0)==len(r1) and set(dm)=={(la-1,3),(la-1,4),(la-1,5),(la-1,8),(la-1,12)} and dr==[(ro-1,2)] and m1[la-1][8]==I and m1[la-1][3]==D and r1[ro-1][2]==NEW
print('RESULTADO:','OK' if ok else 'FALHOU',round(time.time()-t0))
