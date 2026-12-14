"""Páginas da base fundamentalista no portfólio (chamado por ferramentas/site.py).

  fundamentalista/base/              painel das 20 empresas (identificação CVM e situação da base)
  fundamentalista/base/<TICKER>/     página da empresa (demonstrações, indicadores, gráficos, trilha)
  fundamentalista/base/dicionario/   dicionário de indicadores e de contas padronizadas
"""
from __future__ import annotations

import shutil

import yaml

from . import exportar as ex
from .calcular import INDICADORES
from .comum import BASE, CONFIG, CVM, RAIZ, ler_csv


def _cfg() -> dict:
    p = CONFIG / "empresas.yaml"
    return (yaml.safe_load(p.read_text(encoding="utf-8")) or {}) if p.exists() else {}


def construir(site) -> None:
    cfg = _cfg()
    carteira5 = cfg.get("_carteira", [])
    cad = {r["ticker"]: r for r in ex.cadastro()}
    if not cad:
        return
    ultima = (BASE / "ultima_atualizacao.txt").read_text(encoding="utf-8") if (BASE / "ultima_atualizacao.txt").exists() else ""
    linhas = []
    for tk, e in site.empresas.items():
        c = cad.get(tk, {})
        js = ex.carregar(tk)
        k = {}
        if js and js["ltm"]:
            ult = f"LTM {js['ltm'][-1]}"
            for iid in ("margem_ebitda", "roe", "dl_ebitda", "cresc_receita", "liq_corrente"):
                d = next(i for i in INDICADORES if i["id"] == iid)
                x = js["indicadores"][ult]["v"].get(iid)
                k[iid] = ex.fmt_ind(x[0] if x else None, d["un"])
            k["ref"] = js["ltm"][-1]
        linhas.append({"ticker": tk, "nome": e["nome"], "subsetor": e["subsetor"], "cad": c, "carteira": tk in carteira5,
                       "tem_base": js is not None, "k": k,
                       "mesmo_cnpj": [t for t, x in cad.items() if t != tk and x.get("cnpj") and x.get("cnpj") == c.get("cnpj")]})
    n_cnpj = len({l["cad"].get("cnpj") for l in linhas if l["cad"].get("cnpj")})
    site.escrever("fundamentalista/base/", "base_painel.html", "Base fundamentalista (CVM)", "fundamentalista",
                  "Demonstrações e indicadores das 20 empresas do Setor Básico a partir dos dados abertos da CVM, com trilha de auditoria.",
                  linhas=linhas, n_cnpj=n_cnpj, ultima=ultima, grupos=site.subsetores())
    site.indexar("Base fundamentalista (CVM)", "fundamentalista/base/", "fundamentalista", "Base de dados",
                 "demonstrações financeiras indicadores CVM DFP ITR liquidez endividamento rentabilidade")

    for tk, e in site.empresas.items():
        js = ex.carregar(tk)
        if not js:
            continue
        # arquivos para o navegador: JSON (trilha) e Excel
        dest_json = site.destino / "dados" / "base" / f"{tk}.json"
        dest_json.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(BASE / tk / "empresa.json", dest_json)
        ex.excel(js, site.destino / "arquivos" / "base" / f"{tk}_base_fundamentalista.xlsx")
        cfg_e = cfg.get(tk, {})
        site.escrever(f"fundamentalista/base/{tk}/", "base_empresa.html", f"{e['nome']} ({tk}) — base CVM", "fundamentalista",
                      f"Demonstrações financeiras e indicadores de {e['nome']} ({tk}) a partir da CVM, 2023–2026, com trilha de auditoria.",
                      e=e, js=js, cad=cad.get(tk, {}), dem=ex.tabelas_demonstracoes(js), ind=ex.tabelas_indicadores(js),
                      leitura=ex.leitura(js), kpis=ex.kpis(js), carteira=tk in carteira5, cfg_e=cfg_e,
                      indicadores_def=[{k: v for k, v in i.items() if k != "f" and k != "aplica"} for i in INDICADORES],
                      alertas=sorted(js["alertas"], key=lambda a: {"erro": 0, "aviso": 1, "info": 2}.get(a["nivel"], 3)),
                      gh_base=f"dados/base/{tk}/")
        site.indexar(f"{e['nome']} ({tk}) — base CVM", f"fundamentalista/base/{tk}/", "fundamentalista", "Base de dados",
                     f"{e['nome']} {tk} balanço DRE fluxo de caixa indicadores CVM")

    contas = ler_csv(BASE / "dicionario_contas.csv") if (BASE / "dicionario_contas.csv").exists() else []
    grupos = []
    for g in ex.GRUPOS:
        grupos.append((g, [i for i in INDICADORES if i["grupo"] == g]))
    site.escrever("fundamentalista/base/dicionario/", "base_dicionario.html", "Dicionário de indicadores", "fundamentalista",
                  "Fórmula, leitura, interpretação e observações metodológicas de cada indicador da base fundamentalista.",
                  grupos=grupos, contas=contas)
    site.indexar("Dicionário de indicadores", "fundamentalista/base/dicionario/", "fundamentalista", "Metodologia",
                 " ".join(i["nome"] + " " + i["formula"] for i in INDICADORES))
