import sys, openpyxl, time
ENT, SAI = sys.argv[1:3]
t0=time.time(); P=' | Atualizado a partir do post publicado em 30/11/2026: '
MARCA='Aethelsohn'
D="Mostradores de pedra natural, madrepérola e esmalte em camadas em relógios de US$ 109 a US$ 329"
M67="D igual ao ⭐ do post publicado em 30/11/2026 (instagram.com/p/DgYtzEFEU1z). A frase antiga dizia 'abaixo de US$ 300', mas a loja oficial tinha em 30/11/2026 44 produtos de US$ 109 a US$ 329 (o RIFT custa US$ 329)."
I=("O nome vem do inglês antigo e quer dizer \"filho nobre\". Para a Aethelsohn, a ideia tem menos a ver com status e mais com caráter: confiança discreta, integridade e propósito. Fundada em Hong Kong, com endereço em Tai Kok Tsui, em Kowloon, a marca conta que nasceu de anos de experiência em relojoaria, engenharia, desenvolvimento de produto e escolha de fornecedores. Os relógios mais antigos da loja oficial são de outubro de 2025."
"\n\nO que chama atenção é o mostrador. Na linha Shard, uma base de latão é prensada para formar um desenho de gelo fraturado e depois recebe 20 camadas de laca esmaltada, aplicadas uma a uma. Na Terra, entram pedras naturais de verdade, como lápis-lazúli, charoíta e ferro-tigre, além de mosaicos de madrepérola; por isso nenhum mostrador sai igual ao outro. A Forge traz até damasco de titânio, colorido pelo calor e não por tinta."
"\n\nPor dentro, há de tudo um pouco: o automático PT5000 em muitos modelos das linhas Shard, Terra, Forge e Glacier, o NH34 nos Horizon GMT, quartzo nos mergulhadores Ocean Crest de 200 m e um cronógrafo solar, o Solaris. Os materiais incluem aço 316L, titânio e cristal de safira, e a garantia é de 24 meses.")
M68=("I igual à história do post publicado em 30/11/2026 (instagram.com/p/DgYtzEFEU1z); a história antiga tinha um '[⚠️ verificar: ano de fundação, calibres automáticos usados e materiais exatos dos mostradores Terra]' e saiu inteira. Fontes, todas do site oficial aethelsohnwatch.com, lidas em 30/11/2026: página Our Story (nome do inglês antigo, 'noble son'; fundada em Hong Kong; experiência em relojoaria, engenharia, desenvolvimento de produto e sourcing; aço 316L, titânio, safira); Privacy Policy (endereço: RM F10, Workshop 8, 11/F, 9 Walnut Street, Tai Kok Tsui, Kowloon, Hong Kong); Warranty Policy e FAQ (garantia internacional limitada de 24 meses); products.json (44 produtos de US$ 109 a US$ 329; os mais antigos publicados em 13/10/2025); páginas de produto: Amethyst Shard (latão prensado, 20 camadas de laca esmaltada, PT5000, 100 m), Terra Lazulite (lápis-lazúli natural, PT5000), Terra Charoite e Terra Tiger Iron (pedras naturais), Terra Tessera (mosaico de madrepérola natural, PT5000), Forge Titanium Damascus (ligas de titânio em camadas, cor por oxidação a calor, PT5000), Tidal Azure Fade (TMI VH31 a quartzo, 200 m), Horizon Azure GMT (TMI NH34), Solaris (Epson VR42 solar). Calibres agora publicados no site (a M antiga dizia que os automáticos não eram publicados): PT5000 (Shard, Glacier, vários Terra e Forge), NH34 (Horizon GMT), NH35 (Mariner), Ronda 515 24H (Meridian GMT), VH31 (Ocean Crest, Evermont, Shard Radial, Forge Guilloché, Terra Nova, Pearl, Abyss, Gaia, Golden Strata e Verdant Stardust), VR42 (Solaris), Miyota 9015 (RIFT). Fora do post: ano de fundação (o site não informa) e o registro da marca no Reino Unido em nome de empresa de Shenzhen (não conferido pela conversa do post). Só anotado, sem pedido do usuário: três produtos da loja ainda não estão na aba Relógios (Pink Shard, publicado em 28/11/2026; TERRA YUAN, 16/11/2026; RIFT, 19/10/2026), e vários produtos têm variantes que a aba Relógios traz numa linha só (Evermont: Vintage Amber, Mint, Charcoal; Mariner: Emerald Tide, Polar Blue, Ocean Blue, Crimson Tide; Forge Bamboo: Verdant, Azure, Amethyst; Meridian GMT: Green, Silver, Deep Blue, Black; Forge Guilloché: Amethyst, Graphite, Mint Green, Turquoise; Terra Nova: Black Agate, Amazonyte, Rose Quartz, Rhodochrosite; Terra Pearl: Ocean, Crimson, Amethyst, Verdant; Shard Radial: Blue, Graphite, Purple, Red, Green). As fotos de Terra Golden Strata e Terra Verdant Stardust na planilha têm nome de arquivo 'ChatGPT Image' (imagens de ambiente); ficaram fora do post.")
FOTOS={'Terra – Tessera Aurora':('21_5d3bff9d-529c-45e8-b80f-708aef28fae8.png','https://cdn.shopify.com/s/files/1/0774/3858/3043/files/19.png'),
       'Solaris – Lake Blue':('22_efed3cf4-23b8-4522-b8a3-66057686f3b2.jpg','https://cdn.shopify.com/s/files/1/0774/3858/3043/files/23_97f10da2-e21b-45fb-bcfd-cb86c3931aab.jpg')}
M69="Aba Relógios: fotos de 'Terra – Tessera Aurora' (antes 21_5d3bff9d-….png) e 'Solaris – Lake Blue' (antes 22_efed3cf4-….jpg) trocadas pelas fotos de frente usadas no post (19.png e 23_97f10da2-….jpg); as antigas eram de detalhe/inclinadas."
def snap(p):
    wb=openpyxl.load_workbook(p,read_only=True)
    a=[list(r) for r in wb['Marcas'].iter_rows(max_col=13,values_only=True)]
    b=[list(r) for r in wb['Relógios'].iter_rows(max_col=5,values_only=True)]
    wb.close(); return a,b
m0,r0=snap(ENT); print('snap',round(time.time()-t0),flush=True)
wb=openpyxl.load_workbook(ENT); m=wb['Marcas']; w=wb['Relógios']; print('load',round(time.time()-t0),flush=True)
l=[c.row for c in m._cells.values() if c.column==1 and c.value==MARCA]; assert len(l)==1; la=l[0]
m.cell(la,4).value=D; m.cell(la,9).value=I
m.cell(la,13).value=(m.cell(la,13).value or '')+P+M67+P+M68+P+M69
ros={}
for nome,(antigo,novo) in FOTOS.items():
    rows=[c.row for c in w._cells.values() if c.column==1 and c.value==MARCA and w.cell(c.row,2).value==nome]
    assert len(rows)==1,(nome,rows); ro=rows[0]
    assert antigo in (w.cell(ro,3).value or ''), w.cell(ro,3).value
    w.cell(ro,3).value=novo
    if w.cell(ro,3).hyperlink is not None: w.cell(ro,3).hyperlink.target=novo
    ros[ro]=novo
for c in w._cells.values():
    if c.hyperlink is not None: c.hyperlink.ref=c.coordinate
wb.save(SAI); del wb
m1,r1=snap(SAI)
dm=[(i,j) for i,(a,b) in enumerate(zip(m0,m1)) for j in range(13) if a[j]!=b[j]]
dr=[(i,j) for i,(a,b) in enumerate(zip(r0,r1)) for j in range(5) if a[j]!=b[j]]
print(la,ros,dm,dr)
ok=len(m0)==len(m1) and len(r0)==len(r1) and set(dm)=={(la-1,3),(la-1,8),(la-1,12)} and set(dr)=={(r-1,2) for r in ros} and m1[la-1][8]==I and m1[la-1][3]==D and all(r1[r-1][2]==v for r,v in ros.items())
print('RESULTADO:','OK' if ok else 'FALHOU',round(time.time()-t0))
