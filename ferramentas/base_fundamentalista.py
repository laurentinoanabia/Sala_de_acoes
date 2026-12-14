#!/usr/bin/env python3
"""Base fundamentalista do Setor Básico: CVM (DFP/ITR) + mercado, com rastreabilidade.

    python ferramentas/base_fundamentalista.py coletar      # baixa CVM (cadastro, FCA, DFP, ITR) -> dados/cvm/
    python ferramentas/base_fundamentalista.py mercado      # baixa cotações (fonte complementar) -> dados/mercado/
    python ferramentas/base_fundamentalista.py processar    # padroniza contas e calcula indicadores -> dados/base/
    python ferramentas/base_fundamentalista.py tudo         # as três etapas, em ordem

Manual: docs/base-fundamentalista.md
"""
from __future__ import annotations

import argparse
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

ANO_INICIAL = 2023


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("etapa", choices=["coletar", "mercado", "processar", "tudo"])
    ap.add_argument("--empresas", help="restringe o processamento a estes tickers, ex.: SBSP3,KLBN11")
    a = ap.parse_args()
    hoje = date.today().year
    if a.etapa in ("coletar", "tudo"):
        from fundamentos import coletar
        # DFP: exercícios encerrados (a DFP de um ano sai no ano seguinte). ITR: todos os anos.
        coletar.main(anos_dfp=list(range(ANO_INICIAL, hoje)), anos_itr=list(range(ANO_INICIAL, hoje + 1)))
    if a.etapa in ("mercado", "tudo"):
        from fundamentos import mercado
        mercado.main()
    if a.etapa in ("processar", "tudo"):
        from fundamentos import processar
        processar.main(a.empresas.split(",") if a.empresas else None)


if __name__ == "__main__":
    main()
