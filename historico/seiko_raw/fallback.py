import re,collections
L=open('dados_Seiko.txt').read().splitlines()
wb=set(l.split('|')[0] for l in open('raw_wb.txt'))
PL='https://www.seikowatches.com/us-en/products/prospex/lineup'
FR='https://www.fratellowatches.com/seiko-watches/finding-the-best-seiko-divers-in-the-brands-prospex-collection/'
TW='https://thewatchology.com/articles/brand-guides/seiko-prospex-complete-guide-every-current-model-explained/'
F60='https://www.fratellowatches.com/seiko-watches/buying-guide-the-best-seiko-watches-from-the-1960s/'
F70='https://www.fratellowatches.com/seiko-watches/buying-guide-the-best-seiko-watches-from-the-1970s/'
FT='https://www.fratellowatches.com/seiko-watches/top-vintage-seiko-watches/'
FD='https://www.fratellowatches.com/seiko-watches/6-discontinued-seiko-watches-collectors-love'
W5='https://thewatchology.com/articles/seiko/seiko-5-sports-history-7-references/'
m={}
def s(refs,u,t):
    for r in refs.split(): m[r]=(u,t)
s('SPB145 SPB147 SPB149 SPB185 SPB187 SPB534 SPB101 SRPA21 SPB297 SPB509 SPB179',FR,'artigo da Fratello')
s('SNR025 SLA081 SLA061 SRP777 SRQ053 SPB511 SPB143',TW,'guia do Watchology')
s('SLA017 SBDX017 SBDX014 SBBN035','https://watchbase.com/seiko/prospex-divers','lista do WatchBase')
s('HCB006 HCC009 SRPK93 HCB001 HCB002 HCB003 HCC001 HCC002 SRPE45 SRPB46','https://www.seikowatches.com/us-en/products/presage','lista do site oficial')
s('5717-8990',F60,'artigo da Fratello'); s('6105-8000 9983-7000 7549-7009 SLA033 SLA049 SLA051',F70,'artigo da Fratello')
s('6119-8220 6619-8090 SKX009 SRPK09 SRPK11 SRPK13',W5,'artigo do Watchology')
s('6139-6002','https://www.analogshift.com/blogs/transmissions/seiko-6139-watch-history','artigo da Analog/Shift')
s('45-7001 5626-7000 5625-7000 6117-6400 5740-8000',FT,'artigo da Fratello')
s('44-9990','https://thewatchology.com/articles/seiko/seiko-history-in-12-references/','artigo do Watchology')
s('SKX781 SRPD25 SKX011 SKX013 SARB035 SBDC003 SBDC031 SBDC033 SBCM023 SARB033 SARB017',FD,'artigo da Fratello')
s('SKX173','https://www.fratellowatches.com/the-seiko-skx173-a-lesser-known-take-on-the-skx007/','título de artigo da Fratello')
s('SARX035','https://nomods.co/blogs/seiko-mods-prebuilt-watches/seiko-watches-that-are-no-longer-available','artigo da Nomods')
s('SKX399 SBSA307','https://en.webchronos.net/features/139310/','artigo da Webchronos')
s('SSC813 SRPL91 SKX175 SPB409 SSH003 SSC376 SNKN01','https://watchcharts.com/watches/brand/seiko','lista da WatchCharts')
s('SARB065 SRPA29','https://watchbase.com/seiko/mechanical','lista do WatchBase')
s('SRPE03 SRPE07 SRPE39','https://www.strapcode.com/en-au/blogs/the-latest-watches-news/seikos-upgraded-king-turtle-srpe03-srpe05','artigo da Strapcode')
s('SRPC91','https://timeandtidewatches.com/?p=7407','artigo da Time+Tide')
def img(u): return bool(re.search(r'\.(jpg|jpeg|png|webp)', u, re.I)) or 'watchcharts.com/listings' in u or 'watchcharts.com/users' in u or '_next/image' in u
out=[]
for l in L:
    n,r,i,c=l.split('|')
    if not i:
        u,t=m.get(r) or (('https://watchbase.com/seiko/prospex-divers','lista do WatchBase') if r in wb else (PL,'lista do site oficial'))
        i=u; c=(c+' ' if c else '')+f'Visto só na {t} (link da página, sem foto direta).'
    if img(i) and 'Visto só' in c: c=re.sub(r'\s*Visto só [^.]*\([^)]*\)\.?','',c).strip()
    assert '|' not in n+c
    out.append('|'.join([n,r,i,c]))
open('dados_Seiko_final.txt','w').write('\n'.join(out)+'\n')
k=collections.Counter(re.sub(r'[^A-Z0-9]','',x.split('|')[1].upper()) for x in out)
print(len(out),'com foto:',sum(1 for x in out if img(x.split('|')[2])),'dups:',[a for a,b in k.items() if b>1])
