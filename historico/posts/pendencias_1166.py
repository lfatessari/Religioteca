import sys, openpyxl, time, copy
ENT, SAI = sys.argv[1:3]
t0=time.time(); P=' | Atualizado a partir do post publicado em 07/12/2026: '
MARCA='Aion Watch'
W='https://static.wixstatic.com/media/'
KS='https://i.kickstarter.com/assets/031/139/654/87490d29237967e28a10fd748d4ae091_original.jpg?anim=false&fit=cover&gravity=auto&height=873&origin=ugc&q=92&v=1603536338&width=1552&sig=Tpf4o5vVAvzTS0bjMV8K0YxC4QvdzMBIvz8j2zO7AGk%3D'
LUCE='Caixa, luneta e fundo de 40 mm impressos em 3D em PLA com pós fotoluminescentes (a caixa inteira brilha no escuro), mostrador guilloché {}, automático Seiko NH35A, 5 ATM. Cor listada no seletor "Dial Color" da ficha oficial (foto "{}"). € 379 no site oficial.'
NOVAS=[
 ['Puro Elemento Luce Blu', W+'7403ca_73f8e6bbdece4371b6b27f6010499ace~mv2.jpg', LUCE.format('azul','Luce blu.jpg')],
 ['Puro Elemento Luce Verde', W+'7403ca_5656e3fdd63544c783a2fdaf1fe40a45~mv2.jpg', LUCE.format('verde','Luce verde.jpg')],
 ['Puro Elemento Luce Black', W+'7403ca_a766eca4a813477c8b3b937917cb2eaa~mv2.jpg', LUCE.format('preto','Luce black.jpg')],
 ['Puro Elemento Luce Bianco', W+'7403ca_6009c0d48fad4abeabfa28d437ff8e3b~mv2.jpg', LUCE.format('branco','Luce bianco.jpg')],
 ['Puro Elemento Mark 3 Notte Turchese', 'https://media.fera.ai/customer_photos/images/001/001/964/064/original/1000102552.jpg', 'Versão do Mark 3 (caixa de 40 mm em carbono impresso em 3D) com mostrador e luneta em tons de turquesa que mudam com a luz. A ficha /product-page/puro-elemento-mark-3-notte-turchese foi retirada da loja oficial (dá "produto não encontrado"), mas as 11 avaliações continuam no site; foto de cliente publicada numa dessas avaliações. Não é o GMT Abisso.'],
]
M=("Item 101 da pendência do post (fotos que faltavam) feito em 07/12/2026 pelo Firecrawl no site oficial aionwatch.com (loja /shop, ficha /product-page/puro-elemento-luce e a ficha retirada do Notte Turchese) e na campanha do Kickstarter: "
   "(a) 'Pure Element (1ª geração, Kickstarter 2020)' ganhou a foto principal da campanha (antes tinha só o link da campanha); "
   "(c) a Luce tem 4 cores de mostrador no seletor da ficha oficial: BLU, VERDE, Black e White/BIANCO (as fotos 5656…, 6009… e a766… são verde, branco e preto, não cinza/prateado/preto como se supunha); entraram 4 linhas, uma por cor, e a linha 'Puro Elemento Luce – edição limitada' ficou como está; "
   "(d) 'Notte Turchese' é o 'Puro Elemento Mark 3 Notte turchese' (ficha retirada da loja, avaliações ainda no site), não o GMT Abisso: entrou 1 linha com a foto de uma avaliação de cliente. Mark II Black/White e Swiss Mark 3 ficaram como estavam.")
def snap(p):
    wb=openpyxl.load_workbook(p,read_only=True)
    a=[list(r) for r in wb['Marcas'].iter_rows(max_col=13,values_only=True)]
    b=[list(r) for r in wb['Relógios'].iter_rows(max_col=5,values_only=True)]
    wb.close(); return a,b
m0,r0=snap(ENT); print('snap',round(time.time()-t0),flush=True)
wb=openpyxl.load_workbook(ENT); m=wb['Marcas']; w=wb['Relógios']; print('load',round(time.time()-t0),flush=True)
print('merged',len(w.merged_cells.ranges),'CF',len(w.conditional_formatting),'DV',len(w.data_validations.dataValidation),'tables',list(w.tables.keys()),'af',w.auto_filter.ref)
l=[c.row for c in m._cells.values() if c.column==1 and c.value==MARCA]; assert len(l)==1; la=l[0]
rs=sorted(c.row for c in w._cells.values() if c.column==1 and c.value==MARCA); z=rs[-1]
assert rs==list(range(rs[0],z+1))
assert w.cell(z,2).value.startswith('Pure Element (1ª'), w.cell(z,2).value
n=len(NOVAS)
for k in sorted((k for k in w._cells if k[0]>z), reverse=True):
    cell=w._cells.pop(k); cell.row=k[0]+n; w._cells[(k[0]+n,k[1])]=cell
w.cell(z,3).value=KS; w.cell(z,3).hyperlink=KS
ref=rs[0]
for i,(nome,foto,car) in enumerate(NOVAS,1):
    r=z+i
    for col,v in ((1,MARCA),(2,nome),(3,foto),(5,car)):
        c=w.cell(r,col); c.value=v; c._style=copy.copy(w.cell(ref,col)._style)
    w.cell(r,3).hyperlink=foto
m.cell(la,13).value=(m.cell(la,13).value or '')+P+M
for ws in wb.worksheets:
    for c in ws._cells.values():
        if c.hyperlink is not None: c.hyperlink.ref=c.coordinate
wb.save(SAI); del wb; print('save',round(time.time()-t0),flush=True)
m1,r1=snap(SAI)
dm=[(i,j) for i,(a,b) in enumerate(zip(m0,m1)) for j in range(13) if a[j]!=b[j]]
antes=all(r0[i]==r1[i] for i in range(z-1))
ultima=r1[z-1][:2]==r0[z-1][:2] and r1[z-1][2]==KS and r1[z-1][3:]==r0[z-1][3:]
depois=r0[z:]==r1[z+n:]
novas=[r1[z-1+i][:3] for i in range(1,n+1)]==[[MARCA,a,b] for a,b,_ in NOVAS]
wb=openpyxl.load_workbook(SAI,read_only=False); w=wb['Relógios']
hl=all(w.cell(z+i,3).hyperlink and w.cell(z+i,3).hyperlink.target==w.cell(z+i,3).value for i in range(0,n+1))
hl2=w.cell(z+n+1,3).hyperlink is None or w.cell(z+n+1,3).hyperlink.target==w.cell(z+n+1,3).value
print('Marcas mudanças',dm,'antes',antes,'ultima',ultima,'depois',depois,'novas',novas,'hyperlinks',hl,hl2,'linhas',len(r0),len(r1))
ok=dm==[(la-1,12)] and antes and ultima and depois and novas and hl and hl2 and len(r1)==len(r0)+n
print('RESULTADO:','OK' if ok else 'FALHOU',round(time.time()-t0))
