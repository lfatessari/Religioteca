import sys, openpyxl, time
ENT, SAI = sys.argv[1:3]
t0=time.time(); P=' | Atualizado a partir do post publicado em 30/11/2026: '
H="-"
M63="H trocado de @aesoptourbillonofficialstore para '-' em 30/11/2026: os dois perfis conhecidos da marca, o @aesoptourbillonofficialstore (que estava na planilha) e o @aesoptourbillonstore (ligado no rodapé do site aesoptourbillon.com), abrem como 'página não disponível' no Instagram (conferido duas vezes em 30/11/2026). O post publicado (instagram.com/p/DgX8Pv7Fre4) saiu com '📸 -'. Se a marca voltar a ter um perfil ativo, preencher de novo."
D="Marca chinesa de Guangzhou especializada em relógios com turbilhão a preços acessíveis"
M64="D igual ao ⭐ do post publicado em 30/11/2026 (instagram.com/p/DgX8Pv7Fre4)."
I=("A Aesop conta que sua história começa em 1988, quando o primeiro relógio, numerado \"1988-001\", saiu da Guangzhou Watch Factory. Em 2000, a marca AESOP foi registrada oficialmente em Guangzhou, no sul da China, na mesma época em que nasceu seu primeiro movimento desenvolvido dentro de casa."
"\n\nA empresa se apresenta como uma fabricante completa, que projeta, desenvolve, produz e vende os próprios relógios, com um departamento só para o controle de qualidade. O catálogo se divide em quatro linhas: masculina, feminina, de casais e a de turbilhões, que tem loja oficial própria. A proposta é oferecer o turbilhão, uma das complicações mais admiradas da relojoaria, por um preço acessível: a maioria dos modelos custa até US$ 500."
"\n\nOs mostradores são a marca registrada. Há a série do zodíaco chinês em relevo dourado, cavalos em pintura a nanquim, céus estrelados, o globo terrestre esmaltado e até a Torre de Cantão, cartão-postal da cidade natal. Para quem quer mais, existem versões com dois turbilhões e, no topo, o Triple Tourbillon, de corda manual e com três deles no mesmo mostrador, vendido sob encomenda.")
M65=("I igual à história do post publicado em 30/11/2026 (instagram.com/p/DgX8Pv7Fre4); a história antiga tinha um '[⚠️ verificar dados atuais]' e saiu inteira. Fontes, lidas em 30/11/2026: loja oficial, páginas aesoptourbillon.com/pages/contact-us (1988: primeiro relógio '1988-001' sai da Guangzhou Watch Factory; 2000: marca AESOP registrada em Guangzhou e primeiro movimento próprio; fabricante que projeta, desenvolve, produz e vende; quatro séries: masculina, feminina, casais e turbilhão; departamento de controle de qualidade) e aesoptourbillon.com/pages/contact (este site é a loja oficial da série de turbilhões); perfil da empresa no Alibaba, aesoptourbillon.en.alibaba.com (mesmos fatos de 1988 e 2000); catálogo da loja (products.json em 30/11/2026: 94 relógios, de US$ 333 a US$ 1.799, mediana US$ 499, 75 deles até US$ 500; temas dos mostradores pelos nomes dos produtos: zodíaco, cavalo em nanquim, Star Galaxy, Enamel Earth, Guangzhou Tower; modelos com dois turbilhões 7075 e 7026); página do Triple Tourbillon 7103 (US$ 1.799, pré-venda, corda manual, três turbilhões). Divergência deixada FORA do post: o site aesopvip.com (site de atacado do fabricante) diz 'fundada em 2008 por Yujing'; o post seguiu a versão da loja oficial (1988/2000).")
FOTO="https://aesopvip.com/assets/catalog-configs/7103g/7103g-01.webp"
M66=("Aba Relógios: foto do 'Triple Tourbillon - 7103' trocada pela do aesopvip.com (site do fabricante, 1000 × 1000, sem marca-d'água; foi a usada no post); a antiga (aesoptourbillon.com/cdn/shop/files/1_9be5ecb5-…jpg) tinha a marca-d'água 'www.aesoptourbillon.com'. Só anotado, sem trocar: as fotos da loja dos modelos 7116, 7102, 7033, 7095 e 7106 têm a mesma marca-d'água.")
def snap(p):
    wb=openpyxl.load_workbook(p,read_only=True)
    a=[list(r) for r in wb['Marcas'].iter_rows(max_col=13,values_only=True)]
    b=[list(r) for r in wb['Relógios'].iter_rows(max_col=5,values_only=True)]
    wb.close(); return a,b
m0,r0=snap(ENT)
wb=openpyxl.load_workbook(ENT); m=wb['Marcas']; w=wb['Relógios']
l=[c.row for c in m._cells.values() if c.column==1 and c.value=='Aesop']; assert len(l)==1; la=l[0]
m.cell(la,8).value=H; m.cell(la,4).value=D; m.cell(la,9).value=I
m.cell(la,13).value=(m.cell(la,13).value or '')+P+M63+P+M64+P+M65+P+M66
rows=[c.row for c in w._cells.values() if c.column==1 and c.value=='Aesop' and w.cell(c.row,2).value=='Triple Tourbillon - 7103']
assert len(rows)==1; ro=rows[0]
w.cell(ro,3).value=FOTO
if w.cell(ro,3).hyperlink is not None: w.cell(ro,3).hyperlink.target=FOTO
for c in w._cells.values():
    if c.hyperlink is not None: c.hyperlink.ref=c.coordinate
wb.save(SAI); del wb
m1,r1=snap(SAI)
dm=[(i,j) for i,(a,b) in enumerate(zip(m0,m1)) for j in range(13) if a[j]!=b[j]]
dr=[(i,j) for i,(a,b) in enumerate(zip(r0,r1)) for j in range(5) if a[j]!=b[j]]
print(la,ro,dm,dr)
ok=len(m0)==len(m1) and len(r0)==len(r1) and set(dm)=={(la-1,3),(la-1,7),(la-1,8),(la-1,12)} and set(dr)=={(ro-1,2)} and m1[la-1][8]==I and r1[ro-1][2]==FOTO
print('RESULTADO:','OK' if ok else 'FALHOU',round(time.time()-t0))
