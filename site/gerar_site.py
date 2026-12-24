#!/usr/bin/env python3
"""Gera o site Relogioteca (Atlas Horológico) a partir da planilha.

Uso: python3 gerar_site.py <planilha.xlsx> <pasta_saida> [--fotos <pasta_fotos>] [--completo]

  --fotos     pasta do baixar_fotos.py (manifest.json + img/); as fotos baixadas
              são copiadas para <saida>/fotos/ e usadas no lugar dos links
  --pacotes   fotos menores (AVIF de 300 px) juntadas em pacotes .zip
  --completo  gera a página com <!doctype>/<head> (para o GitHub Pages);
              sem isso, sai no formato do Artifact do Claude

O site público usa --completo --pacotes: o GitHub Pages aceita até 1 GB, e só
as fotos compactas cabem nisso (as de 400 px ficam guardadas no ramo "fotos").

Saída:
  <saida>/index.html          página com o índice das marcas embutido
  <saida>/dados/NN.json       fichas completas (história + relógios), em lotes
"""
import hashlib, json, os, re, sys, unicodedata, urllib.parse
from collections import defaultdict
import openpyxl

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comum import aviso_publico, chave, limpar_url, limpo, texto_publico  # noqa: E402
from linhas import agrupar, chave_ordem  # noqa: E402

URL_SITE = "https://lfatessari.github.io/Religioteca/"   # trocar se o site ganhar domínio próprio
AQUI = os.path.dirname(os.path.abspath(__file__))
LIMITE_LOTE = 900_000  # bytes por arquivo de dados

# Nomes da aba Relógios que diferem da aba Marcas
APELIDOS = {
    "victorinox": "Victorinox Swiss Army",
    "wylergeneve": "Wyler",
    "zrc": "ZRC 1904",
}


def slug(s):
    s = unicodedata.normalize("NFKD", str(s).lower()).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-") or "marca"


def limpar_site(s):
    s = limpo(s)
    if not s or " " in s.strip():
        return ""
    s = re.sub(r"^https?://", "", s).strip("/")
    return s if "." in s else ""


def limpar_insta(s):
    s = limpo(s)
    if not s:
        return ""
    m = re.search(r"instagram\.com/([A-Za-z0-9._]+)", s)
    if m:
        return "@" + m.group(1)
    s = s.split()[0]
    return s if s.startswith("@") else ("@" + s if re.fullmatch(r"[A-Za-z0-9._]+", s) else "")


def separar_historia(h):
    h = limpo(h)
    aviso = []
    def tira(m):
        aviso.append(m.group(1).strip())
        return ""
    h = re.sub(r"\[\s*⚠️?\s*([^\]]*)\]", tira, h)
    paras = [p.strip() for p in re.split(r"\n\s*\n|\n", h) if p.strip()]
    return paras, aviso_publico("; ".join(a for a in aviso if a))


def lista(s):
    s = limpo(s)
    if not s:
        return []
    itens = [x.strip(" •-\t") for x in re.split(r"\n|;", s)]
    return [x for x in itens if x and len(x) < 120]


def main(planilha, saida, pasta_fotos=None, completo=False, pacotes=False):
    manifest = {}
    if pasta_fotos:
        with open(os.path.join(pasta_fotos, "manifest.json"), encoding="utf-8") as fh:
            manifest = json.load(fh)
    usadas = set()
    wb = openpyxl.load_workbook(planilha, read_only=True, data_only=True)
    faixas = []
    for r in wb["Tabela de faixa de preços"].iter_rows(values_only=True, max_col=3):
        if isinstance(r[0], (int, float)):
            faixas.append((int(r[0]), int(r[1]), int(r[2])))

    def faixa_de(preco):
        for f, a, b in faixas:
            if a <= preco <= b:
                return f
        return 10 if preco > 600000 else 0

    marcas = []
    for r in wb["Marcas"].iter_rows(min_row=2, values_only=True, max_col=13):
        if not limpo(r[0]):
            continue
        nome = limpo(r[0])
        preco = r[5] if isinstance(r[5], (int, float)) else None
        faixa = r[4] if isinstance(r[4], (int, float)) else None
        if faixa is None and isinstance(r[4], str) and r[4].strip().isdigit():
            faixa = int(r[4])
        if faixa is None and preco:
            faixa = faixa_de(preco)
        paras, aviso = separar_historia(r[8])
        marcas.append({
            "marca": nome, "pais": limpo(r[1]), "cidade": limpo(r[2]),
            "carac": limpo(r[3]), "faixa": int(faixa) if faixa else 0,
            "preco": int(preco) if preco else 0,
            "site": limpar_site(r[6]), "insta": limpar_insta(r[7]),
            "hist": paras, "aviso": aviso, "principais": lista(r[9]),
            "relogios": [], "logo": "", "claro": 0, "lat": None, "lon": None,
            "_logo_url": limpar_url(r[10]),
        })

    # logos (coluna K), baixados pelo baixar_fotos.py
    for m in marcas:
        f = (manifest.get(m["_logo_url"]) or {}).get("f", "")
        if f:
            usadas.add(f)
            m["logo"] = "fotos/" + f
            m["claro"] = logo_claro(os.path.join(pasta_fotos, "img", f))

    # coordenadas da cidade de origem (pins do globo)
    try:
        from geo import Geo
        geo = Geo()
    except ImportError:
        geo = None
        print("aviso: pacote geonamescache ausente; o globo sai sem pins")
    if geo:
        ws = wb["Marcas"]
        for m, r in zip(marcas, (r for r in ws.iter_rows(min_row=2, values_only=True, max_col=3) if limpo(r[0]))):
            v = geo.local(r[1], r[2])
            if v:
                m["lat"], m["lon"] = round(v[0], 2), round(v[1], 2)

    por_chave = {chave(m["marca"]): m for m in marcas}
    orfas = defaultdict(int)
    vistos = defaultdict(set)
    for r in wb["Relógios"].iter_rows(min_row=2, values_only=True, max_col=5):
        if not limpo(r[0]) or not limpo(r[1]):
            continue
        k = chave(r[0])
        m = por_chave.get(k) or por_chave.get(chave(APELIDOS.get(k, "")))
        if not m:
            orfas[limpo(r[0])] += 1
            continue
        modelo = limpo(r[1])
        fonte = limpar_url(r[2]) or limpar_url(r[3])
        par = (modelo.lower(), fonte)
        if par in vistos[m["marca"]]:
            continue
        vistos[m["marca"]].add(par)
        foto = (manifest.get(fonte) or {}).get("f", "")
        if foto:
            usadas.add(foto)
            foto = "fotos/" + foto
        m["relogios"].append([modelo, foto, texto_publico(r[4]), fonte])

    # slugs únicos
    usados = set()
    for m in marcas:
        s = slug(m["marca"])
        base, i = s, 2
        while s in usados:
            s, i = f"{base}-{i}", i + 1
        usados.add(s)
        m["id"] = s

    if pacotes and pasta_fotos:
        empacotar(marcas, pasta_fotos, saida)
        usadas.clear()

    # galeria organizada por linha (modelo), como nos sites das marcas
    for m in marcas:
        rel = m["relogios"]
        m["linhas"] = []
        if not rel:
            continue
        tit = agrupar([r[0] for r in rel], m["marca"])
        ordem = sorted(range(len(rel)), key=lambda i: (chave_ordem(tit[i]), 0 if rel[i][1] else 1, i))  # com foto primeiro
        novos = []
        for i in ordem:
            novos.append(rel[i])   # nome completo, com a linha (pedido do usuário)
            if not m["linhas"] or m["linhas"][-1][0] != tit[i]:
                m["linhas"].append([tit[i], 0])
            m["linhas"][-1][1] += 1
        m["relogios"] = novos

    # lotes de fichas
    os.makedirs(os.path.join(saida, "dados"), exist_ok=True)
    for f in os.listdir(os.path.join(saida, "dados")):
        os.remove(os.path.join(saida, "dados", f))
    lote, tam, n = {}, 0, 0

    def grava():
        nonlocal lote, tam, n
        if lote:
            with open(os.path.join(saida, "dados", f"{n:02d}.json"), "w", encoding="utf-8") as fh:
                json.dump(lote, fh, ensure_ascii=False, separators=(",", ":"))
            n += 1
        lote, tam = {}, 0

    indice = []
    for m in marcas:
        ficha = {k: m[k] for k in ("hist", "aviso", "principais", "site", "insta", "preco", "relogios", "linhas")}
        t = len(json.dumps(ficha, ensure_ascii=False).encode())
        if tam and tam + t > LIMITE_LOTE:
            grava()
        lote[m["id"]] = ficha
        tam += t
        busca = " ".join([m["marca"], m["pais"], m["cidade"]] + m["principais"])
        indice.append([m["id"], m["marca"], m["pais"], m["cidade"], m["faixa"],
                       len(m["relogios"]), n, 0 if m["aviso"] else 1, m["carac"],
                       chave_busca(busca), m["logo"], m["claro"], m["lat"], m["lon"]])
    grava()

    with open(os.path.join(AQUI, "modelo.html"), encoding="utf-8") as fh:
        html = fh.read()
    dados = {"faixas": faixas, "marcas": indice}
    html = html.replace("/*__DADOS__*/null", json.dumps(dados, ensure_ascii=False, separators=(",", ":")))
    with open(os.path.join(AQUI, "terra.json"), encoding="utf-8") as fh:
        html = html.replace("/*__TERRA__*/null", fh.read().strip())
    blocos10 = sorted(f[:-5] for f in os.listdir(os.path.join(AQUI, "geo", "t10")) if f.endswith(".json"))
    html = html.replace("/*__BLOCOS10__*/[]", json.dumps(blocos10))
    if completo:
        if pacotes and pasta_fotos:
            # Nome do pacote = conteúdo dele: uma página nova nunca lê um pacote antigo guardado
            # no navegador (as posições das fotos mudam a cada atualização).
            nomes = []
            pasta_p = os.path.join(saida, "p")
            for f in sorted(os.listdir(pasta_p)):
                with open(os.path.join(pasta_p, f), "rb") as fh:
                    novo = hashlib.sha1(fh.read()).hexdigest()[:12] + ".zip"
                os.replace(os.path.join(pasta_p, f), os.path.join(pasta_p, novo))
                nomes.append("p/" + novo)
            assert len(set(nomes)) == len(nomes)
            html = html.replace("/*__PACOTES__*/null", json.dumps(nomes))
        resumo = hashlib.sha1()
        for f in sorted(os.listdir(os.path.join(saida, "dados"))):
            with open(os.path.join(saida, "dados", f), "rb") as fh:
                resumo.update(fh.read())
        html = html.replace('/*__VERSAO__*/""', json.dumps("?v=" + resumo.hexdigest()[:10]))
        titulo = "<title>Relogioteca — Atlas Horológico</title>"
        assert html.count(titulo) == 1
        html = html.replace(titulo, "")
        n_marcas = f"{len(marcas):,}".replace(",", ".")
        n_rel = f"{sum(len(m['relogios']) for m in marcas):,}".replace(",", ".")
        descricao = f"Atlas de {n_marcas} marcas e {n_rel} relógios: origem, história, faixa de preço e galeria de modelos."
        html = ('<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">'
                '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">'
                + titulo +
                f'<meta name="description" content="{descricao}">'
                f'<link rel="canonical" href="{URL_SITE}">'
                '<link rel="icon" type="image/png" href="publico/icone.png">'
                '<link rel="apple-touch-icon" href="publico/icone.png">'
                '<meta name="theme-color" content="#0B0B0A">'
                '<meta property="og:type" content="website"><meta property="og:locale" content="pt_BR">'
                '<meta property="og:title" content="Relogioteca — O Maior Atlas Horológico do Mundo">'
                f'<meta property="og:description" content="{descricao}">'
                f'<meta property="og:url" content="{URL_SITE}">'
                f'<meta property="og:image" content="{URL_SITE}publico/capa.jpg">'
                '<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
                '<meta name="twitter:card" content="summary_large_image">'
                '</head><body>' + html + '</body></html>')
    with open(os.path.join(saida, "index.html"), "w", encoding="utf-8") as fh:
        fh.write(html)

    import shutil
    # contornos detalhados do globo (carregados só quando a pessoa aproxima)
    shutil.copytree(os.path.join(AQUI, "geo"), os.path.join(saida, "geo"), dirs_exist_ok=True)

    if completo:
        shutil.copytree(os.path.join(AQUI, "publico"), os.path.join(saida, "publico"), dirs_exist_ok=True)

    if pasta_fotos:
        destino = os.path.join(saida, "fotos")
        shutil.rmtree(destino, ignore_errors=True)
        for rel in usadas:
            d = os.path.join(destino, rel)
            os.makedirs(os.path.dirname(d), exist_ok=True)
            shutil.copy2(os.path.join(pasta_fotos, "img", rel), d)

    total = sum(len(m["relogios"]) for m in marcas)
    com = sum(1 for m in marcas if m["relogios"])
    com_foto = sum(1 for m in marcas for r in m["relogios"] if r[1])
    print(f"marcas: {len(marcas)} | com relógios: {com} | relógios: {total} | com foto própria: {com_foto} | lotes: {n}")
    if orfas:
        print("relógios sem marca correspondente:", dict(orfas))


def logo_claro(caminho):
    """1 se o logo é claro (branco/prateado) e precisa de fundo escuro."""
    from PIL import Image
    try:
        im = Image.open(caminho).convert("RGBA")
    except Exception:  # noqa: BLE001
        return 0
    im.thumbnail((120, 120))
    px = [p for p in im.getdata() if p[3] > 128]
    if not px:
        return 0
    # pixels do "desenho": ignora o fundo branco opaco
    tinta = [p for p in px if not (p[0] > 235 and p[1] > 235 and p[2] > 235)]
    transparente = len(px) < 0.9 * im.width * im.height
    if not transparente:
        return 0
    if not tinta:
        return 1
    lum = sum(0.299 * p[0] + 0.587 * p[1] + 0.114 * p[2] for p in tinta) / len(tinta)
    return 1 if lum > 190 else 0


PACOTE_MAX = 1_600_000   # bytes por pacote de fotos (guardados como "assets" do Artifact)
PREVIA_LADO, PREVIA_QUALIDADE = 300, 48


def _converter(args):
    origem, destino = args
    from PIL import Image
    im = Image.open(origem)
    im.thumbnail((PREVIA_LADO, PREVIA_LADO))
    tmp = destino + ".tmp"
    im.save(tmp, "AVIF", quality=PREVIA_QUALIDADE, speed=10)
    os.replace(tmp, destino)
    return destino


def empacotar(marcas, pasta_fotos, saida):
    """Prévia no Artifact do Claude: fotos menores (AVIF) juntadas em pacotes .avif.

    O Artifact aceita no máximo 511 arquivos por versão, então as fotos vão em
    pacotes de ~750 KB; a página corta cada foto do pacote quando precisa dela.
    """
    from multiprocessing import Pool
    cache = os.path.join(pasta_fotos, "previa")
    tarefas, pendentes = [], set()
    for m in marcas:
        for r in ([[None, m["logo"]]] if m["logo"] else []) + m["relogios"]:
            if r[1]:
                rel = r[1][len("fotos/"):]
                dest = os.path.join(cache, rel[:-5] + ".avif")
                if dest not in pendentes and not os.path.exists(dest):
                    pendentes.add(dest)
                    os.makedirs(os.path.dirname(dest), exist_ok=True)
                    tarefas.append((os.path.join(pasta_fotos, "img", rel), dest))
    if tarefas:
        print(f"convertendo {len(tarefas)} fotos para a prévia…", flush=True)
        with Pool() as pool:
            for i, _ in enumerate(pool.imap_unordered(_converter, tarefas, chunksize=64), 1):
                if i % 5000 == 0:
                    print(f"  {i}/{len(tarefas)}", flush=True)
    pasta_p = os.path.join(saida, "p")
    os.makedirs(pasta_p, exist_ok=True)
    for f in os.listdir(pasta_p):
        os.remove(os.path.join(pasta_p, f))
    # Pacotes .zip sem compressão: o Artifact só aceita como "asset" tipos que ele consegue
    # conferir (AVIF solto é recusado; dentro de um .zip passa). A página lê cada foto
    # direto pelos bytes do pacote, com o início e o tamanho anotados aqui.
    import zipfile
    membros, tam, n, total = [], 0, 0, 0
    ja, ref = {}, {}   # foto -> chave provisória; chave -> "#pacote,início,tamanho"

    def fecha():
        nonlocal membros, tam, n
        if not membros:
            return
        caminho = os.path.join(pasta_p, f"{n:03d}.zip")
        with zipfile.ZipFile(caminho, "w", zipfile.ZIP_STORED) as z:
            for k, (chave_f, b) in enumerate(membros):
                z.writestr(zipfile.ZipInfo(f"{k:04d}.avif", (2026, 1, 1, 0, 0, 0)), b)
        with open(caminho, "rb") as fh:
            dados_zip = fh.read()
        with zipfile.ZipFile(caminho) as z:
            for info, (chave_f, b) in zip(z.infolist(), membros):
                o = info.header_offset
                nl = int.from_bytes(dados_zip[o + 26:o + 28], "little")
                el = int.from_bytes(dados_zip[o + 28:o + 30], "little")
                ini = o + 30 + nl + el
                assert dados_zip[ini:ini + len(b)] == b
                ref[chave_f] = f"#{n},{ini},{len(b)}"
        n += 1
        membros, tam = [], 0

    logos = [[None, m["logo"], m] for m in marcas if m["logo"]]
    for m in [None] + marcas:
        for r in (logos if m is None else m["relogios"]):
            if not r[1]:
                continue
            rel = r[1][len("fotos/"):]
            if rel in ja:
                r[1] = ja[rel]
                continue
            with open(os.path.join(cache, rel[:-5] + ".avif"), "rb") as fh:
                b = fh.read()
            if tam + len(b) > PACOTE_MAX:
                fecha()
            r[1] = ja[rel] = "@" + rel
            membros.append((r[1], b))
            tam += len(b) + 80
            total += len(b)
        if m is None:
            fecha()   # logos ficam em pacotes só deles (a Home carrega todos de uma vez)
    fecha()
    for r in logos:
        r[2]["logo"] = ref[r[1]]
    for m in marcas:
        for r in m["relogios"]:
            if r[1] and r[1].startswith("@"):
                r[1] = ref[r[1]]
    print(f"prévia: {n} pacotes, {total / 1e6:.0f} MB de fotos")


def chave_busca(s):
    s = unicodedata.normalize("NFKD", s.lower()).encode("ascii", "ignore").decode()
    return re.sub(r"\s+", " ", s)


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("planilha")
    ap.add_argument("saida")
    ap.add_argument("--fotos")
    ap.add_argument("--completo", action="store_true")
    ap.add_argument("--pacotes", action="store_true", help="prévia para o Artifact do Claude (fotos em pacotes)")
    a = ap.parse_args()
    main(a.planilha, a.saida, a.fotos, a.completo, a.pacotes)
