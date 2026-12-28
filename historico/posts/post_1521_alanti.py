import sys,time,openpyxl
ENT,SAI=sys.argv[1:3]; MARCA='Alanti Watches'; t0=time.time()
K='https://alanti.me/cdn/shop/files/ALANTI_WATCHES_LOGO.png'
I=("Aos cinco anos, Al Antimia convenceu o avô a lhe dar um relógio de corda. Dias depois, desmontou tudo para entender como funcionava. A curiosidade ficou. Já adulto, ele se mudou para o Canadá, fez MBA na Universidade de Toronto e descobriu ali o gosto pelo design. O empurrão final veio dos mostradores de pedra da suíça H. Moser & Cie. Assim nasceu a Alanti, em Ottawa.\n\n"
"A ideia é levar pedras raras ao pulso, e é o próprio Al quem escolhe cada uma. Tem olho de tigre dourado e vermelho, tiger iron e aventurina, que lembra um céu estrelado. O Abalone foge à regra: é feito de concha. E o Ultrablack vai para o outro extremo, com um material que absorve 99,4% da luz. A caixa é sempre a mesma: 38 mm, em aço, com movimento automático japonês Miyota.\n\n"
"O mais curioso é o Tiffany Lapis. Ele saiu de um lápis-lazúli considerado imperfeito, que Al encontrou esquecido numa prateleira. A pedra rendeu só doze mostradores, e o relógio entrou na lista dos melhores mostradores de pedra de 2026 do site britânico Oracle of Time.")
L='Não – alanti.me abriu normalmente no navegador (Chrome) em 27/12/2026, inclusive products.json'
M=" | Atualizado a partir do post publicado em 27/12/2026: K trocado: a célula trazia o logo da Alato; o cabeçalho do site oficial tem imagem de logo (corrige a nota anterior de que usa só texto). I igual à história do post da Alanti de 27/12/2026. Fontes: site oficial (About us, páginas dos 7 relógios e blog de 05/01/2026); Oracle of Time (Best Stone Dial Watches of 2026). A capa do post saiu com fundação 2022, que só o Microbrand Atlas e o Lug2Lug trazem, sem dizer a origem: a confirmar. A marca não usa referência: 41414 e 41415, na loja, acompanham a cor da pulseira e se repetem em relógios diferentes. O site cita o Instagram @alanti.me, que não abre; o ativo é o @alantiwatches."
CAR={'Aventurine – com data':'Mostrador de aventurina, com data. Caixa de 38 mm em aço 316L, 9,1 mm de espessura (10,3 mm com o vidro), safira dupla abaulada, movimento automático Miyota 9015, 50 m. Esgotado no site oficial.',
'Red Tiger Eye – com data':'Mostrador de olho-de-tigre vermelho, com data. Caixa de 38 mm em aço 316L, 9,1 mm de espessura (10,3 mm com o vidro), safira dupla abaulada, movimento automático Miyota 9015, 50 m.',
'Tiffany Lapis – edição muito limitada':'Mostrador de lápis-lazúli com incrustação azul nas imperfeições. Caixa de 38 mm em aço 316L, 9,1 mm de espessura (10,3 mm com o vidro), safira dupla abaulada, movimento automático Miyota 9015, 50 m. Só doze mostradores foram feitos ("Very Limited Edition").'}
def snap(p):
    wb=openpyxl.load_workbook(p,read_only=True); o={}
    for ws in wb.worksheets:
        n={'Marcas':13,'Relógios':5}.get(ws.title,12)
        o[ws.title]=[tuple(r) for r in ws.iter_rows(max_col=n,values_only=True)]
    wb.close(); return o
s0=snap(ENT)
wb=openpyxl.load_workbook(ENT); m=wb['Marcas']; w=wb['Relógios']
l=[c.row for c in list(m._cells.values()) if c.column==1 and c.value==MARCA]; assert len(l)==1; la=l[0]
m.cell(la,11).value=K; m.cell(la,11).hyperlink=K
m.cell(la,9).value=I; m.cell(la,12).value=L
c=m.cell(la,13); c.value=(c.value or '')+M
rs={}
for r in range(90000,w.max_row+1):
    if w.cell(r,1).value==MARCA and w.cell(r,2).value in CAR: rs[w.cell(r,2).value]=r
assert len(rs)==3,rs
for n,r in rs.items(): w.cell(r,5).value=CAR[n]
wb.save(SAI); wb.close()
s1=snap(SAI); ok=True
for t in s0:
    a,b=s0[t],s1[t]
    if len(a)!=len(b): ok=False; print('ERRO linhas',t)
    for i,(x,y) in enumerate(zip(a,b),1):
        if x!=y:
            d=[j+1 for j in range(len(x)) if x[j]!=y[j]]
            if t=='Marcas' and i==la and set(d)<={9,11,12,13}: continue
            if t=='Relógios' and i in rs.values() and d==[5]: continue
            ok=False; print('ERRO',t,i,d)
print('linha',la,rs, round(time.time()-t0),'s'); print('RESULTADO:', 'OK' if ok else 'FALHOU')
