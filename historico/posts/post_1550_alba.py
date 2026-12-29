"""v1550 (pedido do usuário, 29/12/2026): itens 168, 169 e 171 (Alba) + E/F gravados como texto viram número (valor igual)
+ E da Cornelius & Cie (vazio) pela tabela de F. O item 170 (281 modelos) entra depois, com gravar_marca.py.
Uso: python3 rapido.py post_1550_alba.py ENTRADA SAIDA"""
import sys,re,time,openpyxl
ENT,SAI=sys.argv[1:3]; t0=time.time(); D='historico/alba_novos_2026-12-29/'
I=open(D+'historia_I.txt',encoding='utf-8').read().strip()
a='que em 2026 ganhou um cronógrafo com data grande, o primeiro deste carrossel.'; assert I.count(a)==1
I=I.replace(a,'que em 2026 ganhou um cronógrafo com data grande.')
M=" | Atualizado a partir do post publicado em 29/12/2026: Post da Alba publicado em 28/12/2026 (instagram.com/p/DhhFNspFn3u); I = história do post, 3 parágrafos, sem a menção ao carrossel. Fontes: página Heritage da Seiko Watch Corporation, albawatches.com (About Us e fichas) e alba.jp/rikiwatanabe. Site internacional da marca: albawatches.com (G continua alba.jp). Em 29/12/2026 o arquivo do site internacional tinha 2.185 referências; 281 dos modelos das coleções atuais e da loja oficial da Índia entraram na aba Relógios; cerca de 1.300 modelos mais antigos do mesmo arquivo ainda não estão na planilha (o usuário vai decidir). F (316) é a média só do catálogo japonês; os modelos internacionais do post custam cerca de R$ 608 a R$ 1.095."
F=" Ficha do site oficial internacional (albawatches.com)."
T={'AS9W37X1':'Quartzo VJ42, caixa de aço de 40,95 mm, mostrador roxo em degradê, pulseira de aço, vidro abaulado, 10 bar.',
'AT3L25X1':'Cronógrafo a quartzo VD53, caixa de aço de 39,3 mm, mostrador azul, pulseira de aço, vidro mineral, 10 bar.',
'AM3A41X1':'Cronógrafo a quartzo VD57, caixa de aço de 43 mm, pulseira de aço, vidro mineral, 10 bar.',
'AT3L19X1':'Cronógrafo a quartzo VD53, caixa de aço de 45 mm, mostrador branco-prateado e preto, pulseira de aço, vidro mineral, 10 bar.',
'AT3K07X1':'Cronógrafo a quartzo VD53, caixa de aço de 40,95 mm, pulseira de aço, vidro mineral, 10 bar.'}
def snap(p):
    wb=openpyxl.load_workbook(p,read_only=True); o={}
    for ws in wb.worksheets:
        n={'Marcas':13,'Relógios':5}.get(ws.title,12)
        o[ws.title]=[tuple(r) for r in ws.iter_rows(max_col=n,values_only=True)]
    wb.close(); return o
def links(ws): return {c.coordinate:c.hyperlink.target for c in ws._cells.values() if c.hyperlink is not None}
s0=snap(ENT); wb=openpyxl.load_workbook(ENT); m=wb['Marcas']; w=wb['Relógios']; lk0=[links(m),links(w)]
prev=set(); num=set()
for i,r in enumerate(s0['Marcas'],1):
    if i==1: continue
    for c,k in ((5,'E'),(6,'F')):
        v=r[c-1]
        if isinstance(v,str) and re.fullmatch(r'\d+',v.strip()): m.cell(i,c).value=int(v); prev.add(('Marcas',i,k)); num.add((i,c))
    if r[0]=='Cornelius & Cie':
        assert r[4] is None and int(r[5])==2000; m.cell(i,5).value=2; prev.add(('Marcas',i,'E'))
    if r[0]=='Alba': la=i
m.cell(la,9).value=I; m.cell(la,13).value=m.cell(la,13).value+M; prev|={('Marcas',la,'I'),('Marcas',la,'M')}
novos={}
for i,r in enumerate(s0['Relógios'],1):
    if r[0]=='Alba':
        for k,t in T.items():
            if r[1].endswith(' - '+k):
                u=f'https://www.albawatches.com/storage/product/{k}.PNG'
                c=w.cell(i,3); c.value=u; c.hyperlink=u; w.cell(i,5).value=t+F; novos[f'C{i}']=u; prev|={('Relógios',i,'C'),('Relógios',i,'E')}
assert len(novos)==5
for ws in (m,w):
    for c in ws._cells.values():
        if c.hyperlink is not None: c.hyperlink.ref=c.coordinate
wb.save(SAI); del wb,m,w
s1=snap(SAI); ok=list(s0)==list(s1); dif=set()
for t in s0:
    ok&=len(s0[t])==len(s1[t])
    dif|={(t,i+1,'ABCDEFGHIJKLM'[j]) for i,(a,b) in enumerate(zip(s0[t],s1[t])) if a!=b for j in range(len(a)) if a[j]!=b[j]}
ok&=dif==prev
ok&=all(int(s0['Marcas'][i-1][c-1])==s1['Marcas'][i-1][c-1] for i,c in num)
lk1=[links(x) for x in (lambda b:(b['Marcas'],b['Relógios']))(openpyxl.load_workbook(SAI))]
esp=dict(lk0[1]); esp.update(novos); ok&=lk0[0]==lk1[0] and esp==lk1[1]
print('preço/faixa de texto para número:',len(num),'células | outras:',sorted(prev-{('Marcas',i,'EF'[c-5]) for i,c in num}))
print('RESULTADO:','OK' if ok else 'FALHOU',round(time.time()-t0),'s')
