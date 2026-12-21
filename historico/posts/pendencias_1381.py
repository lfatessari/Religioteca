import sys, openpyxl, time
ENT, SAI = sys.argv[1:3]
t0=time.time(); P=' | Atualizado a partir do post publicado em 21/12/2026: '
MARCA='Akrivia'; RR='Rexhep Rexhepi'
def par(s): return '\n\n'.join(x.strip() for x in s.split('¶'))
I=par("""A Akrivia nasceu em 2012, em Genebra, pelas mãos de Rexhep Rexhepi. Nascido no Kosovo, ele chegou à Suíça aos 11 anos, enquanto a guerra se espalhava pelo seu país, e aos 15 começou como aprendiz na Patek Philippe. Depois passou pela BNB Concept, especialista em movimentos complicados, e pela F.P. Journe, até abrir o próprio ateliê aos 25 anos. O nome vem do grego "akrivia", que significa precisão. ¶ A estreia foi ousada: o AK-01, de 2013, unia turbilhão e cronógrafo de um só botão, em apenas 12 peças de cada metal: aço, ouro rosa e titânio. Vieram depois o AK-02, com mostrador martelado à mão, o AK-03, de hora saltante que toca a cada hora, o AK-04, um regulador inspirado nos relógios de escola feitos por aprendizes, e o AK-05, que comemorou os quatro anos da marca. Todos tinham turbilhão. O AK-06, de 2017, foi o primeiro sem ele, no mesmo ano em que o ateliê se mudou para a Cidade Velha de Genebra. ¶ A partir de 2018, Rexhepi passou a assinar uma nova linha com o próprio nome, e a fama dele cresceu rápido. Em 2023, o LVRR-01, criado com a Louis Vuitton, foi o último relógio com Akrivia no mostrador. Desde então as peças levam só o nome Rexhep Rexhepi, mas a empresa continua se chamando Atelier Akrivia, na Grand-Rue, em Genebra.""")
J=par("""Linha AK (assinada AKRIVIA no mostrador) — caixa almofadada, corda manual, safira na frente e no fundo, 3 ATM ¶ AK-01 Tourbillon Chronographe Monopoussoir (2013) — 42,5 mm, aço, titânio ou ouro 18K, 100 h; 12 peças de cada em aço, ouro rosa e titânio ¶ AK-02 Tourbillon Heure Minute (2014) — 42,5 mm, aço, titânio ou ouro 18K, 100 h; CHF 124.000 em aço e CHF 128.000 em titânio (2019) ¶ AK-03 Tourbillon Chiming Jump Hour (2015) — 42,5 mm, aço ou titânio, 100 h; CHF 180.000 sem IVA ¶ AK-04 Tourbillon Régulateur (2015) — 42,5 mm, aço, titânio ou ouro 18K, 100 h; CHF 125.000 ¶ AK-05 Tourbillon Barrette-Miroir (2016) — 42,5 mm, aço, titânio, ouro vermelho ou platina, 100 h; a partir de cerca de CHF 165.000 sem impostos ¶ AK-06 (2017) — primeiro sem turbilhão, 41,5 mm, 100 h; aço com vazado cinza martelado CHF 79.000; titânio com vazado martelado banhado a ouro CHF 83.000 ¶ LVRR-01 Chronographe à Sonnerie (2023, com a Louis Vuitton) — platina, 39,9 mm, turbilhão de 5 minutos e cronógrafo que toca a cada minuto, 72 h; CHF 450.000; último relógio com Akrivia no mostrador ¶ Os relógios com o nome Rexhep Rexhepi (Chronomètre Contemporain, RRCC II e Chronograph Flyback RRCHF) ficam na marca Rexhep Rexhepi.""")
M126="I igual à história do post publicado em 21/12/2026 (instagram.com/p/DhNGgJolkFy). Fontes: site oficial rexheprexhepi.com (páginas das coleções AK-01 a AK-06 e LVRR-01: anos, metais, medidas e reserva de marcha); A Collected Man, 'The story of AKRIVIA' (AK-01 revelado na Baselworld de 2013; 12 peças de cada em aço, ouro rosa e titânio); Time+Tide (LVRR-01 como último relógio com Akrivia no mostrador); SJX e Monochrome (AK-02 a AK-06). A I antiga dizia que o AK-01 é de 2012; o site oficial diz 2013."
M127="J refeita só com os relógios assinados AKRIVIA no mostrador (decisão do usuário de 21/12/2026). Preços: SJX 2019 (AK-02), gphg.org sem IVA (AK-03), SJX 2015 (AK-04), Time and Watches 2016 (AK-05), Monochrome 2017 (AK-06), aBlogtoWatch e Deployant (LVRR-01)."
M128="Post de 21/12/2026: preços em real pelo franco × 6,6608 (16/12/2026); caixa e preço de cada slide seguem a versão da imagem (AK-05 aço, AK-04 aço, AK-03 titânio com o preço do aço, AK-02 aço a CHF 124.000, AK-01 com metal não confirmado). Imagens dos relógios feitas pelo usuário em outra IA (o site oficial só tem fotos de ambiente e inclinadas); post com rótulo de IA. Logo do post: AKRIVIA recortado da foto de perfil do Instagram @akrivia ('ATELIER AKRIVIA'), preto sobre #E9D5B4. A linha Rexhep Rexhepi da aba Marcas tem H '@rexhepirexhepi', mas o @akrivia liga para @rexhep.rexhepi: conferir quando for a vez dessa marca."
M129="Aba Relógios: saíram da Akrivia 8 linhas assinadas Rexhep Rexhepi (RRCC ouro vermelho e platina, RRCC II ouro rosa e platina, RRCC II Only Watch 2021, RRCA Only Watch 2023, RRCHF platina e ouro rosa), porque a marca Rexhep Rexhepi já tinha cada um desses relógios (decisão do usuário de 21/12/2026: separar pelo nome do mostrador). O LVRR-01 fica na Akrivia. AK-01 passou de (2012) para (2013) no nome (site oficial). Coluna E preenchida nas linhas AK-01, AK-02 (2), AK-03, AK-04, AK-05, AK-06 aço, AK-06 titânio e LVRR-01, com as páginas das coleções do site oficial rexheprexhepi.com (21/12/2026)."
MRR="Aba Relógios: 8 linhas assinadas Rexhep Rexhepi que estavam na marca Akrivia (RRCC, RRCC II, Only Watch 2021 e 2023, RRCHF) foram apagadas de lá porque esta marca já tinha cada um desses relógios (decisão do usuário de 21/12/2026). A anotar: esta marca tem linhas que repetem os AK-01 a AK-06 e o LVRR-01 da Akrivia; será resolvido no post desta marca."
SAIR=["Chronomètre Contemporain Ouro vermelho 5N, esmalte grand feu preto (2018) - RRCC","Chronomètre Contemporain Platina, esmalte grand feu branco (2018) - RRCC","Chronomètre Contemporain II Ouro rosa 5N, esmalte marfim (50 peças) - RRCC II","Chronomètre Contemporain II Platina, esmalte preto (50 peças) - RRCC II","Chronomètre Contemporain II Only Watch 2021 - RRCC II","Chronomètre Antimagnétique Only Watch 2023 - RRCA",'Chronograph Flyback Platina, esmalte "storm blue" (2026) - RRCHF',"Chronograph Flyback Ouro rosa, esmalte preto (2026) - RRCHF"]
AK01_OLD="AK-01 Tourbillon Chronographe Monopoussoir (2012) - AK-01"; AK01_NEW="AK-01 Tourbillon Chronographe Monopoussoir (2013) - AK-01"
E={"AK-01 ":"Turbilhão e cronógrafo monopoussoir, corda manual, 100 h (72 h com o cronógrafo ligado). Caixa de 42,5 × 12,9 mm em aço, titânio ou ouro 18K. Safira na frente e no fundo, 3 ATM. Pulseira de aligátor costurada à mão.",
"AK-02 ":"Turbilhão voador, horas e minutos, corda manual, 21.600 a/h, 100 h. Caixa de 42,5 × 12,9 mm em aço, titânio ou ouro 18K. Safira na frente e no fundo, 3 ATM. Pulseira de aligátor azul costurada à mão.",
"AK-03 ":"Turbilhão e hora saltante que toca a cada hora (função silenciosa no botão das 3 h), corda manual, 21.600 a/h, 100 h. Caixa de 42,5 × 10,6 mm em aço ou titânio. Safira na frente e no fundo, 3 ATM. Pulseira de aligátor preta costurada à mão.",
"AK-04 ":"Regulador com turbilhão de um minuto, corda manual, 100 h. Caixa de 42,5 × 12,9 mm em aço, titânio ou ouro 18K. Safira na frente e no fundo, 3 ATM. Pulseira de couro azul costurada à mão.",
"AK-05 ":"Turbilhão com moldura de aço polido espelhado e números arábicos aplicados, corda manual, 100 h. Caixa de 42,5 × 12,9 mm em aço, titânio ou ouro 18K. Safira na frente e no fundo, 3 ATM. Pulseira de aligátor costurada à mão.",
"AK-06 Aço":"Corda manual, horas, minutos, segundos com zeragem e reserva de marcha, 18.000 a/h, 100 h. Caixa de aço, 41,5 × 9,9 mm. Mostrador vazado cinza, martelado à mão. Safira na frente e no fundo, 3 ATM. Pulseira de aligátor costurada à mão.",
"AK-06 Titânio":"Corda manual, horas, minutos, segundos com zeragem e reserva de marcha, 18.000 a/h, 100 h. Caixa de titânio, 41,5 × 9,9 mm. Mostrador vazado martelado à mão, banhado a ouro amarelo. Safira na frente e no fundo, 3 ATM. Pulseira de aligátor costurada à mão.",
"Louis Vuitton x Akrivia":"Turbilhão de 5 minutos e cronógrafo que toca a cada minuto, corda manual, 21.600 a/h, 72 h. Caixa de platina, 39,9 × 11,9 mm. Mostrador de safira fumê com seis cubos dourados em esmalte plique-à-jour. Safira na frente e no fundo, 3 ATM. Pulseira de couro de bezerro natural."}
def snap(p):
    wb=openpyxl.load_workbook(p,read_only=True)
    a=[list(r) for r in wb['Marcas'].iter_rows(max_col=13,values_only=True)]
    b=[list(r) for r in wb['Relógios'].iter_rows(max_col=5,values_only=True)]
    wb.close(); return a,b
def apagar(ws,r):
    for k in [k for k in ws._cells if k[0]==r]: del ws._cells[k]
    for k in sorted(k for k in ws._cells if k[0]>r):
        cell=ws._cells.pop(k); cell.row=k[0]-1; ws._cells[(k[0]-1,k[1])]=cell
m0,r0=snap(ENT); print('snap',round(time.time()-t0),flush=True)
# esperado na aba Relógios
exp=[]; mudE=0
for row in r0:
    row=list(row)
    if row[0]==MARCA and row[1] in SAIR: continue
    if row[0]==MARCA:
        if row[1]==AK01_OLD: row[1]=AK01_NEW
        if not (row[4] or '').strip():
            for pre,txt in E.items():
                if (row[1] or '').startswith(pre): row[4]=txt; mudE+=1; break
    exp.append(row)
wb=openpyxl.load_workbook(ENT); m=wb['Marcas']; w=wb['Relógios']; print('load',round(time.time()-t0),flush=True)
l=[c.row for c in m._cells.values() if c.column==1 and c.value==MARCA]; assert len(l)==1; la=l[0]
l=[c.row for c in m._cells.values() if c.column==1 and c.value==RR]; assert len(l)==1; lr=l[0]
m.cell(la,9).value=I; m.cell(la,10).value=J
m.cell(la,13).value=(m.cell(la,13).value or '')+P+M126+P+M127+P+M128+P+M129
m.cell(lr,13).value=(m.cell(lr,13).value or '')+' | Ajuste feito no post da Akrivia em 21/12/2026: '+MRR
rs=sorted(c.row for c in w._cells.values() if c.column==1 and c.value==MARCA)
sair=[r for r in rs if w.cell(r,2).value in SAIR]; assert len(sair)==8, sair
for r in rs:
    if r in sair: continue
    nome=w.cell(r,2).value or ''
    if nome==AK01_OLD: w.cell(r,2).value=AK01_NEW
    if not (w.cell(r,5).value or '').strip():
        for pre,txt in E.items():
            if nome.startswith(pre): w.cell(r,5).value=txt; break
for r in sorted(sair,reverse=True): apagar(w,r)
for ws in wb.worksheets:
    for c in ws._cells.values():
        if c.hyperlink is not None: c.hyperlink.ref=c.coordinate
wb.save(SAI); del wb; print('save',round(time.time()-t0),flush=True)
m1,r1=snap(SAI)
dm=[(i,j) for i,(a,b) in enumerate(zip(m0,m1)) for j in range(13) if a[j]!=b[j]]
okr=[list(x) for x in r1]==exp
ok=set(dm)=={(la-1,8),(la-1,9),(la-1,12),(lr-1,12)} and len(m1)==len(m0) and okr and mudE==9 and len(r1)==len(r0)-8 and m1[la-1][8]==I and m1[la-1][9]==J
print('la',la,'lr',lr,'apagadas',sair,'E preenchidas',mudE,'Relógios ok',okr,dm)
print('RESULTADO:','OK' if ok else 'FALHOU',round(time.time()-t0))
