"""Monta a base de uma ou mais empresas: períodos, demonstrações padronizadas, indicadores,
mercado, conferências e saídas (CSV para auditoria, JSON para o site).

Períodos:
  anual       exercícios encerrados (DFP): 2023, 2024, 2025
  trimestre   trimestres isolados: 1T a 3T vêm do ITR (DRE direto; DFC, DVA e DMPL por diferença
              de acumulados); 4T = DFP do ano − ITR de 9 meses
  ltm         últimos 12 meses no fim de cada trimestre = soma dos 4 trimestres isolados
"""
from __future__ import annotations

import csv
import json
import math
from collections import defaultdict
from datetime import date, timedelta
from pathlib import Path

import yaml

from .calcular import INDICADORES, Contexto, calcular
from .comum import BASE, CONFIG, CVM, MERCADO, RAIZ, agora_iso, carteira, escrever_csv, ler_csv
from .cvm import EmpresaCVM
from .padronizar import (conferir_trilha, DEMONSTRACAO, NATUREZA, NOMES, ORDEM_EXIBICAO, Valor, derivar, extrair, somar,
                         subtrair)

FIM_TRI = {1: "03-31", 2: "06-30", 3: "09-30", 4: "12-31"}
INI_TRI = {1: "01-01", 2: "04-01", 3: "07-01", 4: "10-01"}
CHAVES_CONFERENCIA = ["receita_liquida", "ebit", "lucro_liquido", "ativo_total", "patrimonio_liquido",
                      "emprestimos_cp", "emprestimos_lp", "fco"]


def rot_tri(ano: int, q: int) -> str:
    return f"{q}T{str(ano)[2:]}"


def data_br(iso: str) -> str:
    return f"{iso[8:10]}/{iso[5:7]}/{iso[:4]}"


class Base:
    def __init__(self, ticker: str, cad: dict, cfg: dict):
        self.ticker = ticker
        self.cad = cad
        self.cfg = cfg or {}
        self.emp = EmpresaCVM(cad["cnpj"])
        self.alertas: list[dict] = []
        self.reapres: list[dict] = []
        self.saldos: dict[str, dict] = {}
        self.ytd: dict[str, dict] = {}
        self.tri: dict[str, dict] = {}      # rótulo -> fluxos isolados
        self.tri_fim: dict[str, str] = {}   # rótulo -> data fim
        self.anual: dict[int, dict] = {}
        self.anual_comp: dict[int, dict] = {}   # exercício anterior ao início da série (comparativo)
        self.ltm: dict[str, dict] = {}

    def alerta(self, nivel: str, periodo: str, tema: str, msg: str):
        self.alertas.append({"ticker": self.ticker, "nivel": nivel, "periodo": periodo, "tema": tema, "mensagem": msg})

    # ------------------------------------------------------------------ períodos
    def montar(self) -> None:
        e = self.emp
        datas = sorted({dt for (_t, dt) in e.docs})
        if not datas:
            self.alerta("erro", "—", "dados", "Nenhum documento DFP/ITR encontrado para o CNPJ.")
            return
        # saldo inicial de 2022 (comparativo da DFP 2023)
        primeira_dfp = min((dt for (t, dt) in e.docs if t == "DFP"), default=None)
        if primeira_dfp:
            ant = f"{int(primeira_dfp[:4]) - 1}-12-31"
            s = extrair(e, "DFP", primeira_dfp, "saldo", ordem="PENÚLTIMO")
            derivar(s, "saldo")
            vistos = set()
            for v in s.values():
                for o in v.origens:
                    if id(o) not in vistos:
                        o["documento"] += " (coluna comparativa)"
                        vistos.add(id(o))
            self.saldos[ant] = s
            # fluxos do exercício anterior (comparativo da primeira DFP): só como base de crescimento
            fc = extrair(e, "DFP", primeira_dfp, "fluxo", ordem="PENÚLTIMO", dt_ini=f"{int(ant[:4])}-01-01")
            derivar(fc, "fluxo")
            vistos = set()
            for v in fc.values():
                for o in v.origens:
                    if id(o) not in vistos and "comparativa" not in o["documento"]:
                        o["documento"] += " (coluna comparativa)"
                        vistos.add(id(o))
            self.anual_comp = {int(ant[:4]): fc}
        for (t, dt) in sorted(e.docs, key=lambda k: k[1]):
            if (t == "DFP") != dt.endswith("12-31"):
                continue
            if not any(k[0] == t and k[1] == dt for k in e.linhas):
                self.alerta("aviso", data_br(dt), "dados", f"{t} {data_br(dt)} listado no índice da CVM sem demonstrações nos arquivos.")
                continue
            if e.escopo(t, dt) == "ind":
                self.alerta("aviso", data_br(dt), "escopo", f"{t} {data_br(dt)}: sem demonstrações consolidadas com valores; usada a individual. "
                            "Compare com cuidado com períodos consolidados.")
            s = extrair(e, t, dt, "saldo")
            derivar(s, "saldo")
            self.saldos[dt] = s
            f = extrair(e, t, dt, "fluxo", dt_ini=dt[:4] + "-01-01")
            self.ytd[dt] = f
        # trimestres isolados
        anos = sorted({int(d[:4]) for d in self.ytd})
        for a in anos:
            for q in (1, 2, 3, 4):
                dt = f"{a}-{FIM_TRI[q]}"
                if dt not in self.ytd:
                    continue
                r = rot_tri(a, q)
                iso: dict[str, Valor] = {}
                base_ytd = self.ytd[dt]
                if q == 1:
                    iso = {k: v for k, v in base_ytd.items()}
                    regra_q = None
                else:
                    ant = f"{a}-{FIM_TRI[q - 1]}"
                    prev = self.ytd.get(ant)
                    rot_a = "DFP " + str(a) if q == 4 else f"ITR {rot_tri(a, q)} acumulado"
                    rot_b = f"ITR {rot_tri(a, q - 1)} acumulado"
                    direto = {} if q == 4 else extrair(self.emp, "ITR", dt, "fluxo", dt_ini=f"{a}-{INI_TRI[q]}")
                    for k, v in base_ytd.items():
                        if DEMONSTRACAO.get(k) == "DRE" and q != 4 and k in direto and direto[k].v is not None:
                            iso[k] = direto[k]
                            iso[k].regra = iso[k].regra + " (trimestre, ITR)"
                        else:
                            iso[k] = subtrair(v, prev.get(k) if prev else None, rot_a, rot_b)
                derivar(iso, "fluxo")
                mist = sorted({NOMES[k] for k, v in iso.items() if "⚠ mistura" in (v.regra or "") and k in NOMES})
                if mist:
                    self.alerta("aviso", r, "escopo", "Trimestre isolado por diferença entre documento consolidado e individual "
                                f"({', '.join(mist[:4])}{'…' if len(mist) > 4 else ''}): valor aproximado.")
                self.tri[r] = iso
                self.tri_fim[r] = dt
            if f"{a}-12-31" in self.ytd:
                an = dict(self.ytd[f"{a}-12-31"])
                derivar(an, "fluxo")
                self.anual[a] = an
        for dt, f in self.ytd.items():
            derivar(f, "fluxo")
        # LTM
        rots = sorted(self.tri, key=lambda r: self.tri_fim[r])
        for i, r in enumerate(rots):
            if i < 3:
                continue
            ult4 = rots[i - 3:i + 1]
            datas4 = [self.tri_fim[x] for x in ult4]
            # exige 4 trimestres consecutivos
            if date.fromisoformat(datas4[-1]) - date.fromisoformat(datas4[0]) > timedelta(days=280):
                continue
            ltm = {}
            for k in self.tri[r]:
                ltm[k] = somar([self.tri[x].get(k) for x in ult4], "soma de " + " + ".join(ult4))
            self.ltm[r] = ltm

    # ------------------------------------------------------------------ conferências
    def conferir(self) -> None:
        tol = 2.0  # R$ mil (arredondamento)
        for dt, s in self.saldos.items():
            at, pp = s.get("ativo_total"), s.get("passivo_e_pl")
            if at and pp and at.v is not None and pp.v is not None and abs(at.v - pp.v) > tol:
                self.alerta("erro", data_br(dt), "consistência", f"Ativo total ({at.v:,.0f}) ≠ Passivo + PL ({pp.v:,.0f}).")
            ac, anc = s.get("ativo_circulante"), s.get("ativo_nao_circulante")
            if at and ac and anc and None not in (at.v, ac.v, anc.v) and abs(ac.v + anc.v - at.v) > tol:
                self.alerta("erro", data_br(dt), "consistência", "AC + ANC ≠ Ativo total.")
            pc, pnc, pl = s.get("passivo_circulante"), s.get("passivo_nao_circulante"), s.get("patrimonio_liquido")
            if pp and None not in (pp.v, pc.v, pnc.v, pl.v) and abs(pc.v + pnc.v + pl.v - pp.v) > tol:
                self.alerta("erro", data_br(dt), "consistência", "PC + PNC + PL ≠ Passivo total.")
            for k in ("ativo_total", "passivo_circulante", "patrimonio_liquido", "emprestimos_cp", "emprestimos_lp"):
                if s.get(k) is None or s[k].v is None:
                    self.alerta("aviso", data_br(dt), "dados ausentes", f"{NOMES[k]}: {s[k].regra if s.get(k) else 'ausente'}.")
            if pl and pl.v is not None and pl.v < 0:
                self.alerta("aviso", data_br(dt), "leitura", "PL negativo (passivo a descoberto): índices sobre o PL marcados com ‡.")
        for dt, f in self.ytd.items():
            rot = data_br(dt)
            rl, cu, lb = f.get("receita_liquida"), f.get("custos"), f.get("lucro_bruto")
            if None not in (rl and rl.v, cu and cu.v, lb and lb.v) and abs(rl.v + cu.v - lb.v) > tol:
                self.alerta("erro", rot, "consistência", "Receita + Custos ≠ Lucro Bruto.")
            partes = [f.get(k) for k in ("fco", "fci", "fcf", "variacao_cambial_caixa")]
            vc = f.get("variacao_caixa")
            if vc and vc.v is not None and all(p is not None for p in partes[:3]) and all(p.v is not None for p in partes[:3]):
                soma = sum(p.v for p in partes if p is not None and p.v is not None)
                if abs(soma - vc.v) > tol:
                    self.alerta("erro", rot, "consistência", f"FCO + FCI + FCF + câmbio ({soma:,.0f}) ≠ variação de caixa ({vc.v:,.0f}).")
            da, dad = f.get("depreciacao_amortizacao"), f.get("da_dfc")
            if da and da.v is None:
                self.alerta("aviso", rot, "EBITDA", "DVA sem depreciação (7.04.01): EBITDA não calculado.")
            elif da and dad and dad.v and da.v and abs(da.v / dad.v - 1) > 0.02:
                self.alerta("info", rot, "EBITDA",
                            f"D&A da DVA ({da.v:,.0f}) difere da D&A identificada na DFC ({dad.v:,.0f}) em "
                            f"{(da.v / dad.v - 1) * 100:+.1f}%. A base usa a DVA; a diferença costuma vir de amortizações classificadas em outras linhas.")
            cx = f.get("capex")
            if cx and cx.v in (0, None):
                self.alerta("aviso", rot, "CAPEX", "Nenhuma conta de CAPEX identificada em 6.02: FCL não confiável; ajustar a regra em config/empresas.yaml.")
        for (t, dt), d in self.emp.docs.items():
            if len(d.versoes) > 1:
                vs = sorted(d.versoes)
                self.alerta("info", data_br(dt), "reapresentação",
                            f"{t} {data_br(dt)} tem {len(vs)} versões entregues à CVM ("
                            + ", ".join(f"v{v} em {data_br(rec)}" for v, _i, rec, _l in vs) + f"). A base usa a v{d.versao}.")
        self._comparativos()
        self._acoes()

    def _comparativos(self) -> None:
        """Compara o valor original de cada período com o comparativo (PENÚLTIMO) de documentos posteriores."""
        e = self.emp
        for (t, dt) in e.docs:
            if (t == "DFP") != dt.endswith("12-31") or (t, dt, "BPA", e.escopo(t, dt)) not in e.linhas:
                continue
            a = int(dt[:4])
            # saldos: comparativo é sempre o 31/12 anterior
            ref = f"{a - 1}-12-31"
            if ref in self.saldos:
                comp = extrair(e, t, dt, "saldo", ordem="PENÚLTIMO")
                self._compara(self.saldos[ref], comp, f"saldo em {data_br(ref)}", f"{t} {data_br(dt)}")
            # fluxos
            if t == "DFP" and (a - 1) in self.anual:
                comp = extrair(e, t, dt, "fluxo", ordem="PENÚLTIMO", dt_ini=f"{a - 1}-01-01")
                self._compara(self.anual[a - 1], comp, f"exercício {a - 1}", f"DFP {a}")
            elif t == "ITR":
                q = [k for k, v in FIM_TRI.items() if dt.endswith(v)][0]
                r_ant = rot_tri(a - 1, q)
                if r_ant in self.tri:
                    comp = extrair(e, t, dt, "fluxo", ordem="PENÚLTIMO", dt_ini=f"{a - 1}-{INI_TRI[q]}")
                    self._compara({k: v for k, v in self.tri[r_ant].items() if DEMONSTRACAO.get(k) == "DRE"},
                                  {k: v for k, v in comp.items() if DEMONSTRACAO.get(k) == "DRE"},
                                  f"trimestre {r_ant}", f"ITR {rot_tri(a, q)}")

    def _compara(self, orig: dict, comp: dict, periodo: str, doc_novo: str) -> None:
        for k in CHAVES_CONFERENCIA:
            o, c = orig.get(k), comp.get(k)
            if not o or not c or o.v is None or c.v is None or not o.origens or not c.origens:
                continue
            if o.origens[0]["escopo"] != c.origens[0]["escopo"]:
                continue  # mudança de escopo (individual -> consolidado), não reapresentação
            if abs(o.v - c.v) > max(2.0, abs(o.v) * 0.001):
                doc_orig = o.origens[0]["documento"] if o.origens else ""
                self.reapres.append({"ticker": self.ticker, "periodo": periodo, "linha": NOMES[k],
                                     "valor_original": round(o.v, 2), "documento_original": doc_orig,
                                     "valor_reapresentado": round(c.v, 2), "documento_comparativo": doc_novo,
                                     "diferenca": round(c.v - o.v, 2),
                                     "diferenca_pct": round((c.v / o.v - 1) * 100, 2) if o.v else ""})
        if any(r["periodo"] == periodo and r["documento_comparativo"] == doc_novo for r in self.reapres):
            self.alerta("aviso", periodo, "reapresentação",
                        f"{doc_novo} reapresenta valores de {periodo} (ver reapresentacoes.csv). A base mantém o valor do documento original do período.")

    # ------------------------------------------------------------------ ações e mercado
    def _acoes(self) -> None:
        self.acoes = {}
        for dt, r in sorted(self.emp.acoes.items()):
            tot = int(r["QT_ACAO_TOTAL_CAP_INTEGR"] or 0)
            tes = int(r["QT_ACAO_TOTAL_TESOURO"] or 0)
            self.acoes[dt] = {"on": int(r["QT_ACAO_ORDIN_CAP_INTEGR"] or 0) - int(r["QT_ACAO_ORDIN_TESOURO"] or 0),
                              "pn": int(r["QT_ACAO_PREF_CAP_INTEGR"] or 0) - int(r["QT_ACAO_PREF_TESOURO"] or 0),
                              "total": tot, "tesouraria": tes, "circulacao": tot - tes, "arquivo": r["_arquivo"],
                              "versao": r["VERSAO"]}
        self.precos, self.eventos = {}, []
        classes = self.cfg.get("classes") or {"ON" if self.ticker[-1] == "3" else "PN": self.ticker}
        self.classes = classes
        for cls, tk in classes.items():
            p = MERCADO / "precos" / f"{tk}.csv"
            if p.exists():
                self.precos[cls] = [(r["data"], float(r["fechamento"]), float(r["fechamento_ajustado"] or 0)) for r in ler_csv(p)]
        tk0 = list(classes.values())[0]
        pe = MERCADO / "eventos" / f"{tk0}.csv"
        if pe.exists():
            for r in ler_csv(pe):
                if r["tipo"].startswith("desdobramento"):
                    n, d = r["valor"].split(":")
                    self.eventos.append((r["data"], float(n) / float(d)))
        ib = MERCADO / "precos" / "IBOV.csv"
        self.ibov = [(r["data"], float(r["fechamento_ajustado"] or r["fechamento"])) for r in ler_csv(ib)] if ib.exists() else []
        # conferência: variação de ações na CVM x eventos da fonte de cotação
        datas = sorted(self.acoes)
        for d0, d1 in zip(datas, datas[1:]):
            a0, a1 = self.acoes[d0]["total"], self.acoes[d1]["total"]
            if not a0:
                continue
            fat = math.prod(f for (d, f) in self.eventos if d0 < d <= d1)
            if abs((a1 / a0) / fat - 1) > 0.005:
                self.alerta("info", data_br(d1), "ações",
                            f"Total de ações mudou de {a0:,} para {a1:,} ({(a1 / a0 - 1) * 100:+.2f}%) entre {data_br(d0)} e {data_br(d1)}"
                            + (f"; desdobramentos/bonificações informados explicam {(fat - 1) * 100:+.2f}%" if fat != 1 else "")
                            + ". Diferença = emissão, cancelamento ou erro: conferir fato relevante.")
            elif fat != 1:
                self.alerta("info", data_br(d1), "ações",
                            f"Desdobramento/bonificação entre {data_br(d0)} e {data_br(d1)} (fator {fat:.6g}) confirmado pela composição do capital na CVM.")

    def _fator_apos(self, d: str) -> float:
        return math.prod(f for (de, f) in self.eventos if de > d)

    def _preco_em(self, cls: str, d: str):
        serie = self.precos.get(cls) or []
        ult = None
        for x in serie:
            if x[0] <= d:
                ult = x
            else:
                break
        return ult

    def mercado_em(self, d: str, dt_acoes: str, fim: dict) -> dict | None:
        """Mercado na data d com ações da composição do capital em dt_acoes."""
        ac = self.acoes.get(dt_acoes)
        if not ac or not self.precos:
            return None
        vm, insumos, obs = 0.0, {}, []
        data_preco, preco_ref = None, None
        for cls, tk in self.classes.items():
            px = self._preco_em(cls, d)
            if px is None:
                return None
            fator = self._fator_apos(px[0])
            preco_negociado = px[1] * fator
            q = ac["on"] if cls == "ON" else ac["pn"]
            vm += preco_negociado * q / 1000.0
            insumos[f"Cotação {tk} em {data_br(px[0])} (R$, como negociado)"] = round(preco_negociado, 4)
            insumos[f"Ações {cls} em circulação (CVM, {data_br(dt_acoes)})"] = q
            if fator != 1:
                obs.append(f"Cotação da fonte ({px[1]:.4f}) já vinha ajustada por eventos posteriores; multiplicada por {fator:.6g} para voltar ao preço negociado na data.")
            data_preco, preco_ref = data_br(px[0]), preco_negociado
        outras = {"ON", "PN"} - set(self.classes)
        for cls in outras:
            q = ac["on"] if cls == "ON" else ac["pn"]
            if q:
                obs.append(f"{q:,} ação(ões) {cls} sem negociação/cotação na base (ex.: ação especial do Estado) ficaram fora do valor de mercado.")
        dl = fim.get("divida_liquida").v if fim.get("divida_liquida") else None
        nc = fim.get("nao_controladores").v if fim.get("nao_controladores") and fim["nao_controladores"].v is not None else 0.0
        ev = None if dl is None else vm + dl + nc
        fator_ac = self._fator_apos(dt_acoes)
        m = {"data_preco": data_preco, "preco": preco_ref, "acoes": sum(ac[c.lower()] for c in self.classes),
             "acoes_base_atual": sum(ac[c.lower()] for c in self.classes) * fator_ac, "fator_eventos": fator_ac,
             "valor_mercado": vm, "ev": ev,
             "insumos_preco": insumos, "obs_preco": obs,
             "insumos_valor_mercado": dict(insumos), "obs_valor_mercado": obs,
             "insumos_ev": {"Valor de mercado (R$ mil)": vm, "Dívida Líquida (R$ mil)": dl, "Não controladores (R$ mil)": nc}}
        b, nb = self._beta(d)
        m["beta"], m["insumos_beta"] = b, {"Semanas usadas": nb, "Índice": "Ibovespa (^BVSP)"}
        if nb and nb < 52:
            m["obs_beta"] = ["Menos de 52 semanas de histórico: beta não calculado."]
            m["beta"] = None
        r12, i12 = self._retorno(d)
        m["retorno_12m"], m["insumos_retorno_12m"] = r12, i12
        return m

    def _semanal(self, serie, d):
        out = {}
        for x in serie:
            if x[0] > d:
                break
            dd = date.fromisoformat(x[0])
            out[dd.isocalendar()[:2]] = x[-1]
        return [out[k] for k in sorted(out)]

    def _beta(self, d):
        cls = list(self.classes)[0]
        a = self._semanal([(x[0], x[2]) for x in self.precos.get(cls, [])], d)
        b = self._semanal(self.ibov, d)
        n = min(len(a), len(b), 105)
        if n < 10:
            return None, 0
        a, b = a[-n:], b[-n:]
        ra = [a[i] / a[i - 1] - 1 for i in range(1, n)]
        rb = [b[i] / b[i - 1] - 1 for i in range(1, n)]
        ma, mb = sum(ra) / len(ra), sum(rb) / len(rb)
        cov = sum((x - ma) * (y - mb) for x, y in zip(ra, rb)) / (len(ra) - 1)
        var = sum((y - mb) ** 2 for y in rb) / (len(rb) - 1)
        return (cov / var if var else None), len(ra)

    def _retorno(self, d):
        cls = list(self.classes)[0]
        s = self.precos.get(cls, [])
        fim = self._preco_em(cls, d)
        ini_d = (date.fromisoformat(d) - timedelta(days=365)).isoformat()
        ini = self._preco_em(cls, ini_d)
        if not fim or not ini or ini[0] < s[0][0] or not ini[2]:
            return None, {}
        return fim[2] / ini[2] - 1, {f"Fechamento ajustado em {data_br(ini[0])}": round(ini[2], 4),
                                     f"Fechamento ajustado em {data_br(fim[0])}": round(fim[2], 4)}

    # ------------------------------------------------------------------ indicadores
    def contextos(self) -> list[Contexto]:
        cs = []
        obs = self.cfg.get("observacoes_setor") or {}
        for a in sorted(self.anual):
            fim = self.saldos.get(f"{a}-12-31")
            ini = self.saldos.get(f"{a - 1}-12-31")
            ant = self.anual.get(a - 1) or self.anual_comp.get(a - 1)
            rot_ant = str(a - 1) if (a - 1) in self.anual else (f"{a - 1} (comparativo da DFP {a})" if ant else None)
            cs.append(Contexto(str(a), "anual", fim, ini, self.anual[a], self.anual[a], ant, rot_ant, f"31/12/{a - 1}" if ini else None,
                               self.mercado_em(f"{a}-12-31", f"{a}-12-31", fim), obs))
        rots = sorted(self.tri, key=lambda r: self.tri_fim[r])
        for r in rots:
            dt = self.tri_fim[r]
            a, q = int(dt[:4]), int(r[0])
            dt_ant = f"{a - 1}-{FIM_TRI[q]}"
            r_ant = rot_tri(a - 1, q)
            fim, ini = self.saldos.get(dt), self.saldos.get(dt_ant)
            cs.append(Contexto(r, "trimestre", fim, ini, self.tri[r], self.ltm.get(r, {}), self.tri.get(r_ant),
                               r_ant if r_ant in self.tri else None, data_br(dt_ant) if ini else None, None, obs))
            if r in self.ltm:
                cs.append(Contexto(f"LTM {r}", "ltm", fim, ini, self.ltm[r], self.ltm[r], self.ltm.get(r_ant),
                                   f"LTM {r_ant}" if r_ant in self.ltm else None, data_br(dt_ant) if ini else None,
                                   self.mercado_em(dt, dt, fim), obs))
        # valuation atual: último LTM com a cotação mais recente
        if rots and rots[-1] in self.ltm and self.precos:
            r = rots[-1]
            dt = self.tri_fim[r]
            ult = max(x[0] for s in self.precos.values() for x in s)
            m = self.mercado_em(ult, dt, self.saldos[dt])
            if m:
                a, q = int(dt[:4]), int(r[0])
                dt_ant = f"{a - 1}-{FIM_TRI[q]}"
                c = Contexto(f"Atual ({data_br(ult)})", "ltm", self.saldos[dt], self.saldos.get(dt_ant), self.ltm[r],
                             self.ltm[r], None, None, data_br(dt_ant), m, obs)
                c.base_contabil = f"LTM {r}"
                cs.append(c)
        return cs


# --------------------------------------------------------------------------- saídas
def _orig_txt(v: Valor) -> str:
    return " | ".join(f"{'+' if o['fator'] > 0 else '−'} [{o['documento']} · {o['demonstracao']} {o['escopo']} · {o['conta']} {o['descricao']}"
                      + (f" · coluna {o['coluna']}" if o.get("coluna") else "") + " = " + f"{o['valor_cvm']:,.0f}".replace(",", ".") + "]"
                      for o in v.origens)


def _docs_txt(v: Valor) -> str:
    return " | ".join(sorted({f"{o['documento']}: {o['link']}" for o in v.origens if o.get("link")}))


def salvar(b: Base, quando: str) -> dict:
    pasta = BASE / b.ticker
    pasta.mkdir(parents=True, exist_ok=True)
    linhas = []

    def add(tipo, periodo, dt_ini, dt_fim, vals):
        for k, v in vals.items():
            if k not in NOMES or k == "da_dfc":
                continue
            if not conferir_trilha(v):
                b.alerta("erro", periodo, "trilha", f"{NOMES[k]}: soma das contas de origem não fecha com o valor.")
            linhas.append({"ticker": b.ticker, "cnpj": b.cad["cnpj"], "cd_cvm": b.cad["cd_cvm"], "tipo_periodo": tipo,
                           "periodo": periodo, "dt_ini": dt_ini, "dt_fim": dt_fim, "linha": k, "nome": NOMES[k],
                           "demonstracao": DEMONSTRACAO[k], "valor_r_mil": "" if v.v is None else round(v.v, 2),
                           "regra": v.regra, "contas_origem": _orig_txt(v), "documentos": _docs_txt(v),
                           "data_extracao": b.cad.get("data_extracao", "")})

    for dt, s in sorted(b.saldos.items()):
        add("saldo", data_br(dt), "", dt, s)
    for a, f in sorted(b.anual_comp.items()):
        add("anual_comparativo", str(a), f"{a}-01-01", f"{a}-12-31", f)
    for a, f in sorted(b.anual.items()):
        add("anual", str(a), f"{a}-01-01", f"{a}-12-31", f)
    for r in sorted(b.tri, key=lambda r: b.tri_fim[r]):
        dt = b.tri_fim[r]
        add("trimestre", r, dt[:5] + INI_TRI[int(r[0])], dt, b.tri[r])
        if r in b.ltm:
            add("ltm", f"LTM {r}", "", dt, b.ltm[r])
    campos = list(linhas[0].keys()) if linhas else []
    escrever_csv(pasta / "demonstracoes.csv", linhas, campos)

    ind_linhas = []
    resultados = []
    for c in b.contextos():
        res = calcular(c)
        for ind in INDICADORES:
            if ind["id"] not in res:
                continue
            r = res[ind["id"]]
            ins = "; ".join(f"{k} = {_fmt_ins(v)}" for k, v in r.insumos.items())
            ind_linhas.append({"ticker": b.ticker, "tipo_periodo": c.tipo, "periodo": c.rotulo,
                               "base_contabil": getattr(c, "base_contabil", c.rotulo),
                               "indicador": ind["id"], "nome": ind["nome"], "grupo": ind["grupo"],
                               "valor": "" if r.valor is None else round(r.valor, 6), "unidade": ind["un"],
                               "alerta": "‡" if r.alerta else "", "formula": ind["formula"], "insumos": ins,
                               "observacoes": " ".join(r.obs)})
        resultados.append((c, res))
    escrever_csv(pasta / "indicadores.csv", ind_linhas, list(ind_linhas[0].keys()) if ind_linhas else [])
    escrever_csv(pasta / "alertas.csv", b.alertas, ["ticker", "nivel", "periodo", "tema", "mensagem"])
    escrever_csv(pasta / "reapresentacoes.csv", b.reapres,
                 ["ticker", "periodo", "linha", "valor_original", "documento_original", "valor_reapresentado",
                  "documento_comparativo", "diferenca", "diferenca_pct"])
    docs = []
    for (t, dt), d in sorted(b.emp.docs.items(), key=lambda k: k[0][1]):
        for v, i, rec, link in sorted(d.versoes):
            docs.append({"ticker": b.ticker, "documento": t, "data_referencia": dt, "versao": v, "id_doc": i,
                         "data_entrega_cvm": rec, "link": link, "usada_na_base": "sim" if v == d.versao else "não"})
    escrever_csv(pasta / "documentos.csv", docs, list(docs[0].keys()) if docs else [])
    acoes = [{"data_referencia": dt, **{k: v for k, v in a.items()}} for dt, a in sorted(getattr(b, "acoes", {}).items())]
    escrever_csv(pasta / "acoes.csv", acoes, ["data_referencia", "on", "pn", "total", "tesouraria", "circulacao", "versao", "arquivo"])
    _comparar_ind_con(b, pasta)
    js = _json_site(b, resultados, docs, quando)
    (pasta / "empresa.json").write_text(json.dumps(js, ensure_ascii=False, indent=1, default=_json_default), encoding="utf-8")
    return js


def _fmt_ins(v):
    if isinstance(v, float):
        return f"{v:,.4f}".replace(",", "X").replace(".", ",").replace("X", ".")
    if isinstance(v, int):
        return f"{v:,}".replace(",", ".")
    return str(v)


def _json_default(o):
    if isinstance(o, float) and (math.isnan(o) or math.isinf(o)):
        return None
    return str(o)


def _comparar_ind_con(b: Base, pasta: Path) -> None:
    """Individual x consolidado nos exercícios anuais: mostra o peso das controladas."""
    out = []
    for (t, dt) in sorted(b.emp.docs):
        if t != "DFP" or (t, dt, "BPA", "con") not in b.emp.linhas or (t, dt, "BPA", "ind") not in b.emp.linhas:
            continue
        con_s = extrair(b.emp, t, dt, "saldo", esc="con")
        ind_s = extrair(b.emp, t, dt, "saldo", esc="ind")
        con_f = extrair(b.emp, t, dt, "fluxo", dt_ini=dt[:4] + "-01-01", esc="con")
        ind_f = extrair(b.emp, t, dt, "fluxo", dt_ini=dt[:4] + "-01-01", esc="ind")
        for k in ("ativo_total", "patrimonio_liquido", "receita_liquida", "ebit", "lucro_liquido", "lucro_controladores"):
            c = (con_s.get(k) or con_f.get(k))
            i = (ind_s.get(k) or ind_f.get(k))
            if not c or not i or c.v is None or i.v is None:
                continue
            out.append({"ticker": b.ticker, "exercicio": dt[:4], "linha": NOMES[k], "consolidado": c.v, "individual": i.v,
                        "diferenca": c.v - i.v, "diferenca_pct": round((c.v / i.v - 1) * 100, 2) if i.v else ""})
    escrever_csv(pasta / "individual_x_consolidado.csv", out,
                 ["ticker", "exercicio", "linha", "consolidado", "individual", "diferenca", "diferenca_pct"])


def _json_site(b: Base, resultados, docs, quando) -> dict:
    """Estrutura compacta para o site (tudo que a página precisa, inclusive a trilha de auditoria)."""
    def ser(vals: dict):
        return {k: {"v": None if v.v is None else round(v.v, 2), "r": v.regra,
                    "o": [[o["documento"], o["demonstracao"], o["escopo"], o["conta"], o["descricao"], round(o["valor_cvm"], 2), o["fator"], o.get("link", ""), o.get("coluna", "")]
                          for o in v.origens]}
                for k, v in vals.items() if k in NOMES and k != "da_dfc"}
    periodos = {}
    for dt, s in b.saldos.items():
        periodos[f"saldo:{dt}"] = ser(s)
    for a, f in b.anual.items():
        periodos[f"anual:{a}"] = ser(f)
    for r, f in b.tri.items():
        periodos[f"trimestre:{r}"] = ser(f)
    for r, f in b.ltm.items():
        periodos[f"ltm:{r}"] = ser(f)
    ind = {}
    for c, res in resultados:
        ind[c.rotulo] = {"tipo": c.tipo, "base": getattr(c, "base_contabil", c.rotulo),
                         "v": {k: [None if r.valor is None else round(r.valor, 6), 1 if r.alerta else 0,
                                   {kk: vv for kk, vv in r.insumos.items()}, " ".join(r.obs)] for k, r in res.items()}}
    return {"ticker": b.ticker, "cadastro": b.cad, "gerado_em": quando,
            "anos": sorted(b.anual), "trimestres": sorted(b.tri, key=lambda r: b.tri_fim[r]),
            "trimestres_fim": b.tri_fim, "ltm": sorted(b.ltm, key=lambda r: b.tri_fim[r]),
            "saldos": sorted(b.saldos), "periodos": periodos, "indicadores": ind,
            "alertas": b.alertas, "reapresentacoes": b.reapres, "documentos": docs,
            "acoes": getattr(b, "acoes", {}), "classes": getattr(b, "classes", {}),
            "config": b.cfg}


def dicionario() -> None:
    linhas = [{"id": i["id"], "nome": i["nome"], "grupo": i["grupo"], "unidade": i["un"], "formula": i["formula"],
               "leitura": i["leitura"], "interpretacao": i["interpretacao"], "observacoes": i["obs"],
               "periodos": ", ".join(sorted(i["aplica"]))} for i in INDICADORES]
    escrever_csv(BASE / "dicionario_indicadores.csv", linhas, list(linhas[0].keys()))
    from .padronizar import DERIVADAS, LINHAS
    cont = []
    for lid, nome, dem, nat, regra in LINHAS:
        if "conta" in regra:
            r = f"conta {regra['conta']}" + (f" (se zero: {regra['se_zero']})" if regra.get("se_zero") else "") + \
                (" × (−1)" if regra.get("sinal") == -1 else "")
        else:
            bq = regra["busca"]
            r = f"soma das subcontas de {bq['pai']} cuja descrição casa com /{bq['inclui']}/ e não com /{bq['exclui']}/" + \
                (f", coluna '{bq['coluna']}'" if bq.get("coluna") else "") + (" × (−1)" if bq.get("sinal") == -1 else "")
        cont.append({"id": lid, "nome": nome, "demonstracao": dem, "natureza": nat, "regra": r})
    for lid, nome, nat, ins, _f, regra in DERIVADAS:
        cont.append({"id": lid, "nome": nome, "demonstracao": "Derivada", "natureza": nat, "regra": regra})
    escrever_csv(BASE / "dicionario_contas.csv", cont, ["id", "nome", "demonstracao", "natureza", "regra"])


def main(tickers: list[str] | None = None) -> None:
    quando = agora_iso()
    cad = {r["ticker"]: r for r in ler_csv(CVM / "empresas.csv")}
    cfg_p = CONFIG / "empresas.yaml"
    cfg = (yaml.safe_load(cfg_p.read_text(encoding="utf-8")) or {}) if cfg_p.exists() else {}
    piloto = cfg.get("_processar") or [c["ticker"] for c in carteira()]
    alvo = tickers or piloto
    dicionario()
    todos_alertas = []
    for tk in alvo:
        c = cad.get(tk)
        if not c or not c.get("cnpj"):
            todos_alertas.append({"ticker": tk, "nivel": "erro", "periodo": "—", "tema": "cadastro",
                                  "mensagem": "Sem CNPJ/código CVM em dados/cvm/empresas.csv."})
            continue
        print(f"Processando {tk} ({c['denominacao_social']})...")
        b = Base(tk, c, cfg.get(tk, {}))
        b.montar()
        b.conferir()
        salvar(b, quando)
        todos_alertas += b.alertas
        print(f"  {len(b.anual)} exercícios, {len(b.tri)} trimestres, {len(b.ltm)} LTM, {len(b.alertas)} alertas, {len(b.reapres)} reapresentações")
    escrever_csv(BASE / "alertas.csv", todos_alertas, ["ticker", "nivel", "periodo", "tema", "mensagem"])
    (BASE / "ultima_atualizacao.txt").write_text(
        f"processado: {quando}\ncoleta CVM: {(CVM / 'ultima_coleta.txt').read_text().strip() if (CVM / 'ultima_coleta.txt').exists() else '—'}\n"
        f"cotações: {(MERCADO / 'ultima_coleta.txt').read_text().splitlines()[0] if (MERCADO / 'ultima_coleta.txt').exists() else '—'}\n",
        encoding="utf-8")
