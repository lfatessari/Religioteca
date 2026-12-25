import sys, openpyxl, time
ENT, SAI = sys.argv[1:3]
t0=time.time()
MARC={
'AEON Brasil':'⏭️ PULAR NO POST – AINDA NÃO VENDE (só lista de espera, sem preço). Decisão do usuário em 25/12/2026; voltar a ela quando abrir a venda. | ',
'Agapever Watches':'⏭️ PULAR NO POST – AINDA NÃO VENDE (só protótipos no Instagram, "coming soon", sem preço). Decisão do usuário em 25/12/2026; voltar a ela quando abrir a venda. | ',
'A and A Watches':'⏭️ PULAR NO POST – decisão do usuário em 25/12/2026. | '}
AFT='Aft and Anchor Watch Co'
I=open('historia_aft.txt',encoding='utf-8').read().rstrip('\n')
MA=' | Atualizado a partir do post publicado em 25/12/2026: I igual à história do post da Aft & Anchor de 25/12/2026. Fontes: site oficial (Our Story e Founders Edition); resenha da Big Wrist Syndicate no YouTube (27/11/2026). A capa do post saiu com fundação 2026, deduzida do primeiro post da marca no Instagram (28/05/2026): o site não informa o ano, a confirmar. Reserva de marcha de 42 h: da resenha e da ficha do movimento, não do site.'
def snap(p):
    wb=openpyxl.load_workbook(p,read_only=True)
    a=[list(r) for r in wb['Marcas'].iter_rows(max_col=16,values_only=True)]
    b=[list(r) for r in wb['Relógios'].iter_rows(max_col=5,values_only=True)]
    n=wb.sheetnames; wb.close(); return a,b,n
m0,r0,n0=snap(ENT); print('snap',round(time.time()-t0),flush=True)
wb=openpyxl.load_workbook(ENT); m=wb['Marcas']; w=wb['Relógios']; print('load',round(time.time()-t0),flush=True)
lin={}
for c in m._cells.values():
    if c.column==1 and c.value in list(MARC)+[AFT]: assert c.value not in lin; lin[c.value]=c.row
assert len(lin)==4,lin
for k,p in MARC.items():
    c=m.cell(lin[k],13); c.value=p+(c.value or '')
la=lin[AFT]; m.cell(la,9).value=I; c=m.cell(la,13); c.value=(c.value or '')+MA
for c in w._cells.values():
    if c.hyperlink is not None: c.hyperlink.ref=c.coordinate
wb.save(SAI); del wb
m1,r1,n1=snap(SAI)
dm={(i+1,j) for i,(a,b) in enumerate(zip(m0,m1)) for j in range(len(a)) if a[j]!=b[j]}
esp={(lin[k],12) for k in MARC}|{(la,8),(la,12)}
print(lin,sorted(dm))
ok=n0==n1 and len(m0)==len(m1) and len(r0)==len(r1) and dm==esp and r0==r1 and m1[la-1][8]==I
print('RESULTADO:','OK' if ok else 'FALHOU',round(time.time()-t0))
