import zipfile,re,html,json,openpyxl,time
ENT='/tmp/claude-0/x/n.xlsx'; SAI='/home/claude/trab/Relogios_atualizada_1535.xlsx'
U='https://www.lerhone.com/wp-content/uploads/'
PR='CHF 19.300 na Suíça com imposto (ficha oficial).'
DED=' (material deduzido pela referência; ficha oficial não lida)'
# ref -> (de, para) no texto de E ; foto nova
E={
'R1SS013-1-A99D':('Aço. ','Aço 316L, mostrador cinza e azul, couro preto. '),
'R1SS351-1-A99D':('Aço. ','Aço 316L com luneta em DLC preto, mostrador azul índigo desbotado, couro preto. '+PR+' '),
'R1SS096-1-A99D':('Aço. ','Aço 316L, mostrador preto, couro preto. '+PR+' '),
'R1DD097-1-A99D':('Aço com DLC preto, pulseira de jacaré','Aço com DLC preto, mostrador preto, pulseira de jacaré'),
'R1DD09O-1-A9OD':('Aço com DLC. ','Aço 316L com DLC preto, mostrador preto e laranja, couro preto com costura laranja. '+PR+' Esgotado. '),
'H1SS012-1-C91D':('Aço. ','Aço'+DED+'. '),
'H1SS012-1-S00D':('Aço, pulseira de aço. ','Aço 316L, mostrador prata e preto em dois tons, pulseira de aço. CHF 12.500 sem imposto; esgotado. '),
'H1SS091-1-C91D':('Aço, mostrador preto. ','Aço, mostrador preto'+DED+'. '),
'H1SS091-1-S00D':('Aço, mostrador preto','Aço 316L, mostrador preto'),
'H3PG151-1-P00D':('luneta com diamantes. ','luneta com 60 diamantes, mostrador de aventurina azul e lua de madrepérola. '),
'H3PG151-1-A51D':('Ouro rosa, luneta com diamantes, couro azul. ','Ouro rosa, luneta com diamantes, couro azul'+DED+'. '),
'H3PG091-1-A99D':('Ouro rosa, mostrador preto "cósmico", couro. ','Ouro rosa, mostrador preto "cósmico", couro'+DED+'. '),
'H5PG151-1-A51A':('luneta com 60 diamantes','luneta com 68 diamantes (a ficha oficial diz 68; o catálogo de 2022, 60)'),
'H5PG3J2L1-A51A':('37 mm em ouro rosa com pedras','37 mm em ouro rosa com diamantes e safiras'),
'M1TT091-1-A99D':('Titânio, mostrador preto "cósmico". ','Titânio grau 5, mostrador preto "cósmico", couro de jacaré preto, certificado COSC. CHF 21.600 na Suíça com imposto. '),
'M1TT151-1-A00D':('Titânio, mostrador de aventurina, luneta com diamantes. ','Titânio grau 5, luneta com 64 diamantes (0,7 ct), mostrador de aventurina azul com 12 diamantes, couro branco. CHF 27.000 na Suíça com imposto. '),
'M1PG091-2-A99D':('Ouro rosa, mostrador preto "cósmico". ','Ouro rosa, mostrador preto "cósmico", couro preto. O site também usa a referência M1PG091-1-A99D numa das listas, sem ficha própria confirmada. '),
'M1PG151-2-A51D':('luneta com diamantes, couro azul. ','luneta com 64 diamantes (0,7 ct), 12 diamantes no mostrador, couro azul. CHF 44.200 na Suíça com imposto. '),
'M2PG151-2-A51A':('luneta com diamantes. ','luneta com 64 diamantes (0,7 ct), 12 diamantes no mostrador, couro azul. CHF 41.000 na Suíça com imposto. '),
'M2PG251-2-A51A':('luneta com cravação neve. ','luneta com cravação neve de 270 diamantes (1,4 ct), 12 diamantes no mostrador, couro azul. CHF 52.800 na Suíça com imposto. '),
'R4PG012U1-A80D':('Ouro rosa. ','Ouro rosa, couro marrom. '),
'R4DD301U1-A99D':('DLC. ','DLC preto (deduzido pela referência; ficha oficial não lida). '),
'R3TT094U1-A99D':('Titânio. ','Titânio preto, mostrador preto com guilhochê vertical, couro preto; esgotado. '),
'R3WG051U1-A99D':('Ouro branco. ','Ouro branco, mostrador azul. '),
'R2WG091U1-A99D':('Ouro branco. ','Ouro branco, mostrador preto. '),
'R2WP092U1-A90D':('Ouro (a legenda da foto diz ouro rosa). ','Ouro branco e ouro rosa. '),
}
HORO=[k for k in E if re.match(r'R[234]',k)]
FOTO={'H1SS012-1-S00D':U+'2022/05/H1SS012-1-S00D_Soldat-Face_SD-270ko-735x1024.jpg',
'H1SS091-1-S00D':U+'2022/05/Hedonia-stainless-steel-watch-H1SS091-1-S00D-Soldat-Face-731x1024.jpg',
'H3PG151-1-P00D':U+'2022/05/H3PG151-1-P00D_Soldat-Face_SD-330ko-735x1024.jpg'}
wb=openpyxl.load_workbook(ENT,read_only=True)
R={}; 
for i,r in enumerate(wb['Relógios'].iter_rows(min_row=205488,max_row=205576,max_col=5,values_only=True),205488): R[i]=r
M={r[0]:(i,r) for i,r in enumerate(wb['Marcas'].iter_rows(max_col=13,values_only=True),1) if r[0]}
rel={}; mar={}; usados=set()
for i,(ma,b,c,d,e) in R.items():
    if ma=='Le Rhöne':
        ref=b.split(' - ')[-1]
        if ref=='H1TT012-1-S00D':
            rel[f'B{i}']='Hedönia Titanium Special Edition (sem referência publicada)'
            rel[f'C{i}']='https://www.lerhone.com/product/hedonia-titanium-special-edition/'
            rel[f'E{i}']='Visto só no título da página de produto oficial (link da página, que não abriu para leitura). Pode ser o mesmo relógio do Hedönia Chaac ou do Hedönia Angel em titânio; a confirmar.'
            usados.add(ref); continue
        if ref in E:
            a,p=E[ref]; assert e.count(a)==1,(ref,a,e); n=e.replace(a,p)
            if ref in HORO: assert n.count('45 mm, 100 m.')==1,n; n=n.replace('45 mm, 100 m.','45 mm, 30 m (ficha oficial).' if ref=='R3TT094U1-A99D' else '45 mm, 100 m (catálogo de 2022).')
            rel[f'E{i}']=n; usados.add(ref)
        if ref in FOTO: rel[f'C{i}']=FOTO[ref]
        if b.startswith('Moön Blackout'): rel[f'E{i}']=e+' Feito em colaboração com a Qlock, 2022.'
    if ma=='Leman Watches' and 'All Black' in b:
        a='(no Kickstarter de 2024 se chamava "Black & White", versão "panda")'; assert a in e
        rel[f'E{i}']=e.replace(a,'(provavelmente a versão "Black & White" do Kickstarter de 2024; a confirmar)')
    if ma=='Liberum' and '€ 550 (Time+Tide via Pulse)' in e: rel[f'E{i}']=e.replace('€ 550 (Time+Tide via Pulse)','US$ 763 na loja oficial (€ 550 no lançamento, segundo a Time+Tide via Pulse)')
assert usados==set(E)|{'H1TT012-1-S00D'},set(E)-usados
L,lr=M['Liberum']; J=lr[9]
for a,p in (('€ 195','US$ 195'),('€ 283','US$ 283'),('€ 326','US$ 326'),('€ 304','US$ 304'),('fumê; € 550','fumê; US$ 763')): assert J.count(a)==1,a; J=J.replace(a,p)
mar[f'J{L}']=J; mar[f'F{L}']='2064'
m=lr[12]
i0=m.index('F: média dos 5 relógios'); i1=m.index('I: origem com o filho')
m=m[:i0]+'F: média dos 5 relógios da loja oficial (DMD001 195, Aluminium 283, Full Lume 304, PMH Doodle 326, RE-XHAUST 763) = US$ 374,20 × 5,5146 = R$ 2.064 → E = 2 (a loja mostra os preços em dólar; a Time+Tide, via Pulse, deu € 550 para o RE-XHAUST no lançamento). '+m[i1:]
a='Preços do products.json lidos como euros (loja italiana).'; assert a in m; m=m.replace(a,'Preços da loja oficial em dólar.')
mar[f'M{L}']=m+' | Corrigido em 28/12/2026 (v1535): preços de F, J e M estavam em euros por engano (F 2330 → 2064).'
L,lr=M['Le Rhöne']; J=lr[9]; a='a primeira coleção'; assert J.count(a)==1; mar[f'J{L}']=J.replace(a,'a primeira coleção; CHF 19.300')
mar[f'M{L}']=lr[12]+' | Corrigido em 28/12/2026 (v1535): saiu a linha "Hedönia H1TT012-1-S00D" (a página do site é cópia de rascunho da ficha do H1SS012-1-S00D, em aço, que já está na lista) e entrou "Hedönia Titanium Special Edition", vista só no título da página de produto. Fotos trocadas em H1SS012-1-S00D, H1SS091-1-S00D e H3PG151-1-P00D (eram de outra referência). Materiais, cores e preços conferidos nas fichas oficiais e nos títulos das páginas; os ainda deduzidos pela referência estão marcados em cada linha. A conferir: catálogo de 2023 (PDF acima de 50 MB), EveryWatch (exige login) e as 5 linhas com material deduzido pela referência.'
L,lr=M['Leman Watches']; mar[f'M{L}']=lr[12]+' | Anotado em 28/12/2026 (v1535): a confirmar se o "Black & White" do Kickstarter de 2024 é o mesmo relógio que a loja vende hoje como All Black.'
json.dump({'relogios':rel,'marcas':mar},open('/home/claude/trab/correcoes_1535.json','w'),ensure_ascii=False,indent=1)
wb.close()
esc=lambda t:html.escape(t,quote=False).encode('ascii','xmlcharrefreplace').decode()
z=zipfile.ZipFile(ENT); S1='xl/worksheets/sheet1.xml';S3='xl/worksheets/sheet3.xml';RL='xl/worksheets/_rels/sheet3.xml.rels'
novo={}
for f,ch in ((S1,mar),(S3,rel)):
    s=z.read(f).decode()
    for k,v in ch.items():
        i=s.index(f'<c r="{k}"'); j=s.index('</c>',i)+4; cel=s[i:j]
        q,n=re.subn(r'<is><t[^>]*>.*?</t></is>',lambda _:'<is><t xml:space="preserve">'+esc(v)+'</t></is>',cel,flags=re.S); assert n==1,(k,cel[:200])
        s=s[:i]+q+s[j:]
    if f==S3:
        rr=z.read(RL).decode()
        for k,v in ch.items():
            if k[0]!='C': continue
            rid=re.search(rf'ref="{k}" r:id="([^"]+)"',s)[1]
            i=rr.index(f' Id="{rid}"/>'); i0=rr.rindex('<Relationship ',0,i)
            t=rr[i0:i]; q,n=re.subn(r'Target="[^"]*"','Target="'+html.escape(v)+'"',t); assert n==1
            rr=rr[:i0]+q+rr[i:]
        novo[RL]=rr.encode()
    novo[f]=s.encode()
o=zipfile.ZipFile(SAI,'w',zipfile.ZIP_DEFLATED)
for i in z.infolist(): o.writestr(i,novo.get(i.filename) or z.read(i.filename))
o.close()
# conferência: só mudou o previsto
def rows(p,s,mc):
    w=openpyxl.load_workbook(p,read_only=True); return [tuple(r) for r in w[s].iter_rows(max_col=mc,values_only=True)]
ok=True
for s,mc,ch in (('Marcas',13,mar),('Relógios',5,rel),('Planilha1',13,{}),('Tabela de faixa de preços',13,{})):
    a,b=rows(ENT,s,mc),rows(SAI,s,mc); d={}
    if len(a)!=len(b): ok=False
    for i,(x,y) in enumerate(zip(a,b),1):
        if x!=y:
            for j,(p,q) in enumerate(zip(x,y)):
                if p!=q: d['ABCDEFGHIJKLM'[j]+str(i)]=q
    print(s,len(a),len(b),'mudaram',len(d),'previstas',len(ch)); ok&=(d==ch)
w=openpyxl.load_workbook(SAI,read_only=True); from collections import Counter
n=Counter(r[0] for r in w['Relógios'].iter_rows(min_row=205400,max_col=1,values_only=True)); print({k:n[k] for k in ('Leman Watches','Le Rhöne','Liberum','Alazan')})
print('RESULTADO:','OK' if ok else 'FALHOU')
