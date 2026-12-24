"""Padronização das contas da CVM em linhas comparáveis entre empresas.

Cada linha padronizada guarda: valor (R$ mil), a regra usada e TODAS as contas de origem
(documento, versão, demonstração, código e descrição da conta, valor, arquivo bruto).

Três tipos de regra:
  conta   código fixo do plano de contas padronizado da CVM (ST_CONTA_FIXA = S), ex.: 3.01
  busca   soma de subcontas livres (ST_CONTA_FIXA = N) cuja descrição casa com um padrão, dentro de
          uma conta-mãe (ex.: capex dentro de 6.02). As contas encontradas ficam registradas, período a
          período, para conferência: o código de uma conta livre pode mudar entre documentos.
  derivada  combinação de outras linhas (ex.: dívida líquida = dívida bruta − caixa e aplicações)
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field

from .cvm import DEMONS, EmpresaCVM, Linha


@dataclass
class Valor:
    v: float | None
    regra: str = ""
    origens: list = field(default_factory=list)   # dicts

    def __bool__(self):
        return self.v is not None


def _origem(doc, dem, esc, l: Linha, sinal: int = 1) -> dict:
    return {"documento": doc.rotulo if doc else "", "id_doc": doc.id_doc if doc else "",
            "link": doc.link if doc else "", "demonstracao": dem, "escopo": esc,
            "conta": l.cd, "descricao": l.ds, "valor_cvm": l.valor, "fator": sinal,
            "periodo": f"{l.dt_ini or ''}→{l.dt_fim}", "coluna": l.coluna, "arquivo": l.arquivo}


def _com_fator(origens: list, f: int) -> list:
    return [dict(o, fator=o["fator"] * f) for o in origens]


def conferir_trilha(v: "Valor") -> bool:
    """Invariante de auditoria: valor = Σ fator × valor da conta na CVM."""
    if v.v is None or not v.origens:
        return True
    return abs(sum(o["fator"] * o["valor_cvm"] for o in v.origens) - v.v) <= 0.5


# --------------------------------------------------------------------------- catálogo
# (id, nome, demonstração, natureza, regra)
#   natureza: saldo (posição em uma data) | fluxo (acumulado no período)
LINHAS = [
    # Balanço Patrimonial — Ativo
    ("ativo_total", "Ativo Total", "BPA", "saldo", {"conta": "1"}),
    ("ativo_circulante", "Ativo Circulante", "BPA", "saldo", {"conta": "1.01"}),
    ("caixa", "Caixa e Equivalentes de Caixa", "BPA", "saldo", {"conta": "1.01.01"}),
    ("aplicacoes_cp", "Aplicações Financeiras (circulante)", "BPA", "saldo", {"conta": "1.01.02"}),
    ("contas_receber", "Contas a Receber (circulante)", "BPA", "saldo", {"conta": "1.01.03"}),
    ("estoques", "Estoques (circulante)", "BPA", "saldo", {"conta": "1.01.04"}),
    ("ativo_nao_circulante", "Ativo Não Circulante", "BPA", "saldo", {"conta": "1.02"}),
    ("realizavel_lp", "Ativo Realizável a Longo Prazo", "BPA", "saldo", {"conta": "1.02.01"}),
    ("investimentos", "Investimentos", "BPA", "saldo", {"conta": "1.02.02"}),
    ("imobilizado", "Imobilizado", "BPA", "saldo", {"conta": "1.02.03"}),
    ("intangivel", "Intangível", "BPA", "saldo", {"conta": "1.02.04"}),
    # Balanço Patrimonial — Passivo
    ("passivo_e_pl", "Passivo Total + Patrimônio Líquido", "BPP", "saldo", {"conta": "2"}),
    ("passivo_circulante", "Passivo Circulante", "BPP", "saldo", {"conta": "2.01"}),
    ("fornecedores", "Fornecedores", "BPP", "saldo", {"conta": "2.01.02"}),
    ("emprestimos_cp", "Empréstimos e Financiamentos (circulante)", "BPP", "saldo", {"conta": "2.01.04"}),
    ("passivo_nao_circulante", "Passivo Não Circulante", "BPP", "saldo", {"conta": "2.02"}),
    ("emprestimos_lp", "Empréstimos e Financiamentos (não circulante)", "BPP", "saldo", {"conta": "2.02.01"}),
    ("patrimonio_liquido", "Patrimônio Líquido (total, inclui não controladores)", "BPP", "saldo", {"conta": "2.03"}),
    ("nao_controladores", "Participação dos Não Controladores", "BPP", "saldo", {"conta": "2.03.09"}),
    # DRE
    ("receita_liquida", "Receita Líquida", "DRE", "fluxo", {"conta": "3.01"}),
    ("custos", "Custo dos Bens e/ou Serviços Vendidos", "DRE", "fluxo", {"conta": "3.02"}),
    ("lucro_bruto", "Lucro Bruto", "DRE", "fluxo", {"conta": "3.03"}),
    ("despesas_operacionais", "Despesas/Receitas Operacionais", "DRE", "fluxo", {"conta": "3.04"}),
    ("ebit", "EBIT (Resultado antes do Resultado Financeiro e dos Tributos)", "DRE", "fluxo", {"conta": "3.05"}),
    ("resultado_financeiro", "Resultado Financeiro", "DRE", "fluxo", {"conta": "3.06"}),
    ("lair", "Lucro Antes dos Impostos (LAIR)", "DRE", "fluxo", {"conta": "3.07"}),
    ("ir_cs", "Imposto de Renda e Contribuição Social", "DRE", "fluxo", {"conta": "3.08"}),
    ("lucro_liquido", "Lucro Líquido Consolidado do Período", "DRE", "fluxo", {"conta": "3.11"}),
    ("lucro_controladores", "Lucro Líquido Atribuído aos Controladores", "DRE", "fluxo",
     {"conta": "3.11.01", "se_zero": "3.11"}),
    # DVA (fonte da depreciação, amortização e exaustão e da receita bruta)
    ("depreciacao_amortizacao", "Depreciação, Amortização e Exaustão (DVA)", "DVA", "fluxo",
     # D&A é sempre redução: algumas empresas preenchem 7.04.01 com sinal trocado em alguns documentos
     {"conta": "7.04.01", "sinal": -1, "nao_negativo": True}),
    ("receitas_dva", "Receitas (DVA 7.01; referência, não é a receita bruta)", "DVA", "fluxo",
     {"conta": "7.01"}),
    # DFC
    ("fco", "Fluxo de Caixa Operacional", "DFC_MI", "fluxo", {"conta": "6.01"}),
    ("fci", "Fluxo de Caixa de Investimento", "DFC_MI", "fluxo", {"conta": "6.02"}),
    ("fcf", "Fluxo de Caixa de Financiamento", "DFC_MI", "fluxo", {"conta": "6.03"}),
    ("variacao_cambial_caixa", "Variação Cambial sobre Caixa", "DFC_MI", "fluxo", {"conta": "6.04"}),
    ("variacao_caixa", "Aumento (Redução) de Caixa e Equivalentes", "DFC_MI", "fluxo", {"conta": "6.05"}),
    ("capex", "CAPEX (aquisições de imobilizado, intangível e ativos de contrato)", "DFC_MI", "fluxo",
     {"busca": {"pai": "6.02",
                "inclui": r"(aquisi|adi[cç]|compra|investimento|aplica[cç])\w*.*(imobilizad|intang|ativos? de contrato|ativo financeiro|explora|desenvolvimento|propriedade|biol[oó]gic|ativo fixo|infraestrutura|po[cç]os)"
                          r"|^(imobilizado|intang[ií]vel|ativo imobilizado)$|^capex"
                          r"|(aquisi|compra|investimento)\w*.*(plantio|madeira em p[eé]|floresta|reflorestamento)",
                "exclui": r"venda|aliena|recebimento|resgate|baixa|^aplica[cç][oõ]es financeiras",
                "sinal": -1}}),
    # pagos aos acionistas da companhia: exclui linhas de não controladores / minoritários das controladas
    ("dividendos_pagos", "Dividendos e JCP pagos aos acionistas (DFC)", "DFC_MI", "fluxo",
     {"busca": {"pai": "6.03", "inclui": r"dividend|juros s(obre|/)\s*(o\s)?capital|\bjcp\b",
                "exclui": r"receb|n[ãa]o[ -]?controlador|minorit|imposto|retido", "sinal": -1,
                # companhia sem ações PN: dividendos a "preferencialistas" são de ações preferenciais de controladas
                # (Cosan: preferenciais de subsidiárias em poder de bancos), isto é, de não controladores
                "exclui_sem_pn": r"preferencialist|preferenciais"}}),
    ("da_dfc", "Depreciação e amortização informada na DFC (conferência)", "DFC_MI", "fluxo",
     {"busca": {"pai": "6.01", "inclui": r"deprecia|amortiza|exaust",
                "exclui": r"custo[s]? de (transa|capta)|amortiza[cç][aã]o de (empr|financ|d[ií]vida|debent|capta|custo|ágio|agio|deságio|desagio|pr[eê]mio)|juros|encargos|direito de uso|arrendamento|ativo financeiro",
                "sinal": 1}}),
    # DMPL (coluna "Patrimônio Líquido", isto é, atribuível aos controladores)
    ("proventos_declarados", "Dividendos e JCP declarados (DMPL, controladores)", "DMPL", "fluxo",
     {"busca": {"pai": "5.0", "inclui": r"dividend|juros s(obre|/)\s*(o\s)?capital|\bjcp\b",
                "exclui": r"prescri|revers|reserva|adicion(al|ais) propost|receb|^dividendos adicionais",
                "coluna": "Patrimônio Líquido", "sinal": -1}}),
]
NOMES = {i: n for i, n, *_ in LINHAS}
DEMONSTRACAO = {i: d for i, _, d, *_ in LINHAS}
NATUREZA = {i: nat for i, _, _, nat, _ in LINHAS}

# (id, nome, natureza, insumos, sinais, regra) — todas são combinações lineares, para a trilha fechar
DERIVADAS = [
    ("divida_bruta", "Dívida Bruta", "saldo", ("emprestimos_cp", "emprestimos_lp"), (1, 1),
     "Empréstimos e Financiamentos circulante (2.01.04) + não circulante (2.02.01); inclui debêntures e "
     "arrendamentos quando a empresa os classifica nessas contas."),
    ("caixa_aplicacoes", "Caixa e Aplicações Financeiras (circulante)", "saldo", ("caixa", "aplicacoes_cp"), (1, 1),
     "Caixa e Equivalentes (1.01.01) + Aplicações Financeiras circulantes (1.01.02)."),
    ("divida_liquida", "Dívida Líquida", "saldo", ("divida_bruta", "caixa_aplicacoes"), (1, -1),
     "Dívida Bruta − Caixa e Aplicações (circulante)."),
    ("passivo_exigivel", "Passivo Exigível (capital de terceiros)", "saldo",
     ("passivo_circulante", "passivo_nao_circulante"), (1, 1), "Passivo Circulante + Passivo Não Circulante."),
    ("pl_controladores", "Patrimônio Líquido dos Controladores", "saldo", ("patrimonio_liquido", "nao_controladores"),
     (1, -1), "PL total (2.03) − Participação dos Não Controladores (2.03.09)."),
    ("ativo_permanente", "Ativo Permanente (Investimentos + Imobilizado + Intangível)", "saldo",
     ("investimentos", "imobilizado", "intangivel"), (1, 1, 1), "1.02.02 + 1.02.03 + 1.02.04."),
    ("ebitda", "EBITDA (Resolução CVM 156/2022)", "fluxo", ("ebit", "depreciacao_amortizacao"), (1, 1),
     "EBIT (3.05) + Depreciação, Amortização e Exaustão (DVA 7.04.01). Equivale a Lucro Líquido + IR/CS + "
     "Resultado Financeiro + D&A. Não é conta contábil padronizada; não exclui itens não recorrentes."),
    ("fcl", "Fluxo de Caixa Livre (FCO − CAPEX)", "fluxo", ("fco", "capex"), (1, -1),
     "Fluxo de Caixa Operacional (6.01) − CAPEX (aquisições identificadas em 6.02)."),
]
for _i, _n, _nat, *_ in DERIVADAS:
    NOMES[_i] = _n
    NATUREZA[_i] = _nat
    DEMONSTRACAO[_i] = "Derivada"
REGRA_DERIVADA = {d[0]: d[5] for d in DERIVADAS}

ORDEM_EXIBICAO = {
    "Balanço Patrimonial": ["ativo_total", "ativo_circulante", "caixa", "aplicacoes_cp", "contas_receber",
                            "estoques", "ativo_nao_circulante", "realizavel_lp", "investimentos", "imobilizado",
                            "intangivel", "passivo_circulante", "fornecedores", "emprestimos_cp",
                            "passivo_nao_circulante", "emprestimos_lp", "passivo_exigivel", "patrimonio_liquido",
                            "nao_controladores", "pl_controladores", "divida_bruta", "caixa_aplicacoes",
                            "divida_liquida"],
    "Demonstração do Resultado": ["receita_liquida", "custos", "lucro_bruto",
                                  "despesas_operacionais", "ebitda", "depreciacao_amortizacao", "ebit",
                                  "resultado_financeiro", "lair", "ir_cs", "lucro_liquido", "lucro_controladores"],
    "Fluxo de Caixa": ["fco", "fci", "fcf", "variacao_cambial_caixa", "variacao_caixa", "capex", "fcl",
                       "dividendos_pagos", "proventos_declarados"],
    "Referência (DVA)": ["receitas_dva"],
}


def _hierarquia_sem_duplicar(achadas: list[Linha]) -> list[Linha]:
    """Se uma conta e sua subconta casam com o padrão, fica só a de nível mais alto."""
    cods = {l.cd for l in achadas}
    return [l for l in achadas if not any(l.cd != c and l.cd.startswith(c + ".") for c in cods)]


def extrair(emp: EmpresaCVM, tipo: str, dt: str, natureza: str, ordem: str = "ÚLTIMO",
            dt_ini: str | None = None, esc: str | None = None) -> dict[str, Valor]:
    """Linhas padronizadas de UM documento (tipo, dt) para saldos ou fluxos."""
    esc = esc or emp.escopo(tipo, dt, ordem)
    doc = emp.doc(tipo, dt)
    out: dict[str, Valor] = {}
    for lid, nome, dem, nat, regra in LINHAS:
        if nat != natureza:
            continue
        ini = dt_ini if dem == "DRE" else (dt[:4] + "-01-01" if nat == "fluxo" else None)
        if ordem == "PENÚLTIMO" and nat == "fluxo" and dem != "DRE":
            ini = None
        if "conta" in regra:
            cand = emp.contas(tipo, dt, dem, esc, ordem, ini)
            por_cd = {l.cd: l for l in cand}
            l = por_cd.get(regra["conta"])
            sinal = regra.get("sinal", 1)
            if l is None and regra.get("se_zero") in por_cd:
                l2 = por_cd[regra["se_zero"]]
                out[lid] = Valor(l2.valor * sinal, f"{regra['se_zero']} (demonstração {esc} sem a conta {regra['conta']})",
                                 [_origem(doc, dem, esc, l2, sinal)])
                continue
            if l is None:
                out[lid] = Valor(None, f"conta {regra['conta']} ausente em {dem} {esc}")
                continue
            if regra.get("se_zero") and l.valor == 0 and regra["se_zero"] in por_cd:
                l2 = por_cd[regra["se_zero"]]
                if l2.valor != 0:
                    out[lid] = Valor(l2.valor * sinal,
                                     f"{regra['se_zero']} (a empresa não preenche {regra['conta']}; sem segregação de não controladores)",
                                     [_origem(doc, dem, esc, l2, sinal)])
                    continue
            if regra.get("nao_negativo") and l.valor * sinal < 0:
                out[lid] = Valor(l.valor * -sinal, f"CVM {regra['conta']} (informada com sinal trocado no documento; usado o valor absoluto)",
                                 [_origem(doc, dem, esc, l, -sinal)])
                continue
            out[lid] = Valor(l.valor * sinal, f"CVM {regra['conta']}", [_origem(doc, dem, esc, l, sinal)])
        else:
            b = regra["busca"]
            cand = emp.contas(tipo, dt, dem, esc, ordem, ini, b.get("coluna"))
            if not cand:
                out[lid] = Valor(None, f"{dem} {esc} ausente")
                continue
            inc, exc = re.compile(b["inclui"], re.I), re.compile(b["exclui"], re.I)
            achadas = [l for l in cand if l.cd.startswith(b["pai"]) and l.cd != b["pai"]
                       and inc.search(l.ds) and not exc.search(l.ds) and l.valor != 0]
            if b.get("exclui_sem_pn") and not any(int(r.get("QT_ACAO_PREF_CAP_INTEGR") or 0) for r in emp.acoes.values()):
                xp = re.compile(b["exclui_sem_pn"], re.I)
                achadas = [l for l in achadas if not xp.search(l.ds)]
            achadas = _hierarquia_sem_duplicar(achadas)
            sinal = b.get("sinal", 1)
            if not achadas:
                out[lid] = Valor(0.0, f"busca em {b['pai']}: nenhuma conta encontrada (valor zero assumido só se a demonstração existe)", [])
                continue
            out[lid] = Valor(sum(l.valor for l in achadas) * sinal,
                             f"busca por descrição em {b['pai']}: " + "; ".join(f"{l.cd} {l.ds}" for l in achadas),
                             [_origem(doc, dem, esc, l, sinal) for l in achadas])
    return out


def derivar(vals: dict[str, Valor], natureza: str) -> None:
    for lid, _nome, nat, ins, sinais, regra in DERIVADAS:
        if nat != natureza:
            continue
        xs = [vals.get(i) for i in ins]
        if any(x is None or x.v is None for x in xs):
            # não controladores ausente = zero (empresa sem participação de não controladores)
            if lid == "pl_controladores" and vals.get("patrimonio_liquido") and vals["patrimonio_liquido"].v is not None:
                vals[lid] = Valor(vals["patrimonio_liquido"].v, "PL total (2.03); sem não controladores informados",
                                  list(vals["patrimonio_liquido"].origens))
                continue
            vals[lid] = Valor(None, "insumo ausente: " + ", ".join(i for i, x in zip(ins, xs) if not x or x.v is None))
            continue
        orig = []
        for x, sg in zip(xs, sinais):
            orig += _com_fator(x.origens, sg)
        vals[lid] = Valor(sum(x.v * sg for x, sg in zip(xs, sinais)), regra, orig)


def subtrair(a: Valor, b: Valor, rotulo_a: str, rotulo_b: str) -> Valor:
    """Isola um período: acumulado maior − acumulado menor (ex.: DFP anual − ITR 9 meses)."""
    if a is None or b is None or a.v is None or b.v is None:
        return Valor(None, f"não isolável: falta {rotulo_a if not a or a.v is None else rotulo_b}")
    orig = list(a.origens) + _com_fator(b.origens, -1)
    regra = f"{rotulo_a} − {rotulo_b}"
    if len({o["escopo"] for o in orig}) > 1:
        regra += " ⚠ mistura consolidado e individual (a empresa não consolidava no período anterior)"
    return Valor(a.v - b.v, regra, orig)


def somar(vs: list[Valor], rotulo: str) -> Valor:
    if any(v is None or v.v is None for v in vs):
        return Valor(None, f"{rotulo}: falta trimestre")
    orig = []
    for v in vs:
        orig += v.origens
    return Valor(sum(v.v for v in vs), rotulo, orig)


__all__ = ["Valor", "LINHAS", "DERIVADAS", "NOMES", "NATUREZA", "DEMONSTRACAO", "ORDEM_EXIBICAO",
           "REGRA_DERIVADA", "DEMONS", "conferir_trilha", "extrair", "derivar", "subtrair", "somar"]
