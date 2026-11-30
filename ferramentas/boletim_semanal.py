#!/usr/bin/env python3
"""Monta o rascunho do Boletim Setorial — Básico (semanal) a partir da aba BASICO do Monitor.

Faz as contas e a checagem que tomam tempo; o texto final (Resumo Executivo,
notícias, leitura) continua sendo escrito pelo analista.

Fonte de dados (uma das duas):
  1. CSV exportado do Monitor: Arquivo > Fazer download > CSV, com a aba BASICO aberta.
     Salve em boletins/semanal/dados/AAAA-MM-DD_BASICO.csv
  2. --planilha: baixa direto do Google Sheets (só funciona se a planilha estiver
     compartilhada como "qualquer pessoa com o link pode ver").

Uso:
    python ferramentas/boletim_semanal.py boletins/semanal/dados/2026-11-26_BASICO.csv --semana 48
    python ferramentas/boletim_semanal.py --planilha --semana 49 --data 2026-12-04
    opções: --cdi-ano 0.1266 --cdi-mes 0.0082 --cdi-semana 0.0015  (frações; confira no BCB)
            --pregoes 3   (nº de pregões da semana, se houve feriado)

Saída: boletins/semanal/saida/AAAA-SNN_Basico_rascunho.md
"""

from __future__ import annotations

import argparse
import csv
import io
import statistics
import sys
import urllib.request
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from formatos import brl, num, pct, pp, ler_num  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
CARTEIRA = RAIZ / "carteira" / "basico.csv"
SAIDA = RAIZ / "boletins" / "semanal" / "saida"
ID_MONITOR = "1TB09tK1Tl1yKL0y2kKQcPU8KvQONqRYliGytX1-mpXQ"
GID_BASICO = 0

# Colunas da aba BASICO (0 = A). Se o layout do Monitor mudar, ajuste aqui.
COL = dict(ticker=3, entrada=4, p_mes=5, p_sem=6, p_atual=7, r_sem=8, r_mes=9, r_ano=10,
           vol_ant=11, vol_atual=12, var_vol=13)


def ler_carteira():
    return {r["ticker"]: r for r in csv.DictReader(open(CARTEIRA, encoding="utf-8"))}


def ler_monitor(linhas: list[list[str]], carteira: dict):
    empresas, ibov = [], None
    for l in linhas:
        l = l + [""] * (20 - len(l))
        tk = l[COL["ticker"]].strip()
        if tk in carteira:
            e = {k: ler_num(l[i]) for k, i in COL.items() if k != "ticker"}
            e["ticker"] = tk
            e["empresa"] = carteira[tk]["empresa"]
            e["subsetor"] = carteira[tk]["subsetor"]
            empresas.append(e)
        elif l[0].strip().upper() == "IBOVESPA":
            ibov = {k: ler_num(l[i]) for k, i in COL.items() if k != "ticker"}
    return empresas, ibov


def checar(empresas, ibov, carteira) -> list[str]:
    """Confere o Monitor: retornos recalculados pelos preços e papéis faltando."""
    av = []
    faltam = set(carteira) - {e["ticker"] for e in empresas}
    if faltam:
        av.append(f"papéis da carteira ausentes no Monitor: {', '.join(sorted(faltam))}")
    for e in empresas + ([dict(ibov, ticker="IBOVESPA")] if ibov else []):
        for r, base in (("r_sem", "p_sem"), ("r_mes", "p_mes"), ("r_ano", "entrada")):
            if None in (e.get(r), e.get(base), e.get("p_atual")):
                av.append(f"{e['ticker']}: falta dado para conferir {r}")
                continue
            calc = e["p_atual"] / e[base] - 1
            if abs(calc - e[r]) > 0.0006:
                av.append(f"{e['ticker']}: {r} no Monitor {pct(e[r])} ≠ recalculado {pct(calc)} (preço base {num(e[base])})")
        if e["ticker"] != "IBOVESPA" and e.get("vol_ant") and e.get("vol_atual") and e.get("var_vol") is not None:
            calc = e["vol_atual"] / e["vol_ant"] - 1
            if abs(calc - e["var_vol"]) > 0.0006:
                av.append(f"{e['ticker']}: variação de volume {pct(e['var_vol'])} ≠ recalculada {pct(calc)}")
    return av


def media(v):
    v = [x for x in v if x is not None]
    return statistics.mean(v) if v else None


def tabela_md(cab, linhas, alinhar_dir_desde=1):
    out = ["| " + " | ".join(cab) + " |",
           "|" + "|".join(["---"] * alinhar_dir_desde + ["---:"] * (len(cab) - alinhar_dir_desde)) + "|"]
    out += ["| " + " | ".join(str(c) for c in l) + " |" for l in linhas]
    return "\n".join(out)


def montar(empresas, ibov, a) -> str:
    n = len(empresas)
    setor = {k: media(e[k] for e in empresas) for k in ("r_sem", "r_mes", "r_ano")}
    altas = [e for e in empresas if (e["r_sem"] or 0) > 0]
    quedas = [e for e in empresas if (e["r_sem"] or 0) < 0]
    pos_ano = [e for e in empresas if (e["r_ano"] or 0) > 0]
    por_sem = sorted(empresas, key=lambda e: e["r_sem"] or 0, reverse=True)
    por_ano = sorted(empresas, key=lambda e: e["r_ano"] or 0, reverse=True)
    com_vol = [e for e in empresas if e.get("var_vol") is not None]
    por_vol = sorted(com_vol, key=lambda e: e["var_vol"], reverse=True)
    vol_sobe = [e for e in com_vol if e["var_vol"] > 0]

    subs = {}
    for e in empresas:
        subs.setdefault(e["subsetor"], []).append(e)
    sub_lin = sorted(((s, len(v), media(x["r_sem"] for x in v), media(x["r_mes"] for x in v), media(x["r_ano"] for x in v))
                      for s, v in subs.items()), key=lambda t: t[4], reverse=True)

    # destaques: 2 maiores altas, 2 maiores quedas (ou menores altas) e maior aumento de volume
    destaques = []
    for e in por_sem[:2]:
        destaques.append((e, f"entre as maiores altas da semana: {pct(e['r_sem'])}"))
    for e in sorted(empresas, key=lambda e: e["r_sem"] or 0)[:2]:
        rot = "entre as maiores quedas da semana" if (e["r_sem"] or 0) < 0 else "entre os piores desempenhos da semana"
        destaques.append((e, f"{rot}: {pct(e['r_sem'])}"))
    ja = {d[0]["ticker"] for d in destaques}
    for e in por_vol:
        if e["ticker"] not in ja:
            destaques.append((e, f"maior aumento de volume da semana: {pct(e['var_vol'])}; preço {pct(e['r_sem'])}"))
            break

    # setor sem o pior outlier (contexto útil, como no boletim da semana 48)
    pior = min(empresas, key=lambda e: e["r_sem"] or 0)
    sem_pior = media(e["r_sem"] for e in empresas if e is not pior)

    ib = ibov or {}
    cdi = dict(sem=a.cdi_semana, mes=a.cdi_mes, ano=a.cdi_ano)
    fx = lambda v: pct(v) if v is not None else "TODO"
    dif = lambda s, i: (("acima" if s > i else "atrás") + " " + pp(s - i)) if None not in (s, i) else "TODO"

    L = []
    L.append(f"# Boletim Setorial — Básico · Semana {a.semana} — encerrada em {a.data.strftime('%d/%m/%Y')}")
    L.append("_Rascunho gerado por `ferramentas/boletim_semanal.py`. Números conferidos; textos marcados com TODO são do analista._\n")

    L.append("## Resumo Executivo (números para o texto)\n")
    L.append(f"- Setor Básico na semana: **{pct(setor['r_sem'])}** · Ibovespa {fx(ib.get('r_sem'))} ({dif(setor['r_sem'], ib.get('r_sem'))}) · CDI ≈ {fx(cdi['sem'])}")
    L.append(f"- No mês: **{pct(setor['r_mes'])}** · Ibovespa {fx(ib.get('r_mes'))} · CDI ≈ {fx(cdi['mes'])}")
    L.append(f"- No ano: **{pct(setor['r_ano'])}** · Ibovespa {fx(ib.get('r_ano'))} ({dif(setor['r_ano'], ib.get('r_ano'))}) · CDI ≈ {fx(cdi['ano'])}")
    L.append(f"- Altas/quedas na semana: **{len(altas)} altas e {len(quedas)} quedas** em {n} papéis; {len(pos_ano)} de {n} positivos no ano")
    L.append(f"- Sem {pior['ticker']} ({pct(pior['r_sem'])}), a média do setor na semana seria {pct(sem_pior)}")
    grupos = [t for t in sub_lin if t[1] >= 2] or sub_lin
    L.append(f"- Subsetor líder na semana: {max(grupos, key=lambda t: t[2])[0]}; mais fraco: "
             f"{min(grupos, key=lambda t: t[2])[0]} (só subsetores com 2+ papéis)")
    if a.pregoes:
        L.append(f"- Atenção: a semana teve {a.pregoes} pregões (feriado) — registrar no texto e nas notas")
    L.append("\n> TODO: escrever o Resumo Executivo (5–7 frases): resultado do setor x Ibovespa x CDI, amplitude "
             "(altas/quedas), subsetores, posição entre os 6 setores do Monitor (abas ENERGIA, FINANCEIRO, "
             "TRANSPTEL, IMOBILIARIO, CONSUMO) e qualquer ressalva de dados.\n")

    L.append("## 1. Retornos (foco no ano)\n")
    L.append("Posição entre os setores: TODO (preencher com a média simples de cada aba do Monitor).\n")
    L.append(tabela_md(["Posição", "Setor", "Semana", "Mês", "Ano"], [
        ["TODO", "Básico", pct(setor["r_sem"]), pct(setor["r_mes"]), pct(setor["r_ano"])],
        ["—", "Ibovespa", fx(ib.get("r_sem")), fx(ib.get("r_mes")), fx(ib.get("r_ano"))],
        ["—", "CDI (estimado)", "≈ " + fx(cdi["sem"]), "≈ " + fx(cdi["mes"]), "≈ " + fx(cdi["ano"])],
    ], 2))
    L.append("\n**Retornos por empresa, ordenados pelo retorno no ano**\n")
    L.append(tabela_md(["Empresa", "Ativo", "Preço (R$)", "Semana", "Mês", "Ano"],
                       [[e["empresa"], e["ticker"], num(e["p_atual"]), pct(e["r_sem"]), pct(e["r_mes"]), pct(e["r_ano"])]
                        for e in por_ano], 2))
    L.append("\n**Subsetores (média simples)**\n")
    L.append(tabela_md(["Subsetor", "Papéis", "Semana", "Mês", "Ano"],
                       [[s, k, pct(w), pct(m), pct(y)] for s, k, w, m, y in sub_lin], 1))
    L.append(f"\nLíderes no ano: {', '.join(f'{e['ticker']} ({pct(e['r_ano'])})' for e in por_ano[:3])}. "
             f"Lanternas: {', '.join(f'{e['ticker']} ({pct(e['r_ano'])})' for e in por_ano[-2:][::-1])}.\n")

    L.append("## 2. Volume da semana\n")
    L.append(f"O volume médio por pregão subiu em {len(vol_sobe)} das {len(com_vol)} empresas e caiu em "
             f"{len(com_vol) - len(vol_sobe)}. Volume em **quantidade de ações** (o Monitor não traz R$).\n")
    L.append(tabela_md(["Empresa", "Ativo", "Média atual (mi)", "Média anterior (mi)", "Var. volume", "Var. preço", "Leitura"],
                       [[e["empresa"], e["ticker"], num(e["vol_atual"] / 1e6, 1), num(e["vol_ant"] / 1e6, 1),
                         pct(e["var_vol"]), pct(e["r_sem"]), leitura_volume(e)] for e in por_vol], 2))
    conf_alta = [e["ticker"] for e in com_vol if e["var_vol"] > 0 and (e["r_sem"] or 0) > 0]
    conf_queda = [e["ticker"] for e in com_vol if e["var_vol"] > 0 and (e["r_sem"] or 0) < 0]
    L.append(f"\nAltas com volume maior ({len(conf_alta)}): {', '.join(conf_alta) or '—'}. "
             f"Quedas com volume maior ({len(conf_queda)}): {', '.join(conf_queda) or '—'}.\n")

    L.append("## 3. Notícias da semana — empresas em destaque\n")
    L.append("Regra: as 2 maiores altas, as 2 maiores quedas e o maior aumento de volume. "
             "Buscar notícias dos últimos 7 dias (fonte + data); sem notícia, escrever "
             "\"Sem notícia específica localizada nos últimos 7 dias\".\n")
    for e, rot in destaques:
        L.append(f"**{e['empresa']} ({e['ticker']})** — {rot}  ")
        L.append("TODO: título — Fonte, DD/MM/AAAA. Uma frase sobre o fato e o efeito no papel.\n")
    L.append("Notícias registradas no Monitor (aba BASICO, \"Análise Fundamentalista - Notícias\"): conferir e aproveitar.\n")

    L.append("## 4. Carteira do setor x Ibovespa x CDI\n")
    L.append(f"Carteira de pesos iguais desde 31/12/2025: setor {pct(setor['r_ano'])}, Ibovespa {fx(ib.get('r_ano'))}, "
             f"CDI ≈ {fx(cdi['ano'])}. TODO: trajetória (marcos dos boletins anteriores) e leitura.\n")

    L.append("## Notas e fontes\n")
    L.append(f"- Base: Monitor 2026 (aba BASICO), fechamento de {a.data.strftime('%d/%m/%Y')}; carteira desde 31/12/2025.")
    L.append("- Setor = média simples dos papéis; Ibovespa da linha do Monitor.")
    L.append("- CDI estimado: confira o oficial no Banco Central antes de divulgar.")
    L.append("- Volume em quantidade de ações.")
    L.append("\n_Material didático do projeto de extensão Sala de Ações (UFPB). Os dados vêm do Monitor Setorial e de "
             "fontes públicas e podem conter imprecisões; não constitui recomendação de investimento._")
    return "\n".join(L)


def leitura_volume(e) -> str:
    v, r = e["var_vol"], e["r_sem"] or 0
    if v >= 0.10 and r > 0:
        return "alta com volume (força compradora)"
    if v >= 0.10 and r < 0:
        return "queda com volume (pressão vendedora)"
    if v <= -0.10 and r > 0:
        return "alta sem volume"
    if v <= -0.10 and r < 0:
        return "queda sem volume"
    return "estável"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("csv", nargs="?", help="CSV da aba BASICO exportado do Monitor")
    ap.add_argument("--planilha", action="store_true", help="baixa a aba BASICO direto do Google Sheets")
    ap.add_argument("--semana", required=True, type=int)
    ap.add_argument("--data", help="data de fechamento AAAA-MM-DD (padrão: do nome do arquivo ou hoje)")
    ap.add_argument("--pregoes", type=int)
    ap.add_argument("--cdi-semana", type=float)
    ap.add_argument("--cdi-mes", type=float)
    ap.add_argument("--cdi-ano", type=float)
    a = ap.parse_args()

    if a.planilha:
        url = f"https://docs.google.com/spreadsheets/d/{ID_MONITOR}/export?format=csv&gid={GID_BASICO}"
        try:
            texto = urllib.request.urlopen(url, timeout=30).read().decode("utf-8")
        except Exception as ex:  # noqa: BLE001
            sys.exit(f"Não consegui baixar a planilha ({ex}). Exporte a aba BASICO em CSV e passe o arquivo.")
        if texto.lstrip().startswith("<"):
            sys.exit("A planilha não está pública. Exporte a aba BASICO em CSV e passe o arquivo.")
    elif a.csv:
        texto = Path(a.csv).read_text(encoding="utf-8")
    else:
        sys.exit("Informe o CSV ou use --planilha.")

    if a.data:
        a.data = date.fromisoformat(a.data)
    elif a.csv and Path(a.csv).name[:10].count("-") == 2:
        a.data = date.fromisoformat(Path(a.csv).name[:10])
    else:
        a.data = date.today()

    carteira = ler_carteira()
    empresas, ibov = ler_monitor(list(csv.reader(io.StringIO(texto))), carteira)
    if not empresas:
        sys.exit("Nenhum papel da carteira encontrado. O layout do Monitor mudou? Ajuste COL no script.")

    avisos = checar(empresas, ibov, carteira)
    print(f"{len(empresas)} papéis lidos; Ibovespa {'ok' if ibov else 'NÃO encontrado'}.")
    for x in avisos:
        print("  conferir:", x)

    md = montar(empresas, ibov, a)
    if avisos:
        md += "\n\n## Checagem do Monitor (apagar antes de publicar)\n\n" + "\n".join(f"- {x}" for x in avisos)
    SAIDA.mkdir(parents=True, exist_ok=True)
    out = SAIDA / f"{a.data.year}-S{a.semana:02d}_Basico_rascunho.md"
    out.write_text(md, encoding="utf-8")
    print(f"Rascunho: {out.relative_to(RAIZ)}")


if __name__ == "__main__":
    main()
