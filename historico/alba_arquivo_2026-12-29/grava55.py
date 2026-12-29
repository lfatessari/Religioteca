import sys; sys.path.insert(0,'/home/claude/trab'); sys.dont_write_bytecode=True
from final import *
H='/home/claude/religioteca/historico/alba_arquivo_2026-12-29/'
of=lambda u:'www.albawatches.com' in u
D=[(n,c,u,(e+(' Foto do site oficial internacional (albawatches.com).' if of(u) else ' Foto do catálogo oficial japonês (Seiko).' if 'contents.seiko' in u else '')).strip()) for n,c,u,e in fim]
open(H+'dados_Alba.txt','w').write(''.join('|'.join(x)+'\n' for x in D))
open(H+'sem_foto_nao_gravados.txt','w').write('# Alba: referências vistas em loja ou no catálogo TheSeikoGuy, sem foto (não entraram na planilha em 29/12/2026)\n'+''.join('|'.join(x)+'\n' for x in fora))
json.dump({c:[u,('Foto do site oficial internacional (albawatches.com).' if of(u) else 'Foto do catálogo oficial japonês (Seiko).' if 'contents.seiko' in u else 'Foto da loja oficial das Filipinas (albawatches.ph).')] for c,u in r44.items()},open(H+'fotos_linhas_antigas.json','w'),ensure_ascii=False,indent=1)
print(len(D),len(fora),len(r44))
