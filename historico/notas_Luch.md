# Luch (linha 1443 da aba Marcas) — GRANDE, sozinha — INCOMPLETA (salvo em 28/12/2026)
**Por que parou:** limite de 100 chamadas de web por execução agendada (99 usadas). Firecrawl sem créditos. NADA foi gravado na planilha.

## Como retomar
1. Copiar de historico/: `luch_dados.py`, `luch_pdf2018.txt`, `parcial_Luch_*.txt`, estas notas → /home/claude/trabalho/. Os dados ficam em `luch_dados.py` (COL = coleção completa; AVULSOS = coleção ainda incompleta); acrescentar lá e rodar `python3 luch_dados.py` → regenera `parcial_Luch_relogios.txt` (formato do `dados`). Não reabrir as fontes de `parcial_Luch_fontes.txt`. Os números de "novos" de lá são aproximados: na 1ª passada somam-se por alto; conferir antes do marca.json.
2. usa_codigos: true. Vermelho: provável (linha soviética imensa; arquivo com 61 coleções antigas; 435 modelos na Onliner) → 2ª passada com 10+ fontes novas.

## Como abrir o site oficial (o que funciona)
- luch.by só abre com endereço que veio LITERALMENTE de uma WebSearch. Usar WebSearch com `allowed_domains: ["luch.by"]` e "Collection X, Collection Y…" → traz as páginas; depois ajudante web-fetch (até 12 páginas por ajudante; as páginas de coleção mostram TODOS os modelos, sem paginação).
- `?PAGEN_1=N` é proibido pelo robots do site: não tentar. outlet não abriu.
- As listas NÃO trazem foto; a ficha do produto traz a foto (og:image). Loja com fotos: alltime.ru (`static.alltime.ru/obj/catalog/watch/luch/img/normal2020/<artigo>.jpg`; 94 modelos, 77 vistos; só usar para artigo que apareceu lá).
- Não abriram: tempus.ru e smirs.com (robots), shop-luch.ru (redirecionamento em loop); luch-watches.com e russian-watches.info abriram sem produtos.

## Feito
Seções 1 e parte da 2: 58 páginas do luch.by (com museu e PDF), PDF do catálogo 2018 (268 códigos sem repetição), museu (25 modelos históricos), alltime, onliner. Total: 540 relógios anotados (24 ainda sem nome de coleção: marcados "(COLEÇÃO A DESCOBRIR)" — não gravar assim).

## Falta
- Coleções oficiais atuais ainda não abertas por inteiro: 80-s, adventure, asoba-vladimir-mulyavin, big one-hand (bolshoy-odnostrelochnik), charme, commander, dot, drive, duet, ego2, elegance, feniks-4-0, formal-2-0, koler-chasu, lunary, metallic-2-0, minskie, must-art-zhavaranak, mustart-zatmenie, odnostrelochnik-lyuki, raspisnye-uzory-, obratnyy-khod-2-0 (Reverse 2.0), simple2, sirius-zhenskiy, stillgir (Steel gear), temper, twist, vandrounik, zarya; 9-maya. (budilniki e novogodnie-budilniki são despertadores, não entram.) O catálogo tem 338 itens.
- Arquivo (61 coleções antigas, só nomes): Mova 2019/2023/2024, Mikhal Oginsky, Patsa-Vatsa, Van Gogh, Golf, MWP, Sputnik PS-1, LUCH x МIO, LUCH X ZNWR, Kamni, Colours of Armenia, Deco, Pimen Panchanka, Ignat Dameyka, 100 years of BSU, Vinyl, Dotter, The 9th of May, Elegant precise reliable, Brest, Gomel, Slim, Yanka Kupala, Mogilev, Florian Zhdanovich, Revolve, Unovis, Volat/Volat 2, #STOPCOVID-19, 1+1, Asoba, The value of time, Grodno, Simple, Generation, Reverse, European games, Light style, Victory Day, Military, Submariner, Wargaming, Mastaki, Wood, Formal, Blackout, Nude, Time back, Ego, Vyshivanka, Palette, Ceramic.
- Museu: qr20 (Mova/Karatkevich), qr23 (65 e 70 anos), qr43 (Uskhod) vieram da busca e não foram abertos. O Arc 'Victory', 'City' e 'Amulet' do PDF 2018 não têm código (p. 87, 91, 93).
- Vintage/usados/imprensa: soviet-box.com (Luch 2209 ref. 743651), pinkoi, ebay, dumarko, 2209watchmovement.com/history, collectrussia, media.belgim.by/sssr/05197-75.pdf, google doc 0B5bVOHCkvZ-PMEhjc0RCZ2dlNFU, wikiwand, mysku.club; EveryWatch, WatchPatrol, Worn & Wound etc.
- Fotos melhores para os 268 do PDF 2018 (hoje com o link do PDF).

## Dados da aba Marcas (todos vazios menos H) — rascunho com fontes
- B Bielorrússia (conferir a grafia usada na planilha); C Minsk — site oficial (Nezavisimosti 95).
- G luch.by. H já preenchido @luch.official (confere com o site).
- K https://luch.by/local/templates/luch_shop_zmitroc/assets/svg/en/logo_luch_small.svg (os "ny_2025" são o logo de Ano-Novo; evitar)
- D: relógios de um ponteiro com movimento mecânico próprio (Luch 1801.1H), da antiga fábrica soviética de Minsk.
- F: calcular em Python com os preços US$ em COL (câmbio 5,5146; excluir "x"). E pela tabela.
- I (fatos): decisão/fundação da fábrica em 17/12/1953 (Wikipedia; o site oficial fala do início da obra no fim de 1953); primeiros relógios "Zarya" em 1955 (site, Wikipedia; museu: 14/12/1955); lote experimental "Minsk" 1961 (site, museu); 1980: relógios das Olimpíadas (museu); mais de 4,5 milhões/ano nos anos 1980 (só Wikipedia); sociedade aberta em 1994 (só site); falência em 2006 (site, Wikipedia), encerrada em 2009 (site); Franck Muller entra em 2010, 80% das ações (site; Wikipedia: majoritária); museu em 2020 (Wikipedia); cerca de 70 mil relógios/ano em 2026 (Nasha Niva 24/12/2026; o site diz 150–180 mil).
- J: One-hand 3.0 (US$ 199–209), Retro Mechanics (€ 299), Sirius/Orion (US$ 979), Avalon (US$ 1.279), Phoenix 3.0 (US$ 409), Dreva madeira (US$ 149–169).

# GRAVADA na v1539 (28/12/2026, 679 relógios, vermelha) — o que está acima de "Falta" ficou desatualizado
2ª passada com 10 fontes; a 3ª teve só 5 (acabou o limite de 100 chamadas de web). Contagem de "novos" por página da 1ª passada é aproximada.
Complemento pendente (até 20 chamadas de web, com "complemento": true, só relógios novos):
- atuais: Drive, Charme, Lunary, Koler chasu, Minskiye, MustArt Zhavaranak;
- arquivo: Mova 2019/2023, Golf, Vinyl, Slim, Generation, Reverse, Military, Wood, Ceramic, Mikhal Oginsky, Brest, Grodno, Gomel, Mogilev, Van Gogh, Unovis, Light style, Outlet;
- 6 artigos "coleção não identificada": 77740961 71957980 71950016 740577719 740577721 78307250 (se achar o nome, só anotar: não regravar a linha).
Coleção abre quando o endereço vem de WebSearch com allowed_domains ["luch.by"]; a ficha de um produto mostra os irmãos da coleção.
Fora de propósito: anúncios com mostrador provavelmente refeito ("Dama com Arminho", "Football"), variantes sem nome do 2209/2356.

# Complemento gravado na v1540 (28/12/2026): 14 relógios
Charme (2), Drive (5), Lunary (1), Minskiye (4), Mova 2019 (2). ENCERRADO: sem em_andamento. A página do arquivo só dá os nomes das coleções; Generation não lista os 4 modelos. Charme, Drive, Lunary, Mova 2019 e Minskiye 78307249 estão com o link da ficha no lugar da foto (as fichas não abriram).
