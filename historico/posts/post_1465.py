import sys, openpyxl, time
ENT, SAI = sys.argv[1:3]; t0=time.time(); MARCA='Alain Blanco'
I=open('historia_ab.txt',encoding='utf-8').read().rstrip('\n')
MA=' | Atualizado a partir do post publicado em 25/12/2026: I igual à história do post da Alain Blanco. Fontes: site oficial (quadros "Our story" e "Specifications"), Instagram @alainblancowatches (última publicação em 20/02/2025) e post do Alain Blanco no Facebook (25/01/2025). A capa saiu com fundação 2025, o ano da apresentação pública (o site não informa a fundação). A confirmar: se a campanha do Kickstarter aconteceu e se a marca chegou a vender. Fotos do post: Red e Green, dos posts do Instagram; Aventurine e Turquoise, do vídeo oficial em 3D (reel DGDrwp-MWzz).'
def snap(p):
    wb=openpyxl.load_workbook(p,read_only=True)
    a=[list(r) for r in wb['Marcas'].iter_rows(max_col=16,values_only=True)]
    b=[list(r) for r in wb['Relógios'].iter_rows(max_col=5,values_only=True)]
    n=wb.sheetnames; wb.close(); return a,b,n
m0,r0,n0=snap(ENT)
wb=openpyxl.load_workbook(ENT); m=wb['Marcas']; w=wb['Relógios']
l=[c.row for c in m._cells.values() if c.column==1 and c.value==MARCA]; assert len(l)==1; la=l[0]
m.cell(la,9).value=I; c=m.cell(la,13); c.value=(c.value or '')+MA
for c in w._cells.values():
    if c.hyperlink is not None: c.hyperlink.ref=c.coordinate
wb.save(SAI); del wb
m1,r1,n1=snap(SAI)
dm={(i+1,j) for i,(a,b) in enumerate(zip(m0,m1)) for j in range(len(a)) if a[j]!=b[j]}
ok=n0==n1 and len(m0)==len(m1) and dm=={(la,8),(la,12)} and r0==r1 and m1[la-1][8]==I
print(la,sorted(dm)); print('RESULTADO:','OK' if ok else 'FALHOU',round(time.time()-t0))
