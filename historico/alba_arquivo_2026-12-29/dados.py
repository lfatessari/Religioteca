import sys,re,json,pickle; sys.path.insert(0,'/home/claude/trab'); sys.dont_write_bytecode=True
from montar import *
U=sorted(({re.sub(r'X$','',b) if b.endswith('X') else b for b in novos}|(set(cal)-tem))-{'AL4487X7'})
JP=lambda b:bool(re.fullmatch(r'(AEGK|AEFJ|AEFK|AHJD|AHJK|ACCK|ACCA|AQ[A-Z]{2}|AK[A-Z]{2}|AF[A-Z]{2})\d{3}',b))
W='https://www.albawatches.com/storage/product/%s.PNG'; J='https://contents.seikowatches.com/products/%s/%s_600.PNG'
out=[]
for b in U:
    s,e,ds=linha(re.sub(r'X\d$','',b),b[-2:]) if re.search(r'X\d$',b) else linha(b)
    jp=JP(b); cod=b if jp or re.search(r'X\d$',b) else b+'X1'
    n=s or ('ingénu Solar' if b.startswith('AHJD') else 'ingénu' if b.startswith('AHJK') else 'Linha japonesa' if jp else 'Linha internacional')
    assert '|' not in e
    out.append((n,cod,J%(cod,cod) if jp else W%cod,e))
if __name__=='__main__':
    H='/home/claude/religioteca/historico/alba_arquivo_2026-12-29/'
    open(H+'dados_Alba.txt','w').write(''.join('|'.join(x)+'\n' for x in out))
    fs=sorted({u for v in novos.values() for c in v for u in fonte[c]}|{'https://www.theseikoguy.com/th/alba-watches'})
    json.dump({"marca":"Alba","usa_codigos":True,"logo":"","site_bloqueado":"","vermelho":False,"grande":True,"complemento":True,"fontes":[{"url":u,"passada":5,"novos":0} for u in fs]},open(H+'marca_Alba.json','w'),ensure_ascii=False,indent=1)
    print(len(out),len(fs),Counter(x[0] for x in out),sum(1 for x in out if not x[3]))
