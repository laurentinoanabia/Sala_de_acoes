#!/usr/bin/env python3
"""Gera o Boletim Executivo (Boletim de Orientação Acadêmico) de uma empresa.

Uma página A4, no formato dos modelos trimestral e anual da Sala de Ações
(materiais/modelos/). O conteúdo fica num arquivo YAML em
boletins/executivo/dados/; este script valida, revisa e monta o HTML (e o PDF).

Uso:
    python ferramentas/boletim_executivo.py novo KLBN11 3T26          # cria o YAML a partir do modelo
    python ferramentas/boletim_executivo.py gerar boletins/executivo/dados/SBSP3_2T26.yaml
    python ferramentas/boletim_executivo.py gerar ... --pdf           # também exporta PDF
    python ferramentas/boletim_executivo.py revisar ...               # só o checklist

Sem Playwright instalado, abra o HTML no navegador e use Imprimir > Salvar
como PDF (A4, margens "nenhuma", com gráficos de fundo).
"""

from __future__ import annotations

import argparse
import base64
import csv
import html
import mimetypes
import re
import shutil
import subprocess
import sys
from pathlib import Path

import yaml
from jinja2 import Environment, FileSystemLoader
from markupsafe import Markup

RAIZ = Path(__file__).resolve().parent.parent
DIR_DADOS = RAIZ / "boletins" / "executivo" / "dados"
DIR_SAIDA = RAIZ / "boletins" / "executivo" / "saida"   # HTML intermediário


def dir_pdf(stem: str) -> Path:
    """PDF final: boletins/<PERÍODO>/<TICKER>_<PERÍODO>.pdf (ex.: boletins/3T26/VALE3_3T26.pdf)."""
    return RAIZ / "boletins" / stem.split("_")[-1]
MODELO_YAML = DIR_DADOS / "_modelo.yaml"
CARTEIRA = RAIZ / "carteira" / "basico.csv"

AVISO = "sem recomendação de investimento"
OBRIGATORIOS = [
    "empresa", "ticker", "setor", "subtitulo", "cotacao", "data_publicacao",
    "visao_geral", "texto", "indicacao", "analistas", "coordenador",
]


# --------------------------------------------------------------------------- utilidades

def md(texto) -> Markup:
    """Markdown mínimo: **negrito** e *itálico*. Escapa o resto."""
    s = html.escape(str(texto or ""))
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<!\*)\*(?!\*)(.+?)(?<!\*)\*(?!\*)", r"<em>\1</em>", s)
    return Markup(s)


def num_br(v: float, casas: int = 1) -> str:
    s = f"{v:,.{casas}f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return s


def imagem_data_uri(caminho: str | None, base: Path) -> str | None:
    if not caminho:
        return None
    p = (base / caminho).resolve() if not Path(caminho).is_absolute() else Path(caminho)
    if not p.exists():
        print(f"  aviso: logo não encontrado: {caminho}", file=sys.stderr)
        return None
    mime = mimetypes.guess_type(p.name)[0] or "image/png"
    return f"data:{mime};base64,{base64.b64encode(p.read_bytes()).decode()}"


# --------------------------------------------------------------------------- gráfico

def grafico_svg(g: dict) -> Markup | None:
    """Barras (eixo esquerdo) + linha opcional (eixo direito), em SVG puro.

    grafico:
      titulo: ...
      categorias: [Dez/25, Mar/26, Jun/26]
      barras: {nome: "Dívida líquida (R$ bi)", valores: [27.8, 32.5, 34.2], prefixo: "R$ ", sufixo: " bi", casas: 1}
      linha:  {nome: "DL / EBITDA aj. (x)", valores: [2.2, 2.4, 2.5], sufixo: "x", casas: 1}   # opcional
    """
    if not g or not g.get("categorias") or not g.get("barras"):
        return None
    cats = g["categorias"]
    bar = g["barras"]
    lin = g.get("linha")
    W, H = 360, 135
    ml, mr, mt, mb = 34, 34 if lin else 10, 10, 26
    pw, ph = W - ml - mr, H - mt - mb
    n = len(cats)
    vb = [float(v) for v in bar["valores"]]
    vmax = max(vb) * 1.15 if max(vb) > 0 else 1
    vmin = min(0, min(vb))
    esc = lambda v: mt + ph - (v - vmin) / (vmax - vmin) * ph
    slot = pw / n
    bw = slot * 0.55
    azul, azul2, preto = "#1f4e9c", "#8fb0dd", "#1a1a1a"
    p = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" font-family="Liberation Sans, Arial, sans-serif" font-size="7">']
    # grade e eixo esquerdo
    for i in range(5):
        v = vmin + (vmax - vmin) * i / 4
        y = esc(v)
        p.append(f'<line x1="{ml}" x2="{W-mr}" y1="{y:.1f}" y2="{y:.1f}" stroke="#e3e8ef"/>')
        p.append(f'<text x="{ml-3}" y="{y+2:.1f}" text-anchor="end" fill="#444">{num_br(v, 0 if vmax > 20 else 1)}</text>')
    p.append(f'<text transform="translate(9,{mt+ph/2}) rotate(-90)" text-anchor="middle" fill="#333">{html.escape(bar.get("nome",""))}</text>')
    c_bar, casas_b = bar.get("casas", 1), bar.get("casas", 1)
    for i, v in enumerate(vb):
        x = ml + slot * i + (slot - bw) / 2
        y = esc(max(v, 0))
        h = abs(esc(v) - esc(0))
        cor = azul if i == n - 1 else azul2
        p.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{bw:.1f}" height="{h:.1f}" fill="{cor}"/>')
        rot = f'{bar.get("prefixo","")}{num_br(v, casas_b)}{bar.get("sufixo","")}'
        dentro = h > 14
        if v < 0:  # barra negativa: rótulo perto da base da barra (ou abaixo dela, se for curta)
            y_rot = (esc(v) - 4) if dentro else (esc(v) + 9)
        else:
            y_rot = (esc(0) - 4) if dentro else (y - 3)
        p.append(f'<text x="{x+bw/2:.1f}" y="{y_rot:.1f}" text-anchor="middle" '
                 f'fill="{"#fff" if dentro else "#222"}">{html.escape(rot)}</text>')
        p.append(f'<text x="{ml+slot*i+slot/2:.1f}" y="{H-mb+11}" text-anchor="middle" fill="#222">{html.escape(str(cats[i]))}</text>')
    if lin:
        vl = [float(v) for v in lin["valores"]]
        lmin, lmax = min(vl), max(vl)
        folga = (lmax - lmin) * 0.6 or max(abs(lmax) * 0.2, 0.5)
        lmin, lmax = lmin - folga, lmax + folga
        escl = lambda v: mt + ph - (v - lmin) / (lmax - lmin) * ph
        for i in range(5):
            v = lmin + (lmax - lmin) * i / 4
            p.append(f'<text x="{W-mr+3}" y="{escl(v)+2:.1f}" fill="#444">{num_br(v, 1)}</text>')
        p.append(f'<text transform="translate({W-6},{mt+ph/2}) rotate(90)" text-anchor="middle" fill="#333">{html.escape(lin.get("nome",""))}</text>')
        pts = [(ml + slot * i + slot / 2, escl(v)) for i, v in enumerate(vl)]
        p.append('<polyline fill="none" stroke="%s" stroke-width="1.6" points="%s"/>' % (preto, " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)))
        casas_l = lin.get("casas", 1)
        for (x, y), v in zip(pts, vl):
            p.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.6" fill="{preto}"/>')
            p.append(f'<text x="{x:.1f}" y="{y-5:.1f}" text-anchor="middle" font-weight="bold" fill="{preto}">{num_br(v, casas_l)}{html.escape(lin.get("sufixo",""))}</text>')
    p.append(f'<line x1="{ml}" x2="{W-mr}" y1="{esc(0):.1f}" y2="{esc(0):.1f}" stroke="#888"/>')
    p.append("</svg>")
    return Markup("".join(p))


# --------------------------------------------------------------------------- revisão

def revisar(b: dict) -> tuple[list[str], list[str]]:
    """Checklist editorial. Retorna (erros, avisos)."""
    erros, avisos = [], []
    for k in OBRIGATORIOS:
        if not b.get(k):
            erros.append(f"campo obrigatório vazio: {k}")
    ind = str(b.get("indicacao", ""))
    if AVISO not in ind.lower():
        erros.append('a Indicação deve terminar com "Exercício acadêmico, sem recomendação de investimento."')
    for termo in ("compre", "venda a ação", "recomendamos", "preço-alvo nosso", "comprar a ação"):
        if termo in ind.lower():
            avisos.append(f'Indicação usa linguagem de recomendação ("{termo}"); o boletim é acadêmico')
    texto = " ".join(b.get("texto", {}).get("esquerda", []) + b.get("texto", {}).get("direita", []))
    palavras = len(texto.split())
    if palavras > 900:
        avisos.append(f"texto com {palavras} palavras; os modelos têm ~700–800 e cabem numa página")
    if palavras and palavras < 350:
        avisos.append(f"texto com só {palavras} palavras; os modelos têm ~700–800")
    if "orientação" not in texto.lower() and "guidance" not in texto.lower():
        avisos.append("não há parágrafo de Orientação/guidance (o modelo sempre traz)")
    for nome in ("dados_financeiros", "dados_acao"):
        t = b.get(nome)
        if not t:
            avisos.append(f"tabela {nome} ausente")
            continue
        nc = len(t.get("colunas", [])) + 1
        for i, l in enumerate(t.get("linhas", [])):
            if len(l) != nc:
                erros.append(f"{nome}, linha {i+1} ({l[0] if l else '?'}): {len(l)} células, esperado {nc}")
        if not t.get("nota"):
            avisos.append(f"{nome} sem nota de fontes (o modelo sempre cita ITR/release/relatórios)")
        for l in t.get("linhas", []):
            for v in l[1:]:
                if re.search(r"\d\.\d", str(v)) and not re.search(r"\d\.\d{3}", str(v)):
                    avisos.append(f'{nome}: "{v}" usa ponto decimal; use vírgula (padrão BR)')
    if b.get("grafico") and not b["grafico"].get("nota"):
        avisos.append("gráfico sem nota de fonte")
    if re.search(r"\d\.\d{1,2}(?!\d)", texto):
        avisos.append("texto parece ter número com ponto decimal (use vírgula: 3,5 e não 3.5)")
    if "TODO" in yaml.safe_dump(b, allow_unicode=True):
        erros.append("ainda há marcações TODO no arquivo")
    if b.get("revisao"):
        ficha = RAIZ / "empresas" / str(b.get("ticker", "")) / "README.md"
        periodo = str(b.get("subtitulo", "")).split("—")[-1].strip()
        if not ficha.exists() or f"## Fontes do boletim {periodo}" not in ficha.read_text(encoding="utf-8"):
            avisos.append(f'boletim em revisão: liste os pontos em aberto em "## Fontes do boletim {periodo}" '
                          f"da ficha empresas/{b.get('ticker')}/README.md")
    return erros, avisos


# --------------------------------------------------------------------------- geração

def carregar(caminho: Path) -> dict:
    with open(caminho, encoding="utf-8") as f:
        return yaml.safe_load(f)


def renderizar(b: dict, base: Path) -> str:
    env = Environment(loader=FileSystemLoader(RAIZ / "ferramentas" / "templates"), autoescape=True)
    env.filters["md"] = md
    b = dict(b)
    b["logo_empresa"] = imagem_data_uri(b.get("logo_empresa"), base)
    b["logo_sala"] = imagem_data_uri(b.get("logo_sala"), base)
    return env.get_template("boletim_executivo.html").render(b=b, grafico_svg=grafico_svg(b.get("grafico")))


JS_PDF = r"""
const { chromium } = require('playwright');
(async () => {
  const [html, pdf] = process.argv.slice(2);
  let browser;
  try { browser = await chromium.launch(); }
  catch (e) { browser = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium' }); }
  const page = await browser.newPage();
  await page.goto('file://' + html);
  const excesso = await page.evaluate(() => {
    const r = {};
    for (const id of ['col-esq', 'col-dir']) {
      const el = document.getElementById(id);
      r[id] = el.scrollHeight - el.clientHeight;
    }
    return r;
  });
  await page.pdf({ path: pdf, format: 'A4', printBackground: true, margin: {top:0,bottom:0,left:0,right:0} });
  await browser.close();
  console.log(JSON.stringify(excesso));
})();
"""


def exportar_pdf(html_path: Path, pdf_path: Path) -> bool:
    """Exporta com Playwright (Python ou Node). Avisa se alguma coluna estourou a página."""
    excesso = None
    try:
        from playwright.sync_api import sync_playwright  # type: ignore

        with sync_playwright() as pw:
            br = pw.chromium.launch()
            pg = br.new_page()
            pg.goto(html_path.as_uri())
            excesso = pg.evaluate("""() => Object.fromEntries(['col-esq','col-dir'].map(id => {
                const el = document.getElementById(id); return [id, el.scrollHeight - el.clientHeight]; }))""")
            pg.pdf(path=str(pdf_path), format="A4", print_background=True,
                   margin={"top": "0", "bottom": "0", "left": "0", "right": "0"})
            br.close()
    except ImportError:
        if not shutil.which("node"):
            return False
        js = DIR_SAIDA / ".pdf.cjs"
        js.write_text(JS_PDF)
        r = subprocess.run(["node", str(js), str(html_path), str(pdf_path)], capture_output=True, text=True)
        js.unlink(missing_ok=True)
        if r.returncode != 0:
            print(r.stderr[-800:], file=sys.stderr)
            return False
        import json
        excesso = json.loads(r.stdout.strip().splitlines()[-1])
    nomes = {"col-esq": "coluna esquerda", "col-dir": "coluna direita"}
    for k, v in (excesso or {}).items():
        if v > 2:
            print(f"  ATENÇÃO: a {nomes[k]} passou do fim da página ({v}px cortados). "
                  f"Encurte o texto ou mova parágrafos para a outra coluna.")
    return True


def cmd_gerar(args):
    caminho = Path(args.arquivo).resolve()
    b = carregar(caminho)
    erros, avisos = revisar(b)
    for a in avisos:
        print(f"  aviso: {a}")
    for e in erros:
        print(f"  ERRO: {e}")
    if erros and not args.forcar:
        print("Corrija os erros acima (ou use --forcar para gerar um rascunho).")
        sys.exit(1)
    if erros:
        b["rascunho"] = True
    DIR_SAIDA.mkdir(parents=True, exist_ok=True)
    out = DIR_SAIDA / (caminho.stem + ".html")
    out.write_text(renderizar(b, caminho.parent), encoding="utf-8")
    print(f"HTML: {out.relative_to(RAIZ)}")
    if args.pdf:
        destino = dir_pdf(caminho.stem)
        destino.mkdir(parents=True, exist_ok=True)
        pdf = destino / (caminho.stem + ".pdf")
        if exportar_pdf(out, pdf):
            print(f"PDF:  {pdf.relative_to(RAIZ)}")
        else:
            print("PDF não gerado: instale com `pip install playwright && playwright install chromium`,"
                  " ou abra o HTML no navegador e imprima em A4 sem margens.")


def cmd_revisar(args):
    b = carregar(Path(args.arquivo))
    erros, avisos = revisar(b)
    for e in erros:
        print(f"ERRO:  {e}")
    for a in avisos:
        print(f"aviso: {a}")
    if not erros and not avisos:
        print("OK: nenhum problema encontrado.")
    sys.exit(1 if erros else 0)


def cmd_novo(args):
    ticker, periodo = args.ticker.upper(), args.periodo.upper()
    empresa = next((r for r in csv.DictReader(open(CARTEIRA, encoding="utf-8")) if r["ticker"] == ticker), None)
    if not empresa:
        sys.exit(f"{ticker} não está em carteira/basico.csv")
    destino = DIR_DADOS / f"{ticker}_{periodo}.yaml"
    if destino.exists():
        sys.exit(f"já existe: {destino.relative_to(RAIZ)}")
    anual = periodo.isdigit()
    txt = MODELO_YAML.read_text(encoding="utf-8")
    txt = (txt.replace("{{EMPRESA}}", empresa["empresa"].upper())
              .replace("{{TICKER}}", ticker)
              .replace("{{SETOR}}", f'Básico / {empresa["subsetor"]}')
              .replace("{{PERIODO}}", periodo)
              .replace("{{TIPO}}", "anual" if anual else "trimestral"))
    destino.write_text(txt, encoding="utf-8")
    print(f"Criado {destino.relative_to(RAIZ)} — preencha os campos marcados com TODO.")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    g = sub.add_parser("gerar", help="valida e gera HTML/PDF")
    g.add_argument("arquivo")
    g.add_argument("--pdf", action="store_true")
    g.add_argument("--forcar", action="store_true", help="gera mesmo com erros, marcado como RASCUNHO")
    g.set_defaults(f=cmd_gerar)
    r = sub.add_parser("revisar", help="roda só o checklist editorial")
    r.add_argument("arquivo")
    r.set_defaults(f=cmd_revisar)
    n = sub.add_parser("novo", help="cria o YAML de um boletim a partir do modelo")
    n.add_argument("ticker")
    n.add_argument("periodo", help="ex.: 3T26 (trimestral) ou 2026 (anual)")
    n.set_defaults(f=cmd_novo)
    a = ap.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
