import re
L=open('dados_Titoni.txt').read().splitlines();out=[]
mv={'015','88','009','359','777','787','726','939','SCP 660'}
def ispage(u): return not re.search(r'\.(jpe?g|png|webp)(\?|$)|/images/g/|img\.watchcrunch|cache-gd2',u,re.I)
for l in L:
    nome,ref,img,e=l.split('|')
    if ref=='307-345': continue
    if nome=='Space Star Rotomatic dia e data' and ref=='939': continue
    if nome.startswith('Seascoper 300 – edição limitada de 100 peças'): continue
    if ref in mv:
        e=e.replace(f' Número {ref} visto só no título do anúncio do eBay.','')+f' Número {ref} visto só no título do anúncio (não confirmado como referência).'; ref=''
    if ref=='83300 B-BK-R-715': nome='Seascoper 300 Color Block Edition – edição limitada de 100 peças'
    if ref=='83300 B-BK-R-718': nome='Seascoper 300 Ice Blue DLC – edição limitada de 200 peças, homenagem ao recorde alpino de Nicolas Hojac'; e+=' 2025. Aço com DLC preto, Sellita SW200-1 cronômetro COSC, 300 m (Monochrome).'
    if ref=='83300 B-BK-R-716': nome='Seascoper 300 Black Edition – edição limitada de 500 peças'; e+=' 2023. Aço com DLC preto, Sellita SW200-1 cronômetro COSC, 300 m (Monochrome).'
    if ref=='83300 B-BKRY-702': nome='Seascoper 300 DLC – edição limitada'; e+=' A WatchTime apresentou em 2026 uma Seascoper 300 DLC de 100 peças numeradas com pulseira de borracha amarela, provavelmente esta referência (a confirmar).'
    if ref.startswith('1000 Z-R-74'): nome='Impetus CeramTech Luxe Tourbillon Ceramic'; e+=' 2026. Cerâmica preta high-tech, calibre T1000 de corda manual com turbilhão, mais de 100 h, 50 m. CHF 11.900 sem impostos (Monochrome).'
    if ispage(img) and 'link d' not in e:
        e=(e+' Foto não disponível; coluna C com o link da página onde o modelo aparece.').strip()
    out.append('|'.join([nome,ref,img,e.strip()]))
open('dados_Titoni.txt','w').write('\n'.join(out)+'\n');print(len(out))
