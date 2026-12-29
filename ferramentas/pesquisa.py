"""Área "Análise Fundamentalista" do site (chamado por ferramentas/site.py).

Reúne, por empresa, o que já existe no repositório e entrega pronto para os modelos:
  relatorios/anual/<ANO>/conteudo/<TICKER>.md   visão executiva (texto da analista, sem reescrita)
  boletins/executivo/dados/*.yaml               boletins
  dados/base/<TICKER>/empresa.json              demonstrações e indicadores (CVM)
  portfolio/conteudo/pesquisa.yaml              categorias do glossário e regras de comparação

Páginas:
  fundamentalista/                 apresentação, números, catálogo, boletins da carteira
  fundamentalista/<TICKER>/        página da empresa
  fundamentalista/boletins/        todos os boletins, com filtros
  fundamentalista/comparativo/     comparativo interativo da carteira prioritária
  fundamentalista/metodologia/     fontes, critérios, limites e documentos
As páginas de fundamentalista/base/ continuam em fundamentos/site_base.py; os modelos delas leem `site.pesq`.

Nada aqui altera a base. Os únicos cálculos próprios são o acumulado do ano (soma dos trimestres isolados)
e a dívida líquida/PL (EXTRAS), ambos com a regra escrita na tela.
"""
from __future__ import annotations

import json
import re
import sys
from datetime import date
from html.parser import HTMLParser
from pathlib import Path

import yaml
from jinja2 import Environment, StrictUndefined
from markupsafe import Markup

from formatos import num
from fundamentos import exportar as ex
from fundamentos.calcular import INDICADORES
from fundamentos.comum import BASE, CONFIG
from fundamentos.padronizar import NOMES, ORDEM_EXIBICAO

RAIZ = Path(__file__).resolve().parent.parent
CONF = RAIZ / "portfolio" / "conteudo" / "pesquisa.yaml"

# Indicador calculado aqui, só com linhas da base (não existe no catálogo de fundamentos/calcular.py).
EXTRAS = [dict(id="dl_pl", nome="Dívida Líquida / Patrimônio Líquido", grupo="Endividamento e Estrutura de Capital", un="x",
               aplica={"anual", "ltm", "trimestre"}, formula="Dívida Líquida / Patrimônio Líquido total (fim do período)",
               leitura="menor, melhor", interpretacao="Quanto de dívida, já descontado o caixa, existe para cada real de capital próprio.",
               obs="Calculado pelo site a partir de duas linhas da base. PL total inclui não controladores. Negativo = caixa líquido; "
                   "com PL negativo, sem leitura.")]
DEFS = {i["id"]: i for i in INDICADORES + EXTRAS}

LINHAS_DESEMPENHO = [("receita_liquida", "Receita líquida"), ("ebitda", "EBITDA"), ("ebit", "EBIT"),
                     ("lucro_liquido", "Lucro líquido"), ("ativo_total", "Ativo total"),
                     ("patrimonio_liquido", "Patrimônio líquido"), ("divida_bruta", "Dívida bruta"),
                     ("divida_liquida", "Dívida líquida"), ("fco", "Fluxo de caixa operacional"),
                     ("fcl", "Fluxo de caixa livre")]
SALDOS = {"ativo_total", "patrimonio_liquido", "divida_bruta", "divida_liquida"}


# --------------------------------------------------------------------------- relatório anual -> visão executiva
class _Captura:
    """No lugar dos blocos do PDF: guarda o conteúdo passado e não desenha nada (só `fonte` vira link)."""
    def __init__(self):
        self.d = {}

    def fonte(self, txt, url):
        return f'<a href="{url}" rel="noopener">{txt}</a>'

    def __getattr__(self, nome):
        def f(*a, **k):
            self.d.setdefault(nome, a)
            return ""
        return f


class _SoTexto(HTMLParser):
    """Tira do HTML os quadros, gráficos e notas, que só fazem sentido no PDF."""
    FORA = {"div", "svg", "table", "figure"}

    def __init__(self):
        super().__init__(convert_charrefs=False)
        self.out, self.nivel = [], 0

    def handle_starttag(self, tag, attrs):
        if tag in self.FORA:
            self.nivel += 1
        elif not self.nivel:
            self.out.append(self.get_starttag_text())

    def handle_startendtag(self, tag, attrs):
        if not self.nivel and tag not in self.FORA:
            self.out.append(self.get_starttag_text())

    def handle_endtag(self, tag):
        if tag in self.FORA:
            self.nivel = max(0, self.nivel - 1)
        elif not self.nivel:
            self.out.append(f"</{tag}>")

    def handle_data(self, d):
        if not self.nivel:
            self.out.append(d)

    def handle_entityref(self, n):
        self.handle_data(f"&{n};")

    def handle_charref(self, n):
        self.handle_data(f"&#{n};")


def _html(md: str) -> Markup:
    import markdown
    p = _SoTexto()
    p.feed(markdown.markdown(md or "", extensions=["tables", "sane_lists", "attr_list", "md_in_html"]))
    h = "".join(p.out)
    h = re.sub(r"<p class=\"nota\">.*?</p>", "", h, flags=re.S)
    h = re.sub(r"\b([Nn]a|[Dd]a) seção (\d+)", r"\1 seção \2 do relatório", h)      # remissões internas do PDF
    h = re.sub(r"[^.>]*\bneste gráfico\b[^.<]*\.\s*", "", h)                          # frase que só apontava o gráfico
    return Markup(re.sub(r"<p>\s*</p>", "", h).strip())


def relatorio(ticker: str, conf: dict) -> dict | None:
    """Trechos do último relatório anual. PETR3 usa o da PETR4 (mesma companhia)."""
    fonte_tk = conf.get("relatorio_de", {}).get(ticker, ticker)
    arqs = sorted((RAIZ / "relatorios" / "anual").glob(f"*/conteudo/{fonte_tk}.md"))
    if not arqs:
        return None
    arq = arqs[-1]
    ano = arq.parent.parent.name
    try:
        import relatorio_anual as ra
        _, cab, corpo = arq.read_text(encoding="utf-8").split("---\n", 2)
        meta = yaml.safe_load(cab)
        env = Environment(undefined=StrictUndefined, trim_blocks=True, lstrip_blocks=True)
        env.globals.update(ra.contexto(fonte_tk, str(meta["precos_ate"])), meta=meta, dict=dict)
        cap = _Captura()
        txt = env.from_string(corpo).render(b=cap)
    except Exception as e:  # noqa: BLE001  (base nova pode mudar um período citado no texto)
        print(f"  aviso: relatório anual de {ticker} não pôde ser lido ({type(e).__name__}: {e})", file=sys.stderr)
        return None
    sec = {m[0].strip(): m[1].strip() for m in re.findall(r"^#{1,3} (.+)\n((?:(?!^#{1,3} ).*\n?)*)", txt, re.M)}

    def trecho(prefixo):
        return _html(next((v for k, v in sec.items() if k.startswith(prefixo)), ""))

    def lista(nome):
        return [_html(x) for x in re.findall(r"^- (.+)$", sec.get(nome, ""), re.M)]
    if "lados" in cap.d:
        favor, contra = ([_inline(x) for x in l] for l in cap.d["lados"][:2])
    else:  # relatório escrito sem o bloco (BRKM5)
        favor, contra = ([_inline(re.sub(r"</?p>", "", x)) for x in lista(n)] for n in ("A favor", "Contra"))
    ind = cap.d["indicacao"][0] if "indicacao" in cap.d else (re.search(r"\*\*Indicação\.\*\* (.+)", txt) or [None, ""])[1]
    ind = re.sub(r"\s*Exercício acadêmico, sem recomendação de investimento\.\s*$", "", ind).strip()
    pdf = f"relatorios/anual/{ano}/{fonte_tk}_Relatorio_Anual_{ano}.pdf"
    modelo = trecho("1.")
    texto1 = re.sub(r"<[^>]+>", "", str(modelo)).strip()
    return {"ano": ano, "de": fonte_tk, "titulo": next((k for k in sec if f"em {ano}" in k), f"Relatório anual {ano}"),
            "data": meta["data"], "caminho": arq.relative_to(RAIZ).as_posix(), "pdf": pdf if (RAIZ / pdf).exists() else None,
            "aprovado": fonte_tk in conf.get("relatorios_aprovados", []),
            "descricao": re.split(r"(?<=[.!?])\s+(?=[A-ZÀ-Ú])", texto1)[0] if texto1 else "",
            "modelo": modelo, "ano_em": trecho("O ano em"), "caixa": trecho("7."), "controversias": trecho("9."),
            "cenarios": trecho("Três cenários"), "favor": favor, "contra": contra, "indicacao": _inline(ind)}


def _inline(s: str) -> Markup:
    s = str(s).strip()
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    return Markup(re.sub(r"(?<!\*)\*([^*]+)\*", r"<em>\1</em>", s))


# --------------------------------------------------------------------------- números da base
def _v(js, chave, lid):
    return (js["periodos"].get(chave, {}).get(lid) or {}).get("v")


def acumulado(js, q: str, lid: str):
    """Acumulado do ano até o trimestre q (ex.: 3T26 = 1T26+2T26+3T26); None se faltar algum trimestre."""
    vs = [_v(js, f"trimestre:{i}T{q[2:]}", lid) for i in range(1, int(q[0]) + 1)]
    return None if any(x is None for x in vs) else sum(vs)


def series(js: dict) -> dict:
    """Linhas de desempenho e indicadores por tipo de período, para tabelas e gráficos (R$ mil e frações)."""
    fim = js["trimestres_fim"]
    ult = js["trimestres"][-1]
    n = int(ult[0])
    # 4T: o acumulado do ano seria o próprio exercício, então a visão some
    acum = [q for q in js["trimestres"] if q[0] == ult[0]] if n < 4 else []
    tipos = {
        "anual": [(str(a), str(a), f"anual:{a}", f"saldo:{a}-12-31") for a in js["anos"]],
        "acumulado": [(f"{3 * n}M{q[2:]}", q, None, f"saldo:{fim[q]}") for q in acum],
        "trimestre": [(q, q, f"trimestre:{q}", f"saldo:{fim[q]}") for q in js["trimestres"]],
        "ltm": [(q, f"LTM {q}", f"ltm:{q}", f"saldo:{fim[q]}") for q in js["ltm"]],
    }
    out = {}
    for tipo, ps in tipos.items():
        if not ps:
            continue
        s = {"rot": [p[0] for p in ps], "l": {}, "i": {}}
        for lid, _ in LINHAS_DESEMPENHO + [("capex", ""), ("lucro_controladores", "")]:
            s["l"][lid] = [_v(js, sal, lid) if lid in SALDOS else (acumulado(js, q, lid) if tipo == "acumulado" else _v(js, flu, lid))
                           for _r, q, flu, sal in ps]
        for iid in DEFS:
            if tipo == "acumulado":
                num_ = {"margem_bruta": "lucro_bruto", "margem_ebitda": "ebitda", "margem_ebit": "ebit", "margem_liquida": "lucro_liquido"}.get(iid)
                if not num_:
                    continue
                vals = []
                for _r, q, _f, _s in ps:
                    a, b = acumulado(js, q, num_), acumulado(js, q, "receita_liquida")
                    vals.append([a / b, 0] if a is not None and b else None)
            else:
                vals = [valor_ind(js, rot, iid, sal) for _r, rot, _f, sal in ps]
            if any(x is not None for x in vals):
                s["i"][iid] = vals
        out[tipo] = s
    return out


def valor_ind(js, rot, iid, saldo=None):
    """[valor, alerta] do indicador no período; None quando não calculado."""
    if iid == "dl_pl":
        if saldo is None:
            saldo = f"saldo:{js['trimestres_fim'][js['ltm'][-1]]}"
        a, b = _v(js, saldo, "divida_liquida"), _v(js, saldo, "patrimonio_liquido")
        return None if a is None or not b else [a / b, 1 if b < 0 else 0]
    x = js["indicadores"].get(rot, {}).get("v", {}).get(iid)
    return None if x is None or x[0] is None else [x[0], 1 if x[1] else 0]


def chave_atual(js):
    return next((k for k in js["indicadores"] if k.startswith("Atual")), None)


def _fmt(x, un):
    if x is None:
        return "—"
    t = ex.fmt_ind(x[0], un)
    t = {"R$ mil": f"R$ {t} mi", "R$": f"R$ {t}", "dias": f"{t} dias"}.get(un, t)
    return t + (" ‡" if x[1] else "")


def periodos_individuais(js) -> list[str]:
    """Exercícios e trimestres com alguma linha de desempenho vinda da demonstração individual."""
    fim = {v: k for k, v in js["trimestres_fim"].items()}
    out = []
    for chave, linhas in js["periodos"].items():
        tipo, p = chave.split(":")
        if tipo == "ltm" or not any(o[2] == "ind" for lid, _ in LINHAS_DESEMPENHO for o in (linhas.get(lid) or {}).get("o", [])):
            continue
        r = fim.get(p, p) if tipo == "saldo" else p
        if r not in out:
            out.append(r)
    return out


def tabela_desempenho(s: dict) -> list[dict]:
    """Uma tabela por tipo de período; anual e acumulado ganham a variação contra o período anterior."""
    nomes = {"anual": "Anual", "acumulado": "Acumulado do ano", "trimestre": "Trimestre isolado", "ltm": "12 meses"}
    out = []
    for tipo, d in s.items():
        rows = []
        for lid, nome in LINHAS_DESEMPENHO:
            vs = d["l"][lid]
            var = None
            if tipo in ("anual", "acumulado") and len(vs) > 1:
                a, b = vs[-1], vs[-2]
                var = "n.d." if a is None or b is None or a <= 0 or b <= 0 else num((a / b - 1) * 100, 1, True) + "%"
            rows.append({"id": lid, "nome": nome, "saldo": lid in SALDOS, "var": var,
                         "cel": [{"t": ex.fmt_mi(v), "neg": v is not None and v < 0} for v in vs]})
        out.append({"id": tipo, "nome": nomes[tipo], "cols": d["rot"], "rows": rows,
                    "var": f"{d['rot'][-1]} contra {d['rot'][-2]}" if tipo in ("anual", "acumulado") and len(d["rot"]) > 1 else None})
    return out


def indicadores_empresa(js: dict, conf: dict) -> list[dict]:
    """Grupos da página da empresa: valor atual, histórico anual, fórmula, leitura e fonte."""
    at = chave_atual(js)
    ult = f"LTM {js['ltm'][-1]}"
    anos = [str(a) for a in js["anos"]][::-1]
    out = []
    for cat in conf["categorias"]:
        itens = []
        for iid in cat["indicadores"]:
            d = DEFS[iid]
            mercado = d["grupo"] == "Mercado"
            rot = at if mercado and at else ult
            x = valor_ind(js, rot, iid)
            hist = [(a, _fmt(valor_ind(js, a, iid, f"saldo:{a}-12-31"), d["un"])) for a in anos]
            if x is None and all(h[1] == "—" for h in hist):
                continue
            bruto = js["indicadores"].get(rot, {}).get("v", {}).get(iid)
            itens.append({"d": d, "sigla": conf["siglas"].get(iid, ""), "valor": _fmt(x, d["un"]), "neg": bool(x and x[0] < 0),
                          "ref": f"12 meses até o {js['ltm'][-1]}" + (f", cotação de {at[7:-1]}" if mercado and at else ""),
                          "hist": hist, "obs": (bruto[3] if bruto and len(bruto) > 3 else ""), "mercado": mercado})
        if itens:
            out.append({**cat, "itens": itens})
    return out


# KPIs operacionais que o boletim traz e a CVM não padroniza (produção, volumes, custos unitários, perdas)
OPER = re.compile(r"\((mil |mi (?!R|U)|Mt|US\$/|R\$/m|R\$/t)|\bvolume|produção|perdas|vendas de|barris|lifting", re.I)


def operacionais(b: dict | None) -> dict | None:
    if not b or not b.get("dados_financeiros"):
        return None
    ls = [l for l in b["dados_financeiros"]["linhas"] if OPER.search(str(l[0]))]
    return {"colunas": b["dados_financeiros"]["colunas"], "linhas": ls, "nota": b["dados_financeiros"].get("nota", ""), "periodo": b["_periodo"]} if ls else None


def assinatura(js: dict) -> dict | None:
    """Colunas da receita trimestral (a 'marca' do cartão, no lugar de um logotipo que não temos)."""
    vs = [_v(js, f"trimestre:{q}", "receita_liquida") for q in js["trimestres"]]
    if any(v is None or v < 0 for v in vs) or not max(vs):
        return None
    W, H, g = 300, 56, 3
    w = (W - g * (len(vs) - 1)) / len(vs)
    mx = max(vs)
    cols = [{"x": round(i * (w + g), 1), "y": round(H - v / mx * H, 1), "w": round(w, 1), "h": round(v / mx * H, 1), "a": q[2:]}
            for i, (q, v) in enumerate(zip(js["trimestres"], vs))]
    return {"w": W, "h": H, "cols": cols, "ini": js["trimestres"][0], "fim": js["trimestres"][-1], "ano": js["trimestres"][-1][2:],
            "rotulo": f"Receita líquida por trimestre, de {js['trimestres'][0]} (R$ {num(vs[0] / 1e6, 2)} bilhões) "
                      f"a {js['trimestres'][-1]} (R$ {num(vs[-1] / 1e6, 2)} bilhões)"}


# --------------------------------------------------------------------------- montagem
class Pesquisa:
    def __init__(self, site):
        self.site = site
        self.conf = yaml.safe_load(CONF.read_text(encoding="utf-8"))
        cfg = CONFIG / "empresas.yaml"
        self.cfg = yaml.safe_load(cfg.read_text(encoding="utf-8")) or {}
        self.carteira = self.cfg.get("_carteira", [])
        self.cad = {r["ticker"]: r for r in ex.cadastro()}
        self.js = {tk: ex.carregar(tk) for tk in site.empresas}
        self.js = {tk: j for tk, j in self.js.items() if j and j["ltm"]}
        self._conferir_config()
        self.n_indicadores = len(DEFS)
        self.empresas = {tk: self._empresa(tk, e) for tk, e in site.empresas.items()}
        self.prioritarias = [self.empresas[t] for t in self.carteira if t in self.empresas]
        self.demais = sorted((x for t, x in self.empresas.items() if t not in self.carteira), key=lambda x: site.sem_acento(x["nome"]))
        self.boletins = sorted(site.boletins, key=lambda b: (-b["_ordem"], b["ticker"] not in self.carteira, site.sem_acento(site.empresas[b["ticker"]]["nome"])))
        for b in self.boletins:
            b["_resumo"] = re.split(r"(?<=[a-zà-ú%)x])\.\s+(?=[A-ZÀ-Ú])", str(b.get("indicacao", "")).strip())[0].rstrip(".") + "."
            b["_nome"] = self.empresas[b["ticker"]]["nome"]
            b["_prioritaria"] = b["ticker"] in self.carteira
        self.periodos = list(dict.fromkeys(b["_periodo"] for b in self.boletins))
        self.numeros = self._numeros()

    def _conferir_config(self) -> None:
        """Todo indicador precisa estar em uma categoria do glossário e em uma regra de comparação, uma vez só."""
        for nome, grupos in (("categorias", self.conf["categorias"]), ("comparacao", self.conf["comparacao"].values())):
            ids = [i for g in grupos for i in g["indicadores"]]
            errados = set(DEFS) ^ set(ids) | {i for i in ids if ids.count(i) > 1}
            if errados:
                raise SystemExit(f"portfolio/conteudo/pesquisa.yaml, {nome}: revise os indicadores {sorted(errados)}")

    def _empresa(self, tk, e) -> dict:
        r = relatorio(tk, self.conf)
        js = self.js.get(tk)
        b = e["boletins"][0] if e["boletins"] else None
        if not b and not r:
            sit = ("elaboracao", "Em elaboração")
        elif b and not b.get("revisao"):
            sit = ("concluida", "Análise concluída")
        else:
            sit = ("revisao", "Análise em revisão")
        datas = []
        if b and b["_data"]:
            datas.append((b["_data"], f"Boletim executivo {b['_periodo']}"))
        if r:
            datas.append((self.site.para_data(r["data"].split(".")[0]), f"Relatório anual {r['ano']}"))
        if js:
            datas.append((date.fromisoformat(js["gerado_em"][:10]), f"Base CVM processada, até o {js['trimestres'][-1]}"))
        datas = sorted([d for d in datas if d[0]], reverse=True, key=lambda d: d[0])
        ficha = RAIZ / "empresas" / tk / "README.md"
        t = ficha.read_text(encoding="utf-8") if ficha.exists() else ""
        m = re.search(r"^## Base fundamentalista \(CVM\)\n(.*?)(?=^## |\Z)", t, re.M | re.S)
        conf_txt = m.group(1).strip() if m else ""
        return {"ticker": tk, "nome": e["nome"], "subsetor": e["subsetor"], "segmento": e["segmento"], "e": e, "rel": r,
                "boletim": b, "situacao": sit, "datas": datas, "cad": self.cad.get(tk, {}), "prioritaria": tk in self.carteira,
                "assinatura": assinatura(js) if js else None, "individual": periodos_individuais(js) if js else [], "descricao": r["descricao"] if r else "",
                "notas_setor": (self.cfg.get(tk) or {}).get("observacoes_setor", {}),
                "conferencia": re.sub(r"^.*?(?=^- |\bConferência)", "", conf_txt, count=1, flags=re.S | re.M) if conf_txt else ""}

    def _numeros(self) -> list[dict]:
        js = list(self.js.values())
        q = [x["trimestres"] for x in js]
        ordem = lambda t: (int(t[2:]), int(t[0]))
        ini, fim = (min((x[0] for x in q), key=ordem), max((x[-1] for x in q), key=ordem)) if q else ("—", "—")
        cias = len({c.get("cnpj") for c in self.cad.values() if c.get("cnpj")})
        arq = BASE / "ultima_atualizacao.txt"
        m = re.search(r"coleta CVM: (\d{4})-(\d\d)-(\d\d)", arq.read_text(encoding="utf-8")) if arq.exists() else None
        return [{"n": str(len(self.empresas)), "r": "ações acompanhadas", "d": f"de {cias} companhias; {len(self.prioritarias)} na carteira prioritária"},
                {"n": str(len(self.boletins)), "r": "boletins executivos", "d": f"períodos {' e '.join(reversed(self.periodos))}"},
                {"n": str(self.n_indicadores), "r": "indicadores documentados", "d": "com fórmula, leitura e limites"},
                {"n": f"{ini} a {fim}", "r": "histórico na base", "d": "demonstrações enviadas à CVM"},
                {"n": f"{m[3]}/{m[2]}/{m[1]}" if m else "—", "r": "última coleta de dados", "d": "a rotina da CVM roda toda segunda-feira"}]

    # ---- glossário
    def glossario(self) -> list[dict]:
        out = []
        for cat in self.conf["categorias"]:
            itens = []
            for iid in cat["indicadores"]:
                d = DEFS[iid]
                vals = []
                for tk in self.empresas:
                    js = self.js.get(tk)
                    if not js:
                        continue
                    at = chave_atual(js)
                    rot = at if d["grupo"] == "Mercado" and at else f"LTM {js['ltm'][-1]}"
                    x = valor_ind(js, rot, iid)
                    if x is not None:
                        vals.append({"ticker": tk, "t": _fmt(x, d["un"]), "prio": tk in self.carteira, "x": x, "rot": rot})
                itens.append({"d": d, "sigla": self.conf["siglas"].get(iid, ""), "vals": vals, "exemplo": self._exemplo(iid, vals),
                              "comparacao": self.conf["comparacao"][self.regra(iid)], "nivel": self.regra(iid)})
            out.append({**cat, "itens": itens})
        return out

    def _exemplo(self, iid, vals) -> dict | None:
        """Conta real, com os insumos guardados na trilha da base."""
        ordem = self.conf.get("exemplo", []) + self.carteira
        cand = sorted([v for v in vals if v["prio"] and not v["x"][1]], key=lambda v: ordem.index(v["ticker"]))
        if not cand:
            return None
        v = cand[0]
        js = self.js[v["ticker"]]
        if iid == "dl_pl":
            s = f"saldo:{js['trimestres_fim'][js['ltm'][-1]]}"
            ins = {"Dívida Líquida": _v(js, s, "divida_liquida"), "Patrimônio Líquido": _v(js, s, "patrimonio_liquido")}
        else:
            ins = js["indicadores"][v["rot"]]["v"][iid][2]
        ins = [(re.sub(r"\s*\((?:Atual \([\d/]+\)|LTM \dT\d\d)\)", "", k),
                num(x, 4 if abs(x) < 10 else 0) if isinstance(x, (int, float)) else str(x)) for k, x in ins.items() if x is not None]
        if not ins:
            return None
        rot = v["rot"]
        return {"ticker": v["ticker"], "nome": self.empresas[v["ticker"]]["nome"], "valor": v["t"], "ins": ins,
                "ref": f"12 meses até o {js['ltm'][-1]}" + (f", cotação de {rot[7:-1]}" if rot.startswith("Atual") else "")}

    def regra(self, iid) -> str:
        return next(k for k, v in self.conf["comparacao"].items() if iid in v["indicadores"])

    # ---- comparativo
    def dados_comparativo(self) -> dict:
        emp, ref = {}, self.js[self.carteira[0]]
        for tk in self.carteira:
            s = series(self.js[tk])
            s.pop("acumulado", None)
            at = chave_atual(self.js[tk])
            if at:  # último ponto "atual": contábil de 12 meses + cotação mais recente
                s["ltm"]["rot"].append(at)
                for lid, l in s["ltm"]["l"].items():
                    l.append(l[-1])
                for iid in DEFS:
                    x = valor_ind(self.js[tk], at, iid)
                    if iid in s["ltm"]["i"]:
                        s["ltm"]["i"][iid].append(x)
            for t in s.values():
                t["l"] = {k: [None if v is None else round(v) for v in l] for k, l in t["l"].items()}
                t["i"] = {k: [None if v is None else [round(v[0], 5), v[1]] for v in l] for k, l in t["i"].items()}
            x = self.empresas[tk]
            emp[tk] = {"nome": x["nome"], "subsetor": x["subsetor"], "s": s,
                       "nota": (" ".join(re.sub(r"\s+", " ", n) for n in x["notas_setor"].values()))}
        ids = {i for d in self.conf["dimensoes"] for i in d["itens"]}
        defs = {}
        for i in ids:
            if i in DEFS:
                d = DEFS[i]
                defs[i] = {"n": d["nome"], "un": d["un"], "f": d["formula"], "t": d["interpretacao"], "o": d["obs"],
                           "nat": "mercado" if d["grupo"] == "Mercado" else "calculado", "c": self.regra(i)}
            else:
                defs[i] = {"n": NOMES[i], "un": "R$ mil", "f": "", "t": "", "o": "", "c": "tamanho",
                           "nat": "calculado" if i in ("ebitda", "fcl", "divida_liquida", "divida_bruta") else "contabil"}
        return {"ordem": self.carteira, "empresas": emp, "defs": defs, "dimensoes": self.conf["dimensoes"],
                "regras": {k: {"titulo": v["titulo"], "texto": v["texto"], "destaque": v.get("destaque", False)} for k, v in self.conf["comparacao"].items()},
                "referencia": ref["ltm"][-1]}

    def tabela_estatica(self, dados) -> list[dict]:
        """Versão sem JavaScript do comparativo: último período de 12 meses."""
        out = []
        for dim in dados["dimensoes"]:
            rows = []
            for i in dim["itens"]:
                d = dados["defs"][i]
                cel = []
                for tk in self.carteira:
                    s = dados["empresas"][tk]["s"]["ltm"]
                    if i in DEFS:
                        cel.append(_fmt((s["i"].get(i) or [None])[-1], d["un"]))
                    else:
                        v = s["l"][i][-1]
                        cel.append("—" if v is None else "R$ " + num(v / 1e6, 2) + " bi")
                rows.append({"n": d["n"], "cel": cel})
            out.append({"nome": dim["nome"], "rows": rows})
        return out

    # ---- base (explorador)
    def explorador(self) -> dict:
        dem = [{"id": f"d{i}", "nome": g, "linhas": [[l, NOMES[l]] for l in ls]} for i, (g, ls) in enumerate(ORDEM_EXIBICAO.items())]
        cats = [{"id": f"i-{c['id']}", "nome": c["nome"], "linhas": [[i, DEFS[i]["nome"]] for i in c["indicadores"] if i != "dl_pl"]}
                for c in self.conf["categorias"]]
        return {"empresas": [[tk, x["nome"], x["prioritaria"]] for tk, x in self.empresas.items() if tk in self.js],
                "demonstracoes": dem, "categorias": cats,
                "defs": {i: {"n": d["nome"], "un": d["un"], "f": d["formula"], "t": d["interpretacao"], "o": d["obs"]} for i, d in DEFS.items()}}

    def alertas_por_empresa(self) -> list[dict]:
        out = []
        for tk, js in self.js.items():
            c = {n: sum(1 for a in js["alertas"] if a["nivel"] == n) for n in ("erro", "aviso", "info")}
            out.append({"x": self.empresas[tk], **c, "reap": len(js["reapresentacoes"]), "docs": len(js["documentos"])})
        return out


def construir(site) -> None:
    site.env.filters["jsonseg"] = js_seguro
    p = site.pesq = Pesquisa(site)
    for tk, x in p.empresas.items():
        e, js = x["e"], p.js.get(tk)
        s = series(js) if js else None
        graf = None
        if s:
            graf = {t: {"rot": d["rot"], "l": {k: [None if v is None else round(v / 1000, 1) for v in l] for k, l in d["l"].items()},
                        "i": {k: [None if v is None else round(v[0] * 100, 2) for v in d["i"][k]] for k in
                              ("margem_bruta", "margem_ebitda", "margem_ebit", "margem_liquida", "roe", "roic", "roa") if k in d["i"]}}
                    for t, d in s.items()}
        site.escrever(f"fundamentalista/{tk}/", "empresa.html", f"{e['nome']} ({tk})", "fundamentalista",
                      f"Análise fundamentalista de {e['nome']} ({tk}): visão executiva, desempenho, indicadores, boletins e fontes.",
                      e=e, x=x, js=js, desempenho=tabela_desempenho(s) if s else [], graf=graf,
                      grupos=indicadores_empresa(js, p.conf) if js else [], oper=operacionais(x["boletim"]), area="empresas")
        texto = " ".join(" ".join(b.get("texto", {}).get("esquerda", []) + b.get("texto", {}).get("direita", []))
                         + " " + str(b.get("indicacao", "")) for b in e["boletins"])
        b = x["boletim"]
        site.indexar(f"{e['nome']} ({tk})", f"fundamentalista/{tk}/", "fundamentalista", "Empresa",
                     f"{e['subsetor']} {e['segmento']} {x['descricao']} {texto}", b["_data"].year if b and b["_data"] else None)

    subs = [s for s, _ in site.subsetores()]
    site.escrever("fundamentalista/", "fundamentalista.html", "Análise Fundamentalista", "fundamentalista",
                  "Inteligência financeira, análise de desempenho e acompanhamento das companhias do Setor Básico da B3.",
                  p=p, subs=subs, area="inicio")
    site.indexar("Análise Fundamentalista", "fundamentalista/", "fundamentalista", "Seção",
                 "boletins executivos empresas setor básico carteira prioritária")
    site.escrever("fundamentalista/boletins/", "boletins.html", "Boletins Executivos", "fundamentalista",
                  "Boletins executivos trimestrais do Setor Básico, com filtros por empresa e período.", p=p, subs=subs, area="boletins")
    site.indexar("Boletins Executivos", "fundamentalista/boletins/", "fundamentalista", "Seção", "boletins executivos relatórios anuais pdf")
    if p.carteira and all(t in p.js for t in p.carteira):
        d = p.dados_comparativo()
        site.escrever("fundamentalista/comparativo/", "comparativo.html", "Comparativo da Carteira", "fundamentalista",
                      "Compare rentabilidade, endividamento, crescimento, valuation, eficiência e dividendos das empresas da carteira prioritária.",
                      p=p, dados=d, estatica=p.tabela_estatica(d), area="comparativo")
        site.indexar("Comparativo da Carteira", "fundamentalista/comparativo/", "fundamentalista", "Seção",
                     "comparativo carteira " + " ".join(p.carteira))
    site.escrever("fundamentalista/metodologia/", "pesquisa_metodologia.html", "Metodologia da Análise Fundamentalista", "fundamentalista",
                  "Fontes, períodos, critérios de cálculo, regras de comparação e limites da pesquisa.", p=p, area="metodologia")
    site.indexar("Metodologia da Análise Fundamentalista", "fundamentalista/metodologia/", "fundamentalista", "Metodologia",
                 "fontes CVM critérios comparação limites")
    for cat in p.conf["categorias"]:
        for iid in cat["indicadores"]:
            i = DEFS[iid]
            site.indexar(i["nome"], f"fundamentalista/base/dicionario/#ind-{iid}", "fundamentalista", "Indicador",
                         f"{p.conf['siglas'].get(iid, '')} {i['interpretacao']}")


def js_seguro(obj) -> Markup:
    """JSON para dentro de <script type="application/json">."""
    return Markup(json.dumps(obj, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c"))
