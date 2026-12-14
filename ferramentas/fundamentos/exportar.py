"""Saídas da base para pessoas: tabelas do site, leitura automática e planilha Excel.

Tudo aqui LÊ dados/base/<TICKER>/empresa.json (gerado por processar.py); nada é recalculado.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

from .calcular import INDICADORES, POR_ID
from .comum import BASE, CVM, ler_csv
from .padronizar import NOMES, ORDEM_EXIBICAO

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from formatos import num  # noqa: E402

GRUPOS = ["Liquidez", "Endividamento e Estrutura de Capital", "Rentabilidade", "Eficiência Operacional",
          "Crescimento", "Mercado"]


def carregar(ticker: str) -> dict | None:
    p = BASE / ticker / "empresa.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None


def cadastro() -> list[dict]:
    p = CVM / "empresas.csv"
    return ler_csv(p) if p.exists() else []


def data_br(iso: str) -> str:
    return f"{iso[8:10]}/{iso[5:7]}/{iso[:4]}"


def fmt_ind(v, un: str) -> str:
    if v is None:
        return "—"
    if un == "%":
        return num(v * 100, 1) + "%"
    if un == "x":
        return num(v, 2) + "x"
    if un == "dias":
        return num(v, 0)
    if un == "R$ mil":
        return num(v / 1000, 0)
    if un == "R$":
        return num(v, 2)
    return num(v, 2)


def fmt_mi(v) -> str:
    return "—" if v is None else num(v / 1000, 1)


# --------------------------------------------------------------------------- visões das demonstrações
def visoes(js: dict) -> dict:
    """Colunas de cada visão (anual, trimestral, LTM) para as demonstrações."""
    anos = js["anos"]
    tri = js["trimestres"]
    fim = js["trimestres_fim"]
    ltm = js["ltm"]
    saldo_anual = [d for d in js["saldos"] if d.endswith("12-31")]
    return {
        "anual": {"rotulo": "Anual", "bp": [(f"saldo:{d}", data_br(d), d[:4]) for d in saldo_anual],
                  "fl": [(f"anual:{a}", str(a), str(a)) for a in anos]},
        "trimestral": {"rotulo": "Trimestral", "bp": [(f"saldo:{fim[r]}", r, fim[r][:4]) for r in tri],
                       "fl": [(f"trimestre:{r}", r, fim[r][:4]) for r in tri]},
        "ltm": {"rotulo": "12 meses (LTM)", "bp": [(f"saldo:{fim[r]}", r, fim[r][:4]) for r in ltm],
                "fl": [(f"ltm:{r}", f"LTM {r}", fim[r][:4]) for r in ltm]},
    }


def tabelas_demonstracoes(js: dict) -> list[dict]:
    vs = visoes(js)
    out = []
    for grupo, linhas in ORDEM_EXIBICAO.items():
        eh_bp = grupo == "Balanço Patrimonial"
        tab = {"grupo": grupo, "visoes": []}
        for vid, v in vs.items():
            cols = v["bp"] if eh_bp else v["fl"]
            rows = []
            for lid in linhas:
                cel = []
                for chave, rot, ano in cols:
                    x = js["periodos"].get(chave, {}).get(lid)
                    val = None if x is None else x["v"]
                    cel.append({"k": f"{chave}|{lid}", "t": fmt_mi(val), "neg": val is not None and val < 0,
                                "falta": x is None or val is None, "ano": ano, "aviso": bool(x and "⚠" in (x.get("r") or ""))})
                rows.append({"id": lid, "nome": NOMES[lid], "cel": cel,
                             "derivada": lid in ("divida_bruta", "caixa_aplicacoes", "divida_liquida", "passivo_exigivel",
                                                 "pl_controladores", "ebitda", "fcl"),
                             "destaque": lid in ("ativo_total", "patrimonio_liquido", "receita_liquida", "ebitda", "lucro_liquido",
                                                 "fco", "fcl", "divida_liquida")})
            tab["visoes"].append({"id": vid, "rotulo": v["rotulo"], "cols": cols, "rows": rows})
        out.append(tab)
    return out


def tabelas_indicadores(js: dict) -> list[dict]:
    ind = js["indicadores"]
    atual = [k for k in ind if k.startswith("Atual")]
    vis = {
        "anual": [k for k in ind if ind[k]["tipo"] == "anual"] + atual,
        "trimestral": [k for k in ind if ind[k]["tipo"] == "trimestre"],
        "ltm": [k for k in ind if ind[k]["tipo"] == "ltm" and not k.startswith("Atual")] + atual,
    }
    fim = js["trimestres_fim"]

    def ano(k):
        if k.startswith("Atual"):
            return "atual"
        if k.isdigit():
            return k
        r = k.replace("LTM ", "")
        return fim.get(r, "")[:4]
    out = []
    for g in GRUPOS:
        defs = [i for i in INDICADORES if i["grupo"] == g]
        grupo = {"grupo": g, "visoes": []}
        for vid, cols in vis.items():
            rows = []
            for d in defs:
                cel, algum = [], False
                for k in cols:
                    r = ind[k]["v"].get(d["id"])
                    if r is None:
                        cel.append({"k": "", "t": "", "ano": ano(k), "na": True})
                        continue
                    algum = True
                    cel.append({"k": f"{k}|{d['id']}", "t": fmt_ind(r[0], d["un"]) + (" ‡" if r[1] else ""),
                                "neg": r[0] is not None and r[0] < 0, "falta": r[0] is None, "ano": ano(k)})
                if algum:
                    rows.append({"id": d["id"], "nome": d["nome"], "un": d["un"], "leitura": d["leitura"], "cel": cel})
            if rows:
                grupo["visoes"].append({"id": vid, "cols": [(k, k, ano(k)) for k in cols], "rows": rows})
        out.append(grupo)
    return out


# --------------------------------------------------------------------------- leitura automática
def _iv(js, rot, iid):
    x = js["indicadores"].get(rot, {}).get("v", {}).get(iid)
    return None if x is None else x[0]


def leitura(js: dict) -> dict:
    """Comparações objetivas entre períodos equivalentes, com classificação melhora/piora.
    Regras fixas (limiares abaixo) para que a mesma base gere sempre o mesmo texto."""
    ltm = js["ltm"]
    if not ltm:
        return {"itens": [], "ref": None}
    ult = f"LTM {ltm[-1]}"
    q = ltm[-1]
    ant = f"LTM {q[0]}T{int(q[2:]) - 1:02d}"
    if ant not in js["indicadores"]:
        ant = None
    base_ano = str(js["anos"][0]) if js["anos"] else None
    regras = [
        # (id, nome, sentido, limiar, tipo)  sentido +1: subir é melhor; -1: cair é melhor
        ("margem_ebitda", "Margem EBITDA", +1, 0.01, "pp"),
        ("margem_liquida", "Margem líquida", +1, 0.01, "pp"),
        ("roe", "ROE", +1, 0.01, "pp"),
        ("roic", "ROIC", +1, 0.01, "pp"),
        ("dl_ebitda", "Dívida líquida / EBITDA", -1, 0.2, "x"),
        ("endiv_geral", "Endividamento geral", -1, 0.02, "pp"),
        ("liq_corrente", "Liquidez corrente", +1, 0.1, "x"),
        ("giro_ativo", "Giro do ativo", +1, 0.03, "x"),
        ("pmr", "Prazo médio de recebimento", -1, 5, "dias"),
    ]
    itens = []
    for iid, nome, sentido, lim, tipo in regras:
        a = _iv(js, ult, iid)
        if a is None:
            continue
        comps = []
        for rot in (ant, base_ano):
            if not rot:
                continue
            b = _iv(js, rot, iid)
            if b is None:
                continue
            d = a - b
            if tipo == "pp":
                txt = f"{num(d * 100, 1, True)} p.p. vs. {rot}"
            elif tipo == "dias":
                txt = f"{num(d, 0, True)} dias vs. {rot}"
            else:
                txt = f"{num(d, 2, True)}x vs. {rot}"
            classe = "estável" if abs(d) < lim else ("melhora" if d * sentido > 0 else "piora")
            comps.append((rot, txt, classe))
        if not comps:
            continue
        un = POR_ID[iid]["un"]
        itens.append({"nome": nome, "valor": fmt_ind(a, un), "comps": comps,
                      "classe": comps[0][2], "alerta": bool(js["indicadores"][ult]["v"][iid][1])})
    # crescimento e caixa
    p = js["periodos"].get(f"ltm:{q}", {})
    extra = []
    cr = _iv(js, ult, "cresc_receita")
    ce = _iv(js, ult, "cresc_ebitda")
    if cr is not None:
        extra.append(("Receita líquida (12m)", f"{num(cr * 100, 1, True)}% vs. 12 meses antes",
                      "melhora" if cr > 0.02 else "piora" if cr < -0.02 else "estável"))
    if ce is not None:
        extra.append(("EBITDA (12m)", f"{num(ce * 100, 1, True)}% vs. 12 meses antes",
                      "melhora" if ce > 0.02 else "piora" if ce < -0.02 else "estável"))
    fco, capex, fcl = (p.get(k, {}).get("v") for k in ("fco", "capex", "fcl"))
    if fco is not None and capex is not None:
        cob = fco / capex if capex else None
        extra.append(("Geração de caixa (12m)",
                      f"FCO de R$ {num(fco / 1e6, 2)} bi para CAPEX de R$ {num(capex / 1e6, 2)} bi"
                      + (f" (cobertura de {num(cob, 2)}x); FCL de R$ {num(fcl / 1e6, 2)} bi" if cob else ""),
                      "melhora" if fcl and fcl > 0 else "piora"))
    cdl = _iv(js, ult, "cresc_dl")
    if cdl is not None:
        extra.append(("Dívida líquida", f"{num(cdl * 100, 1, True)}% em 12 meses",
                      "piora" if cdl > 0.1 else "melhora" if cdl < -0.05 else "estável"))
    return {"itens": itens, "extra": extra, "ref": ult, "ant": ant, "base": base_ano,
            "melhoras": sum(1 for i in itens if i["classe"] == "melhora") + sum(1 for e in extra if e[2] == "melhora"),
            "pioras": sum(1 for i in itens if i["classe"] == "piora") + sum(1 for e in extra if e[2] == "piora")}


def kpis(js: dict) -> list[dict]:
    if not js["ltm"]:
        return []
    q = js["ltm"][-1]
    ult = f"LTM {q}"
    p = js["periodos"].get(f"ltm:{q}", {})
    s = js["periodos"].get(f"saldo:{js['trimestres_fim'][q]}", {})
    v = lambda d, k: (d.get(k) or {}).get("v")
    return [
        {"r": "Receita líquida (12m)", "t": f"R$ {num(v(p, 'receita_liquida') / 1e6, 2)} bi", "k": f"ltm:{q}|receita_liquida"},
        {"r": "EBITDA (12m)", "t": f"R$ {num(v(p, 'ebitda') / 1e6, 2)} bi", "k": f"ltm:{q}|ebitda"},
        {"r": "Lucro dos controladores (12m)", "t": f"R$ {num(v(p, 'lucro_controladores') / 1e6, 2)} bi", "k": f"ltm:{q}|lucro_controladores"},
        {"r": "Dívida líquida", "t": f"R$ {num(v(s, 'divida_liquida') / 1e6, 2)} bi", "k": f"saldo:{js['trimestres_fim'][q]}|divida_liquida"},
        {"r": "DL / EBITDA", "t": fmt_ind(_iv(js, ult, "dl_ebitda"), "x"), "k": f"{ult}|dl_ebitda"},
        {"r": "ROE (12m)", "t": fmt_ind(_iv(js, ult, "roe"), "%"), "k": f"{ult}|roe"},
    ]


# --------------------------------------------------------------------------- Excel
def excel(js: dict, destino: Path) -> None:
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Font, PatternFill
    from openpyxl.utils import get_column_letter

    wb = Workbook()
    neg = Font(bold=True)
    cab = PatternFill("solid", fgColor="F5DCD6")
    ws = wb.active
    ws.title = "Leia-me"
    c = js["cadastro"]
    linhas = [
        ["Base fundamentalista — Setor Básico (Sala de Ações UFPB)"],
        [],
        ["Empresa", c.get("denominacao_social")], ["Ticker", js["ticker"]], ["CNPJ", c.get("cnpj")],
        ["Código CVM", c.get("cd_cvm")], ["Gerado em (UTC)", js["gerado_em"]],
        [],
        ["Fonte dos dados contábeis", "CVM, dados abertos (DFP e ITR) — https://dados.cvm.gov.br/"],
        ["Cotações", "Fonte complementar (Yahoo Finance), nunca rotulada como CVM"],
        ["Unidade", "R$ mil (como na CVM), salvo indicação"],
        ["Trilha", "A aba 'Trilha' lista, para cada valor, as contas da CVM de origem (documento, versão, conta, valor)."],
        ["Metodologia", "docs/base-fundamentalista.md no repositório"],
        ["Aviso", "Exercício acadêmico, sem recomendação de investimento."],
    ]
    for l in linhas:
        ws.append(l)
    ws["A1"].font = Font(bold=True, size=13)
    ws.column_dimensions["A"].width = 28
    ws.column_dimensions["B"].width = 90

    vs = visoes(js)
    for grupo, ids in ORDEM_EXIBICAO.items():
        w = wb.create_sheet(grupo[:28])
        eh_bp = grupo == "Balanço Patrimonial"
        col = 2
        w.cell(row=2, column=1, value="Linha (R$ mil)").font = neg
        for vid, v in vs.items():
            cols = v["bp"] if eh_bp else v["fl"]
            w.cell(row=1, column=col, value=v["rotulo"]).font = neg
            for j, (chave, rot, _a) in enumerate(cols):
                cc = w.cell(row=2, column=col + j, value=rot)
                cc.font, cc.fill = neg, cab
                for i, lid in enumerate(ids):
                    w.cell(row=3 + i, column=1, value=NOMES[lid])
                    x = js["periodos"].get(chave, {}).get(lid)
                    cell = w.cell(row=3 + i, column=col + j, value=None if x is None else x["v"])
                    cell.number_format = "#,##0;-#,##0"
            col += len(cols) + 1
        w.column_dimensions["A"].width = 52
        w.freeze_panes = "B3"

    w = wb.create_sheet("Indicadores")
    w.append(["Período", "Tipo", "Grupo", "Indicador", "Valor", "Unidade", "‡", "Fórmula", "Insumos", "Observações"])
    for cc in w[1]:
        cc.font, cc.fill = neg, cab
    for rot, blk in js["indicadores"].items():
        for d in INDICADORES:
            r = blk["v"].get(d["id"])
            if r is None:
                continue
            ins = "; ".join(f"{k} = {v}" for k, v in r[2].items())
            w.append([rot, blk["tipo"], d["grupo"], d["nome"], r[0], d["un"], "‡" if r[1] else "", d["formula"], ins, r[3]])
    for i, wd in enumerate([16, 10, 30, 36, 14, 8, 4, 60, 80, 60], 1):
        w.column_dimensions[get_column_letter(i)].width = wd
    w.freeze_panes = "A2"
    w.auto_filter.ref = w.dimensions

    w = wb.create_sheet("Trilha")
    w.append(["Período", "Linha", "Valor (R$ mil)", "Regra", "Operação", "Documento", "Demonstração", "Escopo",
              "Conta CVM", "Descrição da conta", "Valor na CVM", "Coluna (DMPL)", "Link do documento"])
    for cc in w[1]:
        cc.font, cc.fill = neg, cab
    for chave, linhas_p in js["periodos"].items():
        for lid, x in linhas_p.items():
            for o in x["o"] or [[None] * 9]:
                w.append([chave, NOMES.get(lid, lid), x["v"], x["r"], "+" if (o[6] or 1) > 0 else "−",
                          o[0], o[1], o[2], o[3], o[4], o[5], o[8] if len(o) > 8 else "", o[7]])
    w.freeze_panes = "A2"
    w.auto_filter.ref = w.dimensions

    w = wb.create_sheet("Alertas")
    w.append(["Nível", "Período", "Tema", "Mensagem"])
    for a in js["alertas"]:
        w.append([a["nivel"], a["periodo"], a["tema"], a["mensagem"]])
    w.column_dimensions["D"].width = 140
    w = wb.create_sheet("Documentos CVM")
    w.append(["Documento", "Data de referência", "Versão", "ID", "Entrega à CVM", "Usada na base", "Link"])
    for d in js["documentos"]:
        w.append([d["documento"], d["data_referencia"], d["versao"], d["id_doc"], d["data_entrega_cvm"], d["usada_na_base"], d["link"]])
    for ws_ in wb.worksheets:
        for row in ws_.iter_rows(min_row=1, max_row=1):
            for cc in row:
                cc.alignment = Alignment(wrap_text=False)
    destino.parent.mkdir(parents=True, exist_ok=True)
    wb.save(destino)
