import sys, openpyxl, time
ENT, SAI = sys.argv[1:3]
t0=time.time(); P=' | Atualizado a partir do post publicado em 29/11/2026: '
D="Relógios automáticos de visual urbano e robusto, feitos na Alemanha em séries pequenas e limitadas."
M54="D igual ao ⭐ do post publicado em 29/11/2026 (instagram.com/p/DgVldfJlgDI)."
I=("A Aeronom é uma marca alemã independente, tocada por uma equipe pequena sob o comando de Carlos Hartmann, que aposta em um único relógio: o Aero One, lançado sempre em edições limitadas. A proposta é levar o estilo da rua para o pulso, com caixa larga e angulosa, aro grosso e preço acessível para um automático."
"\n\nA estreia foi em 2022, depois de cerca de dois anos de desenvolvimento: 200 peças a € 495, com venda limitada a um relógio por cliente. Por dentro bate o Miyota 8217, um automático japonês regulado na Alemanha, com um pequeno mostrador de 24 horas às 9. Poucos meses depois veio o Carolina Blue, de mostrador azul-claro, uma homenagem ao basquete e a Michael Jordan: só 23 peças, esgotadas em 24 horas."
"\n\nEm 2023 foi a vez do Aero One BLK, todo preto, com revestimento DLC e um diamante negro cravado no aro, às 12 horas. Foram mais 200 peças, a € 595. A edição mais recente é o Big Panda, de mostrador branco com submostrador escuro e apenas 50 unidades.")
M55=("I igual à história do post publicado em 29/11/2026 (instagram.com/p/DgVldfJlgDI). Fontes: página oficial About us (Carlos Hartmann, equipe pequena, ~2 anos de desenvolvimento, Carolina Blue com 23 peças esgotadas em 24 h); Time+Tide (OG: 200 peças, € 495, um relógio por cliente; BLK: 20/09/2023, 200 peças, € 595, diamante negro às 12); Oracle of Time (Miyota 8217 regulado na Alemanha); aBlogtoWatch (DLC); Instagram @aeronom_watches (Carolina Blue: posts de 13 e 15/09/2022, 'Our tribute to the GOAT #michaeljordan', 'Limited to 23 Pieces'; Big Panda: 'WE ARE LIVE… 50 limited edition pieces', posts de 31/10 e 01/11/2024, ou seja, lançado no fim de 2024 e não em fev/2025; o post de jan/2022 do Aero One tem local 'Mannheim, Germany'). Ficaram fora do texto, a confirmar: a inspiração no Notorious B.I.G. (só Time+Tide) e a cidade (Mannheim × Pforzheim).")
FOTO="https://www.instagram.com/p/Cic_b_Erlyq/"
CAR_CB_NOVO=("Mostrador azul-claro com acabamento sunray, caixa e pulseira de aço; anunciado no Instagram da marca em 13/09/2022 e lançado em 15/09/2022, com pré-venda de 24 horas para donos do Aero One; 'Our tribute to the GOAT' (Michael Jordan). [⚠️ a confirmar: movimento ETA 2824, citado numa arte do Instagram da marca de set/2022]")
BP_ADD=" Lançado no Instagram da marca em 31/10/2024 ('WE ARE LIVE', 50 peças)."
def snap(p):
    wb=openpyxl.load_workbook(p,read_only=True)
    a=[list(r) for r in wb['Marcas'].iter_rows(max_col=13,values_only=True)]
    b=[list(r) for r in wb['Relógios'].iter_rows(max_col=5,values_only=True)]
    wb.close(); return a,b
m0,r0=snap(ENT)
wb=openpyxl.load_workbook(ENT); m=wb['Marcas']; w=wb['Relógios']
l=[c.row for c in m._cells.values() if c.column==1 and c.value=='Aeronom']; assert len(l)==1; la=l[0]
m.cell(la,4).value=D; m.cell(la,9).value=I
m.cell(la,13).value=(m.cell(la,13).value or '')+P+M54+P+M55
rows={w.cell(c.row,2).value:c.row for c in w._cells.values() if c.column==1 and c.value=='Aeronom'}
rc=rows['Aero One Carolina Blue – edição limitada de 23 peças']; rb=rows['Aero One Big Panda']
w.cell(rc,3).value=FOTO; w.cell(rc,3).hyperlink=FOTO
e=w.cell(rc,5).value; assert 'sem foto achada' in e
# substitui o trecho sobre "sem foto achada" pela nova descrição
i=e.index(' Visto só no título'); w.cell(rc,5).value=e[:i]+' '+CAR_CB_NOVO
w.cell(rb,5).value=w.cell(rb,5).value.rstrip()+BP_ADD
for c in w._cells.values():
    if c.hyperlink is not None: c.hyperlink.ref=c.coordinate
wb.save(SAI); del wb
m1,r1=snap(SAI)
dm=[(i,j) for i,(a,b) in enumerate(zip(m0,m1)) for j in range(13) if a[j]!=b[j]]
dr=[(i,j) for i,(a,b) in enumerate(zip(r0,r1)) for j in range(5) if a[j]!=b[j]]
print(dm,dr); print(r1[rc-1][4]); print(r1[rb-1][4])
ok=len(m0)==len(m1) and len(r0)==len(r1) and set(dm)=={(la-1,3),(la-1,8),(la-1,12)} and set(dr)=={(rc-1,2),(rc-1,4),(rb-1,4)}
print('RESULTADO:','OK' if ok else 'FALHOU',round(time.time()-t0))
