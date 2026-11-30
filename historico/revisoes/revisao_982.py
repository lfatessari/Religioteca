import sys, openpyxl, time
from urllib.parse import quote
ENT, SAI = sys.argv[1:3]
t0=time.time()
def enc(u): return quote(u, safe=":/?&=%#+~;,@!$'()*[]-._")
OF="https://www.marcolangwatches.com/wp-content/uploads/2020/12/"
FOTOS={
 "Zweigesicht-1 – aço – edição limitada de 18 peças (somando as três versões)": OF+"steilschraeg_Front_1_Stahl_blauer_Zeiger_blaues_Band-2.jpg",
 "Zweigesicht-1 – ouro rosa – edição limitada de 18 peças (somando as três versões)": OF+"steilschraeg_Front_1_rose_rose_Zeiger_braunes_Band-2.jpg",
 "Zweigesicht-1 – platina – edição limitada de 18 peças (somando as três versões)": OF+"steilschraeg_Front_1_Stahl_rose_Zeiger_schwarzes_Band-2.jpg",
}
E_PLAT=("Caixa de platina (Variation III no site oficial), 40 mm, 9,5 mm (12,5 mm com os vidros abaulados), ponteiros de ouro rosa, pulseira de crocodilo preta. Relógio de duas faces: frente prateada guilhochada clous de Paris e verso esqueletizado de prata maciça com esmalte grand feu azul. Calibre manual ml-01 (70 h de reserva). Indicador de choques opcional. 5 bar. Lançado em dezembro de 2020; 68.000 euros com indicador de choques, 62.500 euros sem (sem impostos).")
SS_OLD="Seven Spheres"
SS_NEW="Seven Spheres – edição limitada de 18 peças"
SS_FOTO="https://www.marcolangwatches.com/wp-content/uploads/2026/03/Lang_Marco_Seven_Spheres_V1_mitGravur_Verlauf_2.jpg"
SS_E=("Caixa de platina 950, 42 mm, 10 mm (18 mm com o vidro de safira abaulado), lateral polida ou gravada a mão (o site oficial mostra versões com e sem gravura). Turbilhão central de sete eixos com sete anéis de titânio encaixados; anel de minutos de prata maciça com números vermelhos e ponteiros de aço azulado. Calibre manual próprio ml-02/7sp (35,7 mm, 3 Hz, 43 rubis, 55 h de reserva, quatro tambores). 5 bar. Pulseira de crocodilo azul com fivela de platina. Apresentado em março de 2026, depois de três anos de desenvolvimento; 250.000 euros sem impostos, vendido direto pelo relojoeiro. Edição de 18 peças segundo Monochrome, aBlogtoWatch e Timekeepers (a SJX diz que não é limitada; o site oficial não diz).")
I_ML=("Marco Lang nasceu em 1971 e é relojoeiro de quinta geração: o pai, Rolf Lang, restaurava relógios e instrumentos científicos em Dresden. Formou-se mecânico de precisão em Glashütte e aprendeu relojoaria com Ihno Flessner, no norte da Alemanha, onde passou anos construindo relógios de pêndulo de precisão. Em 1999 voltou a Dresden e, no início de 2001, fundou com Mirko Heyne a manufatura Lang & Heyne, que ajudou a estabelecer um padrão de excelência em acabamento manual e arquitetura clássica de movimentos. É membro da AHCI desde 2005. Em 2013 vendeu a maior parte das suas ações e, em 2019, deixou a Lang & Heyne, que segue como marca distinta."
"\n\nEm 2020 abriu um ateliê com o próprio nome em Dresden e lançou o Zweigesicht-1 (\"duas faces\"), relógio que mostra as horas dos dois lados, com calibre manual próprio ml-01 e indicador de choques opcional, numa série de apenas 18 peças em aço, ouro rosa ou platina. Em 2023 tornou públicos os desenhos do seu movimento. Em 2026, depois de três anos de desenvolvimento, apresentou o Seven Spheres, turbilhão central de sete eixos em caixa de platina. A produção é minúscula, quase individual."
"\n\nHoje Marco Lang é reverenciado como um dos maiores nomes da alta relojoaria alemã independente, dirigindo-se a colecionadores que valorizam autoria, acabamento excepcional e herança de Dresden.")
P=" | Revisão a pedido do usuário em 30/11/2026 (v982): "
M_ML=("I revisto: tirado 'alta complicação' (o Zweigesicht-1 tem horas, minutos, segundos e indicador de choques), acrescentados nascimento em 1971, quinta geração, formação, fundação da Lang & Heyne com Mirko Heyne em 2001, AHCI desde 2005, venda das ações em 2013, saída em 2019, ateliê próprio em 2020, código aberto em 2023 e Seven Spheres em 2026; saiu a nota '[⚠️ …]' (Lang & Heyne confirmada como marca distinta). Fontes: site oficial marcolangwatches.com (main-page/biografia, watches, the-seven-spheres, impressum), AHCI (ahci.ch/members/marco-lang), Wikipedia (Lang & Heyne), SJX (2019, 2020, 2023). Aba Relógios: fotos dos três Zweigesicht-1 trocadas pelas do site oficial (a de platina é a 'Variation III' do site); Seven Spheres renomeado para '– edição limitada de 18 peças' (Monochrome, aBlogtoWatch, Timekeepers; SJX diverge) e foto oficial. Nenhum modelo novo: o site oficial lista só Seven Spheres e Zweigesicht-1. "
"Ainda a verificar: H @marcolangdresden — o site oficial não tem link de redes sociais; a SJX (2019) e a busca mostram o perfil @marcolangwatches ('marco lang'); o e-mail do site usa o domínio marcolangdresden.de. E/F não alterados: preços conhecidos de 51.500 a 68.000 euros (Zweigesicht-1) e 250.000 euros (Seven Spheres).")
M_MK=("Conferido de novo: o catálogo (collections/all) tem só The Nizam, The Captain e The Raja, mais uma bracelete e quatro pulseiras; o blog tem um artigo (História do mercado indiano de relógios, 23/10/2025); nenhum modelo novo. A página de contato só dá e-mail (info@marcksandco.in), sem cidade nem país: B/C (USA/Raleigh) continuam vindo só do Microbrand Atlas. K é a versão branca do logo (o site não tem outra). Peças históricas da casa original (assinadas C. Marcks & Co., Bombay & Poona) não foram gravadas como relógios: 18 resultados de leilão na EveryWatch, relógio-broche fênix c. 1890 (Renaissance Antiques), relógio de trincheira de ouro c. 1914–20 (eBay), relógio de bolso do Nizam por Grandjean c. 1900 (Antiquorum).")
def snap(p):
    wb=openpyxl.load_workbook(p,read_only=True)
    a=[list(r) for r in wb['Marcas'].iter_rows(max_col=13,values_only=True)]
    b=[list(r) for r in wb['Relógios'].iter_rows(max_col=5,values_only=True)]
    wb.close(); return a,b
m0,r0=snap(ENT); print('snapshot',round(time.time()-t0),flush=True)
wb=openpyxl.load_workbook(ENT); m=wb['Marcas']; w=wb['Relógios']
idx={c.value:c.row for c in m._cells.values() if c.column==1 and c.value in ('Marco Lang','Marcks & Co.')}
lml, lmk = idx['Marco Lang'], idx['Marcks & Co.']
m.cell(lml,9).value=I_ML
m.cell(lml,13).value=(m.cell(lml,13).value or '')+P+M_ML
m.cell(lmk,13).value=(m.cell(lmk,13).value or '')+P+M_MK
rows={w.cell(c.row,2).value:c.row for c in w._cells.values() if c.column==1 and c.value=='Marco Lang'}
esp=set()
for n,u in FOTOS.items():
    r=rows[n]; w.cell(r,3).value=enc(u); w.cell(r,3).hyperlink=enc(u); esp.add((r-1,2))
rp=rows["Zweigesicht-1 – platina – edição limitada de 18 peças (somando as três versões)"]; w.cell(rp,5).value=E_PLAT; esp.add((rp-1,4))
rs=rows[SS_OLD]; w.cell(rs,2).value=SS_NEW; w.cell(rs,3).value=enc(SS_FOTO); w.cell(rs,3).hyperlink=enc(SS_FOTO); w.cell(rs,5).value=SS_E
esp|={(rs-1,1),(rs-1,2),(rs-1,4)}
for c in w._cells.values():
    if c.hyperlink is not None: c.hyperlink.ref=c.coordinate
wb.save(SAI); del wb; print('salvo',round(time.time()-t0),flush=True)
m1,r1=snap(SAI)
dm={(i,j) for i,(a,b) in enumerate(zip(m0,m1)) for j in range(13) if a[j]!=b[j]}
dr={(i,j) for i,(a,b) in enumerate(zip(r0,r1)) for j in range(5) if a[j]!=b[j]}
print(sorted(dm),sorted(dr))
ok=len(m0)==len(m1) and len(r0)==len(r1) and dm=={(lml-1,8),(lml-1,12),(lmk-1,12)} and dr==esp
print('RESULTADO:','OK' if ok else 'FALHOU',round(time.time()-t0))
