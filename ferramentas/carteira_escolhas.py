#!/usr/bin/env python3
"""Relatório das cinco escolhas da carteira diante das 20 ações do Setor Básico.

    python ferramentas/carteira_escolhas.py 2026

1. Calcula retornos, regras de janeiro, risco e múltiplos a partir de dados/ e carteira/basico.csv;
2. grava os resultados em relatorios/carteira/<ANO>/resultados.json, para conferência;
3. gera o PDF com o texto de relatorios/carteira/<ANO>/conteudo.md (mesmo modelo dos relatórios anuais).
Dependências: as do relatorio_anual.py e pandas.
"""
from __future__ import annotations

import itertools
import json
import subprocess
import sys

import pandas as pd
import relatorio_anual as ra
from relatorio_anual import RAIZ, Environment, StrictUndefined, markdown, yaml

ESCOLHAS = ["PRIO3", "CSMG3", "SBSP3", "RECV3", "KLBN11"]
ra.ACOES.setdefault("BRKM5", {"BRKM3": 451.7, "BRKM5": 345.5})  # milhões, 30/09/2026 (CVM)
IBOV_ENTRADA = 160539
K, CRESC = 0.17, {"PRIO3": 0.0, "RECV3": -0.03, "SBSP3": 0.07, "CSMG3": 0.07, "KLBN11": 0.05}  # hipóteses do ROE exigido


def indicadores(tk, periodo):
    d = pd.read_csv(RAIZ / f"dados/base/{tk}/indicadores.csv", sep=";")
    d = d[(d.tipo_periodo == "ltm") & (d.periodo == periodo)].drop_duplicates("indicador")
    return pd.to_numeric(d.set_index("indicador").valor, errors="coerce")


def fundamentos(tk, ltm, saldo, data_preco):
    """Indicadores de 12 meses e múltiplos ao preço de data_preco."""
    b = "PETR4" if tk == "PETR3" else tk
    P = json.loads((RAIZ / f"dados/base/{b}/empresa.json").read_text(encoding="utf-8"))["periodos"]
    v = lambda p, k: (P[p].get(k) or {}).get("v")
    m, i, r = ra.valor_mercado(b, data_preco), indicadores(b, "LTM " + ltm), "ltm:" + ltm
    s = "saldo:" + saldo
    z = lambda x: (x or 0) / 1e3
    ebitda, minor = z(v(r, "ebitda")), z(v(s, "nao_controladores"))
    lucro, pl = z(v(r, "lucro_controladores")), z(v(s, "patrimonio_liquido")) - minor
    return dict(roic=i.get("roic"), roe=i.get("roe"), dl_ebitda=i.get("dl_ebitda"), ey=lucro / m, fcfy=(z(v(r, "fco")) - z(v(r, "capex"))) / m,
                ev_ebitda=(m + z(v(s, "divida_liquida")) + minor) / ebitda if ebitda > 0 else None,
                p_l=m / lucro if lucro > 0 else None, p_vp=m / pl if pl > 0 else None)


def calcular(ate: str) -> dict:
    cart = {r["ticker"]: r for r in ra.carteira()}
    T, F = list(cart), ESCOLHAS
    csv = {t: pd.read_csv(RAIZ / f"dados/mercado/precos/{t}.csv", sep=";", index_col="data") for t in T + ["IBOV"]}
    P = pd.DataFrame({t: d.fechamento for t, d in csv.items()}).ffill().loc[:ate]
    A = pd.DataFrame({t: d.fechamento_ajustado for t, d in csv.items()}).ffill().loc[:ate]
    d0 = "2026-01-02"
    Y = P.loc[d0:]
    preco, total = {}, {}
    for t in T:
        e0 = float(cart[t]["preco_entrada_31dez25"])
        e = pd.read_csv(RAIZ / f"dados/mercado/eventos/{t}.csv", sep=";")
        e = e[(e.data > d0) & (e.data <= ate) & e.tipo.str.startswith("prov")]
        prov = float(e.valor.astype(float).sum())
        preco[t], total[t] = Y[t].iloc[-1] / e0 - 1, (Y[t].iloc[-1] + prov) / e0 - 1
    med = lambda s, L: sum(s[t] for t in L) / len(L)
    combos = lambda s: [med(s, k) for k in itertools.combinations(T, 5)]
    cp, ct = combos(preco), combos(total)
    CDI = 0.1375  # acumulado de 02/01 a 23/12/2026 (Portal de Finanças)

    # atribuição por subsetor (Brinson), só preço
    media, aloc, sel = med(preco, T), 0.0, 0.0
    for s in {r["subsetor"] for r in cart.values()}:
        g = [t for t in T if cart[t]["subsetor"] == s]
        fs = [t for t in F if t in g]
        rb = med(preco, g)
        aloc += (len(fs) / 5 - len(g) / 20) * (rb - media)
        sel += len(fs) / 5 * ((med(preco, fs) if fs else rb) - rb)

    # risco: retornos diários, pesos iguais todos os dias
    r, rl = Y.pct_change().dropna(), P.loc["2024-01-01":"2025-12-30"].pct_change().dropna()
    vol = lambda L, x=r: float(x[L].mean(axis=1).std() * 252 ** .5)
    def risco(L):
        return dict(vol=vol(L), vol_ant=vol(L, rl), choque=float(r.loc["2026-10-26", L].mean()), preco=med(preco, L), total=med(total, L))
    troca = lambda *p: [dict(p).get(t, t) for t in F]
    S = r[F].cov()
    parte = (S.sum(axis=1) / S.values.sum()).to_dict()

    # regras simples com o que havia em 02/01/2026: 12 meses até o 3T25 e preço do dia (19 empresas)
    U = [t for t in T if t != "PETR3"]
    jan = pd.DataFrame({t: fundamentos(t, "3T25", "2025-09-30", d0) for t in U}).T.astype(float)
    jan["mom"] = [A[t].loc[d0] / A[t].loc[:"2025-01-02"].iloc[-1] - 1 for t in U]
    regras = {}
    for nome, col, maior in [("Mais lucro por real de preço", "ey", True), ("Maior alta nos 12 meses anteriores", "mom", True),
                             ("Maior ROIC", "roic", True), ("Mais caixa livre por real de preço", "fcfy", True),
                             ("Menor dívida", "dl_ebitda", False), ("Menor EV/EBITDA", "ev_ebitda", False)]:
        L = list(jan[col].dropna().sort_values(ascending=not maior).index[:5])
        regras[nome] = dict(acoes=L, preco=med(preco, L), total=med(total, L))
    melhores = sorted(U, key=lambda t: -total[t])[:5]
    hoje = {t: fundamentos(t, "3T26", "2026-09-30", ate) for t in T}
    base = lambda t: Y[t] / Y[t].iloc[0]
    return dict(
        ate=ate, preco=preco, total=total, hoje=hoje, ibov=float(Y.IBOV.iloc[-1] / IBOV_ENTRADA - 1), cdi=CDI,
        carteira=dict(preco=med(preco, F), total=med(total, F)), setor=dict(preco=media, total=med(total, T)),
        combos=dict(n=len(cp), acima_preco=sum(x < med(preco, F) for x in cp) / len(cp), acima_total=sum(x < med(total, F) for x in ct) / len(ct),
                    cdi=sum(x > CDI for x in ct) / len(ct)),
        atribuicao=dict(alocacao=aloc, selecao=sel), regras=regras, melhores=dict(acoes=melhores, total=med(total, melhores)),
        risco=dict(atual=risco(F), gerdau=risco(troca(("CSMG3", "GGBR4"))), duas=risco(troca(("CSMG3", "GGBR4"), ("KLBN11", "UGPA3"))),
                   so_ultrapar=risco(troca(("KLBN11", "UGPA3")))),
        parte_risco=parte, corr=dict(san=float(r.SBSP3.corr(r.CSMG3)), oleo=float(r.PRIO3.corr(r.RECV3))),
        dias={d: {t: float(r.loc[d, t]) for t in F + ["IBOV"]} | {"media": float(r.loc[d, F].mean())} for d in ("2026-10-26", "2026-06-15", "2026-12-11")},
        roe_exigido={t: CRESC[t] + hoje[t]["p_vp"] * (K - CRESC[t]) for t in F},
        series={"carteira": list((sum(base(t) for t in F) / 5 * 100).round(2).items()), "ibov": list((base("IBOV") * 100).round(2).items())})


def gerar(ano: str):
    pasta = RAIZ / f"relatorios/carteira/{ano}"
    _, cab, corpo = (pasta / "conteudo.md").read_text(encoding="utf-8").split("---\n", 2)
    meta = yaml.safe_load(cab)
    x = calcular(str(meta["precos_ate"]))
    limpo = lambda o: ({k: limpo(v) for k, v in o.items() if k != "series"} if isinstance(o, dict) else [limpo(v) for v in o] if isinstance(o, list)
                       else (None if o != o else round(float(o), 4)) if isinstance(o, float) else o)
    (pasta / "resultados.json").write_text(json.dumps(limpo(x), ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    env = Environment(undefined=StrictUndefined, trim_blocks=True, lstrip_blocks=True)
    env.globals.update(ra.contexto("PRIO3", str(meta["precos_ate"])), meta=meta, x=x, F=ESCOLHAS)
    html_corpo = markdown.markdown(env.from_string(corpo).render(), extensions=["tables", "attr_list", "md_in_html"])
    modelo = env.from_string((RAIZ / "ferramentas/templates/relatorio_anual.html").read_text(encoding="utf-8"))
    (pasta / "saida").mkdir(exist_ok=True)
    h, js = pasta / "saida/carteira.html", pasta / "saida/.pdf.cjs"
    h.write_text(modelo.render(meta=meta, ticker="carteira", corpo=html_corpo, texto=ra.fonte("hanken-grotesk-latin-wght-normal.woff2"),
                               titulo=ra.fonte("instrument-serif-latin-400-normal.woff2")), encoding="utf-8")
    js.write_text(ra.JS)
    pdf = RAIZ / f"materiais/setor-basico/Carteira_Cinco_Escolhas_{ano}.pdf"
    try:
        subprocess.run(["node", str(js), str(h), str(pdf), f"Sala de Ações, UFPB. As cinco escolhas da carteira, {ano}. "
                        "Exercício acadêmico, sem recomendação de investimento."], check=True)
    finally:
        js.unlink()
    return pdf


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    print(gerar(sys.argv[1]))
