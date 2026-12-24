# Relogioteca

Base de dados de marcas de relógios do @relogioteca: aba **Marcas** (uma linha por marca) e aba **Relógios** (todos os modelos de cada marca, com código, foto e características).

A pesquisa da aba Relógios roda sozinha, algumas vezes por dia, seguindo o roteiro da skill `relogioteca-pesquisa-exaustiva`. As regras de cada execução estão em `CLAUDE.md`.

A planilha mais recente fica em `planilha/`.

## Site público

Endereço: https://lfatessari.github.io/Religioteca/

O site (Atlas Horológico) é gerado a partir da planilha pelo GitHub Actions (`.github/workflows/site.yml`) e publicado no GitHub Pages a cada planilha nova. O Pages aceita até 1 GB, então o site usa as fotos em versão compacta (300 px); as de 400 px ficam no ramo `fotos`. Quando passar de 1 GB, as fotos precisam ir para outro serviço (ex.: Cloudflare R2). Para tirar o site do ar: Settings → Pages → Unpublish site, e criar a variável `PUBLICAR_SITE` = `nao`.

- `site/baixar_fotos.py` baixa as fotos da aba Relógios, reduz para 400 px (WebP) e guarda no ramo `fotos` (só as novas a cada vez).
- `site/gerar_site.py` monta a página e os arquivos de dados com as marcas, histórias e galerias.
- Roda a cada planilha nova e uma vez por dia (para tentar de novo as fotos que falharam). Também dá para rodar à mão na aba Actions → "Site público" → "Run workflow".
