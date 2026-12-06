import sys, openpyxl, time, copy
ENT, SAI = sys.argv[1:3]
t0=time.time(); MARCA='ÁIGI'; P=' | Atualizado a partir do post publicado em 06/12/2026: '
C="Trondheim"
D="Relógios noruegueses inspirados na luz do Ártico, com edições numeradas a preço acessível"
I=('ÁIGI quer dizer "tempo" na língua dos povos indígenas do norte da Noruega. A marca foi fundada em 2017, acima do Círculo Polar Ártico, por três noruegueses apaixonados por relógios, e começou vendendo modelos a quartzo antes de partir para os automáticos. A proposta é entregar um acabamento acima do que o preço sugere: o desenho e o desenvolvimento são feitos na Noruega, e a produção, no exterior, com aço inoxidável, vidro de safira, movimentos suíços ou japoneses e couros italianos ou Horween.'
'\n\nMuitos mostradores nascem da luz do Ártico, que muda o tempo todo, e daí vêm nomes como Midnight Sun, Polar Day e Aurora. Outros contam histórias do país. O Satellite Ground Station II tem o mostrador inspirado nas cúpulas que protegem as antenas das estações de satélite, e o ponteiro dos segundos termina num pequeno satélite. O Gruvebus homenageia os mineiros de Svalbard: a caixa é tratada com antracito da Mina 7, o mostrador imita a textura do carvão e o fundo traz a estátua do mineiro de Longyearbyen. Já o Jan Mayen foi criado em conversa com a comunidade da ilha vulcânica e mostra a aurora sobre o vulcão Beerenberg.'
'\n\nBoa parte das peças sai em séries numeradas, como o Arctic Tide, um mergulhador de 200 m que abre uma série anual cujo desenho nunca se repete; a versão vermelha teve só 50 unidades. A marca também cria relógios sob encomenda para unidades militares, como a Força Aérea da Dinamarca, o 10º Esquadrão da Força Aérea Australiana, o 52º Esquadrão de Caça dos EUA e o 1º Esquadrão de Corvetas da Marinha norueguesa. No site, os relógios vão de cerca de 180 a 1.095 dólares.')
M89="C: Trondheim, usada no post publicado em 06/12/2026 (instagram.com/p/Dgl12CYEdy4) e aprovada pelo usuário. Fontes: campanha da própria marca no Indiegogo (indiegogo.com/projects/aigi-automatic-the-perfect-daily-beater; local 'Trondheim, Norway'); registro norueguês da AIGI AS (org. 919 086 742, Østmovegen 6C, 7056 Ranheim, Trondheim; espelho 21st.ai); perfil no LinkedIn do diretor Aleksander Brenn (Trondheim). A marca diz que foi fundada 'acima do Círculo Polar Ártico', e Trondheim fica um pouco abaixo dele; no post o Ártico ficou só na história."
M90="D igual ao ⭐ do post publicado em 06/12/2026 (instagram.com/p/Dgl12CYEdy4); a antiga era longa demais para a linha do ⭐."
M91=open('/home/claude/trab/m91.txt').read().strip()
M92=("Aba Relógios: incluída a linha nova Arctic Lineage 36 (lançada no site em 20/11/2026), 5 versões: Polar Night, Polar Day, Northern Sky, Pearl Sky e Atlantic Silver (item 92 das pendências dos posts). Fontes: páginas de produto do site oficial lidas em 06/12/2026 (aigitime.com/products/arctic-lineage-polar-night, -polar-day, -northern-sky, -pearl-sky, -atlantic-silver) e home aigitime.com (seção 'New'). "
"Fotos de Polar Day e Northern Sky = as do post (cdn.shopify.com); as outras três = og:image da página de cada produto. Preços no site em 06/12/2026: US$ 630 (Polar Night, Northern Sky, Pearl Sky) e US$ 672 (Polar Day, Atlantic Silver). Northern Sky aparece como esgotado no seletor das outras páginas, mas a própria página diz 'Only a few left in stock'.")
FICHA=("Linha Arctic Lineage 36 (lançada em novembro de 2026). Caixa de aço 316L de 36 mm, 9,8 mm de espessura (10,4 mm com o vidro), 42 mm entre pontas; automático japonês Miyota 9039 (4 Hz, cerca de 42 h); safira plana com antirreflexo interno; coroa de rosca; 10 ATM; luneta estilo canelada com pequenos triângulos; pulseira Jubilee com fecho dobrável e microajuste; Super-LumiNova BGW9. ")
NOVOS=[
('Arctic Lineage 36 – Polar Night','https://aigitime.com/cdn/shop/files/arctic-lineage-black-enamel-dial-automatic-36mm-wristwatch.jpg?v=1793608040&width=1600',
 FICHA+"Mostrador preto esmaltado com índices em losango, tudo em aço. US$ 630."),
('Arctic Lineage 36 – Polar Day','https://cdn.shopify.com/s/files/1/2686/1456/files/arctic-lineage-gold-dial-swarovski-crystals-automatic-36mm-wristwatch.jpg',
 FICHA+"Mostrador banhado a ouro 18K com padrão estampado e índices com cristais Swarovski (luminescência só nos ponteiros), pulseira bicolor e luneta dourada. US$ 672."),
('Arctic Lineage 36 – Northern Sky','https://cdn.shopify.com/s/files/1/2686/1456/files/arctic-lineage-aventurine-dial-automatic-36mm-wristwatch.jpg',
 FICHA+"Mostrador de aventurina azul-escura ('as estrelas do inverno'), tudo em aço. US$ 630."),
('Arctic Lineage 36 – Pearl Sky','https://aigitime.com/cdn/shop/files/arctic-lineage-white-mother-of-pearl-dial-automatic-36mm-wristwatch.jpg?v=1793607644&width=1600',
 FICHA+"Mostrador de madrepérola branca, pulseira bicolor e luneta dourada. US$ 630."),
('Arctic Lineage 36 – Atlantic Silver','https://aigitime.com/cdn/shop/files/arctic-lineage-atlantic-silver-36mm-automatic-watch.jpg?v=1793372045&width=1600',
 FICHA+"Mostrador feito à mão em madrepérola cinza-azulada e branca com padrão de escamas de salmão, tudo em aço. US$ 672."),
]
def snapro(p):
    wb=openpyxl.load_workbook(p,read_only=True)
    mar=[list(r) for r in wb['Marcas'].iter_rows(min_row=1,max_col=13,values_only=True)]
    rel=[list(r) for r in wb['Relógios'].iter_rows(min_row=1,max_col=5,values_only=True)]
    wb.close(); return mar,rel
mar0,rel0=snapro(ENT); print('snap',round(time.time()-t0),flush=True)
wb=openpyxl.load_workbook(ENT); m=wb['Marcas']; w=wb['Relógios']; print('load',round(time.time()-t0),flush=True)
l=[c.row for c in m._cells.values() if c.column==1 and c.value==MARCA]; assert len(l)==1; lm=l[0]
assert m.cell(lm-1,1).value=='Agelocer', m.cell(lm-1,1).value
assert not m.cell(lm,3).value
m.cell(lm,3).value=C; m.cell(lm,4).value=D; m.cell(lm,9).value=I
m.cell(lm,13).value=(m.cell(lm,13).value or '')+P+M89+P+M90+P+M91+P+M92
rows=sorted(c.row for c in w._cells.values() if c.column==1 and c.value==MARCA)
assert rows==list(range(rows[0],rows[0]+len(rows))), 'nao contiguo'
assert not any('Lineage' in str(w.cell(r,2).value) for r in rows)
last=rows[-1]; k=len(NOVOS)
for key in sorted((x for x in w._cells if x[0]>last), reverse=True):
    cell=w._cells.pop(key); cell.row=key[0]+k; w._cells[(key[0]+k,key[1])]=cell
for i,(nome,foto,car) in enumerate(NOVOS,1):
    r=last+i
    for col in range(1,6):
        c=w.cell(r,col); c._style=copy.copy(w.cell(last,col)._style)
    w.cell(r,1).value=MARCA; w.cell(r,2).value=nome; w.cell(r,3).value=foto; w.cell(r,3).hyperlink=foto; w.cell(r,5).value=car
for c in w._cells.values():
    if c.hyperlink is not None: c.hyperlink.ref=c.coordinate
wb.save(SAI); print('salvo',round(time.time()-t0),flush=True)
del wb,m,w
mar1,rel1=snapro(SAI); ok=True
dif=[(i,j) for i,(a,b) in enumerate(zip(mar0,mar1)) for j in range(13) if a[j]!=b[j]]
print('Marcas difs',dif); ok&= len(mar0)==len(mar1) and set(dif)=={(lm-1,2),(lm-1,3),(lm-1,8),(lm-1,12)}
ok&= mar1[lm-1][2]==C and mar1[lm-1][3]==D and mar1[lm-1][8]==I
rel1f=rel1[:last]+rel1[last+k:]
ok&= len(rel0)==len(rel1f) and rel0==rel1f
print('novas',[r[1] for r in rel1[last:last+k]])
print('ÁIGI agora:',sum(1 for r in rel1 if r[0]==MARCA),'| linha seguinte:',rel1[last+k][:2])
wb=openpyxl.load_workbook(SAI); w=wb['Relógios']
ruins=[r for r in range(max(2,rows[0]-50),rows[0]+400) if w.cell(r,3).value and (not w.cell(r,3).hyperlink or w.cell(r,3).hyperlink.target!=w.cell(r,3).value)]
ruins+=[r for r in range(w.max_row-300,w.max_row+1) if w.cell(r,3).value and (not w.cell(r,3).hyperlink or w.cell(r,3).hyperlink.target!=w.cell(r,3).value)]
print('hyperlinks ruins (amostra):',ruins[:10]); 
print('RESULTADO:','OK' if ok else 'FALHOU',round(time.time()-t0))
