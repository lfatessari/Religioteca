import sys, openpyxl, time, copy
ENT, SAI = sys.argv[1:3]
t0=time.time(); MARCA='AIM Watches'; P=' | Atualizado a partir do post publicado em 06/12/2026: '
E='4'; F='16068'
D="Relógios suíços montados à mão que levam dentro um pedaço de avião de verdade"
I=("AIM quer dizer Aviator Inspired Movement, e o nome resume a ideia. A marca foi fundada nos Emirados Árabes Unidos por um profissional com longa carreira na aviação, que juntou duas paixões: a relojoaria suíça e a história dos aviões. Cada relógio é desenhado nos Emirados e montado à mão em La Chaux-de-Fonds, na Suíça, e leva dentro uma peça autêntica de uma aeronave identificada pela matrícula e pelo histórico de serviço, com certificado de procedência."
"\n\nO Legends MKIIa, limitado a 20 peças, guarda um fragmento do profundor do Spitfire Mk IIa P7350. Em 25 de outubro de 1940, durante a Batalha da Inglaterra, esse avião foi atingido em combate, e o piloto polonês Ludwik Martel, ferido, conseguiu pousá-lo. Hoje ele é o único Spitfire em condição de voo que lutou naquela batalha. O Alpha, com 380 peças, leva metal de um Airbus A380, como o primeiro entregue à Air France, em 2009."
"\n\nO Beta, de 77 peças, homenageia o Boeing 777. Um pedaço da fuselagem de um 777 da Japan Airlines, entregue em 1999 e desmontado na Califórnia em 2018, fica preso ao suporte do movimento suíço e aparece pelo fundo de safira, ao lado do número da peça. No Alpha e no Beta, o cliente escolhe de qual avião vem o material. A próxima série, o Supersonic, usará material de dois Concorde, da British Airways e da Air France. Os relógios custam entre 10.100 e 11.936 dirhams.")
J=("LEGENDS MKIIa (Spitfire Mk IIa P7350; 42 mm; Sellita SW200-1; 20 peças) — AED 11.936\n\nALPHA (Airbus A380; 40 mm; SW200-1; 380 peças) — AED 10.100\n\nBETA (Boeing 777; 40 mm; SW200-2; 77 peças) — AED 10.100\n\nSUPERSONIC (Concorde G-BOAD e F-BVFD; 60 peças) — em breve, preço a confirmar")
M93="E 5 → 4 e F 29470 → 16068, aprovados pelo usuário ao publicar o post (06/12/2026). Preços do site oficial em 06/12/2026 (products.json e páginas de produto, em AED): ALPHA 10.100, BETA 10.100 e LEGENDS MKIIa 11.936; média 10.712 × 1,5 (câmbio fixo da M) = R$ 16.068. O SUPERSONIC (Concorde) está esgotado e com preço 'TBC' na página, por isso ficou fora da média (o valor antigo de AED 32.869 puxava a faixa para 5). O LEGENDS custava AED 14.140 antes e hoje custa 11.936; o ALPHA, que a J dava como 11.936, hoje custa 10.100."
M94="D igual ao ⭐ do post publicado em 06/12/2026 (instagram.com/p/DgmeKHcEUTM); a antiga era longa demais para a linha do ⭐."
M95="I igual à história do post publicado em 06/12/2026 (instagram.com/p/DgmeKHcEUTM). A antiga sai inteira (dizia que fundadores e ano não aparecem no site; o fundador segue sem nome e sem ano, porque o site não informa). Fontes, do site oficial aimwatches.com lido no navegador em 06/12/2026: Our Story ('AIM: Aviator Inspired Movement, was founded by a long time aviation professional in the United Arab Emirates'; 'designed in the UAE and hand-assembled in La Chaux-de-Fonds, Switzerland, working with a specialist Swiss assembly atelier'; matrícula, histórico de serviço e componente identificam o avião; certificado de procedência); LEGENDS MKIIa (Spitfire Mk IIa P7350; Batalha da Inglaterra, 25/10/1940; piloto polonês Ludwik Martel, 603 Squadron; escapou do ferro-velho em 1947; 'the only airworthy Spitfire that flew and fought in the Battle of Britain'; fragmento do profundor retirado na restauração; 'LIMITED TO 20 PIECES'; 42 mm, 11,5 mm, Sellita SW200-1, safira, 10 atm); ALPHA ('LIMITED TO 380 PIECES'; A380 de Air France F-HPJA, primeiro A380 da Air France, outubro de 2009, Qantas, Singapore, Lufthansa, Korean Air e duas companhias dos Emirados; 40 mm, SW200-1); BETA ('LIMITED TO 77 PIECES'; JAL JA8943, entregue em 07/02/1999, 196º 777, desmontado em San Bernardino, Califórnia, em dezembro de 2018; pele de fuselagem no suporte do movimento, visível pelo fundo de safira com o número da peça; 40 mm, SW200-2, 65 h; outras opções A6-LRB, VT-ALB, A6-ENZ e HZ-AKN); SUPERSONIC ('LIMITED TO 60 PIECES'; Concorde G-BOAD da British Airways e F-BVFD da Air France; 'Coming Soon'). Instagram oficial @aim.watches (verificado, 10,4 mil seguidores; 'Limited editions | Swiss made')."
M96="J com os modelos e preços do site oficial em 06/12/2026 (o BETA é novo, de 27/11/2026; o LEGENDS hoje se chama LEGENDS MKIIa)."
M97=("Aba Relógios (item 97 das pendências dos posts): incluída a linha nova BETA – Boeing 777 (77 peças); LEGENDS renomeado para LEGENDS MKIIa e fichas do LEGENDS e do ALPHA atualizadas, com os dados do site oficial lidos pela conversa do post em 06/12/2026 e aprovados pelo usuário (a execução v1135 não conseguiu reabrir aimwatches.com: a leitura automática recusou o endereço e o Firecrawl estava sem créditos). "
"A linha 'ALPHA (A380) AUH Edition' hoje é a opção A6-APA do próprio ALPHA (não uma série à parte). O SUPERSONIC tem 60 peças e segue sem foto de produto (só silhueta 'Coming Soon').")
BETA=('BETA – Boeing 777 – edição limitada de 77 peças','https://aimwatches.com/cdn/shop/files/day_revised.png',
 "40 mm, 12,5 mm, Sellita SW200-2 automático, 65 h, safira, 10 atm. Leva pele de fuselagem de um Boeing 777 (o cliente escolhe: JAL JA8943, A6-LRB, Air India VT-ALB, A6-ENZ ou Saudia HZ-AKN), visível pelo fundo de safira. Lançado no site em 27/11/2026; AED 10.100.")
LEG_OLD='LEGENDS Edition with Supermarine Spitfire – edição limitada de 20 peças'
LEG_NEW='LEGENDS MKIIa – Spitfire – edição limitada de 20 peças'
LEG_CAR="42 mm, 11,5 mm, Sellita SW200-1, safira, 10 atm. Fragmento do profundor do Spitfire Mk IIa P7350 (Batalha da Inglaterra). AED 11.936."
ALP='ALPHA Series with A380'
ALP_CAR="40 mm, 12,5 mm, Sellita SW200-1, safira, 10 atm, 380 peças. Metal de um A380 à escolha do cliente (Air France F-HPJA, A6-EDA, Qantas VH-OQE, A6-APA, Singapore 9V-SKE, Lufthansa D-AIMJ, Korean HL7612). AED 10.100."
def snapro(p):
    wb=openpyxl.load_workbook(p,read_only=True)
    mar=[list(r) for r in wb['Marcas'].iter_rows(min_row=1,max_col=13,values_only=True)]
    rel=[list(r) for r in wb['Relógios'].iter_rows(min_row=1,max_col=5,values_only=True)]
    wb.close(); return mar,rel
mar0,rel0=snapro(ENT); print('snap',round(time.time()-t0),flush=True)
wb=openpyxl.load_workbook(ENT); m=wb['Marcas']; w=wb['Relógios']; print('load',round(time.time()-t0),flush=True)
l=[c.row for c in m._cells.values() if c.column==1 and c.value==MARCA]; assert len(l)==1; lm=l[0]
assert m.cell(lm-1,1).value=='ÁIGI', m.cell(lm-1,1).value
m.cell(lm,4).value=D; m.cell(lm,5).value=E; m.cell(lm,6).value=F; m.cell(lm,9).value=I; m.cell(lm,10).value=J
m.cell(lm,13).value=(m.cell(lm,13).value or '')+P+M93+P+M94+P+M95+P+M96+P+M97
rows=sorted(c.row for c in w._cells.values() if c.column==1 and c.value==MARCA)
assert rows==list(range(rows[0],rows[0]+len(rows))), 'nao contiguo'
assert not any('BETA' in str(w.cell(r,2).value) for r in rows)
rl=[r for r in rows if w.cell(r,2).value==LEG_OLD]; assert len(rl)==1
ra=[r for r in rows if w.cell(r,2).value==ALP]; assert len(ra)==1
w.cell(rl[0],2).value=LEG_NEW; w.cell(rl[0],5).value=LEG_CAR; w.cell(ra[0],5).value=ALP_CAR
last=rows[-1]; k=1
for key in sorted((x for x in w._cells if x[0]>last), reverse=True):
    cell=w._cells.pop(key); cell.row=key[0]+k; w._cells[(key[0]+k,key[1])]=cell
r=last+1
for col in range(1,6):
    c=w.cell(r,col); c._style=copy.copy(w.cell(last,col)._style)
w.cell(r,1).value=MARCA; w.cell(r,2).value=BETA[0]; w.cell(r,3).value=BETA[1]; w.cell(r,3).hyperlink=BETA[1]; w.cell(r,5).value=BETA[2]
for c in w._cells.values():
    if c.hyperlink is not None: c.hyperlink.ref=c.coordinate
wb.save(SAI); print('salvo',round(time.time()-t0),flush=True)
del wb,m,w
mar1,rel1=snapro(SAI); ok=True
dif=[(i,j) for i,(a,b) in enumerate(zip(mar0,mar1)) for j in range(13) if a[j]!=b[j]]
print('Marcas difs',dif); ok&= len(mar0)==len(mar1) and set(dif)<={(lm-1,3),(lm-1,4),(lm-1,5),(lm-1,8),(lm-1,9),(lm-1,12)}
ok&= [mar1[lm-1][j] for j in (3,4,5,8,9)]==[D,E,F,I,J]
rel1f=rel1[:last]+rel1[last+k:]
ok&= len(rel0)==len(rel1f)
d2=[i for i,(a,b) in enumerate(zip(rel0,rel1f)) if a!=b]
print('Relógios linhas mudadas',[x+1 for x in d2]); ok&= set(d2)=={rl[0]-1,ra[0]-1}
print('AIM agora:',[x[1] for x in rel1 if x[0]==MARCA],'| seguinte:',rel1[last+k][:2])
wb=openpyxl.load_workbook(SAI); w=wb['Relógios']
ruins=[r for r in range(max(2,rows[0]-50),rows[0]+400) if w.cell(r,3).value and (not w.cell(r,3).hyperlink or w.cell(r,3).hyperlink.target!=w.cell(r,3).value)]
ruins+=[r for r in range(w.max_row-300,w.max_row+1) if w.cell(r,3).value and (not w.cell(r,3).hyperlink or w.cell(r,3).hyperlink.target!=w.cell(r,3).value)]
print('hyperlinks ruins (amostra):',ruins[:10])
print('RESULTADO:','OK' if ok else 'FALHOU',round(time.time()-t0))
