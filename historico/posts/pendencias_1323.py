import sys, openpyxl, time, copy
ENT, SAI = sys.argv[1:3]
t0=time.time(); P=' | Atualizado a partir do post publicado em 16/12/2026: '
MARCA='Akhor'
def par(s): return '\n\n'.join(x.strip() for x in s.split('¶'))
I=par("""A Akhor nasceu em 2025, em Genebra, pelas mãos de Anissa Bader, doutora e ex-cientista da indústria farmacêutica que desde 2020 comanda a Clamax, empresa de micromecânica fundada em 1988 que fabrica peças para grandes marcas suíças. O nome vem do egípcio antigo: "Akh" é a força imortal da alma, e "or" evoca a nobreza dos materiais. ¶ A estreia foi às vésperas do Geneva Watch Days de 2025, com a coleção Le Temps en Équilibre. Nela, um disco superior parece flutuar no centro do mostrador, e os ponteiros de horas e minutos passam por baixo dele, aparecendo só em parte, graças a um sistema de dois discos patenteado com a Clamax. Dentro bate o calibre AK10, de corda manual, criado para a marca e fabricado em Genebra, com 60 horas de reserva, numa caixa almofadada de 39 mm. ¶ Em 2026, todos os relógios passaram a levar o Poinçon de Genève e a certificação de cronômetro. Vieram também mostradores de pedras naturais, como estromatólito e maw sit sit, e o Nour La Lumière, com indicação de dia e noite e um dromedário em pintura em miniatura entre dunas, inspirado nas raízes norte-africanas da fundadora. Mais recentemente, a marca abriu sua primeira boutique, na Rue du Rhône, em Genebra.""")
J=par("""Le Temps en Équilibre AK-10 — calibre AK10 de corda manual, 4 Hz, 60 h; caixa almofadada de 39 × 11 mm, safira, 3 ATM; Poinçon de Genève e cronômetro COSC ¶ AK-10 aço — White Sunburst, Blue Sunburst e Green Honeycomb, CHF 28.800 ¶ AK-10-D aço com 120 diamantes no aro — White Sunburst, White Honeycomb, Blue Honeycomb, Black Honeycomb e Green Sunburst, CHF 38.800; Black Diamond Dial, CHF 49.800 ¶ AK-10-AU ouro 4N/5N — White Sunburst, Brown Sunburst, Brown Honeycomb e Black Honeycomb, CHF 57.800 ¶ AK-10-AU-D ouro com 120 diamantes — White Honeycomb e Blue Honeycomb, CHF 67.800; Blue Diamond Dial, CHF 77.800 ¶ Mostradores de pedras naturais — aço: Maw Sit Sit e Boulder Opal, CHF 33.800; aço com diamantes: Ruby Heart e Tiger Iron, CHF 43.800; ouro: Chrysocolla, Yellow Kyanite e Deschutes Jasper, CHF 62.800; ouro com diamantes: Stromatolite, CHF 72.800 ¶ Nour La Lumière — AK-10-AU-JN em ouro 5N 18K (CHF 198.000) e AK-10-PT-JN em platina (CHF 208.000), 40 × 12,5 mm, aro com 120 diamantes baguete (4,85 ct), dia e noite com três discos, gravação à mão e pintura em miniatura""")
M121="""I igual à história do post publicado em 16/12/2026 (instagram.com/p/DhAjpk2Ebf5). Fontes: site oficial akhor.ch (home: Poinçon de Genève e COSC em toda a coleção; /our-story; páginas de produto com o calibre AK10, 4 Hz, 60 h, caixa de 39 × 11 mm); WorldTempus (Anissa Bader, doutora e ex-cientista farmacêutica, à frente da Clamax desde 2020; Clamax fundada em 1988, micromecânica, fornecedora de grandes marcas suíças; lançamento em set/2025); Monochrome Watches (Poinçon de Genève em 2026; mostradores de estromatólito e maw sit sit no Geneva Watch Days 2026; primeira boutique na Rue du Rhône, 3, Genebra); imprensa do lançamento (sistema de dois discos patenteado, desenvolvido com a Clamax; Nour La Lumière e as raízes norte-africanas da fundadora). Sai da I antiga a frase de que Anissa Bader é 'cofundadora' e o detalhe de que a Clamax 'detém a patente' (a imprensa diz 'desenvolvido com a Clamax')."""
M122="J refeita com os 26 relógios da página akhor.ch/watch e os preços do site (com IVA) em 16/12/2026."
M123="""Post de 16/12/2026: preços em real pelo franco do site × 6,6608 (open.er-api.com, 16/12/2026). A média dos 26 preços do site é CHF 61.430,77 × 6,6608 = R$ 409.179 (faixa 9), mas E e F não mudaram: o usuário foi avisado e publicou com a faixa 8. A linha 'À Deux Mesures / A Two Beats Choice' da aba Relógios não aparece na coleção do site em 16/12/2026. Na página do AK-10-AU-D Gold Diamond Blue Honeycomb o texto diz pulseira de aligátor azul, mas a foto oficial mostra pulseira branca. Logo do post: só o nome AKHOR, refeito do SVG oficial do site (akhor-logo.svg) sem a linha 'Maison horlogère indépendante Genève'."""
M124="Aba Relógios: 2 linhas novas (Gold Chrysocolla AK-10-AU-CHY e Steel Boulder Opal AK-10-OPB, fontes akhor.ch/watch/gold-chrysocolla e akhor.ch/watch/steel-boulder-opal) e coluna E (Características) das 24 linhas da coleção preenchida com as fichas do site oficial (16/12/2026); 'À Deux Mesures' sem mudança."
NOVAS=[("Le Temps en Équilibre Gold - Chrysocolla - AK-10-AU-CHY","https://cdn.sanity.io/images/ske2w7um/production/92d345e5ccf68a41e299abe278548d8bac4a5914-3264x5624.png","Mostrador de crisocola. Calibre AK10 de corda manual (4 Hz, 60 h). Caixa almofadada de ouro 4N/5N, 39 × 11 mm. Vidro de safira, 3 ATM. Pulseira de aligátor branca. Poinçon de Genève e cronômetro COSC. CHF 62.800 (site oficial, 16/12/2026)."),
("Le Temps en Équilibre Steel - Boulder Opal - AK-10-OPB","https://cdn.sanity.io/images/ske2w7um/production/a50f0fa5fef7240526252e0401feafa02ab50339-3264x5624.png","Mostrador de opala boulder. Calibre AK10 de corda manual (4 Hz, 60 h). Caixa almofadada de aço, 39 × 11 mm. Vidro de safira, 3 ATM. Pulseira de aligátor branca fosca. Poinçon de Genève e cronômetro COSC. CHF 33.800 (site oficial, 16/12/2026).")]
NG="Calibre AK10 de corda manual (4 Hz, 60 h), dia e noite. Mostrador de três discos com gravação à mão, dromedário em pintura em miniatura e dunas. Caixa de ouro 5N 18K, 40 × 12,5 mm, aro com 120 diamantes baguete (4,85 ct). Vidro de safira, 3 ATM. Pulseira de aligátor azul, fecho de ouro com diamantes. Poinçon de Genève e cronômetro COSC e do Observatoire Chronométrique de Genève. CHF 198.000."
NP=NG.replace("ouro 5N 18K","platina").replace("fecho de ouro com diamantes","fecho de platina com diamantes").replace("CHF 198.000","CHF 208.000")
assert NP!=NG and "platina" in NP and "208.000" in NP and "fecho de platina" in NP
GR=[("Le Temps en Équilibre Steel Diamond - ","Calibre AK10 de corda manual (4 Hz, 60 h). Caixa almofadada de aço, 39 × 11 mm, aro com 120 diamantes. Vidro de safira, 3 ATM. Pulseira de aligátor. Poinçon de Genève e cronômetro COSC."),
("Le Temps en Équilibre Steel - ","Calibre AK10 de corda manual (4 Hz, 60 h). Caixa almofadada de aço, 39 × 11 mm, aro polido. Vidro de safira, 3 ATM. Pulseira de aligátor. Poinçon de Genève e cronômetro COSC."),
("Le Temps en Équilibre Gold Diamond - ","Calibre AK10 de corda manual (4 Hz, 60 h). Caixa almofadada de ouro 4N/5N, 39 × 11 mm, aro com 120 diamantes. Vidro de safira, 3 ATM. Pulseira de aligátor e fecho de ouro. Poinçon de Genève e cronômetro COSC."),
("Le Temps en Équilibre Gold - ","Calibre AK10 de corda manual (4 Hz, 60 h). Caixa almofadada de ouro 4N/5N, 39 × 11 mm, aro polido. Vidro de safira, 3 ATM. Pulseira de aligátor e fecho de ouro. Poinçon de Genève e cronômetro COSC."),
("Nour La Lumière Gold",NG),("Nour La Lumière Platinum",NP)]
def snap(p):
    wb=openpyxl.load_workbook(p,read_only=True)
    a=[list(r) for r in wb['Marcas'].iter_rows(max_col=13,values_only=True)]
    b=[list(r) for r in wb['Relógios'].iter_rows(max_col=5,values_only=True)]
    wb.close(); return a,b
m0,r0=snap(ENT); print('snap',round(time.time()-t0),flush=True)
wb=openpyxl.load_workbook(ENT); m=wb['Marcas']; w=wb['Relógios']; print('load',round(time.time()-t0),flush=True)
l=[c.row for c in m._cells.values() if c.column==1 and c.value==MARCA]; assert len(l)==1; la=l[0]
m.cell(la,9).value=I; m.cell(la,10).value=J
m.cell(la,13).value=(m.cell(la,13).value or '')+P+M121+P+M122+P+M123+P+M124
rs=sorted(c.row for c in w._cells.values() if c.column==1 and c.value==MARCA); z=rs[-1]
assert rs==list(range(rs[0],z+1)); assert 'Deux Mesures' in w.cell(z,2).value
existentes={w.cell(r,2).value for r in rs}
NOVAS=[x for x in NOVAS if x[0] not in existentes]
ros={}
for r in rs:
    nome=w.cell(r,2).value or ''
    for pre,txt in GR:
        if nome.startswith(pre):
            if not (w.cell(r,5).value or '').strip():
                w.cell(r,5).value=txt; ros[r]=txt
            break
n=len(NOVAS)
for k in sorted((k for k in w._cells if k[0]>z), reverse=True):
    cell=w._cells.pop(k); cell.row=k[0]+n; w._cells[(k[0]+n,k[1])]=cell
ref=rs[0]
for i,(nome,foto,car) in enumerate(NOVAS,1):
    r=z+i
    for col,v in ((1,MARCA),(2,nome),(3,foto),(5,car)):
        c=w.cell(r,col); c.value=v; c._style=copy.copy(w.cell(ref,col)._style)
    if w.cell(ref,3).hyperlink is not None: w.cell(r,3).hyperlink=foto
for ws in wb.worksheets:
    for c in ws._cells.values():
        if c.hyperlink is not None: c.hyperlink.ref=c.coordinate
wb.save(SAI); del wb; print('save',round(time.time()-t0),flush=True)
m1,r1=snap(SAI)
dm=[(i,j) for i,(a,b) in enumerate(zip(m0,m1)) for j in range(13) if a[j]!=b[j]]
dr=[(i,j) for i,(a,b) in enumerate(zip(r0[:z],r1[:z])) for j in range(5) if a[j]!=b[j]]
depois=r0[z:]==r1[z+n:]
novas=[r1[z-1+i] for i in range(1,n+1)]==[[MARCA,a,b,None,c] for a,b,c in NOVAS]
ok=set(dm)=={(la-1,8),(la-1,9),(la-1,12)} and set(dr)=={(r-1,4) for r in ros} and len(ros)==24 and depois and novas and n==2 and len(r1)==len(r0)+n and m1[la-1][8]==I and m1[la-1][9]==J
print('la',la,'z',z,'E preenchidas',len(ros),'novas',n,novas,'depois',depois,dm)
print('RESULTADO:','OK' if ok else 'FALHOU',round(time.time()-t0))
