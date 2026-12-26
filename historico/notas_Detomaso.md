# Detomaso (linha 703) — grande (62 modelos atuais Dxx-YY, mais linha antiga pré-2022)
- Lote: De San Felix e Determined Genève ADIADAS (sem fontes); Detomaso feita sozinha.
- Código = SKU sem o sufixo da pulseira (Dxx-YY). Lojas: detomaso-watches.com (UE, Shopify) e detomasowatches.com (EUA).
- Logo: https://detomaso-watches.com/cdn/shop/files/Detomaso_Logo.svg (JSON-LD do site)
- Falta: modelos antigos (San Remo, Viaggio, Forza XXL, Grandprix, Firenze...), imprensa, lojas, usados.
## Achados fontes externas (1ª passada)
- Empresa: Temporex Lifestyle GmbH, Essen (Red Dot, globaldesignnews, rodapé do site). Desde 1993 (gp-award; watchreport 2014); relançada em 2019 (gp-award). Ruhr (watchreport 2016). Climate-neutral desde 2021 (gp-award).
- Antigos: Matera DT1007-C (watchreport img P1010605.jpg); San Marino Multifunction Diver DT1065-A (watchreport P1011550.jpg); Forza XXL Blackout DT2056-D (keepthetime img); Firenze SL1624C (ebay img placeholder 7WgAAOSwQ7haxTU1 -> NÃO usar; usar amazon 51GctNbvzOL); Trentino DT1059-A (ebay ZiYAAeSwreJpeM0U); Colorato Chrono DT2019-L (ebay bbUAAOSwNcRd3ohc); Spacy Timeline (desertcart, sem foto); Grandprix (manual); San Remo antigo (drop, Miyota 8215, 300 m); Viaggio Automatic (Red Dot 2020 img csm_23-06708...; hidden D06-03).
- Manual cita: San Marino, Sangro, Santerno, Spacy Timeline Modell 4, Torino, Firenze, Firenze II, Tordino, Taro.
- Ocultos no site (só título de busca; .js 404): D02-32, D02-33, D02-49, D02-52, D09-01 Adesso, D10-07, D10-13, D11-08, D12-01 Heritage, D06-03 Viaggio Automatic, D16-05 Blue Explorer, D16-07/08/09 Classic Automatic, D05-03 San Remo Diver Automatic.
- VERMELHA: linha antiga (DT/SL) com dezenas de refs.

## Estado ao parar (26/12/2026, execução v1483) — PARAR POR CONTEXTO, retomar na 2ª passada
- 1ª passada ENCERRADA com 51 fontes (lista em parcial_Detomaso_fontes.txt). Marca VERMELHA (linha antiga DT/SL/SM/G com dezenas de refs, muitas só vistas em títulos).
- 2ª passada COMEÇADA: 4 fontes (passada 2 no arquivo). Faltam pelo menos 6 fontes novas (mínimo 10) atrás da linha antiga: Genova SL1592C, Spacy Timeline DT2015-D / G-30723, Mantova G-30817, Tiago DT2009-B, Pesaro XXL DT1042-B, San Marino DT1007-D, Milano DT1052-K, Firenze II, Ustico XL, Casabona, F4 Alpha Jet Crew, Catania, Savona, Perugia, Alba, Atrani, Benchmark Walz Edition, Sorpasso LE Gold/Grün (D02-2?), Grandprix (Walz edition). Os links /itm/ do eBay tirados das páginas de categoria dão PROVENANCE_REQUIRED no web-fetch: abrir pelo Firecrawl com formats ["parse"] e regras {"title":"h1"} + ler o JSON-LD (a resposta do Firecrawl é grande; preferir web-fetch com links que vieram de busca: buscar "detomaso <modelo>" e abrir o resultado).
- Antes de gravar: gerar dados_Detomaso.txt a partir de raw/mods.json (62 modelos dos products.json EU+EUA; preço em € só da loja europeia) + ocultos + linha antiga abaixo.

### Ocultos no site (página abre, imagem não veio): usar link da página na coluna C
- D12-01 Heritage Chronograph Blue (39 mm, Seiko VD54, 5 bar) | D09-01 Adesso Chronograph Limited Edition Blue (1.999 peças, 42 mm, Miyota 6S30) | D16-05 Blue Explorer Automatic (40 mm, NH35, 10 bar) | D06-03 Viaggio Automatic Ivory (42 mm, NH35; foto Red Dot csm_23-06708-2020-2_ef77faa89c.jpg; Red Dot 2020) | D05-03 San Remo Diver Automatic Blue (42,5 mm, 30 bar; página diz Miyota 2115 quartzo) | D16-09 Classic Automatic Slate Black (40 mm, NH35A) | D16-07 Classic Automatic Deep Blue | D16-08 Classic Automatic | D10-13 D10 Chronograph LE Notturno Nero (3.333 peças, 43 mm, VD50) | D02-33 Sorpasso Chronograph LE Velocità Blue Red (999 peças) | só título de busca: D02-32, D02-49, D02-52, D02-55 (Sorpasso), D10-07, D10-08, D10-09, D10-11, D10-12, D10-20 (D10 Chronograph), D11-08 (Venture).

### Linha antiga (antes do relançamento de 2019)
- Matera DT1007-C (Miyota 8215, 45 mm; https://www.watchreport.com/wp-content/uploads/2014/08/P1010605.jpg)
- San Marino Multifunction Diver DT1065-A (45 mm, 20 atm; https://www.watchreport.com/wp-content/uploads/2015/01/P1011550.jpg) ; San Marino Automatik DT1065-C (link https://www.ebay.de/p/1539270697)
- Forza XXL Blackout DT2056-D (Miyota 9100, 50 mm; https://www.keepthetime.com/wp-content/uploads/2020/03/detomaso-forza-xxl-blackout-watch.jpg)
- Firenze SL1624C (link https://www.ebay.de/p/14077724034) ; Firenze SM1624C (https://i.ebayimg.com/images/g/WlEAAeSwtJ9q-oBS/s-l1600.jpg, variantes BK1/BL/WH) ; Firenze DT1069-A (https://i.ebayimg.com/images/g/Y-gAAeSwDpJqz5tt/s-l1600.jpg) ; Firenze S-06-06-12-018L (título)
- Trentino DT1059-A (https://i.ebayimg.com/images/g/ZiYAAeSwreJpeM0U/s-l1600.jpg; 43 mm, Miyota)
- Colorato Chrono DT2019-L (https://i.ebayimg.com/images/g/bbUAAOSwNcRd3ohc/s-l1600.jpg; 44 mm policarbonato)
- Spacy Timeline G-30730 (img https://i.ebayimg.com/00/s/ODYyWDYyOA==/z/b68AAOSwDk5UKp0T/$_57.JPG; binário LED, 3 ATM)
- Carrara DT1018-A (https://i.ebayimg.com/00/z/pFcAAOxyRNJShed3/$_57.JPG; quartzo)
- Rotore DT2061-A (link https://www.ebay.de/p/1074598104; esqueleto, 10 ATM)
- Aurino XXL Chronograph DT1061-F (link https://www.ebay.de/p/13011372187)
- Business Punk DT-YG105-B (https://i.ebayimg.com/images/g/dlkAAOSwTFVi57JI/s-l1600.jpg; 45 mm) ; DT-YG105-C vermelho (howAAOSwFixi57da, s-l1200)
- Tecpunk binário DT-YG106-E (link https://www.ebay.de/p/943858511)
- Partenza D010202/D010204/D010305 (link https://www.ebay.de/p/18044125524; 40 mm)
- Milano Chronograph DT1052-G (https://i.ebayimg.com/00/s/MTAwMFgxMDAw/z/glEAAOSwSypY-KRm/$_57.JPG) ; Milano XL DT1082-A (link https://www.ebay.de/p/17034859470; 48 mm) ; Milano Chronograph Limited Black Edition DT105 (https://i.ebayimg.com/images/g/Is8AAeSwK6Fq4gEh/s-l1600.jpg; 42 mm)
- Discoverer II (sem ref; https://i.ebayimg.com/images/g/Vi0AAeSw0PVppVgG/s-l1600.jpg)
- Salerno Chronograph DT1008-C (https://i.ebayimg.com/images/g/CmoAAOSww4lnl7xz/s-l1600.jpg; 46 mm, 10 ATM)
- Alento DT2036-B (OewAAOSwuOxi6AMp s-l1200) ; Roma DT1079-A (QU8AAOSwf~pi5-LR) ; Rimini DT-1002B (NscAAeSw1nlpjvUT) ; Bolsena SM1552C (gNkAAeSwkB5qDbzI) ; Atrani MTM8802C (8YwAAeSwbgpq6kLY) ; Marian DT3006-H (UpkAAeSwBXJrHLa2) ; Benchmark Automatic Walz Edition DT-W10022-C (7w4AAeSwFy1pHmFp) ; Ana-Digi DT1009.C (7W8AAeSwAUpqRmP2) — imagens das páginas de categoria do eBay (s-l1200.webp; trocar por s-l1600.jpg só se conferido)
- Grandprix (manual notice-facile; 'DETOMASO-WALTZ special edition'); Viaggio Automatic NH35 (D06).
- Dados da marca (falta B,C,D,E,F,G,I,J,K): B Alemanha; C Essen (Temporex Lifestyle GmbH — Red Dot, globaldesignnews, rodapé do site); G detomaso-watches.com; K https://detomaso-watches.com/cdn/shop/files/Detomaso_Logo.svg; desde 1993 (gp-award, watchreport 2014), relançada 2019 (gp-award), climate-neutral desde 2021; prêmios Red Dot 2020, iF 2024, German Design Award 2024, NY Product Design Awards; movimentos japoneses (Miyota/Seiko); preço F a calcular dos preços EU do products.json.

## Execução de 26/12/2026 (retomada, v1484)
- 2ª passada: +11 fontes (total 15 na 2ª). Novos: Siena Chronograph MTM8806C-BK (ebay.de/p/1307993024, quartzo, 10 ATM, sem foto → link da página); Spacy Timeline 1 G30723R (etsy 4495429618, img https://i.etsystatic.com/65483539/r/il/240f57/7956899122/il_680x540.7956899122_rjmv.jpg, binário LED).
- Firenze SL1624C-BK: foto melhor $_57 https://i.ebayimg.com/00/s/NzQzWDYwMA==/z/dcQAAOSwQItUKp34/$_57.JPG (42 mm, quartzo Seiko VD53, 10 ATM). Firenze XL SL1624C-BO (variante laranja). 
- 2ª passada trouxe 6 novos (≥5) → 3ª passada necessária.
- Falharam (client error): ebay itm 177481157196, 116717201552, 376422002124, 256976203631, 157346575864, 147200580707, 286829702563.
