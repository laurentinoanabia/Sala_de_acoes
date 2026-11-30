#!/usr/bin/env python3
"""Calcula os índices do Guia Consolidado de Indicadores (Sala de Ações / Matarazzo).

Entrada: um YAML por empresa com os dados das demonstrações (DFP/ITR), ex.:
empresas/KLBN11/indicadores.yaml. Veja empresas/_modelo/indicadores.yaml.

Uso:
    python ferramentas/indicadores.py empresas/KLBN11/indicadores.yaml
    python ferramentas/indicadores.py empresas/KLBN11/indicadores.yaml empresas/SUZB3/indicadores.yaml   # comparativo
    python ferramentas/indicadores.py ... --csv saida.csv

Regras metodológicas aplicadas (Guia Consolidado, seção 2):
  * valores na mesma unidade (R$ mil) e nº de ações em mil;
  * ações ON + PN somadas;
  * com Lucro Líquido ou PL negativos, os índices são calculados mas marcados
    com "‡" e um alerta: a leitura "quanto maior/menor, melhor" não vale.
"""

from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from formatos import num  # noqa: E402

# (chave, nome, grupo, leitura, formato)  formato: "x" índice, "%" percentual, "R$" valor por ação
INDICES = [
    ("liq_geral", "Liquidez Geral", "Liquidez", "maior, melhor", "x"),
    ("liq_corrente", "Liquidez Corrente", "Liquidez", "maior, melhor", "x"),
    ("liq_seca", "Liquidez Seca", "Liquidez", "maior, melhor", "x"),
    ("liq_imediata", "Liquidez Imediata", "Liquidez", "maior, melhor", "x"),
    ("grau_endiv", "Grau de Endividamento", "Estrutura de Capital", "menor, melhor", "%"),
    ("comp_endiv", "Composição do Endividamento", "Estrutura de Capital", "menor, melhor", "%"),
    ("imob_pl", "Imobilização do PL", "Estrutura de Capital", "menor, melhor", "%"),
    ("roa", "Rentabilidade do Ativo", "Rentabilidade", "maior, melhor", "%"),
    ("margem_liq", "Margem Líquida", "Rentabilidade", "maior, melhor", "%"),
    ("giro_ativo", "Giro do Ativo", "Rentabilidade", "maior, melhor", "x"),
    ("roe", "Rentabilidade do PL", "Rentabilidade", "maior, melhor", "%"),
    ("vpa", "VPA", "Mercado", "maior, melhor", "R$"),
    ("lpa", "LPA", "Mercado", "maior, melhor", "R$"),
    ("pl_ratio", "P/L", "Mercado", "menor, melhor", "x"),
    ("rda", "RDA", "Mercado", "maior, melhor", "%"),
    ("dpa", "DPA", "Mercado", "maior, melhor", "R$"),
    ("dy", "Dividend Yield", "Mercado", "maior, melhor", "%"),
    ("p_vpa", "P/VPA", "Mercado", "menor, melhor (comprador)", "x"),
    ("psr", "PSR", "Mercado", "ver nota", "x"),
    ("payout", "Pay Out", "Mercado", "maior, melhor", "%"),
]
DEPENDE_LL = {"roa", "margem_liq", "roe", "lpa", "pl_ratio", "rda", "payout"}
DEPENDE_PL = {"roe", "vpa", "p_vpa", "imob_pl"}


def _div(a, b):
    if a is None or b in (None, 0):
        return None
    return a / b


def calcular(d: dict) -> dict:
    """d: dados de um exercício (R$ mil; ações em mil; preço em R$)."""
    g = lambda k: d.get(k)
    ac, pc, elp = g("ativo_circulante"), g("passivo_circulante"), g("exigivel_lp")
    rlp, est, disp = g("realizavel_lp") or 0, g("estoques") or 0, g("disponibilidades")
    at, pl, ll, vendas = g("ativo_total"), g("patrimonio_liquido"), g("lucro_liquido"), g("vendas_liquidas")
    perm = g("ativo_permanente")
    acoes = (g("acoes_on") or 0) + (g("acoes_pn") or 0) or g("acoes")
    divs, preco = g("dividendos_jcp"), g("preco")
    passivo_total = (pc or 0) + (elp or 0) if pc is not None and elp is not None else None
    r = {
        "liq_geral": _div((ac or 0) + rlp, passivo_total) if ac is not None else None,
        "liq_corrente": _div(ac, pc),
        "liq_seca": _div(ac - est, pc) if ac is not None else None,
        "liq_imediata": _div(disp, pc),
        "grau_endiv": _div(passivo_total, at),
        "comp_endiv": _div(pc, passivo_total),
        "imob_pl": _div(perm, pl),
        "roa": _div(ll, at),
        "margem_liq": _div(ll, vendas),
        "giro_ativo": _div(vendas, at),
        "roe": _div(ll, pl),
        "vpa": _div(pl, acoes),
        "lpa": _div(ll, acoes),
        "dpa": _div(divs, acoes),
    }
    r["pl_ratio"] = _div(preco, r["lpa"])
    r["rda"] = _div(r["lpa"], preco)
    r["dy"] = _div(r["dpa"], preco)
    r["p_vpa"] = _div(preco, r["vpa"])
    r["psr"] = _div(preco, _div(vendas, acoes))
    r["payout"] = _div(divs, ll)
    return r


def alertas(d: dict) -> set[str]:
    a = set()
    if (d.get("lucro_liquido") or 0) < 0:
        a |= DEPENDE_LL
    if (d.get("patrimonio_liquido") or 0) < 0:
        a |= DEPENDE_PL
    return a


def fmt(v, tipo):
    if v is None:
        return "—"
    if tipo == "%":
        return num(v * 100, 2) + "%"
    if tipo == "R$":
        return num(v, 3 if 0 < abs(v) < 0.1 else 2)
    return num(v, 2)


def carregar(caminho: str):
    with open(caminho, encoding="utf-8") as f:
        y = yaml.safe_load(f)
    return y["ticker"], {str(k): v for k, v in y["exercicios"].items()}


def tabela(colunas: list[tuple[str, str, dict]]) -> tuple[list[str], list[list[str]], list[str]]:
    """colunas: [(rotulo, ticker, dados)] -> cabeçalho, linhas, notas."""
    cab = ["Grupo", "Índice", "Leitura"] + [c[0] for c in colunas]
    linhas, notas = [], []
    calc = [(c, calcular(c[2]), alertas(c[2])) for c in colunas]
    for chave, nome, grupo, leitura, tipo in INDICES:
        lin = [grupo, nome, leitura]
        for _c, r, al in calc:
            s = fmt(r[chave], tipo)
            lin.append(s + (" ‡" if chave in al and r[chave] is not None else ""))
        linhas.append(lin)
    for (rot, tk, d), _r, al in calc:
        if (d.get("lucro_liquido") or 0) < 0:
            notas.append(f"{rot}: prejuízo — LPA, P/L, RDA, Pay Out, ROA, ROE e Margem Líquida não têm leitura tradicional.")
        if (d.get("patrimonio_liquido") or 0) < 0:
            notas.append(f"{rot}: PL negativo (passivo a descoberto) — VPA, P/VPA, ROE e Imobilização do PL sem leitura direta; use o PSR.")
        faltando = [k for k in ("ativo_circulante", "passivo_circulante", "exigivel_lp", "ativo_total",
                                "patrimonio_liquido", "lucro_liquido", "vendas_liquidas", "preco") if d.get(k) is None]
        if faltando:
            notas.append(f"{rot}: dados ausentes ({', '.join(faltando)}); índices dependentes ficam '—'.")
    notas.append("PSR: o guia lista 'quanto maior, melhor', mas para o comprador um PSR menor indica ação mais barata "
                 "por real vendido; registre a leitura usada.")
    return cab, linhas, notas


def markdown(cab, linhas, notas) -> str:
    out = ["| " + " | ".join(cab) + " |", "|" + "---|" * 3 + "---:|" * (len(cab) - 3)]
    out += ["| " + " | ".join(l) + " |" for l in linhas]
    out.append("")
    out += [f"‡ {n}" if i == 0 else f"  {n}" for i, n in enumerate(notas)]
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("arquivos", nargs="+")
    ap.add_argument("--anos", help="filtra exercícios, ex.: 2024,2025")
    ap.add_argument("--csv", help="também grava CSV")
    a = ap.parse_args()
    filtro = set(a.anos.split(",")) if a.anos else None
    colunas = []
    for arq in a.arquivos:
        tk, ex = carregar(arq)
        for ano, d in ex.items():
            if filtro and ano not in filtro:
                continue
            rot = f"{tk} {ano}" if len(a.arquivos) > 1 else ano
            colunas.append((rot, tk, d))
    cab, linhas, notas = tabela(colunas)
    print(markdown(cab, linhas, notas))
    if a.csv:
        with open(a.csv, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(cab)
            w.writerows(linhas)
        print(f"\nCSV: {a.csv}")


if __name__ == "__main__":
    main()
