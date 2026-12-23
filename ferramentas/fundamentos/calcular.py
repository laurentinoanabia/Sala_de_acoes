"""Indicadores: definição (fórmula, leitura, interpretação, observações) e cálculo.

Esta lista é a ÚNICA fonte da metodologia: o dicionário de indicadores do site e o arquivo
dados/base/dicionario_indicadores.csv são gerados a partir dela.

Convenções:
  * Indicadores de rentabilidade e eficiência usam fluxo de 12 meses (exercício ou LTM) e saldo
    MÉDIO (início e fim do período de 12 meses). Sem saldo inicial, usa o saldo final e avisa.
  * Indicadores de balanço usam o saldo do fim do período.
  * Em trimestre isolado só se calculam margens e crescimento contra o mesmo trimestre do ano
    anterior (sazonalidade); índices que pedem 12 meses usam o LTM daquele trimestre.
  * Prejuízo ou PL negativo: o índice é calculado e marcado com "‡" (leitura "maior/menor, melhor"
    não vale), como no Guia Consolidado.
"""
from __future__ import annotations

from dataclasses import dataclass, field

DIAS = 365


@dataclass
class Resultado:
    valor: float | None
    insumos: dict = field(default_factory=dict)    # nome -> (valor, referência)
    obs: list = field(default_factory=list)
    alerta: bool = False


@dataclass
class Contexto:
    """Tudo que um indicador pode usar num período."""
    rotulo: str                 # ex.: 2025, LTM 3T26, 3T26
    tipo: str                   # anual | ltm | trimestre
    fim: dict                   # saldos no fim do período (Valor)
    ini: dict | None            # saldos 12 meses antes (para médias)
    fluxo: dict                 # fluxos do período (Valor)
    fluxo_12m: dict             # fluxos de 12 meses (para DL/EBITDA em trimestre)
    fluxo_ant: dict | None      # mesmo período, 1 ano antes (crescimento)
    rotulo_ant: str | None
    rotulo_ini: str | None
    mercado: dict | None = None  # ver processar._mercado_em
    setor_obs: dict = field(default_factory=dict)


def _v(d, k):
    if d is None:
        return None
    x = d.get(k)
    return None if x is None else x.v


def _div(a, b):
    if a is None or b in (None, 0):
        return None
    return a / b


def _medio(c: Contexto, k: str, r: Resultado, nome: str):
    f, i = _v(c.fim, k), _v(c.ini, k)
    if f is None:
        return None
    if i is None:
        r.obs.append(f"{nome}: sem saldo de 12 meses antes; usado o saldo final.")
        r.insumos[f"{nome} (fim {c.rotulo})"] = f
        return f
    r.insumos[f"{nome} (início, {c.rotulo_ini})"] = i
    r.insumos[f"{nome} (fim, {c.rotulo})"] = f
    return (f + i) / 2


def _ins(r: Resultado, nome: str, v, ref: str):
    r.insumos[f"{nome} ({ref})"] = v
    return v


# --------------------------------------------------------------------------- funções de cálculo
def razao_saldo(num, den, nome_num, nome_den, pct=False):
    def f(c: Contexto):
        r = Resultado(None)
        a = num(c) if callable(num) else _ins(r, nome_num, _v(c.fim, num), c.rotulo)
        if callable(num):
            _ins(r, nome_num, a, c.rotulo)
        b = den(c) if callable(den) else _v(c.fim, den)
        _ins(r, nome_den, b, c.rotulo)
        r.valor = _div(a, b)
        return r
    return f


def margem(num, nome):
    def f(c: Contexto):
        r = Resultado(None)
        a = _ins(r, nome, _v(c.fluxo, num), c.rotulo)
        b = _ins(r, "Receita Líquida", _v(c.fluxo, "receita_liquida"), c.rotulo)
        r.valor = _div(a, b)
        if a is not None and a < 0 and num == "lucro_liquido":
            r.alerta = True
        return r
    return f


def crescimento(k, nome, base="fluxo"):
    def f(c: Contexto):
        r = Resultado(None)
        if base == "fluxo":
            a, b = _v(c.fluxo, k), _v(c.fluxo_ant, k)
        else:
            a, b = _v(c.fim, k), _v(c.ini, k)
        _ins(r, nome, a, c.rotulo)
        _ins(r, nome, b, c.rotulo_ant if base == "fluxo" else (c.rotulo_ini or "—"))
        if b is None and (c.fluxo_ant is None if base == "fluxo" else c.ini is None):
            r.obs.append("Sem o período comparável de 12 meses antes na base (a série começa em 2023).")
            return r
        if a is None or b is None:
            return r
        if b <= 0:
            r.obs.append("Base de comparação nula ou negativa: variação percentual sem leitura; veja a variação nominal.")
            r.alerta = True
            r.valor = None if b == 0 else (a - b) / abs(b)
        else:
            r.valor = a / b - 1
        r.insumos["Variação nominal (R$ mil)"] = a - b
        return r
    return f


def roe(c):
    r = Resultado(None)
    ll = _ins(r, "Lucro Líquido dos Controladores", _v(c.fluxo, "lucro_controladores"), c.rotulo)
    pl = _medio(c, "pl_controladores", r, "PL dos Controladores")
    r.valor = _div(ll, pl)
    r.alerta = (ll is not None and ll < 0) or (pl is not None and pl < 0)
    return r


def roa(c):
    r = Resultado(None)
    ll = _ins(r, "Lucro Líquido", _v(c.fluxo, "lucro_liquido"), c.rotulo)
    at = _medio(c, "ativo_total", r, "Ativo Total")
    r.valor = _div(ll, at)
    r.alerta = ll is not None and ll < 0
    return r


def roic(c):
    r = Resultado(None)
    ebit = _ins(r, "EBIT", _v(c.fluxo, "ebit"), c.rotulo)
    lair = _ins(r, "LAIR", _v(c.fluxo, "lair"), c.rotulo)
    ir = _ins(r, "IR/CS", _v(c.fluxo, "ir_cs"), c.rotulo)
    t = None
    if lair and ir is not None and lair > 0:
        t = -ir / lair
    if t is None or not (0 <= t <= 0.6):
        r.obs.append("Alíquota efetiva fora de 0–60% ou LAIR ≤ 0: usada a alíquota nominal de 34%.")
        t = 0.34
    r.insumos["Alíquota efetiva usada"] = t
    dl = _medio(c, "divida_liquida", r, "Dívida Líquida")
    pl = _medio(c, "patrimonio_liquido", r, "PL total")
    if ebit is None or dl is None or pl is None:
        return r
    r.valor = _div(ebit * (1 - t), dl + pl)
    r.alerta = ebit < 0 or (dl + pl) <= 0
    return r


def giro_ativo(c):
    r = Resultado(None)
    rec = _ins(r, "Receita Líquida", _v(c.fluxo, "receita_liquida"), c.rotulo)
    at = _medio(c, "ativo_total", r, "Ativo Total")
    r.valor = _div(rec, at)
    return r


def _prazo(saldo, nome_saldo, fluxo, nome_fluxo, absoluto=False):
    def f(c):
        r = Resultado(None)
        s = _medio(c, saldo, r, nome_saldo)
        fl = _ins(r, nome_fluxo, _v(c.fluxo, fluxo), c.rotulo)
        if fl is not None and absoluto:
            fl = abs(fl)
        r.valor = None if _div(s, fl) is None else _div(s, fl) * DIAS
        return r
    return f


def giro_estoques(c):
    r = Resultado(None)
    cu = _ins(r, "Custo dos Bens/Serviços (em módulo)", abs(_v(c.fluxo, "custos") or 0) or None, c.rotulo)
    e = _medio(c, "estoques", r, "Estoques")
    at = _v(c.fim, "ativo_total")
    if e is not None and at and e / at < 0.005:
        r.obs.append("Estoques abaixo de 0,5% do ativo: indicador não aplicável ao modelo de negócio.")
        return r
    r.valor = _div(cu, e)
    return r


def pme(c):
    g = giro_estoques(c)
    g.valor = None if not g.valor else DIAS / g.valor
    return g


def ciclo(c, financeiro=False):
    r = Resultado(None)
    a, b = pme(c), _prazo("contas_receber", "Contas a Receber", "receita_liquida", "Receita Líquida")(c)
    pe = a.valor or 0.0
    if a.valor is None:
        r.obs.append("Prazo de estocagem não aplicável: considerado zero.")
    r.insumos["Prazo médio de estocagem (dias)"] = a.valor
    r.insumos["Prazo médio de recebimento (dias)"] = b.valor
    if b.valor is None:
        return r
    r.valor = pe + b.valor
    if financeiro:
        p = _prazo("fornecedores", "Fornecedores", "custos", "Custo", absoluto=True)(c)
        r.insumos["Prazo médio de pagamento (dias)"] = p.valor
        r.valor = None if p.valor is None else r.valor - p.valor
    return r


def dl_ebitda(c):
    r = Resultado(None)
    dl = _ins(r, "Dívida Líquida", _v(c.fim, "divida_liquida"), c.rotulo)
    eb = _ins(r, "EBITDA 12 meses", _v(c.fluxo_12m, "ebitda"), c.rotulo if c.tipo != "trimestre" else f"LTM {c.rotulo}")
    r.valor = _div(dl, eb)
    r.alerta = eb is not None and eb <= 0
    return r


# ---- mercado
def _m(c, k):
    return None if not c.mercado else c.mercado.get(k)


def _mercado_razao(num, nome_num, den_fluxo=None, den_saldo=None, nome_den="", inverter=False, por_acao=False):
    def f(c):
        r = Resultado(None)
        if not c.mercado:
            r.obs.append("Sem cotação para a data de referência.")
            return r
        m = c.mercado
        r.insumos[f"Cotação ({m['data_preco']}, R$)"] = m["preco"]
        r.insumos["Ações em circulação (CVM)"] = m["acoes"]
        if num == "vm":
            a = _ins(r, "Valor de mercado (R$ mil)", m["valor_mercado"], m["data_preco"])
        elif num == "ev":
            a = _ins(r, "Enterprise Value (R$ mil)", m["ev"], m["data_preco"])
        else:
            a = _ins(r, nome_num, _v(c.fluxo_12m if num in ("lucro_controladores", "proventos_declarados") else c.fim, num), c.rotulo)
        if den_fluxo:
            b = _ins(r, nome_den, _v(c.fluxo_12m, den_fluxo), c.rotulo)
        elif den_saldo:
            b = _ins(r, nome_den, _v(c.fim, den_saldo), c.rotulo)
        else:
            b = None
        r.valor = _div(a, b)
        if por_acao:
            r.valor = _div(a, m["acoes"] / 1000.0)
        r.alerta = b is not None and b <= 0
        return r
    return f


def lpa(c):
    r = Resultado(None)
    ll = _ins(r, "Lucro dos Controladores 12m (R$ mil)", _v(c.fluxo_12m, "lucro_controladores"), c.rotulo)
    ac = c.mercado["acoes_base_atual"] if c.mercado else None
    r.insumos["Ações em circulação na base atual (após desdobramentos)" + (" ÷ ações por unit" if c.mercado and c.mercado.get("unit") else "")] = ac
    r.valor = None if ll is None or not ac else ll * 1000 / ac
    if c.mercado and c.mercado.get("unit"):
        r.obs.append(f"Valor por unit ({c.mercado['unit']} ações), comparável à cotação da unit.")
    r.alerta = ll is not None and ll < 0
    if c.mercado and c.mercado.get("fator_eventos", 1) != 1:
        r.obs.append(f"Ações do período multiplicadas por {c.mercado['fator_eventos']:.6g} (desdobramentos/bonificações posteriores) para comparar com a cotação atual.")
    return r


def vpa(c):
    r = Resultado(None)
    pl = _ins(r, "PL dos Controladores (R$ mil)", _v(c.fim, "pl_controladores"), c.rotulo)
    ac = c.mercado["acoes_base_atual"] if c.mercado else None
    r.insumos["Ações em circulação na base atual (após desdobramentos)" + (" ÷ ações por unit" if c.mercado and c.mercado.get("unit") else "")] = ac
    r.valor = None if pl is None or not ac else pl * 1000 / ac
    if c.mercado and c.mercado.get("unit"):
        r.obs.append(f"Valor por unit ({c.mercado['unit']} ações), comparável à cotação da unit.")
    r.alerta = pl is not None and pl < 0
    return r


def mercado_simples(chave, nome):
    def f(c):
        r = Resultado(None)
        if c.mercado:
            r.valor = c.mercado.get(chave)
            for k, v in (c.mercado.get("insumos_" + chave) or {}).items():
                r.insumos[k] = v
            r.obs += c.mercado.get("obs_" + chave, [])
        else:
            r.obs.append("Sem cotação para a data de referência.")
        return r
    return f


# --------------------------------------------------------------------------- catálogo
# aplica: conjunto de tipos de período (anual, ltm, trimestre)
A, L, T = "anual", "ltm", "trimestre"
INDICADORES = [
    # ---------------- A. Liquidez
    dict(id="liq_corrente", nome="Liquidez Corrente", grupo="Liquidez", un="x", aplica={A, L, T},
         formula="Ativo Circulante / Passivo Circulante", leitura="maior, melhor",
         interpretacao="Quantos reais de ativos de curto prazo existem para cada real de obrigação de curto prazo.",
         obs="Saldo do fim do período.", f=razao_saldo("ativo_circulante", "passivo_circulante", "Ativo Circulante", "Passivo Circulante")),
    dict(id="liq_seca", nome="Liquidez Seca", grupo="Liquidez", un="x", aplica={A, L, T},
         formula="(Ativo Circulante − Estoques) / Passivo Circulante", leitura="maior, melhor",
         interpretacao="Liquidez de curto prazo sem depender da venda dos estoques.",
         obs="Estoques = conta 1.01.04.",
         f=razao_saldo(lambda c: None if _v(c.fim, "ativo_circulante") is None else _v(c.fim, "ativo_circulante") - (_v(c.fim, "estoques") or 0),
                       "passivo_circulante", "Ativo Circulante − Estoques", "Passivo Circulante")),
    dict(id="liq_geral", nome="Liquidez Geral", grupo="Liquidez", un="x", aplica={A, L, T},
         formula="(Ativo Circulante + Realizável a Longo Prazo) / (Passivo Circulante + Passivo Não Circulante)",
         leitura="maior, melhor", interpretacao="Capacidade de pagar todas as obrigações com ativos que viram caixa (exclui o permanente).",
         obs="Realizável a LP = conta 1.02.01.",
         f=razao_saldo(lambda c: None if _v(c.fim, "ativo_circulante") is None else _v(c.fim, "ativo_circulante") + (_v(c.fim, "realizavel_lp") or 0),
                       "passivo_exigivel", "AC + Realizável LP", "Passivo Exigível")),
    dict(id="liq_imediata", nome="Liquidez Imediata", grupo="Liquidez", un="x", aplica={A, L, T},
         formula="(Caixa e Equivalentes + Aplicações Financeiras circulantes) / Passivo Circulante", leitura="maior, melhor",
         interpretacao="Quanto do passivo de curto prazo pode ser pago já, com o caixa disponível.",
         obs="Inclui aplicações financeiras de curto prazo (1.01.02), critério da base.",
         f=razao_saldo("caixa_aplicacoes", "passivo_circulante", "Caixa e Aplicações", "Passivo Circulante")),
    # ---------------- B. Endividamento e estrutura de capital
    dict(id="endiv_geral", nome="Endividamento Geral", grupo="Endividamento e Estrutura de Capital", un="%", aplica={A, L, T},
         formula="(Passivo Circulante + Passivo Não Circulante) / Ativo Total", leitura="menor, melhor",
         interpretacao="Parcela do ativo financiada por capital de terceiros.", obs="",
         f=razao_saldo("passivo_exigivel", "ativo_total", "Passivo Exigível", "Ativo Total")),
    dict(id="part_terceiros", nome="Participação de Capital de Terceiros", grupo="Endividamento e Estrutura de Capital", un="%", aplica={A, L, T},
         formula="(Passivo Circulante + Passivo Não Circulante) / Patrimônio Líquido", leitura="menor, melhor",
         interpretacao="Quanto a empresa usa de recursos de terceiros para cada real de capital próprio.",
         obs="PL total (inclui não controladores).",
         f=razao_saldo("passivo_exigivel", "patrimonio_liquido", "Passivo Exigível", "Patrimônio Líquido")),
    dict(id="comp_endiv", nome="Composição do Endividamento", grupo="Endividamento e Estrutura de Capital", un="%", aplica={A, L, T},
         formula="Passivo Circulante / (Passivo Circulante + Passivo Não Circulante)", leitura="menor, melhor",
         interpretacao="Quanto das obrigações vence no curto prazo.", obs="",
         f=razao_saldo("passivo_circulante", "passivo_exigivel", "Passivo Circulante", "Passivo Exigível")),
    dict(id="divida_bruta", nome="Dívida Bruta", grupo="Endividamento e Estrutura de Capital", un="R$ mil", aplica={A, L, T},
         formula="Empréstimos e Financiamentos circulante (2.01.04) + não circulante (2.02.01)", leitura="contexto",
         interpretacao="Tamanho da dívida financeira.",
         obs="Inclui debêntures e arrendamentos apenas quando a empresa os classifica nessas contas; outras obrigações financeiras (ex.: PPP, concessões) ficam fora — ver notas explicativas.",
         f=lambda c: Resultado(_v(c.fim, "divida_bruta"), {f"Dívida Bruta ({c.rotulo})": _v(c.fim, "divida_bruta")})),
    dict(id="divida_liquida", nome="Dívida Líquida", grupo="Endividamento e Estrutura de Capital", un="R$ mil", aplica={A, L, T},
         formula="Dívida Bruta − (Caixa e Equivalentes + Aplicações Financeiras circulantes)", leitura="menor, melhor",
         interpretacao="Dívida que sobraria se todo o caixa fosse usado para amortizá-la. Negativa = caixa líquido.",
         obs="Aplicações de longo prazo não são descontadas (critério conservador).",
         f=lambda c: Resultado(_v(c.fim, "divida_liquida"), {f"Dívida Bruta ({c.rotulo})": _v(c.fim, "divida_bruta"),
                                                            f"Caixa e Aplicações ({c.rotulo})": _v(c.fim, "caixa_aplicacoes")})),
    dict(id="dl_ebitda", nome="Dívida Líquida / EBITDA", grupo="Endividamento e Estrutura de Capital", un="x", aplica={A, L, T},
         formula="Dívida Líquida (fim do período) / EBITDA dos últimos 12 meses", leitura="menor, melhor",
         interpretacao="Anos de geração operacional (EBITDA) necessários para quitar a dívida líquida; base de covenants.",
         obs="EBITDA calculado pela base (CVM 156/2022), não o 'ajustado' do release; em trimestre usa o EBITDA LTM.", f=dl_ebitda),
    dict(id="perfil_divida", nome="Perfil da Dívida (curto prazo)", grupo="Endividamento e Estrutura de Capital", un="%", aplica={A, L, T},
         formula="Empréstimos e Financiamentos circulantes / Dívida Bruta", leitura="menor, melhor",
         interpretacao="Parcela da dívida financeira que vence em até 12 meses.",
         obs="Moeda e indexador da dívida estão nas notas explicativas (não padronizados na CVM).",
         f=razao_saldo("emprestimos_cp", "divida_bruta", "Empréstimos CP", "Dívida Bruta")),
    dict(id="imob_pl", nome="Imobilização do Patrimônio Líquido", grupo="Endividamento e Estrutura de Capital", un="%", aplica={A, L, T},
         formula="(Investimentos + Imobilizado + Intangível) / Patrimônio Líquido", leitura="menor, melhor",
         interpretacao="Quanto do capital próprio está aplicado no ativo permanente.",
         obs="Em concessões (saneamento) a infraestrutura fica no Intangível, o que eleva o índice por natureza.",
         f=razao_saldo("ativo_permanente", "patrimonio_liquido", "Ativo Permanente", "Patrimônio Líquido")),
    dict(id="imob_rnc", nome="Imobilização dos Recursos Não Correntes", grupo="Endividamento e Estrutura de Capital", un="%", aplica={A, L, T},
         formula="(Investimentos + Imobilizado + Intangível) / (Patrimônio Líquido + Passivo Não Circulante)", leitura="menor, melhor",
         interpretacao="Se o permanente é financiado por recursos de longo prazo (abaixo de 100% sobra recurso de LP para o giro).", obs="",
         f=razao_saldo("ativo_permanente", lambda c: None if _v(c.fim, "patrimonio_liquido") is None else _v(c.fim, "patrimonio_liquido") + (_v(c.fim, "passivo_nao_circulante") or 0),
                       "Ativo Permanente", "PL + Passivo Não Circulante")),
    # ---------------- C. Rentabilidade
    dict(id="roe", nome="ROE (Retorno sobre o PL)", grupo="Rentabilidade", un="%", aplica={A, L},
         formula="Lucro Líquido dos Controladores (12m) / PL dos Controladores médio", leitura="maior, melhor",
         interpretacao="Retorno gerado para o acionista sobre o capital próprio.",
         obs="PL médio = (início + fim) / 2.", f=roe),
    dict(id="roa", nome="ROA (Retorno sobre o Ativo)", grupo="Rentabilidade", un="%", aplica={A, L},
         formula="Lucro Líquido (12m) / Ativo Total médio", leitura="maior, melhor",
         interpretacao="Quanto cada real de ativo gera de lucro.", obs="Ativo médio = (início + fim) / 2.", f=roa),
    dict(id="roic", nome="ROIC (Retorno sobre o Capital Investido)", grupo="Rentabilidade", un="%", aplica={A, L},
         formula="EBIT × (1 − alíquota efetiva de IR/CS) / (Dívida Líquida + PL total) médio", leitura="maior, melhor",
         interpretacao="Retorno operacional, depois de impostos, sobre todo o capital investido (próprio e de terceiros); compare com o custo de capital.",
         obs="Alíquota efetiva = −IR/CS ÷ LAIR, limitada a 0–60% (fora disso, 34%). Estimativa da base, não da companhia.", f=roic),
    dict(id="margem_bruta", nome="Margem Bruta", grupo="Rentabilidade", un="%", aplica={A, L, T},
         formula="Lucro Bruto / Receita Líquida", leitura="maior, melhor",
         interpretacao="O que sobra da receita depois do custo direto.",
         obs="Saneamento: a receita e o custo de construção (ICPC 01/IFRIC 12) entram com margem próxima de zero e reduzem a margem.",
         f=margem("lucro_bruto", "Lucro Bruto")),
    dict(id="margem_ebitda", nome="Margem EBITDA", grupo="Rentabilidade", un="%", aplica={A, L, T},
         formula="EBITDA / Receita Líquida", leitura="maior, melhor",
         interpretacao="Geração operacional de caixa (antes de juros, impostos e depreciação) por real de receita.",
         obs="EBITDA da base (CVM 156/2022), sem ajustes de não recorrentes.", f=margem("ebitda", "EBITDA")),
    dict(id="margem_ebit", nome="Margem EBIT", grupo="Rentabilidade", un="%", aplica={A, L, T},
         formula="EBIT / Receita Líquida", leitura="maior, melhor",
         interpretacao="Resultado operacional por real de receita.", obs="EBIT = conta 3.05 (inclui equivalência patrimonial).",
         f=margem("ebit", "EBIT")),
    dict(id="margem_liquida", nome="Margem Líquida", grupo="Rentabilidade", un="%", aplica={A, L, T},
         formula="Lucro Líquido Consolidado / Receita Líquida", leitura="maior, melhor",
         interpretacao="Quanto da receita vira lucro.", obs="", f=margem("lucro_liquido", "Lucro Líquido")),
    dict(id="giro_ativo", nome="Giro do Ativo", grupo="Rentabilidade", un="x", aplica={A, L},
         formula="Receita Líquida (12m) / Ativo Total médio", leitura="maior, melhor",
         interpretacao="Quantas vezes o ativo 'se transforma' em receita no ano; empresas de infraestrutura giram pouco.",
         obs="Também listado em Eficiência.", f=giro_ativo),
    # ---------------- D. Eficiência operacional
    dict(id="giro_estoques", nome="Giro dos Estoques", grupo="Eficiência Operacional", un="x", aplica={A, L},
         formula="|Custo dos Bens e Serviços Vendidos| (12m) / Estoques médios", leitura="maior, melhor",
         interpretacao="Quantas vezes o estoque se renova no ano.",
         obs="Não aplicável quando os estoques são irrelevantes (< 0,5% do ativo).", f=giro_estoques),
    dict(id="pme", nome="Prazo Médio de Estocagem", grupo="Eficiência Operacional", un="dias", aplica={A, L},
         formula="365 / Giro dos Estoques", leitura="menor, melhor", interpretacao="Dias que o produto fica em estoque.",
         obs="", f=pme),
    dict(id="pmr", nome="Prazo Médio de Recebimento", grupo="Eficiência Operacional", un="dias", aplica={A, L},
         formula="Contas a Receber médias (1.01.03) / Receita Líquida (12m) × 365", leitura="menor, melhor",
         interpretacao="Dias que a empresa leva para receber dos clientes.",
         obs="Usa receita líquida (a bruta não é padronizada na DRE); contas a receber incluem tributos, o que alonga o prazo.",
         f=_prazo("contas_receber", "Contas a Receber", "receita_liquida", "Receita Líquida")),
    dict(id="pmp", nome="Prazo Médio de Pagamento", grupo="Eficiência Operacional", un="dias", aplica={A, L},
         formula="Fornecedores médios (2.01.02) / |Custo dos Bens e Serviços Vendidos| (12m) × 365", leitura="maior, melhor",
         interpretacao="Dias que a empresa leva para pagar os fornecedores.",
         obs="Aproximação: o ideal seria usar compras, que não são divulgadas de forma padronizada.",
         f=_prazo("fornecedores", "Fornecedores", "custos", "Custo", absoluto=True)),
    dict(id="ciclo_operacional", nome="Ciclo Operacional", grupo="Eficiência Operacional", un="dias", aplica={A, L},
         formula="Prazo Médio de Estocagem + Prazo Médio de Recebimento", leitura="menor, melhor",
         interpretacao="Dias entre a compra do insumo e o recebimento da venda.", obs="", f=lambda c: ciclo(c)),
    dict(id="ciclo_financeiro", nome="Ciclo Financeiro", grupo="Eficiência Operacional", un="dias", aplica={A, L},
         formula="Ciclo Operacional − Prazo Médio de Pagamento", leitura="menor, melhor",
         interpretacao="Dias em que a empresa financia a própria operação (negativo = fornecedores financiam).", obs="",
         f=lambda c: ciclo(c, financeiro=True)),
    # ---------------- E. Crescimento (e evolução)
    dict(id="cresc_receita", nome="Crescimento da Receita Líquida", grupo="Crescimento", un="%", aplica={A, L, T},
         formula="Receita Líquida do período / mesmo período do ano anterior − 1", leitura="maior, melhor",
         interpretacao="Expansão (ou retração) das vendas.",
         obs="Trimestre comparado com o mesmo trimestre do ano anterior (sazonalidade).", f=crescimento("receita_liquida", "Receita Líquida")),
    dict(id="cresc_ebitda", nome="Crescimento do EBITDA", grupo="Crescimento", un="%", aplica={A, L, T},
         formula="EBITDA do período / mesmo período do ano anterior − 1", leitura="maior, melhor",
         interpretacao="Evolução da geração operacional.", obs="", f=crescimento("ebitda", "EBITDA")),
    dict(id="cresc_ebit", nome="Crescimento do EBIT", grupo="Crescimento", un="%", aplica={A, L, T},
         formula="EBIT do período / mesmo período do ano anterior − 1", leitura="maior, melhor",
         interpretacao="Evolução do resultado operacional.", obs="", f=crescimento("ebit", "EBIT")),
    dict(id="cresc_lucro", nome="Crescimento do Lucro Líquido", grupo="Crescimento", un="%", aplica={A, L, T},
         formula="Lucro Líquido dos Controladores / mesmo período do ano anterior − 1", leitura="maior, melhor",
         interpretacao="Evolução do lucro do acionista.", obs="Base negativa: ver variação nominal.",
         f=crescimento("lucro_controladores", "Lucro dos Controladores")),
    dict(id="cresc_pl", nome="Crescimento do Patrimônio Líquido", grupo="Crescimento", un="%", aplica={A, L, T},
         formula="PL total no fim / PL total 12 meses antes − 1", leitura="maior, melhor",
         interpretacao="Acúmulo de capital próprio (lucros retidos, aumentos de capital).", obs="",
         f=crescimento("patrimonio_liquido", "Patrimônio Líquido", base="saldo")),
    dict(id="cresc_ativo", nome="Crescimento dos Ativos", grupo="Crescimento", un="%", aplica={A, L, T},
         formula="Ativo Total no fim / Ativo Total 12 meses antes − 1", leitura="contexto",
         interpretacao="Expansão da base de ativos (investimentos, aquisições).", obs="",
         f=crescimento("ativo_total", "Ativo Total", base="saldo")),
    dict(id="cresc_dl", nome="Crescimento da Dívida Líquida", grupo="Crescimento", un="%", aplica={A, L, T},
         formula="Dívida Líquida no fim / Dívida Líquida 12 meses antes − 1", leitura="menor, melhor",
         interpretacao="Ritmo de aumento do endividamento líquido; leia junto com o EBITDA.", obs="",
         f=crescimento("divida_liquida", "Dívida Líquida", base="saldo")),
    # ---------------- F. Mercado (fonte complementar de cotação)
    dict(id="preco", nome="Cotação de referência", grupo="Mercado", un="R$", aplica={A, L},
         formula="Fechamento do último pregão até a data de referência, como negociado (sem ajuste de proventos)",
         leitura="contexto", interpretacao="Preço usado nos múltiplos.", obs="Fonte complementar (Yahoo Finance), não CVM.",
         f=mercado_simples("preco", "Cotação")),
    dict(id="valor_mercado", nome="Valor de Mercado (Market Cap)", grupo="Mercado", un="R$ mil", aplica={A, L},
         formula="Cotação × ações em circulação (total − tesouraria, composição do capital na CVM)", leitura="contexto",
         interpretacao="Quanto o mercado paga pela empresa inteira.",
         obs="Ações: CVM (composição do capital do mesmo documento). Cotação: fonte complementar.",
         f=mercado_simples("valor_mercado", "Valor de mercado")),
    dict(id="ev", nome="Enterprise Value (EV)", grupo="Mercado", un="R$ mil", aplica={A, L},
         formula="Valor de Mercado + Dívida Líquida + Participação dos Não Controladores", leitura="contexto",
         interpretacao="Valor da empresa para todos os financiadores (acionistas e credores).", obs="",
         f=mercado_simples("ev", "EV")),
    dict(id="lpa", nome="LPA (Lucro por Ação)", grupo="Mercado", un="R$", aplica={A, L},
         formula="Lucro Líquido dos Controladores (12m) / ações em circulação", leitura="maior, melhor",
         interpretacao="Lucro que cabe a cada ação.",
         obs="Ações na base atual (ajustadas por desdobramentos/bonificações posteriores) para comparar períodos; o LPA oficial da DRE (3.99) usa a média ponderada de ações do período.",
         f=lpa),
    dict(id="vpa", nome="VPA (Valor Patrimonial por Ação)", grupo="Mercado", un="R$", aplica={A, L},
         formula="PL dos Controladores / ações em circulação", leitura="contexto",
         interpretacao="Patrimônio contábil por ação.", obs="Ações na base atual.", f=vpa),
    dict(id="p_l", nome="P/L", grupo="Mercado", un="x", aplica={A, L},
         formula="Valor de Mercado / Lucro Líquido dos Controladores (12m)", leitura="menor, melhor",
         interpretacao="Anos de lucro atual para 'pagar' o preço.", obs="Equivale a Preço / LPA.",
         f=_mercado_razao("vm", "", den_fluxo="lucro_controladores", nome_den="Lucro dos Controladores 12m")),
    dict(id="p_vp", nome="P/VP", grupo="Mercado", un="x", aplica={A, L},
         formula="Valor de Mercado / PL dos Controladores", leitura="menor, melhor (comprador)",
         interpretacao="Quanto o mercado paga por real de patrimônio contábil.", obs="",
         f=_mercado_razao("vm", "", den_saldo="pl_controladores", nome_den="PL dos Controladores")),
    dict(id="ev_ebitda", nome="EV/EBITDA", grupo="Mercado", un="x", aplica={A, L},
         formula="Enterprise Value / EBITDA (12m)", leitura="menor, melhor",
         interpretacao="Múltiplo operacional, neutro à estrutura de capital.", obs="",
         f=_mercado_razao("ev", "", den_fluxo="ebitda", nome_den="EBITDA 12m")),
    dict(id="ev_ebit", nome="EV/EBIT", grupo="Mercado", un="x", aplica={A, L},
         formula="Enterprise Value / EBIT (12m)", leitura="menor, melhor", interpretacao="Como o EV/EBITDA, mas descontando a depreciação.",
         obs="", f=_mercado_razao("ev", "", den_fluxo="ebit", nome_den="EBIT 12m")),
    dict(id="p_sr", nome="P/SR (PSR)", grupo="Mercado", un="x", aplica={A, L},
         formula="Valor de Mercado / Receita Líquida (12m)", leitura="menor, melhor (comprador)",
         interpretacao="Quanto o mercado paga por real de receita; útil quando há prejuízo.", obs="",
         f=_mercado_razao("vm", "", den_fluxo="receita_liquida", nome_den="Receita Líquida 12m")),
    dict(id="dy", nome="Dividend Yield (caixa)", grupo="Mercado", un="%", aplica={A, L},
         formula="Dividendos e JCP pagos aos acionistas (12m, DFC 6.03) / Valor de Mercado", leitura="maior, melhor",
         interpretacao="Retorno em proventos efetivamente pagos sobre o valor de mercado. Critério padrão da base.",
         obs="Regime de caixa, como o DY de sites e corretoras (que usam proventos pagos por ação). Linhas de "
             "dividendos pagos a não controladores das controladas são excluídas. Por ser caixa, um provento "
             "declarado em dezembro e pago em janeiro entra no ano seguinte.",
         f=lambda c: _inverso(_mercado_razao("vm", "", den_fluxo="dividendos_pagos", nome_den="Dividendos e JCP pagos 12m")(c))),
    dict(id="dy_declarado", nome="Dividend Yield (competência)", grupo="Mercado", un="%", aplica={A, L},
         formula="Dividendos e JCP declarados (12m, DMPL) / Valor de Mercado", leitura="maior, melhor",
         interpretacao="Proventos atribuídos ao período em que foram declarados (referência ao DY pelo caixa).",
         obs="Regime de competência (declarados na DMPL, coluna dos controladores).",
         f=lambda c: _inverso(_mercado_razao("vm", "", den_fluxo="proventos_declarados", nome_den="Proventos declarados 12m")(c))),
    dict(id="payout", nome="Payout", grupo="Mercado", un="%", aplica={A, L},
         formula="Dividendos e JCP declarados (12m, DMPL) / Lucro Líquido dos Controladores (12m)", leitura="contexto",
         interpretacao="Parcela do lucro distribuída. Acima de 100% = distribuição maior que o lucro.",
         obs="Dado 100% CVM (não depende de cotação).",
         f=lambda c: _payout(c)),
    dict(id="beta", nome="Beta (2 anos, semanal, vs. Ibovespa)", grupo="Mercado", un="x", aplica={A, L},
         formula="cov(retornos semanais da ação, do Ibovespa) / var(retornos semanais do Ibovespa), 104 semanas até a data",
         leitura="contexto", interpretacao="Sensibilidade da ação ao mercado: 1 = acompanha o índice; abaixo de 1 = defensiva.",
         obs="Cálculo próprio com fechamentos ajustados (fonte complementar).", f=mercado_simples("beta", "Beta")),
    dict(id="retorno_12m", nome="Valorização em 12 meses", grupo="Mercado", un="%", aplica={A, L},
         formula="Fechamento ajustado na data / fechamento ajustado 12 meses antes − 1", leitura="contexto",
         interpretacao="Retorno total aproximado (preço + proventos reinvestidos).", obs="Fonte complementar.",
         f=mercado_simples("retorno_12m", "Retorno 12m")),
]
POR_ID = {i["id"]: i for i in INDICADORES}


def _inverso(r: Resultado) -> Resultado:
    # DY = proventos / VM: a função genérica calcula VM / proventos
    prov = [v for k, v in r.insumos.items() if k.startswith(("Dividendos", "Proventos"))]
    if not r.valor and prov and prov[0] == 0 and any(k.startswith("Valor de mercado") and v for k, v in r.insumos.items()):
        r.valor = 0.0  # nenhum provento no período (ex.: empresa que só recompra ações)
        r.alerta = False
        r.obs.append("Nenhum provento no período (DY zero).")
        return r
    r.valor = None if not r.valor else 1 / r.valor
    return r


def _payout(c):
    r = Resultado(None)
    pv = _ins(r, "Proventos declarados 12m", _v(c.fluxo_12m, "proventos_declarados"), c.rotulo)
    ll = _ins(r, "Lucro dos Controladores 12m", _v(c.fluxo_12m, "lucro_controladores"), c.rotulo)
    r.valor = _div(pv, ll)
    r.alerta = ll is not None and ll < 0
    return r


def calcular(c: Contexto) -> dict[str, Resultado]:
    out = {}
    for ind in INDICADORES:
        if c.tipo not in ind["aplica"]:
            continue
        try:
            r = ind["f"](c)
        except Exception as e:  # noqa: BLE001
            r = Resultado(None, obs=[f"erro de cálculo: {e}"])
        if r.valor is None and not r.obs:
            faltam = [k for k, v in r.insumos.items() if v is None]
            r.obs.append("Não calculável: falta " + ", ".join(faltam) if faltam else "Não calculável.")
        out[ind["id"]] = r
    return out
