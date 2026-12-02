import sys, openpyxl, time
ENT, SAI = sys.argv[1:3]
t0=time.time(); P=' | Atualizado a partir do post publicado em 01/12/2026: '
MARCA='Aethia'
D="Relógios automáticos de titânio feitos para motociclistas, com 200 m de resistência à água"
M74="D igual ao ⭐ do post publicado em 01/12/2026 (instagram.com/p/DgbMOPCEV61). A bio do Instagram oficial diz 'Wristwatches for Motorcycle Enthusiasts'; a frase antiga falava em atividades outdoor."
I=("A Aethia Watch Company se apresenta como a casa dos relógios de pulso para apaixonados por motocicleta. A marca diz existir para quem se recusa a seguir o caminho esperado e defende que um relógio deve ser mais do que algo que marca as horas: deve fazer parte dos momentos que ficam na memória, como a primeira viagem, a estrada desconhecida ou a moto montada com as próprias mãos. Em 2025, mudou a sede para São Francisco, na Califórnia, no que chama de começo de um novo capítulo."
"\n\nO relógio dessa fase é o PULSIQ, com caixa de titânio de 39 mm e 12,2 mm de espessura, cristal de safira e resistência à água de 200 m. Por dentro trabalha o automático japonês NH38, com parada de segundos, e os números e marcadores recebem Super-LumiNova BGW9 para a leitura no escuro. A pulseira de borracha FKM é trocada em segundos, com opções de náilon e couro. São duas versões: a Rhino, de mostrador cinza, por US$ 600, e a Agate, de mostrador branco, por US$ 650, ambas com 3 anos de garantia."
"\n\nA cultura da moto entra pelos parceiros da marca. Javier Ng, ligado à velocidade e à adrenalina, ajudou a levar a Aethia a um desenho mais expressivo, e Tony Perera trouxe a paixão pelas scramblers e pelo espírito de exploração; o PULSIQ, aliás, foi testado em campo por motociclistas. O próximo passo já tem nome: NOVI, um modelo unissex de caixa menor e desenho mais agressivo, por enquanto mostrado só em imagens de conceito e de protótipo.")
M75=("I igual à história do post publicado em 01/12/2026 (instagram.com/p/DgbMOPCEV61); a história antiga tinha '[⚠️ verificar dados atuais: ano de fundação e fundador]' e saiu inteira. Fontes, todas do site oficial aethiawatch.com, lidas em 01/12/2026: página The Brand (/pages/the-brand: filosofia; 'In 2025, Aethia moved its headquarters to San Francisco'; PULSIQ; cultura de moto; parceiros Javier Ng e Tony Perera); páginas de produto PULSIQ AAJA201 Rhino (US$ 600) e PULSIQ AAJA203 Agate (US$ 650): caixa de titânio, cristal de safira, 39 mm de diâmetro, 12,2 mm de espessura, 20 mm entre asas, 200 m, movimento japonês NH38 automático com hacking, Super-LumiNova BGW9, pulseira de borracha FKM de troca rápida com opções de náilon e couro, 'field-tested by motorcycle enthusiasts'; página Warranty (garantia de fabricante de 3 anos); home (NOVI: unissex, caixa menor, desenho mais agressivo, imagens de conceito e protótipo). Instagram oficial verificado @aethiawatchcompany_usa (H conferida): 'Official home of Aethia. Wristwatches for Motorcycle Enthusiasts. San Francisco, California.' Fora do post, por falta de fonte: ano de fundação e fundador (o site não informa e a busca não achou) e o Activa (o artigo aethiawatch.com/blogs/news/aethia-activa-reveal não está mais no blog e abre como 'página não encontrada' no navegador; a loja só vende o PULSIQ). No post a cidade saiu 'São Francisco', em português; a coluna C não muda. A coluna J ('Activa, PULSIQ') não mudou.")
ANT='PULSIQ Agate (mostrador branco) - AAJA202'; NOVO='PULSIQ Agate (mostrador branco) - AAJA203'
M76=("Aba Relógios: o modelo 'PULSIQ Agate (mostrador branco) - AAJA202' passou a se chamar 'PULSIQ Agate (mostrador branco) - AAJA203' (o site oficial chama o produto de 'PULSIQ AAJA203 Agate', SKU WFPAAJA203; só o endereço da página traz 'aaja202'); a foto não mudou. Só anotado, sem mexer: a linha 'Activa (primeiro modelo, 2024)' tem na coluna C um link que hoje abre como página não encontrada e o site não cita mais esse modelo; a linha 'NOVI (em lançamento)' segue sem foto de produto (só há imagens de conceito).")
def snap(p):
    wb=openpyxl.load_workbook(p,read_only=True)
    a=[list(r) for r in wb['Marcas'].iter_rows(max_col=13,values_only=True)]
    b=[list(r) for r in wb['Relógios'].iter_rows(max_col=5,values_only=True)]
    wb.close(); return a,b
m0,r0=snap(ENT); print('snap',round(time.time()-t0),flush=True)
wb=openpyxl.load_workbook(ENT); m=wb['Marcas']; w=wb['Relógios']; print('load',round(time.time()-t0),flush=True)
l=[c.row for c in m._cells.values() if c.column==1 and c.value==MARCA]; assert len(l)==1; la=l[0]
assert m.cell(la-1,1).value=='Aether'
m.cell(la,4).value=D; m.cell(la,9).value=I
m.cell(la,13).value=(m.cell(la,13).value or '')+P+M74+P+M75+P+M76
rows=[c.row for c in w._cells.values() if c.column==1 and c.value==MARCA and w.cell(c.row,2).value==ANT]
assert len(rows)==1,rows; ro=rows[0]; w.cell(ro,2).value=NOVO
for c in w._cells.values():
    if c.hyperlink is not None: c.hyperlink.ref=c.coordinate
wb.save(SAI); del wb
m1,r1=snap(SAI)
dm=[(i,j) for i,(a,b) in enumerate(zip(m0,m1)) for j in range(13) if a[j]!=b[j]]
dr=[(i,j) for i,(a,b) in enumerate(zip(r0,r1)) for j in range(5) if a[j]!=b[j]]
print(la,ro,dm,dr)
ok=len(m0)==len(m1) and len(r0)==len(r1) and set(dm)=={(la-1,3),(la-1,8),(la-1,12)} and dr==[(ro-1,1)] and m1[la-1][8]==I and m1[la-1][3]==D and r1[ro-1][1]==NOVO
print('RESULTADO:','OK' if ok else 'FALHOU',round(time.time()-t0))
