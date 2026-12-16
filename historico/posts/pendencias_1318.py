import sys, openpyxl, time
ENT, SAI = sys.argv[1:3]
t0=time.time(); P=' | Atualizado a partir do post publicado em 16/12/2026: '
MARCA='Akerfalk'
def par(s): return '\n\n'.join(x.strip() for x in s.split('¶'))
I=par("A Åkerfalk nasceu em 2016, em Karlstad, na Suécia, pelas mãos de três amigos vindos da moda: Mikael Söderberg, Joakim Lidbäck e Anders Lipkin. Incomodados com tantos relógios parecidos, eles apostaram numa ideia rara no pulso: um mostrador de 24 horas, em que o ponteiro dá uma única volta por dia. ¶ O primeiro modelo, o First Season, levou meses de esboços e protótipos até chegar ao desenho final, inspirado nos relógios dos anos 1960 e em ícones do design sueco como Fjällräven, Svenskt Tenn e Volvo. Com caixa de 40 mm, vidro abaulado, máquina suíça Ronda e pulseiras de couro Horween, ele conquistou o público por financiamento coletivo e, em 2018, chegou ao Japão pela plataforma Makuake. ¶ Depois vieram o Chronograph, com subdial de 24 horas, e o Äventyr, de espírito aventureiro, com bezel giratório, vidro de safira e 20 ATM. A novidade mais recente é o Mecha Quartz, que troca as 24 horas por um mostrador de 12 e um ponteiro de segundos que desliza; na versão preta, ele é amarelo como a bandeira sueca.")
J=par("First Season — 24 horas, 40 mm, quartzo suíço Ronda 515.24, vidro mineral K1 abaulado, 5 ATM; caixa prata, dourada ou preta fosca (as pretas foscas esgotadas no site em 12/2026) ¶ Second Season — 24 horas, 36 mm, unissex (esgotado no site em 12/2026) ¶ Chronograph 12h/24h — meca-quartz Seiko VK64, 42 mm, subdial de 24 horas (Lake, Forrest e Panda) ¶ Äventyr 24-Hour — quartzo Ronda 515.24, 41,5 mm, vidro de safira, bezel giratório, 20 ATM (Vanta Black e Dull Steel) ¶ Mecha Quartz — Seiko VH31 com ponteiro de segundos contínuo, mostrador de 12 horas, 40 mm (Silk Black e Silk White; na loja desde set/2026)")
M117="I igual à história do post publicado em 16/12/2026 (instagram.com/p/DhAFZABkfrk). Fontes: Scan Magazine, 'Åkerfalk: Make every hour count' (14/01/2020: fundação em 2016 em Karlstad por Mikael Söderberg, Joakim Lidbäck e Anders Lipkin, todos vindos da moda); site oficial akerfalk.se (/pages/the-story: inspiração nos anos 1960 e em Fjällräven, Svenskt Tenn e Volvo, meses de esboços e protótipos; /pages/contact-us: Akerfalk Watches AB, Karlstad; páginas de produto e products.json, lidos em 15 e 16/12/2026); Makuake (estreia no Japão em 2018, depois de financiamento coletivo). Saem da I antiga o Indiegogo em 2017 (sem confirmação; a marca tem perfil no Indiegogo, sem data) e 'movimentos suíços Ronda' para todos os modelos (o Chronograph usa Seiko VK64 e o Mecha Quartz, Seiko VH31)."
M118="J refeita com o movimento e as medidas de cada linha pelas páginas de produto do site oficial (16/12/2026)."
M119="Post de 16/12/2026: preços em real pelo preço cheio em coroas × 0,5471 (open.er-api.com, 16/12/2026): First Season SEK 2.595 (NATO 2.395), Chronograph 2.796 (Panda 3.196), Äventyr 3.596, Mecha Quartz 2.236; em dezembro o site mostrava preços de promoção. O Chronograph 12h/24h branco (AK.004.SI.WH.BRLE.004) não aparece mais na loja; Second Season e First Season preto fosco esgotados. Logo do post: script 'Åkerfalk' branco tirado do Instagram da marca (o logo do site, na K, tem só 201 × 61 px)."
M120="Aba Relógios: coluna E (Características) das linhas First Season, Chronograph, Äventyr 24-Hour e Mecha Quartz recebeu as fichas técnicas do site oficial (16/12/2026); Second Season sem mudança."
E_={'First Season':"Quartzo suíço Ronda 515.24, 40 mm, 10,4 mm de espessura, vidro mineral K1, 5 ATM.",
    'Chronograph':"Meca-quartz Seiko VK64, 42 mm, 12,7 mm de espessura, vidro mineral K1, 5 ATM.",
    'Äventyr 24-Hour':"Quartzo Ronda 515.24, 41,5 mm, 12 mm de espessura, vidro de safira levemente abaulado, bezel giratório, 20 ATM.",
    'Mecha Quartz':"Seiko VH31 (meca-quartz de segundos contínuos), mostrador de 12 horas, 40 mm, 10,3 mm de espessura, vidro mineral K1, 5 ATM."}
def snap(p):
    wb=openpyxl.load_workbook(p,read_only=True)
    a=[list(r) for r in wb['Marcas'].iter_rows(max_col=13,values_only=True)]
    b=[list(r) for r in wb['Relógios'].iter_rows(max_col=5,values_only=True)]
    wb.close(); return a,b
m0,r0=snap(ENT); print('snap',round(time.time()-t0),flush=True)
wb=openpyxl.load_workbook(ENT); m=wb['Marcas']; w=wb['Relógios']; print('load',round(time.time()-t0),flush=True)
l=[c.row for c in m._cells.values() if c.column==1 and c.value==MARCA]; assert len(l)==1; la=l[0]
m.cell(la,9).value=I; m.cell(la,10).value=J
m.cell(la,13).value=(m.cell(la,13).value or '')+P+M117+P+M118+P+M119+P+M120
ros={}
for c in list(w._cells.values()):
    if c.column==1 and c.value==MARCA:
        nome=w.cell(c.row,2).value or ''
        for pre,txt in E_.items():
            if nome.startswith(pre):
                old=w.cell(c.row,5).value or ''
                if txt in old: break
                new=(old.rstrip()+' '+txt).strip()
                w.cell(c.row,5).value=new; ros[c.row]=new; break
print('linhas Relógios alteradas',len(ros))
wb.save(SAI); del wb
m1,r1=snap(SAI)
dm=[(i,j) for i,(a,b) in enumerate(zip(m0,m1)) for j in range(13) if a[j]!=b[j]]
dr=[(i,j) for i,(a,b) in enumerate(zip(r0,r1)) for j in range(5) if a[j]!=b[j]]
ok=len(m0)==len(m1) and len(r0)==len(r1) and set(dm)=={(la-1,8),(la-1,9),(la-1,12)} and set(dr)=={(r-1,4) for r in ros} and m1[la-1][8]==I and m1[la-1][9]==J and all(r1[r-1][4]==v for r,v in ros.items()) and len(ros)==48
print(la,len(ros),dm)
print('RESULTADO:','OK' if ok else 'FALHOU',round(time.time()-t0))
