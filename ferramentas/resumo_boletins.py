#!/usr/bin/env python3
"""Resumo dos Boletins Executivos de um período, em boletins/resumos/<PERÍODO>.md.

    python ferramentas/resumo_boletins.py 3T26

Monta, por subsetor, uma tabela com cotação de referência, variação desde a entrada na carteira
(31/12/2025), P/L, P/VP, DY, status e o destaque do painel de cada empresa, a partir dos YAMLs em
boletins/executivo/dados/, de carteira/basico.csv e de carteira/painel.md. Nada é inventado: tudo vem
desses arquivos. O texto escrito à mão acima da linha "<!-- tabela gerada -->" é preservado.
"""

from __future__ import annotations

import csv
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from formatos import pct  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
MARCA = "<!-- tabela gerada -->"


def br_float(s: str) -> float | None:
    try:
        return float(str(s).replace("*", "").replace(".", "").replace(",", ".").strip())
    except ValueError:
        return None


def linha(b: dict, rotulo: str) -> str:
    for l in b.get("dados_acao", {}).get("linhas", []):
        if l[0].startswith(rotulo):
            return str(l[-1]).replace("*", "")
    return "—"


def destaques_painel() -> dict[str, str]:
    out = {}
    for l in (RAIZ / "carteira" / "painel.md").read_text(encoding="utf-8").splitlines():
        c = [x.strip() for x in l.split("|")]
        if len(c) > 10 and c[1].isalnum() and c[1] not in ("Ticker",):
            out[c[1]] = c[9]
    return out


def main(periodo: str) -> None:
    carteira = list(csv.DictReader(open(RAIZ / "carteira" / "basico.csv", encoding="utf-8")))
    painel = destaques_painel()
    destino = RAIZ / "boletins" / "resumos" / f"{periodo}.md"
    destino.parent.mkdir(parents=True, exist_ok=True)

    cabecalho = (f"# Resumo dos Boletins Executivos — Setor Básico, {periodo}\n\n"
                 "(Escreva aqui a leitura do setor no período.)\n\n")
    if destino.exists() and MARCA in destino.read_text(encoding="utf-8"):
        cabecalho = destino.read_text(encoding="utf-8").split(MARCA)[0]

    partes = [cabecalho.rstrip() + "\n\n" + MARCA + "\n",
              "Gerado por `python ferramentas/resumo_boletins.py " + periodo + "` a partir dos YAMLs dos "
              "boletins, de `carteira/basico.csv` e de `carteira/painel.md`. Cotação de referência = fechamento "
              "do pregão seguinte ao resultado; variação desde a entrada (31/12/2025): cálculo próprio. P/L, "
              "P/VP e DY: estimativas próprias (base na nota de cada boletim). ‡ lucro ou PL negativo.\n"]
    faltam = []
    subsetores: dict[str, list[dict]] = {}
    for r in carteira:
        subsetores.setdefault(r["subsetor"], []).append(r)
    for sub, empresas in subsetores.items():
        partes.append(f"\n## {sub}\n\n| Ticker | Cotação de referência | Desde a entrada | P/L | P/VP | DY | Status | Destaque |\n"
                      "|---|---|---|---|---|---|---|---|")
        for r in empresas:
            t = r["ticker"]
            y = RAIZ / "boletins" / "executivo" / "dados" / f"{t}_{periodo}.yaml"
            if not y.exists():
                faltam.append(t)
                partes.append(f"| {t} | — | — | — | — | — | sem boletim | {painel.get(t, '')} |")
                continue
            b = yaml.safe_load(open(y, encoding="utf-8"))
            preco = br_float(b["cotacao"]["preco"])
            entrada = float(r["preco_entrada_31dez25"]) if r["preco_entrada_31dez25"] else None
            var = pct(preco / entrada - 1, 1) if preco and entrada else "—"
            pl = linha(b, "P/L proforma") + " (proforma)" if t == "VALE3" else linha(b, "P/L")
            status = "em revisão" if b.get("revisao") else "release lido"
            pdf = f"../{periodo}/{t}_{periodo}.pdf"
            partes.append(f"| [{t}]({pdf}) | R$ {b['cotacao']['preco']} ({b['cotacao']['data'][:5]}) | {var} | {pl} | "
                          f"{linha(b, 'P/VP')} | {linha(b, 'Dividend Yield')} | {status} | {painel.get(t, '')} |")
    partes.append("\nPontos em aberto de cada boletim: seção \"Fontes do boletim " + periodo +
                  "\" em `empresas/<TICKER>/README.md`.\n")
    if faltam:
        partes.append("Sem boletim neste período: " + ", ".join(faltam) + ".\n")
    partes.append("\n> Material didático. Exercício acadêmico, sem recomendação de investimento.\n")
    destino.write_text("\n".join(partes), encoding="utf-8")
    print(f"Resumo: {destino.relative_to(RAIZ)}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1].upper())
