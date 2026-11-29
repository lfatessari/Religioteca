import sys, openpyxl, time, copy
ENT, SAI = sys.argv[1:3]
t0=time.time(); MARCA='Aeronom'
OBS=(" | Busca extra a pedido do usuário em 29/11/2026 (v960): a marca só fez o Aero One, em 5 edições — OG (jan/2022, 200 peças, € 495, esgotado), Carolina Blue (3º trim. 2022, 23 peças, homenagem ao basquete, esgotou em 24 h), BLK (2023, 200 peças, € 595), BLK Special (só o título da página do produto, sem detalhes) e Big Panda (fev/2025, 50 peças, £ 425, Oracle Time). "
"Incluídos na aba Relógios: Carolina Blue e BLK Special; fotos do OG e do Big Panda trocadas (eram links de página) e coluna E preenchida nas 3 linhas antigas. "
"Página oficial aeronom-watches.com/pages/about-us (aberta em 29/11/2026): CEO Carlos Hartmann; 'pequena equipe na Alemanha', sem cidade; ~2 anos de desenvolvimento antes do OG; diz BLK lançado em nov/2023 (imprensa: set/2023). "
"Cidade segue a confirmar (Pforzheim na WatchTime e no aBlogtoWatch; Mannheim no Facebook da marca). Tamanho da caixa varia por fonte: 41,5 mm no topo da luneta, 43–46 mm no ponto mais largo, 13 mm de espessura, 51 mm entre pontas. "
"A referência 'IW395601' que a Oracle Time dá ao BLK é de outro relógio (erro do artigo), não usada. J está com texto sujo ('AERONOM®\\n+1') e não cita Carolina Blue; não alterado. "
"As páginas de produto do site (products/aero-one-carolina-blue, aeronom®-aero-one-blk-special, collections/all) aparecem nas buscas mas não abrem (site em 'Back soon'); Instagram, Facebook e LinkedIn recusam leitura; Firecrawl sem créditos. "
"Fontes: aeronom-watches.com/pages/about-us; timeandtidewatches.com (AeroOne, 09/05/2022; BLK, 18/09/2023; Last Week in Watches, 24/09/2023); oracleoftime.com (review 15/06/2022; BLK 20/12/2023; microbrands fev/2025); watchtime.net (BLK, 11/10/2023); ablogtowatch.com (BLK, patrocinado, 27/09/2023).")
EDIT={
'Aero One (Limited Edition 2022)':('https://timeandtidewatches.com/wp-content/uploads/2022/04/Aeronom-4April22-3928-scaled-e1652063717829.jpg',
 "Primeira edição (Aero One OG), lançada em janeiro de 2022 e limitada a 200 peças (esgotada). Caixa de aço escovado com 13 mm de espessura e 51 mm entre pontas (41,5 mm no topo da luneta; 45 mm no ponto mais largo), 100 m, coroa rosqueada; mostrador cinza-escuro fosco com subdial de 24 horas e janela de data ampla; automático Miyota 8217, 21.600 alt/h, 42 h; fundo com pequena janela sobre o balanço; pulseira de aço de três elos com fecho borboleta. € 495."),
'Aero One BLK (Limited Edition 2023)':(None,
 "Segunda edição de série, lançada em setembro de 2023 e limitada a 200 peças numeradas. Caixa de aço 316L jateado com DLC preto (41,5 mm no topo da luneta, 46 mm no ponto mais largo, 13 mm de espessura), safira plana de 2,5 mm com antirreflexo, luneta unidirecional de 120 cliques com um diamante negro de 1,8 mm no zero, 100 m; mostrador preto fosco com ponteiros e índices pretos e Super-LumiNova, 24 horas às 9 e data às 3; automático Miyota 8217, 42 h; pulseira de aço com DLC preto e fecho borboleta. € 595."),
'Aero One Big Panda':('https://oracleoftime.com/wp-content/uploads/2025/02/Aeronom-Aero-One-Big-Panda.jpg',
 "Edição de 2025 limitada a 50 peças. Caixa de aço de 41,5 × 13 mm, 100 m; mostrador off-white de alto contraste, com numerais de estilo manuscrito na janela de data; automático Miyota 8217, 42 h; pulseira de aço e uma segunda de camurça preta. £ 425 (Oracle Time, fev/2025)."),
}
NOVOS=[('Aero One Carolina Blue – edição limitada de 23 peças','https://aeronom-watches.com/products/aero-one-carolina-blue',
 "Edição lançada no 3º trimestre de 2022, poucos meses depois do OG, em homenagem ao basquete; só 23 peças, esgotadas em 24 horas (página 'About us' oficial). Visto só no título da página do produto e no texto oficial (link da página, que não abre mais); sem foto achada."),
('Aero One BLK Special','https://aeronom-watches.com/products/aeronom%C2%AE-aero-one-blk-special',
 "Visto só no título da página do produto no site oficial ('Aeronom® Aero One BLK Special'), que não abre mais (link da página); sem detalhes nem foto. [⚠️ a confirmar: o que o diferencia do Aero One BLK]")]
def snapro(p):
    wb=openpyxl.load_workbook(p,read_only=True)
    mar=[list(r) for r in wb['Marcas'].iter_rows(min_row=1,max_col=13,values_only=True)]
    rel=[list(r) for r in wb['Relógios'].iter_rows(min_row=1,max_col=5,values_only=True)]
    wb.close(); return mar,rel
mar0,rel0=snapro(ENT)
wb=openpyxl.load_workbook(ENT); m=wb['Marcas']; w=wb['Relógios']; print('load',round(time.time()-t0),flush=True)
l=[c.row for c in m._cells.values() if c.column==1 and c.value==MARCA]; assert len(l)==1; lm=l[0]
m.cell(lm,13).value=(m.cell(lm,13).value or '')+OBS
rows=sorted(c.row for c in w._cells.values() if c.column==1 and c.value==MARCA)
assert rows==list(range(rows[0],rows[0]+len(rows))) and len(rows)==3, rows
nomes={w.cell(r,2).value:r for r in rows}
for n,(f,e) in EDIT.items():
    r=nomes[n]
    if f: w.cell(r,3).value=f; w.cell(r,3).hyperlink=f
    c=w.cell(r,5); c.value=e; c._style=copy.copy(w.cell(r,2)._style)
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
print('Marcas difs',dif); ok&= len(mar0)==len(mar1) and dif==[(lm-1,12)]
rel1f=rel1[:last]+rel1[last+k:]
ok&= len(rel0)==len(rel1f)
difr=[(i,j) for i,(a,b) in enumerate(zip(rel0,rel1f)) for j in range(5) if a[j]!=b[j]]
print('difs Relógios',difr); ok&= all(rel0[i][0]==MARCA and j in (2,4) for i,j in difr) and len(difr)==5
print('novas',rel1[last:last+k])
print('Aeronom agora:',sum(1 for r in rel1 if r[0]==MARCA), '| linha seguinte:',rel1[last+k][:2])
# hyperlinks: conferir amostra ao redor
wb=openpyxl.load_workbook(SAI); w=wb['Relógios']
ruins=[r for r in range(rows[0],rows[0]+400) if w.cell(r,3).value and (not w.cell(r,3).hyperlink or w.cell(r,3).hyperlink.target!=w.cell(r,3).value)]
ruins+=[r for r in range(w.max_row-300,w.max_row+1) if w.cell(r,3).value and (not w.cell(r,3).hyperlink or w.cell(r,3).hyperlink.target!=w.cell(r,3).value)]
print('hyperlinks ruins (amostra):',ruins, '| max_row',w.max_row); ok&= not ruins
print('RESULTADO:','OK' if ok else 'FALHOU',round(time.time()-t0))
