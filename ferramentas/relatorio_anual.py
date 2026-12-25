#!/usr/bin/env python3
"""Relatório Anual da Sala de Ações: texto em Markdown + números da base CVM -> PDF A4.

    python ferramentas/relatorio_anual.py BRKM5 2026          # gera HTML e PDF
    python ferramentas/relatorio_anual.py COMPARATIVO 2026    # melhores e piores (depois dos individuais)

O texto fica em relatorios/anual/<ANO>/conteudo/<TICKER>.md. Nele, {{ ... }} busca números na base
(dados/base/<TICKER>/empresa.json) e desenha os gráficos (ferramentas/graficos_svg.py), para que nenhum
valor contábil seja digitado à mão. Funções disponíveis no texto: ver `contexto()`.
Dependências: jinja2, pyyaml, markdown e o Playwright (Node) para o PDF.
"""
from __future__ import annotations

import base64
import csv
import json
import re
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


CRITERIOS = [  # id, nome, unidade, maior é melhor
    ("cresc_receita", "Crescimento da receita", "p", True), ("margem_ebitda", "Margem EBITDA", "p", True),
    ("roic", "Retorno sobre o capital (ROIC)", "p", True), ("dl_ebitda", "Dívida líquida/EBITDA (base CVM)", "x", False),
    ("liq_corrente", "Liquidez corrente", "x", True), ("retorno", "Retorno da ação no ano", "p", True)]


# Ações em circulação em 30/09/2026 (milhões, sem tesouraria; CVM): {classe negociada: quantidade}
ACOES = {
    "PETR4": {"PETR3": 7442.2, "PETR4": 5446.5}, "PRIO3": {"PRIO3": 792.1}, "RECV3": {"RECV3": 293.5}, "BRAV3": {"BRAV3": 464.5},
    "UGPA3": {"UGPA3": 1086.3}, "VBBR3": {"VBBR3": 1196.6}, "CSAN3": {"CSAN3": 3945.0}, "VALE3": {"VALE3": 4255.8},
    "BRAP4": {"BRAP3": 137.99, "BRAP4": 255.11}, "CMIN3": {"CMIN3": 5367.5}, "GGBR4": {"GGBR3": 716.8, "GGBR4": 1245.0},
    "GOAU4": {"GOAU3": 486.8, "GOAU4": 835.9}, "CSNA3": {"CSNA3": 1326.1}, "USIM5": {"USIM3": 702.7, "USIM5": 528.2},
    "SUZB3": {"SUZB3": 1231.6}, "KLBN11": {"KLBN3": 2287.8, "KLBN4": 3828.8}, "SBSP3": {"SBSP3": 3506.7}, "CSMG3": {"CSMG3": 379.2}}


def valor_mercado(ticker: str, ate: str) -> float:
    """Valor de mercado em R$ milhões, cada classe pelo próprio preço."""
    return sum(q * [x for x in precos(c) if x[0] <= ate][-1][1] for c, q in ACOES[ticker].items())


def _ltm(ticker, nome):
    with open(RAIZ / f"dados/base/{ticker}/indicadores.csv", encoding="utf-8") as fh:
        for k in csv.DictReader(fh, delimiter=";"):
            if (k["tipo_periodo"], k["periodo"], k["indicador"]) == ("ltm", "LTM 3T26", nome):
                return float(k["valor"]) if k["valor"] else None


def f_data(d):
    """Data da cotação usada nos múltiplos de 12 meses, lida da trilha da base."""
    trilha = d["indicadores"]["LTM 3T26"]["v"]["preco"][2]
    return next(iter(trilha)).split(" em ")[1].split(" ")[0]


def regua(ate: str) -> list[dict]:
    """Régua comum: posição e nota (terços) de cada empresa em cada critério. Também alimenta o relatório comparativo."""
    out = []
    for cid, nome, un, maior in CRITERIOS:
        vals = []
        for r in carteira():
            tk = r["ticker"]
            if cid == "retorno":
                z = [x for x in precos(tk) if x[0] <= ate][-1][1] / float(r["preco_entrada_31dez25"]) - 1
            elif tk == "PETR3" or (tk == "BRAP4" and cid in ("cresc_receita", "margem_ebitda")):
                continue
            else:
                z = _ltm(tk, cid)
            vals.append((tk, z))
        # sem valor (ex.: EBITDA negativo) vai para o fim
        vals.sort(key=lambda x: (x[1] is None, -(x[1] or 0) if maior else (x[1] or 0)))
        n = len(vals)
        rk = []
        for i, (tk, z) in enumerate(vals, 1):
            nota = "Forte" if i <= n / 3 else ("Regular" if i <= 2 * n / 3 else "Fraco")
            txt = "n.d." if z is None else (f.pct(z, 1, cid in ("retorno", "cresc_receita")) if un == "p" else f.num(z, 2) + "x")
            item = dict(ticker=tk, bruto=z, valor=txt, posicao=f"{i}ª de {n}", nota=nota)
            if rk and rk[-1]["valor"] == txt and z is not None:  # empate no valor publicado: mesma posição e nota
                item.update(posicao=rk[-1]["posicao"], nota=rk[-1]["nota"])
            rk.append(item)
        out.append(dict(id=cid, nome=nome, ranking=rk))
    return out


PONTOS = {"Forte": 2, "Regular": 1, "Fraco": 0}


def quadro(ano: str, ate: str) -> list[dict]:
    """Classificação das empresas para o relatório comparativo: notas da régua + governança escrita em cada relatório."""
    r_, out = regua(ate), []
    for arq in sorted((RAIZ / f"relatorios/anual/{ano}/conteudo").glob("*[0-9].md")):
        tk, txt = arq.stem, arq.read_text(encoding="utf-8")
        gov = re.search(r"Governança e controvérsias \| n\.a\. \| n\.a\. \| (\w+)|\}, '(Forte|Regular|Fraco)', '", txt)
        crit = {c["id"]: x for c in r_ for x in c["ranking"] if x["ticker"] == tk}
        notas = {k: x["nota"] for k, x in crit.items()} | {"gov": gov[1] or gov[2]}

        def pontos(sem=(), n=notas):
            usa = [PONTOS[z] for k, z in n.items() if k not in sem]
            return sum(usa) / (2 * len(usa)) * 100
        out.append(dict(tk=tk, nome=yaml.safe_load(txt.split("---\n", 2)[1])["empresa"], notas=notas, crit=crit,
                        pontos=pontos, total=pontos(), c=contexto(tk, ate)))
    return sorted(out, key=lambda x: (-x["total"], x["tk"]))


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

    def varia(a, b):
        """Variação em %, ou em R$ milhões quando o sinal muda ou a base é negativa e o resultado não é uma despesa."""
        if a is None or not b:
            return "n.d."
        if (a < 0) != (b < 0) or abs(a / b - 1) > 9.99:
            return f.num(a - b, 0, True)
        return f.pct(a / b - 1, 1) if a > 0 else f.pct(abs(a) / abs(b) - 1, 1)

    def fmt(z, t):
        if z is None:
            return "n.d."
        if t == "p":
            return f.pct(z, 1, False)
        if t == "x":
            return f.num(z, 2) + "x"
        if t == "d":
            return f.num(z, 0)
        return f.num(z, 2) + (" ‡" if z < 0 else "")

    def tri(linha, qs):
        return [None if v(f"trimestre:{q}", linha) is None else v(f"trimestre:{q}", linha) / 1e3 for q in qs]

    def dl_ebitda(qs):
        return [ind("ltm", f"LTM {q}", "dl_ebitda") for q in qs]

    def ponte_caixa():
        x = {k: (v("9M26", k) or 0) / 1e3 for k in ("fco", "capex", "fci", "dividendos_pagos", "variacao_caixa")}
        dif = x["variacao_caixa"] - x["fco"] - x["fci"] + x["dividendos_pagos"]
        return [("Caixa|operacional", x["fco"], "total"), ("Capex", -x["capex"], "var"), ("Outros|invest.", x["fci"] + x["capex"], "var"),
                ("Dividendos|e JCP", -x["dividendos_pagos"], "var"), ("Dívida e|outros", dif, "var"),
                ("Variação|do caixa", x["variacao_caixa"], "total")]

    def regua_linhas():
        return [{**c, **next(x for x in c["ranking"] if x["ticker"] == ticker)} if any(x["ticker"] == ticker for x in c["ranking"])
                else {**c, "valor": "n.a.", "posicao": "n.a.", "nota": "n.a."} for c in regua(ate)]

    def dia(tk, data):
        """Variação do fechamento no dia (AAAA-MM-DD)."""
        s = precos(tk)
        i = next(k for k, x in enumerate(s) if x[0] == data)
        return f.pct(s[i][1] / s[i - 1][1] - 1, 1)

    vm = lambda: valor_mercado(ticker, ate)

    def hoje(i):
        """Múltiplos ao preço da data de corte, com 12 meses até o 3T26."""
        L, S_ = "ltm:3T26", "saldo:2026-09-30"
        x = vm()
        minor = v(S_, "nao_controladores") or 0
        if i in ("p_l", "p_vp"):
            den = v(L, "lucro_controladores") if i == "p_l" else v(S_, "patrimonio_liquido") - minor
            return x / den if den > 0 else None
        if i == "ev_ebitda":
            e = v(L, "ebitda")
            return (x + v(S_, "divida_liquida") + minor) / e if e and e > 0 else None
        return v(L, "dividendos_pagos") / x if i == "dy" else None

    # dividend yield negativo é entrada de caixa rotulada como dividendo no ITR (CSN), não rendimento
    sem_neg = lambda i, z: None if i == "dy" and z is not None and z < 0 else z
    mi = lambda x, c=0: "n.d." if x is None else f.num(x, c)
    bi = lambda x, c=1: f.num(x / 1000, c)
    var = lambda a, b, c=1: f.pct(a / b - 1, c)
    entrada = next(float(r["preco_entrada_31dez25"]) for r in carteira() if r["ticker"] == ticker)
    return dict(TK=ticker, sem_neg=sem_neg, vm=vm, hoje=hoje, ate_curto=f'{ate[8:10]}/{ate[5:7]}/{ate[:4]}', entrada=entrada, varia=varia, fmt=fmt, tri=tri, dl_ebitda=dl_ebitda, ponte_caixa=ponte_caixa,
                regua_linhas=regua_linhas, dia=dia, data_preco=lambda: f"Preço de {f_data(d)}", v=v, saldos=saldos, ind=ind, mi=mi, bi=bi, var=var, num=f.num, pct=f.pct, vezes=f.vezes, retornos=retornos,
                indice=indice, preco=lambda tk: [x for x in precos(tk) if x[0] <= ate][-1][1],
                **{n: (lambda fn: lambda *a, **k: Markup(fn(*a, **k)))(getattr(g, n)) for n in
                   ("colunas", "empilhadas", "cascata", "linhas_tempo", "paineis", "barras_h", "dispersao")},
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
    comparativo = ticker == "COMPARATIVO"  # usa os mesmos blocos, sem destacar empresa
    ctx = contexto("PETR4" if comparativo else ticker, str(meta["precos_ate"]))
    if comparativo:
        ctx.update(TK="", quadro=quadro(ano, str(meta["precos_ate"])))
    env.globals.update(ctx, meta=meta, dict=dict)
    blocos = env.from_string((RAIZ / "ferramentas/templates/relatorio_blocos.md").read_text(encoding="utf-8")).module
    texto = env.from_string(corpo).render(b=blocos)
    html_corpo = markdown.markdown(texto, extensions=["tables", "attr_list", "md_in_html"])
    modelo = env.from_string((RAIZ / "ferramentas/templates/relatorio_anual.html").read_text(encoding="utf-8"))
    html = modelo.render(meta=meta, ticker=ticker, corpo=html_corpo, texto=fonte("hanken-grotesk-latin-wght-normal.woff2"),
                         titulo=fonte("instrument-serif-latin-400-normal.woff2"))
    (pasta / "saida").mkdir(exist_ok=True)
    h = pasta / f"saida/{ticker}_{ano}.html"
    h.write_text(html, encoding="utf-8")
    pdf = pasta / (f"Melhores_e_Piores_{ano}.pdf" if comparativo else f"{ticker}_Relatorio_Anual_{ano}.pdf")
    js = pasta / "saida/.pdf.cjs"
    js.write_text(JS)
    try:
        subprocess.run(["node", str(js), str(h), str(pdf), f"Sala de Ações, UFPB. {meta['empresa']}{'' if comparativo else f' ({ticker})'}, {ano}. "
                        "Exercício acadêmico, sem recomendação de investimento."], check=True)
    finally:
        js.unlink()
    return pdf


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    print(gerar(sys.argv[1].upper(), sys.argv[2]))
