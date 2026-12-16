#!/usr/bin/env python3
"""Gera o portfólio digital (site estático) a partir dos arquivos do repositório.

    python ferramentas/site.py                 # gera em _site/
    python ferramentas/site.py --servir        # gera e abre em http://localhost:8000
    python ferramentas/site.py --checar        # gera e verifica links e arquivos quebrados (falha se houver)

Fontes de conteúdo (nada é duplicado; o site só lê):
  portfolio/site.yaml                       perfil, Sala de Ações, áreas, linha do tempo
  portfolio/conteudo/atividades/*.yaml      atividades e projetos (modelo em _modelo.yaml)
  portfolio/conteudo/analise-tecnica/*.yaml análises técnicas
  portfolio/conteudo/setores/*.yaml         estudos setoriais
  portfolio/conteudo/educacao-financeira.yaml
  portfolio/conteudo/documentos.yaml        metadados extras da biblioteca
  boletins/executivo/dados/*.yaml           uma página por empresa (todos os períodos)
  dados/base/<TICKER>/empresa.json          base fundamentalista CVM (ferramentas/base_fundamentalista.py)
  carteira/basico.csv, carteira/painel.md   composição e status
  empresas/<TICKER>/README.md               fontes e pontos em aberto
  boletins/, materiais/                     documentos da biblioteca (varredura automática)
  docs/*.md                                 metodologia
"""

from __future__ import annotations

import argparse
import csv
import html
import json
import re
import shutil
import sys
import unicodedata
from datetime import date, datetime
from pathlib import Path

import markdown as mdlib
import yaml
from jinja2 import Environment, FileSystemLoader, select_autoescape
from markupsafe import Markup

sys.path.insert(0, str(Path(__file__).resolve().parent))
from formatos import num  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
PORT = RAIZ / "portfolio"
SAIDA = RAIZ / "_site"
CONTEUDO = PORT / "conteudo"

MESES = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto",
         "setembro", "outubro", "novembro", "dezembro"]
MESES_CURTOS = ["jan", "fev", "mar", "abr", "mai", "jun", "jul", "ago", "set", "out", "nov", "dez"]

AREAS_NOMES = {
    "fundamentalista": "Análise Fundamentalista",
    "setorial": "Estudos Setoriais",
    "analise-tecnica": "Análise Técnica",
    "educacao-financeira": "Educação Financeira",
    "atividades": "Outras atividades",
    "metodologia": "Metodologia",
    "formacao": "Formação",
}
FORMATOS = {".pdf": "PDF", ".pptx": "PowerPoint", ".docx": "Word", ".xlsx": "Excel",
            ".csv": "CSV", ".md": "Texto", ".yaml": "Dados (YAML)", ".html": "Página interativa"}


# --------------------------------------------------------------------------- utilidades

def ler_yaml(p: Path):
    return yaml.safe_load(p.read_text(encoding="utf-8")) or {}


def slug(s: str) -> str:
    s = unicodedata.normalize("NFKD", str(s)).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def sem_acento(s: str) -> str:
    return unicodedata.normalize("NFKD", str(s)).encode("ascii", "ignore").decode().lower()


def para_data(v) -> date | None:
    if isinstance(v, date):
        return v
    if not v:
        return None
    s = str(v).strip()
    for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
        try:
            return datetime.strptime(s, fmt).date()
        except ValueError:
            pass
    m = re.match(r"(\d{1,2}) de (\w+) de (\d{4})", s)
    if m and m.group(2).lower() in MESES:
        return date(int(m.group(3)), MESES.index(m.group(2).lower()) + 1, int(m.group(1)))
    return None


def data_br(d: date | None) -> str:
    return d.strftime("%d/%m/%Y") if d else ""


def data_extenso(d: date | None) -> str:
    return f"{d.day} de {MESES[d.month - 1]} de {d.year}" if d else ""


LIMPA_CLAUDE = re.compile(r"^.*https://claude\.ai/\S+.*$\n?", re.M)


def markdown(texto: str, base_repo: str | None = None) -> Markup:
    """Markdown → HTML. Remove linhas com links privados do claude.ai. Links relativos a arquivos do
    repositório (ex.: ../3T26/VALE3_3T26.pdf) são reescritos para a cópia publicada em arquivos/."""
    t = LIMPA_CLAUDE.sub("", texto or "")
    # lista logo após um parágrafo, sem linha em branco (comum no YAML): o Markdown exige a linha
    t = re.sub(r"^([^\n\-\*|#>\s][^\n]*)\n(?=[-*] |\d+\. )", r"\1\n\n", t, flags=re.M)
    h = mdlib.markdown(t, extensions=["tables", "sane_lists", "fenced_code"])
    if base_repo is not None:
        def troca(m):
            alvo = m.group(2)
            if re.match(r"^(https?:|#|mailto:)", alvo) or alvo.startswith("{{"):
                return m.group(0)
            caminho = (RAIZ / base_repo / alvo).resolve()
            try:
                rel = caminho.relative_to(RAIZ).as_posix()
            except ValueError:
                return m.group(0)
            return f'{m.group(1)}"@REPO@{rel}"'
        h = re.sub(r'(href=)"([^"]+)"', troca, h)
    h = h.replace("<table>", '<div class="tabela-rolagem"><table class="tabela">').replace("</table>", "</table></div>")
    return Markup(h)


def md_inline(texto) -> Markup:
    s = html.escape(str(texto or ""))
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<!\*)\*(?!\*)(.+?)(?<!\*)\*(?!\*)", r"<em>\1</em>", s)
    s = re.sub(r"`(.+?)`", r"<code>\1</code>", s)
    return Markup(s)


def br_float(s) -> float | None:
    try:
        return float(str(s).replace("*", "").replace("R$", "").replace(".", "").replace(",", ".")
                     .replace("−", "-").replace("%", "").strip())
    except ValueError:
        return None


# --------------------------------------------------------------------------- gráficos (SVG)

COR = {"tinta": "#0f1f33", "petroleo": "#1f5f6b", "petroleo2": "#9fbfc4", "grade": "#e4e1d8",
       "texto": "#4a5563", "pos": "#2f6b4f", "neg": "#a2463b", "ouro": "#9a7b3c"}


def svg_barras_linha(g: dict) -> Markup | None:
    """Gráfico do boletim (barras + linha opcional), refeito no estilo do site."""
    if not g or not g.get("categorias") or not g.get("barras"):
        return None
    cats, bar, lin = g["categorias"], g["barras"], g.get("linha")
    W, H = 640, 300
    ml, mr, mt, mb = 56, 56 if lin else 16, 28, 40
    pw, ph = W - ml - mr, H - mt - mb
    vb = [float(v) for v in bar["valores"]]
    vmax = max(max(vb), 0) * 1.18 or 1
    vmin = min(0, min(vb)) * 1.18
    esc = lambda v: mt + ph - (v - vmin) / (vmax - vmin) * ph
    n = len(cats)
    slot = pw / n
    bw = min(slot * 0.5, 56)
    casas = bar.get("casas", 1)
    p = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{html.escape(g.get("titulo", "Gráfico"))}" class="grafico">']
    for i in range(5):
        v = vmin + (vmax - vmin) * i / 4
        y = esc(v)
        p.append(f'<line x1="{ml}" x2="{W - mr}" y1="{y:.1f}" y2="{y:.1f}" stroke="{COR["grade"]}"/>')
        p.append(f'<text x="{ml - 8}" y="{y + 4:.1f}" text-anchor="end" class="eixo">{num(v, 0 if vmax > 20 else 1)}</text>')
    for i, v in enumerate(vb):
        x = ml + slot * i + (slot - bw) / 2
        y0, y1 = esc(0), esc(v)
        cor = COR["petroleo"] if i == n - 1 else COR["petroleo2"]
        p.append(f'<rect x="{x:.1f}" y="{min(y0, y1):.1f}" width="{bw:.1f}" height="{abs(y1 - y0):.1f}" fill="{cor}"/>')
        dentro = abs(y1 - y0) > 26
        ty = ((y1 + 16) if dentro else (y1 - 6)) if v >= 0 else ((y1 - 8) if dentro else (y1 + 14))
        p.append(f'<text x="{x + bw / 2:.1f}" y="{ty:.1f}" text-anchor="middle" class="rotulo{" claro" if dentro and i == n - 1 else ""}">'
                 f'{html.escape(bar.get("prefixo", ""))}{num(v, casas)}{html.escape(bar.get("sufixo", ""))}</text>')
        p.append(f'<text x="{ml + slot * i + slot / 2:.1f}" y="{H - mb + 20}" text-anchor="middle" class="eixo">{html.escape(str(cats[i]))}</text>')
    p.append(f'<line x1="{ml}" x2="{W - mr}" y1="{esc(0):.1f}" y2="{esc(0):.1f}" stroke="#8a8f98"/>')
    leg = [(COR["petroleo"], "rect", bar.get("nome", ""))]
    if lin:
        vl = [float(v) for v in lin["valores"]]
        lmin, lmax = min(vl), max(vl)
        folga = (lmax - lmin) * 0.6 or max(abs(lmax) * 0.2, 0.5)
        lmin, lmax = lmin - folga, lmax + folga
        escl = lambda v: mt + ph - (v - lmin) / (lmax - lmin) * ph
        pts = [(ml + slot * i + slot / 2, escl(v)) for i, v in enumerate(vl)]
        p.append(f'<polyline fill="none" stroke="{COR["tinta"]}" stroke-width="2" points="' +
                 " ".join(f"{x:.1f},{y:.1f}" for x, y in pts) + '"/>')
        for (x, y), v in zip(pts, vl):
            p.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.5" fill="{COR["tinta"]}"/>')
            p.append(f'<text x="{x:.1f}" y="{y - 9:.1f}" text-anchor="middle" class="rotulo forte">{num(v, lin.get("casas", 1))}{html.escape(lin.get("sufixo", ""))}</text>')
        leg.append((COR["tinta"], "line", lin.get("nome", "")))
    x = ml
    for cor, forma, nome in leg:
        if forma == "rect":
            p.append(f'<rect x="{x}" y="6" width="12" height="12" fill="{cor}"/>')
        else:
            p.append(f'<line x1="{x}" x2="{x + 14}" y1="12" y2="12" stroke="{cor}" stroke-width="2"/><circle cx="{x + 7}" cy="12" r="3" fill="{cor}"/>')
        p.append(f'<text x="{x + 20}" y="16" class="eixo">{html.escape(nome)}</text>')
        x += 30 + len(nome) * 6.4
    p.append("</svg>")
    return Markup("".join(p))


def svg_barras_h(itens: list[tuple[str, float]], sufixo="%", casas=1, destaque: str | None = None,
                 titulo="Gráfico", ml: int = 120, sinal: bool = True) -> Markup:
    """Barras horizontais; com negativos, o zero fica proporcional ao maior positivo e ao maior negativo."""
    n = len(itens)
    W, linha_h, mt = 720, 28, 10
    H = mt * 2 + n * linha_h
    mr = 70
    pw = W - ml - mr
    vpos = max([v for _, v in itens if v > 0] or [0])
    vneg = max([-v for _, v in itens if v < 0] or [0])
    total = (vpos + vneg) or 1
    esc = pw / total
    x0 = ml + vneg * esc
    p = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{html.escape(titulo)}" class="grafico">']
    for i, (rot, v) in enumerate(itens):
        y = mt + i * linha_h
        w = abs(v) * esc
        x = x0 if v >= 0 else x0 - w
        cor = COR["pos"] if v >= 0 else COR["neg"]
        op = "1" if (destaque is None or rot == destaque) else "0.85"
        p.append(f'<text x="{ml - 10}" y="{y + 18}" text-anchor="end" class="eixo">{html.escape(rot)}</text>')
        p.append(f'<line x1="{ml}" x2="{W - mr}" y1="{y + linha_h / 2:.1f}" y2="{y + linha_h / 2:.1f}" stroke="{COR["grade"]}" stroke-dasharray="1 3"/>')
        p.append(f'<rect x="{x:.1f}" y="{y + 5}" width="{max(w, 1):.1f}" height="{linha_h - 10}" fill="{cor}" opacity="{op}"/>')
        rot_v = f"{'+' if (v > 0 and sinal) else ''}{num(v, casas)}{sufixo}"
        if v >= 0:
            p.append(f'<text x="{x + w + 6:.1f}" y="{y + 18}" class="rotulo">{rot_v}</text>')
        elif w > 64:
            p.append(f'<text x="{x + 6:.1f}" y="{y + 18}" class="rotulo claro">{rot_v}</text>')
        else:
            p.append(f'<text x="{x0 + 6:.1f}" y="{y + 18}" class="rotulo">{rot_v}</text>')
    p.append(f'<line x1="{x0:.1f}" x2="{x0:.1f}" y1="{mt}" y2="{H - mt}" stroke="#8a8f98"/>')
    p.append("</svg>")
    return Markup("".join(p))


def montar_graficos(lista: list | None) -> list[dict]:
    """Gráficos declarados no YAML (campo `graficos`): barras horizontais com rótulo e valor.
    Cada item: {titulo, itens: [[rótulo, valor], ...], sufixo, casas, sinal, margem, nota}."""
    out = []
    for g in lista or []:
        itens = [(str(r), float(v)) for r, v in g.get("itens", [])]
        if not itens:
            continue
        out.append({**g, "_svg": svg_barras_h(itens, sufixo=g.get("sufixo", "%"), casas=g.get("casas", 1),
                                               titulo=g.get("titulo", "Gráfico"), ml=g.get("margem", 160),
                                               sinal=g.get("sinal", True))})
    return out


def svg_macd(serie: list[dict], ticker: str, sinais: list[tuple[str, str, float]] | None = None) -> Markup:
    """Preço (painel superior) e MACD/sinal/histograma (painel inferior)."""
    W, H = 900, 430
    ml, mr = 56, 20
    p1t, p1h = 30, 200
    p2t, p2h = 270, 120
    n = len(serie)
    pw = W - ml - mr
    xs = lambda i: ml + pw * i / (n - 1)
    pr = [r["fechamento"] for r in serie]
    pmin, pmax = min(pr) * 0.97, max(pr) * 1.03
    ey = lambda v: p1t + p1h - (v - pmin) / (pmax - pmin) * p1h
    ms = [r["macd"] for r in serie] + [r["sinal"] for r in serie] + [r["histograma"] for r in serie]
    mabs = max(abs(v) for v in ms) * 1.1
    em = lambda v: p2t + p2h / 2 - v / mabs * (p2h / 2)
    p = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="Preço e MACD de {ticker}" class="grafico grafico-largo">']
    for i in range(5):
        v = pmin + (pmax - pmin) * i / 4
        p.append(f'<line x1="{ml}" x2="{W - mr}" y1="{ey(v):.1f}" y2="{ey(v):.1f}" stroke="{COR["grade"]}"/>')
        p.append(f'<text x="{ml - 8}" y="{ey(v) + 4:.1f}" text-anchor="end" class="eixo">{num(v, 0)}</text>')
    p.append(f'<text x="{ml}" y="{p1t - 12}" class="eixo forte">Fechamento (R$)</text>')
    p.append(f'<text x="{ml}" y="{p2t - 12}" class="eixo forte">MACD 12/26/9 · linha de sinal · histograma</text>')
    # meses no eixo
    ult = None
    for i, r in enumerate(serie):
        d = r["data"]
        if d.month != ult:
            ult = d.month
            if d.month in (1, 4, 7, 10) or i == 0:
                rot = f"{MESES_CURTOS[d.month - 1]}/{str(d.year)[2:]}"
                p.append(f'<line x1="{xs(i):.1f}" x2="{xs(i):.1f}" y1="{p1t}" y2="{p2t + p2h}" stroke="{COR["grade"]}" stroke-dasharray="2 4"/>')
                p.append(f'<text x="{xs(i):.1f}" y="{H - 10}" text-anchor="middle" class="eixo">{rot}</text>')
    p.append('<polyline fill="none" stroke="%s" stroke-width="1.6" points="%s"/>' % (
        COR["tinta"], " ".join(f"{xs(i):.1f},{ey(v):.1f}" for i, v in enumerate(pr))))
    # sinais de compra/venda
    idx = {r["data"].strftime("%d/%m/%Y"): i for i, r in enumerate(serie)}
    for d, tipo, preco in sinais or []:
        if d not in idx:
            continue
        x, y = xs(idx[d]), ey(preco)
        if tipo == "C":
            p.append(f'<path d="M{x:.1f},{y + 6:.1f} l-5,9 h10 z" fill="{COR["pos"]}"><title>Compra {d} · R$ {num(preco)}</title></path>')
        else:
            p.append(f'<path d="M{x:.1f},{y - 6:.1f} l-5,-9 h10 z" fill="{COR["neg"]}"><title>Venda {d} · R$ {num(preco)}</title></path>')
    # painel MACD
    p.append(f'<line x1="{ml}" x2="{W - mr}" y1="{em(0):.1f}" y2="{em(0):.1f}" stroke="#8a8f98"/>')
    bw = max(pw / n * 0.7, 1)
    for i, r in enumerate(serie):
        h = r["histograma"]
        y0, y1 = em(0), em(h)
        cor = COR["pos"] if h >= 0 else COR["neg"]
        p.append(f'<rect x="{xs(i) - bw / 2:.1f}" y="{min(y0, y1):.1f}" width="{bw:.1f}" height="{abs(y1 - y0):.1f}" fill="{cor}" opacity="0.45"/>')
    for chave, cor, larg in (("macd", COR["tinta"], 1.6), ("sinal", COR["ouro"], 1.4)):
        p.append('<polyline fill="none" stroke="%s" stroke-width="%s" points="%s"/>' % (
            cor, larg, " ".join(f"{xs(i):.1f},{em(r[chave]):.1f}" for i, r in enumerate(serie))))
    for v in (-mabs / 1.1 * 0.8, mabs / 1.1 * 0.8):
        p.append(f'<text x="{ml - 8}" y="{em(v) + 4:.1f}" text-anchor="end" class="eixo">{num(v, 1)}</text>')
    p.append("</svg>")
    return Markup("".join(p))


# --------------------------------------------------------------------------- carga de dados

class Site:
    def __init__(self, destino: Path):
        self.destino = destino
        self.cfg = ler_yaml(PORT / "site.yaml")
        repo = self.cfg["repositorio"]
        self.repo_url = repo["url"].rstrip("/")
        self.repo_branch = repo.get("branch", "main")
        self.repo_publico = bool(repo.get("publico"))
        self.env = Environment(loader=FileSystemLoader(PORT / "modelos"),
                               autoescape=select_autoescape(["html"]), trim_blocks=True, lstrip_blocks=True)
        self.env.filters.update(md=lambda t, base=None: markdown(t, base), mdi=md_inline, data=data_br,
                                extenso=data_extenso, num=num)
        self.paginas: list[str] = []
        self.indice: list[dict] = []
        self.arquivos_publicados: set[str] = set()
        self.docs_meta = ler_yaml(CONTEUDO / "documentos.yaml")
        self.carregar()

    # ---- leitura
    def carregar(self):
        with open(RAIZ / "carteira" / "basico.csv", encoding="utf-8") as f:
            self.carteira = {r["ticker"]: r for r in csv.DictReader(f)}
        self.painel = self._ler_painel()
        self.boletins = self._ler_boletins()
        self.empresas = self._montar_empresas()
        self.documentos = self._varrer_documentos()
        self.atividades = self._ler_atividades()
        self.tecnicas = self._ler_tecnicas()
        self.setores = {p.stem: ler_yaml(p) for p in sorted((CONTEUDO / "setores").glob("*.yaml"))}
        self.educ = ler_yaml(CONTEUDO / "educacao-financeira.yaml")

    def _ler_painel(self) -> dict:
        out = {}
        for l in (RAIZ / "carteira" / "painel.md").read_text(encoding="utf-8").splitlines():
            cols = [c.strip() for c in l.strip().strip("|").split("|")]
            if len(cols) >= 9 and re.fullmatch(r"[A-Z]{4}\d{1,2}", cols[0]):
                out[cols[0]] = {"analista": cols[3], "status": cols[7], "obs": cols[8]}
        return out

    def _ler_boletins(self) -> list[dict]:
        out = []
        for p in sorted((RAIZ / "boletins" / "executivo" / "dados").glob("*.yaml")):
            if p.name.startswith("_"):
                continue
            b = ler_yaml(p)
            periodo = p.stem.split("_")[-1]
            pdf = f"boletins/{periodo}/{p.stem}.pdf"
            b.update(_yaml=p.relative_to(RAIZ).as_posix(), _periodo=periodo,
                     _pdf=pdf if (RAIZ / pdf).exists() else None,
                     _data=para_data(b.get("data_publicacao")),
                     _ordem=self._ordem_periodo(periodo))
            out.append(b)
        return out

    @staticmethod
    def _ordem_periodo(p: str) -> int:
        m = re.match(r"(\d)T(\d\d)", p)
        if m:
            return int(m.group(2)) * 10 + int(m.group(1))
        m = re.match(r"(\d{4})", p)
        return (int(m.group(1)) % 100) * 10 + 5 if m else 0

    def _ficha(self, ticker: str) -> dict:
        p = RAIZ / "empresas" / ticker / "README.md"
        if not p.exists():
            return {}
        t = p.read_text(encoding="utf-8")
        secoes = {}
        for bloco in re.split(r"\n(?=## )", t):
            m = re.match(r"## (.+)\n", bloco)
            if m:
                secoes[m.group(1).strip()] = bloco[m.end():].strip()
        def util(s):
            s = (s or "").strip()
            return "" if (not s or s.startswith("TODO") or s == "- TODO") else s
        fontes = {k: v for k, v in secoes.items() if k.startswith("Fontes do boletim")}
        return {"tese": util(secoes.get("Tese em uma frase")), "modelo": util(secoes.get("Modelo de negócio")),
                "kpis": secoes.get(next((k for k in secoes if k.startswith("KPIs")), ""), ""),
                "riscos": util(secoes.get("Riscos")), "fontes": fontes,
                "noticias": util(secoes.get("Notícias relevantes")) if "(registrar aqui" not in secoes.get("Notícias relevantes", "") else "",
                "caminho": p.relative_to(RAIZ).as_posix()}

    def _montar_empresas(self) -> dict:
        emp = {}
        for t, c in self.carteira.items():
            bs = sorted([b for b in self.boletins if b.get("ticker") == t], key=lambda b: b["_ordem"], reverse=True)
            emp[t] = {"ticker": t, "nome": c["empresa"], "subsetor": c["subsetor"], "segmento": c["segmento"],
                      "entrada": br_float(c["preco_entrada_31dez25"].replace(".", ",")), "ri": c.get("site_ri"),
                      "boletins": bs, "ficha": self._ficha(t), "painel": self.painel.get(t, {})}
            if bs:
                ult = bs[0]
                preco = br_float(ult.get("cotacao", {}).get("preco"))
                emp[t]["cotacao"] = preco
                emp[t]["cotacao_data"] = ult.get("cotacao", {}).get("data")
                emp[t]["var_entrada"] = (preco / emp[t]["entrada"] - 1) * 100 if preco and emp[t]["entrada"] else None
                emp[t]["multiplos"] = self._multiplos(ult)
            emp[t]["tem_base"] = (RAIZ / "dados" / "base" / t / "empresa.json").exists()
            ind = RAIZ / "empresas" / t / "indicadores.yaml"
            emp[t]["indicadores"] = self._indicadores(ind) if ind.exists() else None
        return emp

    @staticmethod
    def _multiplos(b: dict) -> dict:
        out = {}
        for l in b.get("dados_acao", {}).get("linhas", []):
            r = str(l[0])
            v = str(l[-1]).replace("*", "")
            for chave, pref in (("pl", "P/L"), ("pvp", "P/VP"), ("dy", "Dividend Yield")):
                if r.startswith(pref) and chave not in out:
                    out[chave] = v
        return out

    @staticmethod
    def _indicadores(p: Path):
        try:
            import indicadores as ind
            ticker, ex = ind.carregar(str(p))
            cab, linhas, notas = ind.tabela([(ticker, a, d) for a, d in ex.items()])
            y = ler_yaml(p)
            return {"cab": cab, "linhas": linhas, "notas": notas, "fonte": y.get("fonte", ""),
                    "unidade": y.get("unidade", ""), "caminho": p.relative_to(RAIZ).as_posix()}
        except Exception as e:  # noqa: BLE001
            print(f"  aviso: indicadores de {p}: {e}", file=sys.stderr)
            return None

    def _varrer_documentos(self) -> list[dict]:
        docs = []
        caminhos = set()
        for padrao in ("boletins/*/*.pdf", "materiais/**/*.pdf", "materiais/**/*.pptx", "materiais/**/*.docx",
                       "materiais/**/*.xlsx", "materiais/**/*.md", "materiais/**/*.html"):
            for p in RAIZ.glob(padrao):
                caminhos.add(p.relative_to(RAIZ).as_posix())
        por_pdf = {b["_pdf"]: b for b in self.boletins if b["_pdf"]}
        for c in sorted(caminhos):
            ext = Path(c).suffix.lower()
            d = {"caminho": c, "formato": FORMATOS.get(ext, ext[1:].upper()), "ext": ext, "publicar": True,
                 "tamanho": (RAIZ / c).stat().st_size}
            if c in por_pdf:
                b = por_pdf[c]
                an = b.get("analistas") or []
                d.update(titulo=f"Boletim executivo — {self.carteira.get(b['ticker'], {}).get('empresa', b['empresa'])} ({b['ticker']}) {b['_periodo']}",
                         tipo="Boletim executivo", area="fundamentalista", data=b["_data"],
                         autoria=self.cfg["perfil"]["nome"] + (" (em equipe)" if len(an) > 1 else ""), coletivo=len(an) > 1, projeto=f"Boletins executivos {b['_periodo']}",
                         revisao=bool(b.get("revisao")), ticker=b["ticker"],
                         descricao=f"{b.get('setor', '')}. Cotação de referência R$ {b.get('cotacao', {}).get('preco', '')} ({b.get('cotacao', {}).get('data', '')}).")
            elif c.startswith("materiais/boletins-semanais/"):
                d.update(tipo="Boletim setorial semanal", area="setorial", projeto="Boletim Setorial semanal")
            elif c.startswith("materiais/setor-basico/notas/"):
                d.update(tipo="Nota de preparação", area="setorial", projeto="Sínteses do Setor Básico")
            elif c.startswith("materiais/modelos/"):
                d.update(tipo="Modelo", area="fundamentalista", projeto="Modelos do boletim executivo")
            elif c.startswith("materiais/apresentacoes/"):
                d.update(tipo="Apresentação", area="fundamentalista", projeto="Apresentações")
            elif c.startswith("materiais/monitor-renda-fixa/"):
                d.update(tipo={".pdf": "Síntese de dados", ".pptx": "Apresentação"}.get(ext, "Roteiro e estudo"),
                         area="atividades", projeto="Monitor de Renda Fixa")
            elif c.startswith("materiais/analise-tecnica/curso/"):
                d.update(tipo="Página interativa" if ext == ".html" else "Relatório e estudo",
                         area="analise-tecnica", projeto="Curso de Análise Técnica")
            elif c.startswith("materiais/educacao-financeira/pesquisa-corecon/"):
                d.update(tipo="Entrega do projeto", area="educacao-financeira", projeto="Pesquisa e Glossário · CORECON-PB")
            elif c.startswith("materiais/educacao-financeira/ensino-medio/"):
                d.update(tipo="Slides da aula" if ext == ".html" else "Material de aula", area="educacao-financeira",
                         projeto="Educação financeira no ensino médio")
            elif "analise-tecnica" in c:
                d.update(tipo="Resumo de estudo", area="analise-tecnica", projeto="Mentoria de análise técnica")
            elif c.startswith("materiais/estudos/"):
                d.update(tipo="Material de estudo", area="metodologia", projeto="Materiais de estudo")
            elif c.startswith("materiais/educacao-financeira/"):
                d.update(tipo="Documento", area="educacao-financeira", projeto="Educação Financeira")
            else:
                d.update(tipo="Documento", area="atividades", projeto="Outros")
            meta = self.docs_meta.get(c, {}) or {}
            for k, v in meta.items():
                d[k] = para_data(v) if k == "data" else v
            if not d.get("titulo"):
                nome = Path(c).stem
                if c.endswith(".md"):
                    m = re.search(r"^# (.+)$", (RAIZ / c).read_text(encoding="utf-8"), re.M)
                    nome = m.group(1) if m else nome
                d["titulo"] = nome.replace("_", " ")
            if not d.get("data") and c.endswith(".md"):
                m = re.search(r"(\d{4}-\d{2}-\d{2})", c)
                d["data"] = para_data(m.group(1)) if m else None
            d.setdefault("autoria", "")
            d.setdefault("coletivo", False)
            d["id"] = slug(Path(c).stem)
            d["ano"] = d["data"].year if d.get("data") else None
            docs.append(d)
        ids = {}
        for d in docs:  # ids únicos
            if d["id"] in ids:
                d["id"] = slug(d["caminho"])
            ids[d["id"]] = d
        docs.sort(key=lambda d: (d.get("data") or date(1900, 1, 1), d["titulo"]), reverse=True)
        return docs

    def doc(self, caminho: str) -> dict | None:
        return next((d for d in self.documentos if d["caminho"] == caminho), None)

    def _ler_atividades(self) -> list[dict]:
        out = []
        for p in sorted((CONTEUDO / "atividades").glob("*.yaml")):
            if p.name.startswith("_"):
                continue
            a = ler_yaml(p)
            a["id"] = p.stem
            a["data"] = para_data(a.get("data"))
            a["fonte_yaml"] = p.relative_to(RAIZ).as_posix()
            a["_docs"] = [self.doc(c) for c in a.get("documentos", [])]
            a["_faltando"] = [c for c, d in zip(a.get("documentos", []), a["_docs"]) if d is None and not (RAIZ / c).exists()]
            a["_extras"] = [c for c, d in zip(a.get("documentos", []), a["_docs"]) if d is None and (RAIZ / c).exists()]
            a["_docs"] = [d for d in a["_docs"] if d]
            a["_graficos"] = montar_graficos(a.get("graficos"))
            out.append(a)
        out.sort(key=lambda a: a["data"] or date(1900, 1, 1), reverse=True)
        return out

    def _ler_tecnicas(self) -> list[dict]:
        out = []
        for p in sorted((CONTEUDO / "analise-tecnica").glob("*.yaml")):
            a = ler_yaml(p)
            a["id"] = p.stem
            a["data"] = para_data(a.get("data"))
            a["fonte_yaml"] = p.relative_to(RAIZ).as_posix()
            serie = {}
            if a.get("serie") and (RAIZ / a["serie"]).exists():
                with open(RAIZ / a["serie"], encoding="utf-8") as f:
                    for r in csv.DictReader(f):
                        serie.setdefault(r["ticker"], []).append({
                            "data": para_data(r["data"]), "fechamento": float(r["fechamento"]),
                            "macd": float(r["macd"]), "sinal": float(r["sinal"]), "histograma": float(r["histograma"])})
            for at in a.get("ativos", []):
                s = serie.get(at["ticker"], [])
                sinais = []
                for c, pc, v, pv in (at.get("operacoes", {}).get("MACDS (sinal)", [])):
                    sinais.append((str(c), "C", float(pc)))
                    sinais.append((str(v).rstrip("*"), "V", float(pv)))
                at["grafico"] = svg_macd(s, at["ticker"], sinais) if s else None
                at["comparacao"] = svg_barras_h([(e["nome"], float(e["retorno"])) for e in at["estrategias"]],
                                                titulo=f"Retorno por estratégia — {at['ticker']}", ml=150)
                at["n_pregoes"] = len(s)
                at["serie_inicio"] = data_br(s[0]["data"]) if s else ""
                at["serie_fim"] = data_br(s[-1]["data"]) if s else ""
                ops = {}
                for nome, lista in at.get("operacoes", {}).items():
                    linhas = []
                    for c, pc, v, pv in lista:
                        aberta = str(v).endswith("*")
                        luc = float(pv) - float(pc)
                        linhas.append({"compra": c, "pc": float(pc), "venda": str(v).rstrip("*"), "pv": float(pv),
                                       "lucro": luc, "ret": luc / float(pc) * 100, "aberta": aberta})
                    ops[nome] = linhas
                at["ops"] = ops
            if a.get("leituras") and (RAIZ / a["leituras"]).exists():
                with open(RAIZ / a["leituras"], encoding="utf-8") as f:
                    a["_leituras"] = list(csv.DictReader(f))
            out.append(a)
        out.sort(key=lambda a: a["data"] or date(1900, 1, 1), reverse=True)
        return out

    # ---- links
    def link_repo(self, caminho: str) -> str:
        tipo = "tree" if (RAIZ / caminho).is_dir() else "blob"
        return f"{self.repo_url}/{tipo}/{self.repo_branch}/{caminho}"

    def publicar_arquivo(self, caminho: str) -> str:
        """Copia o arquivo para _site/arquivos/<caminho> e devolve o caminho relativo à raiz do site."""
        orig = RAIZ / caminho
        dest = self.destino / "arquivos" / caminho
        if caminho not in self.arquivos_publicados:
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(orig, dest)
            self.arquivos_publicados.add(caminho)
        return f"arquivos/{caminho}"

    # ---- escrita
    def escrever(self, rota: str, modelo: str, titulo: str, secao: str = "", descricao: str = "",
                 rel_forcado: str | None = None, **ctx):
        """rota: '' (início) ou 'fundamentalista/VALE3/'."""
        prof = rota.count("/")
        rel = rel_forcado if rel_forcado is not None else "../" * prof
        doc_by_path = {d["caminho"]: d for d in self.documentos}

        def arq(caminho):
            d = doc_by_path.get(caminho)
            if d is not None and not d.get("publicar", True):
                return None
            if not (RAIZ / caminho).exists():
                return None
            return rel + self.publicar_arquivo(caminho)

        tpl = self.env.get_template(modelo)
        out = tpl.render(cfg=self.cfg, rel=rel, rota=rota, titulo=titulo, secao=secao, descricao=descricao,
                         site=self, arq=arq, gh=self.link_repo, gh_rotulo=("Ver no GitHub" if self.repo_publico else "Ver no GitHub (acesso restrito)"),
                         areas_nomes=AREAS_NOMES, hoje=date.today(), **ctx)
        # só materiais/ e boletins/ viram cópia no site; arquivos de trabalho (carteira/, empresas/...) apontam para o GitHub
        def repo(alvo):
            caminho, _, ancora = alvo.partition("#")
            d = doc_by_path.get(caminho)
            if d is not None and d["ext"] == ".md" and d.get("publicar", True):
                # outro .md da biblioteca: abre a página do documento, não o arquivo cru
                return f"{rel}biblioteca/{d['id']}/" + (f"#{ancora}" if ancora else "")
            return ((arq(caminho) if caminho.startswith(("materiais/", "boletins/")) else None)
                    or self.link_repo(caminho)) + (f"#{ancora}" if ancora else "")
        out = re.sub(r'"@REPO@([^"]+)"', lambda m: '"' + repo(m.group(1)) + '"', out)
        dest = self.destino / rota / "index.html" if rota else self.destino / "index.html"
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(out, encoding="utf-8")
        self.paginas.append(rota)

    def indexar(self, titulo, url, area, tipo, texto="", ano=None):
        t = re.sub(r"<[^>]+>", " ", str(texto))
        t = re.sub(r"\s+", " ", t).strip()
        self.indice.append({"t": titulo, "u": url, "a": AREAS_NOMES.get(area, area), "k": tipo,
                            "y": ano or "", "x": t[:400], "n": sem_acento(f"{titulo} {tipo} {area} {t}")[:2000]})

    # ---- construção
    def construir(self):
        if self.destino.exists():
            shutil.rmtree(self.destino)
        self.destino.mkdir(parents=True)
        shutil.copytree(PORT / "estatico", self.destino / "estatico")
        (self.destino / ".nojekyll").write_text("")

        self.pag_empresas()
        self.pag_base()
        self.pag_setores()
        self.pag_tecnica()
        self.pag_educacao()
        self.pag_atividades()
        self.pag_metodologia()
        self.pag_biblioteca()
        self.pag_sobre()
        self.pag_inicio()
        # a 404 é servida em qualquer endereço: usa caminhos absolutos a partir de url_base
        from urllib.parse import urlparse
        base = urlparse(self.cfg.get("url_base", "/")).path or "/"
        self.escrever("404/", "404.html", "Página não encontrada", rel_forcado=base)
        shutil.move(self.destino / "404" / "index.html", self.destino / "404.html")
        shutil.rmtree(self.destino / "404")
        self.paginas.remove("404/")
        (self.destino / "busca.json").write_text(json.dumps(self.indice, ensure_ascii=False), encoding="utf-8")
        print(f"Site gerado em {self.destino.relative_to(RAIZ)}/: {len(self.paginas)} páginas, "
              f"{len(self.arquivos_publicados)} arquivos, {len(self.indice)} itens na busca.")

    # páginas -------------------------------------------------------------
    def subsetores(self):
        ordem = []
        for e in self.empresas.values():
            if e["subsetor"] not in ordem:
                ordem.append(e["subsetor"])
        return [(s, [e for e in self.empresas.values() if e["subsetor"] == s]) for s in ordem]

    def pag_empresas(self):
        for t, e in self.empresas.items():
            for b in e["boletins"]:
                b["_grafico"] = svg_barras_linha(b.get("grafico"))
                b["_analistas"] = b.get("analistas") or []
            self.escrever(f"fundamentalista/{t}/", "empresa.html", f"{e['nome']} ({t})", "fundamentalista",
                          f"Análise fundamentalista de {e['nome']} ({t}): boletins executivos, dados financeiros, múltiplos e fontes.",
                          e=e)
            texto = " ".join(" ".join(b.get("texto", {}).get("esquerda", []) + b.get("texto", {}).get("direita", []))
                             + " " + str(b.get("indicacao", "")) for b in e["boletins"])
            self.indexar(f"{e['nome']} ({t})", f"fundamentalista/{t}/", "fundamentalista", "Empresa",
                         f"{e['subsetor']} {e['segmento']} {texto}", e["boletins"][0]["_data"].year if e["boletins"] and e["boletins"][0]["_data"] else None)
        n_bol = len(self.boletins)
        self.escrever("fundamentalista/", "fundamentalista.html", "Análise Fundamentalista", "fundamentalista",
                      "Boletins executivos trimestrais das 20 empresas do Setor Básico da B3.",
                      grupos=self.subsetores(), n_bol=n_bol)
        self.indexar("Análise Fundamentalista", "fundamentalista/", "fundamentalista", "Seção",
                     "boletins executivos empresas setor básico")

    def pag_base(self):
        """Base fundamentalista (dados abertos da CVM): ferramentas/fundamentos/site_base.py."""
        from fundamentos import site_base
        from fundamentos.calcular import INDICADORES
        self.n_indicadores = len(INDICADORES)
        site_base.construir(self)

    def pag_setores(self):
        for sid, s in self.setores.items():
            ret = []
            if s.get("retornos") and (RAIZ / s["retornos"]).exists():
                with open(RAIZ / s["retornos"], encoding="utf-8") as f:
                    for r in csv.DictReader(f):
                        t = r.get("Ativo")
                        if t in self.carteira:
                            ret.append({"ticker": t, "semana": br_float(r["Retorno Semana"]),
                                        "mes": br_float(r["Retorno Mês"]), "ano": br_float(r["Retorno 2026"]),
                                        "preco": br_float(r["Preço Sexta 26/11/2026"]) if "Preço Sexta 26/11/2026" in r else None})
            graf_ano = svg_barras_h(sorted([(r["ticker"], r["ano"]) for r in ret if r["ano"] is not None], key=lambda x: -x[1]),
                                    titulo="Retorno em 2026 por ação") if ret else None
            graf_sem = svg_barras_h(sorted([(r["ticker"], r["semana"]) for r in ret if r["semana"] is not None], key=lambda x: -x[1]),
                                    titulo="Retorno na semana por ação") if ret else None
            sub_med = []
            for nome, emps in self.subsetores():
                vals = [r["ano"] for r in ret if r["ticker"] in {e["ticker"] for e in emps} and r["ano"] is not None]
                if vals:
                    sub_med.append((nome, sum(vals) / len(vals)))
            graf_sub = svg_barras_h(sorted(sub_med, key=lambda x: -x[1]), titulo="Retorno médio em 2026 por subsetor", ml=210) if sub_med else None
            media = sum(r["ano"] for r in ret if r["ano"] is not None) / max(len([r for r in ret if r["ano"] is not None]), 1) if ret else None
            resumo_md = ""
            if s.get("resumo_trimestre") and (RAIZ / s["resumo_trimestre"]).exists():
                t = (RAIZ / s["resumo_trimestre"]).read_text(encoding="utf-8")
                m = re.search(r"## Leitura do trimestre\n(.+?)(?=\n## |\n<!--)", t, re.S)
                resumo_md = m.group(1).strip() if m else ""
            feitos = sum(1 for r in s.get("roteiro", []) if r["status"] == "feito")
            semanais = [d for d in self.documentos if d.get("tipo") == "Boletim setorial semanal"]
            self.escrever(f"setorial/{sid}/", "setor.html", s["nome"], "setorial", s.get("subtitulo", ""),
                          s=s, ret=ret, graf_ano=graf_ano, graf_sem=graf_sem, graf_sub=graf_sub, media=media,
                          resumo_md=resumo_md, feitos=feitos, grupos=self.subsetores(), semanais=semanais)
            self.indexar(s["nome"], f"setorial/{sid}/", "setorial", "Estudo setorial",
                         f"{s.get('subtitulo', '')} {s.get('apresentacao', '')} {resumo_md}")
        self.escrever("setorial/", "setorial.html", "Estudos Setoriais", "setorial",
                      "Estudos setoriais da Sala de Ações, do macro à empresa.", setores=self.setores)

    def pag_tecnica(self):
        for a in self.tecnicas:
            self.escrever(f"analise-tecnica/{a['id']}/", "tecnica.html", a["titulo"], "analise-tecnica",
                          a.get("subtitulo", ""), a=a)
            txt = " ".join(" ".join(at.get("observacoes", []) + at.get("hipoteses", []) + at.get("conclusoes", []))
                           + f" {at['ticker']} {at['nome']}" for at in a.get("ativos", []))
            self.indexar(a["titulo"], f"analise-tecnica/{a['id']}/", "analise-tecnica", "Análise técnica", txt,
                         a["data"].year if a["data"] else None)
        ativs = [x for x in self.atividades if x.get("area") == "analise-tecnica"]
        roteiro = ler_yaml(CONTEUDO / "mentoria-analise-tecnica.yaml") if (CONTEUDO / "mentoria-analise-tecnica.yaml").exists() else {}
        for e in roteiro.get("etapas", []):
            e["data"] = para_data(e.get("data"))
        self.escrever("analise-tecnica/", "tecnica_indice.html", "Análise Técnica", "analise-tecnica",
                      "Análises gráficas de ativos: indicadores, sinais, hipóteses e resultados.",
                      tecnicas=self.tecnicas, ativs=ativs, roteiro=roteiro)

    def pag_educacao(self):
        e = self.educ
        e["_docs"] = [self.doc(c) for c in e.get("documentos", []) if self.doc(c)]
        e["_graficos"] = montar_graficos(e.get("graficos"))
        e["data"] = para_data(e.get("data"))
        ativs = [x for x in self.atividades if x.get("area") == "educacao-financeira"]
        self.escrever("educacao-financeira/", "educacao.html", e["titulo"], "educacao-financeira", e.get("subtitulo", ""),
                      e=e, ativs=ativs)
        self.indexar(e["titulo"], "educacao-financeira/", "educacao-financeira", "Projeto",
                     f"{e.get('subtitulo', '')} CORECON questionário educação financeira glossário "
                     + " ".join(str(b.get("texto", "")) for b in e.get("blocos", [])),
                     e["data"].year if e["data"] else None)

    def pag_atividades(self):
        for a in self.atividades:
            self.escrever(f"atividades/{a['id']}/", "atividade.html", a["titulo"], a.get("area", "atividades"),
                          a.get("resumo", ""), a=a)
            self.indexar(a["titulo"], f"atividades/{a['id']}/", a.get("area", "atividades"), a.get("tipo", "Atividade"),
                         f"{a.get('resumo', '')} " + " ".join(s.get("texto", "") for s in a.get("secoes", [])),
                         a["data"].year if a["data"] else None)
        cards = self.cartoes_atividades()
        self.escrever("atividades/", "atividades.html", "Atividades", "atividades",
                      "Todas as atividades e projetos, com filtros por área, tipo e ano.", cards=cards,
                      linha=self.linha_do_tempo())

    def cartoes_atividades(self) -> list[dict]:
        """Atividades cadastradas + análises técnicas + educação financeira, num formato comum."""
        cards = []
        for a in self.atividades:
            cards.append({"titulo": a["titulo"], "url": f"atividades/{a['id']}/", "area": a.get("area", "atividades"),
                          "tipo": a.get("tipo", ""), "data": a["data"], "resumo": a.get("resumo", ""),
                          "modalidade": a.get("participacao", {}).get("modalidade", ""), "status": a.get("status", ""),
                          "destaque": a.get("destaque")})
        for a in self.tecnicas:
            cards.append({"titulo": a["titulo"], "url": f"analise-tecnica/{a['id']}/", "area": "analise-tecnica",
                          "tipo": "Análise técnica", "data": a["data"], "resumo": a.get("subtitulo", ""),
                          "modalidade": a.get("participacao", {}).get("modalidade", ""), "status": a.get("status", ""),
                          "destaque": a.get("destaque")})
        e = self.educ
        cards.append({"titulo": e["titulo"], "url": "educacao-financeira/", "area": "educacao-financeira",
                      "tipo": e.get("tipo", "Projeto de extensão"), "data": para_data(e.get("data")), "resumo": e.get("resumo") or e.get("subtitulo", ""),
                      "modalidade": e.get("participacao", {}).get("modalidade", ""), "status": e.get("status", ""),
                      "destaque": bool(e.get("destaque"))})
        cards.sort(key=lambda c: c["data"] or date(1900, 1, 1), reverse=True)
        return cards

    def linha_do_tempo(self) -> list[dict]:
        itens = []
        for i in self.cfg.get("linha_do_tempo", []):
            d = para_data(i.get("data"))
            itens.append({**i, "data": d, "rotulo": i.get("rotulo") or data_br(d)})
        itens.sort(key=lambda i: i["data"] or date(1900, 1, 1))
        return itens

    def pag_metodologia(self):
        docs = []
        for p in sorted((RAIZ / "docs").glob("*.md")):
            t = p.read_text(encoding="utf-8")
            m = re.search(r"^# (.+)$", t, re.M)
            tit = m.group(1) if m else p.stem
            corpo = re.sub(r"^# .+\n", "", t, count=1, flags=re.M)
            docs.append({"id": p.stem, "titulo": tit, "caminho": p.relative_to(RAIZ).as_posix()})
            self.escrever(f"metodologia/{p.stem}/", "metodologia_doc.html", tit, "metodologia", "",
                          corpo=markdown(corpo, base_repo="docs"), caminho=p.relative_to(RAIZ).as_posix())
            self.indexar(tit, f"metodologia/{p.stem}/", "metodologia", "Metodologia", corpo)
        estudos = [d for d in self.documentos if d.get("area") == "metodologia"]
        self.escrever("metodologia/", "metodologia.html", "Metodologia", "metodologia",
                      "Padrões editoriais, guias de indicadores, rotina e ferramentas.", docs=docs, estudos=estudos)

    def pag_biblioteca(self):
        for d in self.documentos:
            corpo = None
            if d["ext"] == ".md":
                t = (RAIZ / d["caminho"]).read_text(encoding="utf-8")
                corpo = markdown(re.sub(r"^# .+\n", "", t, count=1, flags=re.M), base_repo=str(Path(d["caminho"]).parent))
            usado_em = [a for a in self.atividades if d["caminho"] in a.get("documentos", [])]
            if d.get("ticker"):
                usado_em_emp = self.empresas.get(d["ticker"])
            else:
                usado_em_emp = None
            self.escrever(f"biblioteca/{d['id']}/", "documento.html", d["titulo"], "biblioteca", d.get("descricao", ""),
                          d=d, corpo=corpo, usado_em=usado_em, emp=usado_em_emp)
            self.indexar(d["titulo"], f"biblioteca/{d['id']}/", d.get("area", ""), d.get("tipo", "Documento"),
                         f"{d.get('descricao', '')} {d.get('autoria', '')} {d.get('projeto', '')}", d.get("ano"))
        tipos = sorted({d["tipo"] for d in self.documentos})
        anos = sorted({d["ano"] for d in self.documentos if d["ano"]}, reverse=True)
        projetos = sorted({d.get("projeto", "") for d in self.documentos if d.get("projeto")})
        formatos = sorted({d["formato"] for d in self.documentos})
        areas = sorted({d.get("area") for d in self.documentos}, key=lambda a: list(AREAS_NOMES).index(a) if a in AREAS_NOMES else 99)
        grupos = []
        for a in areas:
            da = [d for d in self.documentos if d.get("area") == a]
            por_proj = {}
            for d in da:
                por_proj.setdefault(d.get("projeto") or "Outros", []).append(d)
            projs = sorted(por_proj.items(), key=lambda kv: max((d.get("data") or date(1900, 1, 1)) for d in kv[1]), reverse=True)
            grupos.append({"area": a, "nome": AREAS_NOMES.get(a, a), "n": len(da), "projetos": projs})
        self.escrever("biblioteca/", "biblioteca.html", "Biblioteca", "biblioteca",
                      "Todos os documentos do portfólio, com filtros e busca.", docs=self.documentos, grupos=grupos,
                      tipos=tipos, anos=anos, projetos=projetos, formatos=formatos, areas=areas)

    def pag_sobre(self):
        self.escrever("sobre/", "sobre.html", "Sobre", "sobre", "A Sala de Ações UFPB e a trajetória deste portfólio.",
                      linha=self.linha_do_tempo())

    def numeros(self) -> list[tuple[str, str, str]]:
        n_bol = len(self.boletins)
        n_emp = len({b["ticker"] for b in self.boletins})
        n_sub = len({e["subsetor"] for e in self.empresas.values()})
        n_sem = len([d for d in self.documentos if d.get("tipo") == "Boletim setorial semanal"])
        n_apr = len([d for d in self.documentos if d.get("tipo") == "Apresentação"])
        n_tec = sum(len(a.get("ativos", [])) for a in self.tecnicas)
        return [(str(n_bol), "boletins executivos", "fundamentalista/"),
                (str(n_emp), "empresas analisadas", "fundamentalista/"),
                (str(n_sub), "subsetores do Setor Básico", "setorial/basico/"),
                (str(n_sem), "boletins setoriais semanais", "atividades/boletins-setoriais-semanais/"),
                (str(n_tec), "ativos em análise técnica", "analise-tecnica/"),
                (str(n_apr), "apresentação no repositório" if n_apr == 1 else "apresentações no repositório", "biblioteca/")]

    def pag_inicio(self):
        destaques = [c for c in self.cartoes_atividades() if c.get("destaque")]
        destaques.insert(1 if destaques else 0, {"titulo": "Setor Básico — estudo setorial", "url": "setorial/basico/",
                                                 "area": "setorial", "tipo": "Estudo setorial", "data": None,
                                                 "resumo": self.setores.get("basico", {}).get("subtitulo", ""),
                                                 "modalidade": "individual", "status": "em andamento"})
        cards = self.cartoes_atividades()
        stats = {a["id"]: {"docs": len([d for d in self.documentos if d.get("area") == a["id"]]),
                           "ativ": len([c for c in cards if c["area"] == a["id"]])} for a in self.cfg["areas"]}
        self.escrever("", "inicio.html", self.cfg["titulo"], "inicio", self.cfg["perfil"]["apresentacao"],
                      numeros=self.numeros(), destaques=destaques[:3], linha=self.linha_do_tempo()[-6:],
                      stats=stats, assinatura=self.assinatura(),
                      fita=[{"t": tk, "v": e.get("var_entrada")} for tk, e in self.empresas.items() if e.get("var_entrada") is not None])

    def assinatura(self) -> dict | None:
        """Linha de preço real (ALOS3, atividade de MACD) desenhada na capa, com a fonte."""
        p = RAIZ / "materiais/analise-tecnica/macd-alos3-tims3/serie.csv"
        if not p.exists():
            return None
        with p.open(encoding="utf-8") as f:
            pts = [(r["data"], float(r["fechamento"])) for r in csv.DictReader(f) if r["ticker"] == "ALOS3"]
        if len(pts) < 10:
            return None
        lo, hi = min(v for _, v in pts), max(v for _, v in pts)
        W, H = 1200, 220
        xy = [(i * W / (len(pts) - 1), H - 12 - (v - lo) / (hi - lo) * (H - 40)) for i, (_, v) in enumerate(pts)]
        linha = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in xy)
        imax = max(range(len(pts)), key=lambda i: pts[i][1])
        return {"d": linha, "area": linha + f" L{W},{H} L0,{H} Z", "w": W, "h": H,
                "topo": {"x": xy[imax][0], "y": xy[imax][1], "v": f"{pts[imax][1]:.2f}".replace(".", ","), "data": data_br(para_data(pts[imax][0]))},
                "ini": data_br(para_data(pts[0][0])), "fim": data_br(para_data(pts[-1][0]))}


# --------------------------------------------------------------------------- verificação

def checar(destino: Path) -> int:
    """Verifica links internos (href/src) de todas as páginas geradas."""
    erros = 0
    for pag in destino.rglob("*.html"):
        if pag.name == "404.html" or pag.relative_to(destino).parts[0] == "arquivos":
            continue  # 404 usa base absoluta; arquivos/ são originais copiados do repositório
        t = pag.read_text(encoding="utf-8")
        for alvo in re.findall(r'(?:href|src|data)="([^"]+)"', t):
            if re.match(r"^(https?:|mailto:|#|data:|javascript:)", alvo):
                continue
            a = alvo.split("#")[0].split("?")[0]
            if not a:
                continue
            p = (pag.parent / a).resolve()
            if a.endswith("/"):
                p = p / "index.html"
            if not p.exists():
                print(f"  link quebrado em {pag.relative_to(destino)}: {alvo}")
                erros += 1
        if 'lang="pt-BR"' not in t:
            print(f"  sem lang em {pag.relative_to(destino)}")
            erros += 1
        for img in re.findall(r"<img(?![^>]*alt=)[^>]*>", t):
            print(f"  imagem sem alt em {pag.relative_to(destino)}: {img[:60]}")
            erros += 1
    erros += checar_enderecos(destino)
    print("Checagem: " + ("nenhum problema encontrado." if not erros else f"{erros} problema(s)."))
    return erros


ENDERECOS = RAIZ / "portfolio" / "urls.txt"
ARQUIVOS = RAIZ / "portfolio" / "arquivos.txt"


def checar_enderecos(destino: Path) -> int:
    """Garante que nenhum endereço já publicado deixe de existir (links externos e o Hub apontam para eles).

    portfolio/urls.txt guarda todos os endereços de página já publicados. Página nova entra na lista
    sozinha; página que sumiu é erro (renomeie com cuidado ou crie um redirecionamento).
    """
    atuais = set()
    for pag in destino.rglob("*.html"):
        rel = pag.relative_to(destino)
        if rel.parts[0] == "arquivos":
            continue
        atuais.add(rel.parent.as_posix() + "/" if pag.name == "index.html" else rel.as_posix())
    atuais = {"" if u == "./" else u for u in atuais}
    antigos = set()
    if ENDERECOS.exists():
        antigos = {l.strip() for l in ENDERECOS.read_text(encoding="utf-8").splitlines()
                   if l.strip() and not l.startswith("#")}
        antigos.discard("(raiz)")
    sumiram = sorted(antigos - atuais - {""})
    for u in sumiram:
        print(f"  endereço publicado que deixou de existir: {u}")
    linhas = ["# Endereços de página já publicados (relativos a https://laurentinoanabia.github.io/Sala_de_acoes/).",
              "# Atualizado por ferramentas/site.py. Remover um endereço daqui só com redirecionamento no lugar.",
              "(raiz)"] + sorted((antigos | atuais) - {""})
    ENDERECOS.write_text("\n".join(linhas) + "\n", encoding="utf-8")
    # Arquivos copiados para arquivos/ nesta geração (o Hub confere os links de documentos contra esta lista).
    # Sem histórico: um arquivo pode sair do site de propósito (por exemplo, publicar: false).
    copiados = sorted(a.relative_to(destino).as_posix() for a in (destino / "arquivos").rglob("*") if a.is_file())
    ARQUIVOS.write_text("# Arquivos publicados em arquivos/ na última geração (gerado por ferramentas/site.py).\n"
                        + "\n".join(copiados) + "\n", encoding="utf-8")
    return len(sumiram)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--destino", default=str(SAIDA))
    ap.add_argument("--checar", action="store_true", help="verifica links e falha se houver problema")
    ap.add_argument("--servir", action="store_true", help="abre um servidor local em http://localhost:8000")
    args = ap.parse_args()
    destino = Path(args.destino).resolve()
    Site(destino).construir()
    if args.checar and checar(destino):
        sys.exit(1)
    if args.servir:
        import functools
        import http.server
        h = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(destino))
        print("Servindo em http://localhost:8000 (Ctrl+C para sair)")
        http.server.ThreadingHTTPServer(("", 8000), h).serve_forever()


if __name__ == "__main__":
    main()
