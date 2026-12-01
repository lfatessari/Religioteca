import sys, openpyxl, time
ENT, SAI = sys.argv[1:3]
t0=time.time(); P=' | Atualizado a partir do post publicado em 01/12/2026: '
MARCA='Aether'
D="Relógios sociais de corda manual desenhados nos EUA e feitos na Alemanha, com pulseiras artesanais da Stone Creek Straps"
M70="D igual ao ⭐ do post publicado em 01/12/2026 (instagram.com/p/DgbEfrJkdF1)."
I=("A Æther Watch Co. nasceu em 2012 em Phoenix, no Arizona, como uma extensão da Stone Creek Straps, oficina de pulseiras feitas à mão: foram os donos da Stone Creek que criaram a marca de relógios. A proposta cabe em uma frase da própria Æther: relógios desenhados nos Estados Unidos e feitos na Alemanha, usando apenas componentes suíços e alemães."
"\n\nO modelo principal é o AE01, um relógio social de 42 mm com caixa de aço 316L feita em Pforzheim, na Alemanha, cristal de safira na frente e no fundo e resistência à água de 5 ATM. Por dentro vai o ETA 6498 (o antigo Unitas), de corda manual, com 17 rubis, 46 horas de reserva de marcha, decoração Côtes de Genève e parafusos azulados pelo calor. O site oficial lista quatro mostradores, Sun-Brushed Anthracite, Sun-Brushed Brown, Matte Black e Silver, a US$ 1.350, e há também uma versão rose gold."
"\n\nA peça mais especial é a Æther by Benzinger, edição limitada a 25 relógios numerados, feita com o gravador alemão Jochen Benzinger. A platina de 3/4 é recortada à mão e rodiada, a ponte do balanço é gravada à mão e banhada a ouro rosé, e o fundo da caixa também recebe gravação manual. Cada relógio é montado na oficina do próprio Benzinger e chega com pulseira feita conforme o pedido do comprador. As pulseiras, claro, vêm da Stone Creek Straps, em couros como jacaré, lagarto, cobra, bezerro e bisão.")
M71=("I igual à história do post publicado em 01/12/2026 (instagram.com/p/DgbEfrJkdF1). Saíram da história antiga: o mostrador 'carmim' (o site oficial lista quatro mostradores: Sun-Brushed Anthracite, Sun-Brushed Brown, Matte Black e Silver), a faixa 'US$ 1.350 a US$ 1.500' (ficou o preço do site oficial, US$ 1.350), o preço do Benzinger, a frase 'desde meados da década de 2010 a marca não apresentou novos modelos' e o aviso sobre a Aether Apparel (continua valendo e já está nesta M). Fontes: site oficial, lido em 01/12/2026 no Chrome do usuário; ele só abre em http://www.aetherwatches.com/ (em https o navegador mostra erro de certificado, e por isso a leitura automática falha): página ae01.html (42 mm, aço 316L, safira na frente e no fundo, 5 ATM, ETA 6498 de corda manual com 17 rubis, Côtes de Genève, 46 h de reserva de marcha, parafusos azulados; os quatro mostradores; 'Price: $1350'; '100% Swiss and German components'), página benzinger.html (edição limitada com Jochen Benzinger, 25 peças numeradas, platina 3/4 recortada à mão e rodiada, fundo gravado à mão, montagem na oficina de Benzinger, pulseira conforme o pedido do comprador) e página straps.html (pulseiras feitas à mão pela Stone Creek Straps: jacaré, lagarto, cobra, bezerro, bisão). Worn & Wound, 16/04/2013 (fundada pelos donos da Stone Creek Straps; caixa feita em Pforzheim; versão rose gold; no Benzinger, ponte do balanço gravada e banhada a ouro rosé). aBlogtoWatch, 11/09/2015 (Phoenix, Arizona; 2012, como extensão da Stone Creek Straps). Bio do Instagram oficial ('designed in the USA and made in Germany using 100% Swiss and German components'). H conferida: @aetherwatches existe, 224 posts, o último de 18/06/2017. Só anotado, sem pedido do usuário: a linha 'AE01 Crimson' da aba Relógios é provavelmente o mesmo mostrador da 'AE01 Sun-Brushed Brown' (o site oficial mostra um mostrador vermelho-acastanhado e lista o nome Sun-Brushed Brown; a Worn & Wound de 2013 falava em 'crimson'); o post usou o nome do site e a linha Crimson não foi mexida. A coluna J ainda cita 'carmim' (não mudou).")
K="https://lh4.ggpht.com/6frKKV69iVXRkUQS5JST3Rc75PO3XkdBS-fqqMyFbE6duR3u6CJ1SnxZ0SRLsNZ-vGEtn4adaKoQo87fJB4D=s0"
M72="K: logo oficial (Æ / ÆTHER / WATCH CO., branco sobre preto, 372 × 206), imagem do cabeçalho do site oficial, hospedada no Google; conferida em 01/12/2026 nas páginas ae01.html e benzinger.html e usada na capa do post."
FOTOS={'AE01 Matte Black':'https://lh3.googleusercontent.com/4mAAEKJPpOPRxa3AiQeeuz2x7fyBP7REABMw8PYFkGFVcuUrIFYWShw8KaDGbqSq3CYfYmVbsQAv0bHrgNs82G9KjCc=s0',
'AE01 Sun-Brushed Anthracite':'https://lh3.googleusercontent.com/gaJay9MtOo9J81_hQ1pF5g4K8uAK0R8hv2WxxeB_Y2vnEXXtfNKgslpL6jMlRy8TcO0_CKRpIIor3u4ZsqDW4W0Grg=s0',
'AE01 Sun-Brushed Brown':'https://lh3.googleusercontent.com/Eg1DfOcXHkGqdMUeWymSlnnYY6SPs3wngeJsEDn0J2lEVNZ3V8oWQKBHvI2gIh4wUFh3d9YWuATnfF16oCJw6TrO=s0',
'AE01 Silver':'https://lh3.googleusercontent.com/d5XFvpdVzNruu8daAZQ9PRQQCfEQ1Ft6NFJuWnpbnaASEC6NNkl-WGVLLN2QgMDTmrAytL1YOx8-sfhXwxGlQqb8=s0',
'AE01 Rose Gold (caixa em ouro rosé)':'https://lh3.googleusercontent.com/t78Hpo9yzZyEsLviIutDir1qGJKf3jw-BHqORw8JxgR6YQt2wumMxQAV5cA15GHN0oS5j3MnNG987q-syVJQMArxhA=s0',
'Æther by Jochen Benzinger Special Edition (25 peças)':'https://lh5.ggpht.com/fZ5OUYDU_iDjqrUhmGINxTaE3bNDV3z6rq9jJMHVBQeG68VBbgmTJs7v9y4TvJ87w215hqCb0lxxJdmwEaY=s0'}
M73="Aba Relógios: fotos (coluna C) de AE01 Matte Black, Sun-Brushed Anthracite, Sun-Brushed Brown, Silver, Rose Gold e Æther by Jochen Benzinger trocadas pelas fotos oficiais de frente do site (ae01.html e benzinger.html) usadas no post; antes eram links de artigos (wristwatchreview.com, wornandwound.com, ablogtowatch.com). AE01 Crimson não mudou (sem foto oficial própria)."
def snap(p):
    wb=openpyxl.load_workbook(p,read_only=True)
    a=[list(r) for r in wb['Marcas'].iter_rows(max_col=13,values_only=True)]
    b=[list(r) for r in wb['Relógios'].iter_rows(max_col=5,values_only=True)]
    wb.close(); return a,b
m0,r0=snap(ENT); print('snap',round(time.time()-t0),flush=True)
wb=openpyxl.load_workbook(ENT); m=wb['Marcas']; w=wb['Relógios']; print('load',round(time.time()-t0),flush=True)
l=[c.row for c in m._cells.values() if c.column==1 and c.value==MARCA]; assert len(l)==1; la=l[0]
assert m.cell(la+1,1).value=='Aethia'
m.cell(la,4).value=D; m.cell(la,9).value=I
assert not m.cell(la,11).value; m.cell(la,11).value=K
m.cell(la,13).value=(m.cell(la,13).value or '')+P+M70+P+M71+P+M72+P+M73
ros={}
for nome,novo in FOTOS.items():
    rows=[c.row for c in w._cells.values() if c.column==1 and c.value==MARCA and w.cell(c.row,2).value==nome]
    assert len(rows)==1,(nome,rows); ro=rows[0]
    v=w.cell(ro,3).value or ''
    assert any(s in v for s in ('wristwatchreview.com','wornandwound.com','ablogtowatch.com')), v
    w.cell(ro,3).value=novo
    if w.cell(ro,3).hyperlink is not None: w.cell(ro,3).hyperlink.target=novo
    ros[ro]=novo
for c in w._cells.values():
    if c.hyperlink is not None: c.hyperlink.ref=c.coordinate
wb.save(SAI); del wb
m1,r1=snap(SAI)
dm=[(i,j) for i,(a,b) in enumerate(zip(m0,m1)) for j in range(13) if a[j]!=b[j]]
dr=[(i,j) for i,(a,b) in enumerate(zip(r0,r1)) for j in range(5) if a[j]!=b[j]]
print(la,ros,dm,dr)
ok=len(m0)==len(m1) and len(r0)==len(r1) and set(dm)=={(la-1,3),(la-1,8),(la-1,10),(la-1,12)} and set(dr)=={(r-1,2) for r in ros} and m1[la-1][8]==I and m1[la-1][3]==D and m1[la-1][10]==K and all(r1[r-1][2]==v for r,v in ros.items())
print('RESULTADO:','OK' if ok else 'FALHOU',round(time.time()-t0))
