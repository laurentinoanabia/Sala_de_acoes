#!/usr/bin/env python3
"""Relatório Anual da Sala de Ações: texto em Markdown + números da base CVM -> PDF A4.

    python ferramentas/relatorio_anual.py BRKM5 2026          # gera HTML e PDF

O texto fica em relatorios/anual/<ANO>/conteudo/<TICKER>.md. Nele, {{ ... }} busca números na base
(dados/base/<TICKER>/empresa.json) e desenha os gráficos (ferramentas/graficos_svg.py), para que nenhum
valor contábil seja digitado à mão. Funções disponíveis no texto: ver `contexto()`.
Dependências: jinja2, pyyaml, markdown e o Playwright (Node) para o PDF.
"""
from __future__ import annotations

import base64
import csv
import json
import subprocess
import sys
from pathlib import Path

import markdown
import yaml
from jinja2 import Environment, StrictUndefined
from markupsafe import Markup

sys.path.insert(0, str(Path(__file__).parent))
import formatos as f  # noqa: E402
import graficos_svg as g  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent


def precos(ticker: str, desde: str = "2025-12-30") -> list[tuple[str, float]]:
    with open(RAIZ / f"dados/mercado/precos/{ticker}.csv", encoding="utf-8") as fh:
        return [(r["data"], float(r["fechamento"])) for r in csv.DictReader(fh, delimiter=";")
                if r["data"] >= desde and r["fechamento"]]


def carteira() -> list[dict]:
    with open(RAIZ / "carteira/basico.csv", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def contexto(ticker: str, ate: str) -> dict:
    d = json.loads((RAIZ / f"dados/base/{ticker}/empresa.json").read_text(encoding="utf-8"))
    P = d["periodos"]

    def v(periodo, linha):
        """Valor em R$ milhões. periodo: 'saldo:2026-09-30', 'trimestre:3T26', 'ltm:3T26', 'anual:2025', '9M26'."""
        if periodo[1] == "M":  # acumulado: 9M26 = 1T26+2T26+3T26
            n = int(periodo[0]) // 3
            return sum(v(f"trimestre:{i}T{periodo[2:]}", linha) for i in range(1, n + 1))
        x = P[periodo].get(linha)
        return None if x is None or x["v"] is None else x["v"] / 1e3

    def ind(tipo, periodo, nome):
        for k in d["indicadores"] if isinstance(d["indicadores"], list) else []:
            if (k.get("tipo_periodo"), k.get("periodo"), k.get("indicador")) == (tipo, periodo, nome):
                return k["valor"]
        with open(RAIZ / f"dados/base/{ticker}/indicadores.csv", encoding="utf-8") as fh:
            for k in csv.DictReader(fh, delimiter=";"):
                if (k["tipo_periodo"], k["periodo"], k["indicador"]) == (tipo, periodo, nome):
                    return float(k["valor"]) if k["valor"] else None
        raise KeyError((tipo, periodo, nome))

    def retornos():
        out = []
        for r in carteira():
            p = [x for x in precos(r["ticker"]) if x[0] <= ate][-1][1]
            out.append((r["ticker"], (p / float(r["preco_entrada_31dez25"]) - 1) * 100))
        return sorted(out, key=lambda x: -x[1])

    def indice(tk, base):
        s = [x for x in precos(tk) if x[0] <= ate]
        return [(a, b / base * 100) for a, b in s]

    def saldos(linha, datas):
        return [v(f"saldo:{x}", linha) / 1e3 for x in datas]

    mi = lambda x, c=0: f.num(x, c)
    bi = lambda x, c=1: f.num(x / 1000, c)
    var = lambda a, b, c=1: f.pct(a / b - 1, c)
    return dict(v=v, saldos=saldos, ind=ind, mi=mi, bi=bi, var=var, num=f.num, pct=f.pct, vezes=f.vezes, retornos=retornos,
                indice=indice, preco=lambda tk: [x for x in precos(tk) if x[0] <= ate][-1][1],
                **{n: (lambda fn: lambda *a, **k: Markup(fn(*a, **k)))(getattr(g, n)) for n in
                   ("colunas", "empilhadas", "cascata", "linhas_tempo", "paineis", "barras_h")},
                AZUL=g.AZUL, CINZA=g.CINZA, LARANJA=g.LARANJA)


JS = r"""
const { chromium } = require('playwright');
(async () => {
  const [html, pdf, rodape] = process.argv.slice(2);
  let b; try { b = await chromium.launch(); } catch (e) { b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium' }); }
  const p = await b.newPage();
  await p.goto('file://' + html); await p.evaluate(() => document.fonts.ready);
  await p.pdf({ path: pdf, format: 'A4', printBackground: true, displayHeaderFooter: true, headerTemplate: '<span></span>',
    footerTemplate: `<div style="width:100%;font:7.5px Arial;color:#5b6675;padding:0 16mm;display:flex;justify-content:space-between"><span>${rodape}</span><span class="pageNumber"></span></div>`,
    margin: { top: '15mm', bottom: '16mm', left: '16mm', right: '16mm' } });
  await b.close();
})();
"""


def fonte(nome):
    arq = RAIZ / "portfolio/estatico/fontes" / nome
    return "data:font/woff2;base64," + base64.b64encode(arq.read_bytes()).decode()


def gerar(ticker: str, ano: str) -> Path:
    pasta = RAIZ / f"relatorios/anual/{ano}"
    bruto = (pasta / f"conteudo/{ticker}.md").read_text(encoding="utf-8")
    _, cab, corpo = bruto.split("---\n", 2)
    meta = yaml.safe_load(cab)
    env = Environment(undefined=StrictUndefined, trim_blocks=True, lstrip_blocks=True)
    ctx = contexto(ticker, str(meta["precos_ate"]))
    texto = env.from_string(corpo).render(**ctx, meta=meta)
    html_corpo = markdown.markdown(texto, extensions=["tables", "attr_list", "md_in_html"])
    modelo = env.from_string((RAIZ / "ferramentas/templates/relatorio_anual.html").read_text(encoding="utf-8"))
    html = modelo.render(meta=meta, ticker=ticker, corpo=html_corpo, texto=fonte("hanken-grotesk-latin-wght-normal.woff2"),
                         titulo=fonte("instrument-serif-latin-400-normal.woff2"))
    (pasta / "saida").mkdir(exist_ok=True)
    h = pasta / f"saida/{ticker}_{ano}.html"
    h.write_text(html, encoding="utf-8")
    pdf = pasta / f"{ticker}_Relatorio_Anual_{ano}.pdf"
    js = pasta / "saida/.pdf.cjs"
    js.write_text(JS)
    try:
        subprocess.run(["node", str(js), str(h), str(pdf), f"Sala de Ações, UFPB. {meta['empresa']} ({ticker}), {ano}. "
                        "Exercício acadêmico, sem recomendação de investimento."], check=True)
    finally:
        js.unlink()
    return pdf


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    print(gerar(sys.argv[1].upper(), sys.argv[2]))
