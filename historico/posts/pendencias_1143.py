import sys, openpyxl, time
ENT, SAI = sys.argv[1:3]
t0=time.time(); P=' | Atualizado a partir do post publicado em 06/12/2026: '
MARCA='Aion Watch'
D="Relógios de fibra de carbono impressos em 3D na Itália, com 40 gramas incluindo a pulseira"
M98="D igual ao ⭐ do post publicado em 06/12/2026 (instagram.com/p/DgnS0ukkf6v). A antiga dizia 'menos de 50 gramas com a pulseira'; a página inicial do site oficial (aionwatch.com, lida no navegador em 06/12/2026) diz 'At 40g (including the strap)' e 'The case weighs only 26g'."
I=("A Aion nasceu como projeto em 2019, pelas mãos do designer Francesco Perusi, e virou marca oficialmente em 2021. A ideia era levar ao pulso materiais compostos e tecnologias pouco comuns na relojoaria. O primeiro modelo, o Pure Element, foi lançado no Kickstarter em outubro de 2020; a campanha bateu a meta, a produção começou e os relógios chegaram aos clientes em abril de 2021. Poucos meses depois, a marca, que fica em Verona, estreou na feira Watches of Italy, no Museu Orsi, em Tortona."
"\n\nCaixa, aro e fundo são impressos um a um em 3D, camada por camada, com um polímero natural (PLA) carregado de fibras de carbono, material que a marca chama de AionComposite. Como a impressão é aditiva, dá para desenhar o interior da peça com uma trama em colmeia, que a Aion diz ser patenteada: a caixa pesa 26 gramas e o relógio inteiro, com a pulseira, 40. Segundo a marca, ele também passou por testes de temperatura a -196 °C, em nitrogênio líquido."
"\n\nA linha atual se chama Puro Elemento, sempre com 40 mm. O Mark 3 usa o automático Seiko NH35A e uma pulseira ultraleve com a mesma textura guilloché do mostrador, e também sai em versão suíça, com o Sellita SW-200. Os GMT Ultravioletto, Shadow e Abisso trazem o Seiko NH34, com segundo fuso horário. A Luce tem a caixa de PLA com pós fotoluminescentes, que brilha no escuro, e o GMT Turchese foi uma peça única, com caixa turquesa. Os preços vão de 359 a 619 euros.")
M99=("I igual à história do post publicado em 06/12/2026 (instagram.com/p/DgnS0ukkf6v). A antiga sai inteira (dizia caixa de cerca de 36 gramas e relógio abaixo de 50 gramas, que não batem com o site). Fontes, do site oficial aionwatch.com lido no navegador em 06/12/2026: Who we are (/company-profile: projeto em 2019, marca em 2021, fundada pelo designer Francesco Perusi; Pure Element no Kickstarter em outubro de 2020, entrega em abril de 2021; feira Watches of Italy no Museu Orsi, em Tortona; trama interna hexagonal; 'Aion Watch di Perusi Francesco, Via San Rocco 8/A, Verona'); página inicial ('The world's first 3D printed carbon fiber watch'; 40 g com a pulseira; caixa de 26 g; 'patented internal honeycomb structure'; testes até -196° com nitrogênio líquido; feito na Itália em fibra de carbono e PLA); Details (/dettagli: 40 mm; Seiko NH35A e Sellita SW-200 Swiss made); páginas de produto (Mark 3: AionComposite, NH35A, safira ou mineral, 3 ATM, pulseira PU com efeito guilloché como o mostrador, aro à escolha Standard 3D, Stainless Steel ou Carbon TSC; GMT: Seiko NH34 com segundo fuso, safira, 5 ATM; Luce: PLA com pós fotoluminescentes, mostrador guilloché, NH35A, 5 ATM; Pezzo Unico GMT Turchese: peça única, primeiro GMT da Aion com caixa turquesa); preços da loja de € 359 (Mark 3) a € 619 (Swiss Mark 3).")
M100=("Aba Relógios: foto de 'Puro Elemento Mark II Blu' trocada (antes o link da ficha da Faire) pela foto da galeria da página inicial do site oficial usada no post (7403ca_97ace65f….png). "
"Item 101 (todas as fotos que faltam) não feito em 06/12/2026 (v1143): nesta execução nenhuma ferramenta conseguiu abrir aionwatch.com, o Kickstarter nem o Instagram (todas recusadas, Firecrawl sem créditos, site fora dos buscadores); Pure Element de 1ª geração segue com o link da campanha; Mark II Black/White mantidos; cores da Luce e Notte Turchese ficam para uma execução que consiga abrir o site.")
FOTOS={'Puro Elemento Mark II Blu':('faire.com/it/product/p_9yu9ha9h98','https://static.wixstatic.com/media/7403ca_97ace65fdd984b49890d2636e1231b45~mv2.png',
  " Foto da galeria da página inicial do site oficial; o site não põe nome na foto, identificada pelos parafusos do aro e pela coroa de aço, iguais aos do Mark II Black.")}
def snap(p):
    wb=openpyxl.load_workbook(p,read_only=True)
    a=[list(r) for r in wb['Marcas'].iter_rows(max_col=13,values_only=True)]
    b=[list(r) for r in wb['Relógios'].iter_rows(max_col=5,values_only=True)]
    wb.close(); return a,b
m0,r0=snap(ENT); print('snap',round(time.time()-t0),flush=True)
wb=openpyxl.load_workbook(ENT); m=wb['Marcas']; w=wb['Relógios']; print('load',round(time.time()-t0),flush=True)
l=[c.row for c in m._cells.values() if c.column==1 and c.value==MARCA]; assert len(l)==1; la=l[0]
m.cell(la,4).value=D; m.cell(la,9).value=I
m.cell(la,13).value=(m.cell(la,13).value or '')+P+M98+P+M99+P+M100
ros={}
for nome,(antigo,novo,carac) in FOTOS.items():
    rows=[c.row for c in w._cells.values() if c.column==1 and c.value==MARCA and w.cell(c.row,2).value==nome]
    assert len(rows)==1,(nome,rows); ro=rows[0]
    assert antigo in (w.cell(ro,3).value or ''), w.cell(ro,3).value
    w.cell(ro,3).value=novo
    if w.cell(ro,3).hyperlink is not None: w.cell(ro,3).hyperlink.target=novo
    w.cell(ro,5).value=(w.cell(ro,5).value or '').rstrip()+carac
    ros[ro]=novo
for c in w._cells.values():
    if c.hyperlink is not None: c.hyperlink.ref=c.coordinate
wb.save(SAI); del wb
m1,r1=snap(SAI)
dm=[(i,j) for i,(a,b) in enumerate(zip(m0,m1)) for j in range(13) if a[j]!=b[j]]
dr=[(i,j) for i,(a,b) in enumerate(zip(r0,r1)) for j in range(5) if a[j]!=b[j]]
print(la,ros,dm,dr)
ok=len(m0)==len(m1) and len(r0)==len(r1) and set(dm)=={(la-1,3),(la-1,8),(la-1,12)} and set(dr)=={(r-1,j) for r in ros for j in (2,4)} and m1[la-1][8]==I and m1[la-1][3]==D and all(r1[r-1][2]==v for r,v in ros.items())
print('RESULTADO:','OK' if ok else 'FALHOU',round(time.time()-t0))
