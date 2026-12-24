"""Funções compartilhadas pelo gerador do site e pelo baixador de fotos."""
import hashlib
import re
import unicodedata
import urllib.parse


def limpo(v):
    if v is None:
        return ""
    s = str(v).strip()
    return "" if s in ("-", "—", "None", "N/A", "n/a") else s


def limpar_url(u):
    """Normaliza o link da coluna C/D da aba Relógios (tira srcset, redireciono do Google etc.)."""
    u = limpo(u)
    if not u:
        return ""
    u = u.split(", ")[0].split(" ")[0].strip()
    if "google." in u and "/url?" in u:
        q = urllib.parse.parse_qs(urllib.parse.urlparse(u).query)
        if q.get("url"):
            u = q["url"][0]
    if u.startswith("//"):
        u = "https:" + u
    return u if u.startswith(("http://", "https://")) else ""


def id_foto(url):
    """Identificador estável da foto: mesmo link -> mesmo arquivo."""
    return hashlib.sha1(url.encode("utf-8")).hexdigest()[:16]


def caminho_foto(url):
    h = id_foto(url)
    return f"{h[:2]}/{h}.webp"


def chave(s):
    s = unicodedata.normalize("NFKD", str(s).lower()).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]", "", s)


def links_da_planilha(planilha):
    """Todos os links de foto da aba Relógios, sem repetição, na ordem da planilha."""
    import openpyxl
    wb = openpyxl.load_workbook(planilha, read_only=True, data_only=True)
    vistos, saida = set(), []
    for r in wb["Relógios"].iter_rows(min_row=2, values_only=True, max_col=4):
        if not limpo(r[0]):
            continue
        u = limpar_url(r[2]) or limpar_url(r[3])
        if u and u not in vistos:
            vistos.add(u)
            saida.append(u)
    return saida


def logos_da_planilha(planilha):
    """Links da coluna K (Logo) da aba Marcas."""
    import openpyxl
    wb = openpyxl.load_workbook(planilha, read_only=True, data_only=True)
    saida = []
    for r in wb["Marcas"].iter_rows(min_row=2, values_only=True, max_col=11):
        if limpo(r[0]):
            u = limpar_url(r[10])
            if u and u not in saida:
                saida.append(u)
    return saida


# ---- textos para o leitor do site -------------------------------------------------------
# As características na planilha trazem também anotações internas da pesquisa ("Visto só na
# lista da loja X (link da página)", "Foto não encontrada"). Elas continuam na planilha, mas
# não aparecem no site.
_INTERNO = r"link d|links? (?:para|leva)|sem foto|foto n[ãa]o|coluna [CD]\b|resultado de busca"
_PARENTESE = re.compile(r"\s*\([^()]*(?:" + _INTERNO + r")[^()]*\)", re.I)
_FRASE_INTERNA = re.compile(
    r"^[\s(]*(?:vist[oa]s? (?:s[óo]|apenas|somente|no|na|nos|nas|em)\b|fotos?\b|sem fotos?\b|links?\b|"
    r"[oa] (?:link|foto|coluna|imagem|site n[ãa]o)\b|imagem\b|[CD] = |c[óo]digo tirado|leitura autom)", re.I)
_CAUDA = re.compile(
    r"[\s,;:–—(-]*\b(?:vist[oa]s? s[óo] |sem foto|foto n[ãa]o |links? d[aeo]s? |a coluna [CD] ).*$", re.I)


def texto_publico(s):
    """Tira das características as anotações internas da pesquisa."""
    s = limpo(s)
    if not s:
        return ""
    s = _PARENTESE.sub("", s)
    partes = []
    for f in re.split(r"(?<=[.;])\s+", s):
        if _FRASE_INTERNA.match(f):
            continue
        g = _CAUDA.sub("", f)
        if g != f and g:
            g = g.rstrip(" .,;:(") + "."
        if re.search(r"\w", g):
            partes.append(g.strip())
    t = " ".join(partes).strip()
    if t.count("(") != t.count(")"):   # sobrou metade de um parêntese cortado
        t = t.rstrip(")") if t.count(")") > t.count("(") else t
        if t.count("(") > t.count(")"):
            i = t.rfind("(")
            t = (t[:i] + t[i + 1:]).strip()
    t = re.sub(r"\s+([.,;])", r"\1", t)
    return re.sub(r"[;,:]$", ".", t)


def aviso_publico(s):
    """O aviso interno "verificar ..." vira uma frase para o leitor; os específicos ficam."""
    if not s:
        return ""
    if re.search(r"\bverificar\b", s, re.I) or len(s) < 12:
        return "algumas informações desta marca ainda estão em verificação."
    return re.sub(r"^a confirmar:\s*", "", s, flags=re.I)
