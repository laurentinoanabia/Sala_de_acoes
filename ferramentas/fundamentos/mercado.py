"""Dados de mercado (FONTE COMPLEMENTAR, não CVM).

A CVM não publica cotações históricas, valor de mercado nem beta. Para os indicadores de mercado
usamos a série diária do Yahoo Finance (endpoint público "chart", códigos <TICKER>.SA e ^BVSP),
guardada sem alteração em dados/mercado/precos/<TICKER>.csv com a fonte e a data de extração.

  fechamento            preço de fechamento do pregão, como negociado (sem ajuste de proventos);
                        o Yahoo já corrige desdobramentos/grupamentos na série inteira
  fechamento_ajustado   fechamento ajustado por proventos e eventos (uso: retornos e beta)
  eventos               desdobramentos/grupamentos e proventos informados pela fonte

Toda cotação usada num indicador cita a data do pregão. Divergências com a B3 devem ser
registradas em dados/mercado/LEIA-ME.md.
"""
from __future__ import annotations

import json
import time
from datetime import datetime, timezone

import yaml

from .comum import CONFIG, MERCADO, agora_iso, baixar, carteira, escrever_csv

FONTE = "Yahoo Finance (query1.finance.yahoo.com/v8/finance/chart), fonte complementar, não CVM"
INICIO = int(datetime(2022, 12, 1, tzinfo=timezone.utc).timestamp())


def _serie(codigo: str) -> tuple[list[dict], list[dict]]:
    fim = int(time.time())
    url = (f"https://query1.finance.yahoo.com/v8/finance/chart/{codigo}?period1={INICIO}&period2={fim}"
           "&interval=1d&events=div%2Csplits&includeAdjustedClose=true")
    b, _ = baixar(url)
    r = json.loads(b)["chart"]["result"][0]
    ts = r.get("timestamp") or []
    q = r["indicators"]["quote"][0]
    adj = (r["indicators"].get("adjclose") or [{}])[0].get("adjclose") or [None] * len(ts)
    tz = r["meta"].get("gmtoffset", -10800)
    linhas = []
    for i, t in enumerate(ts):
        if q["close"][i] is None:
            continue
        d = datetime.fromtimestamp(t + tz, tz=timezone.utc).date().isoformat()
        linhas.append({"data": d, "fechamento": q["close"][i], "fechamento_ajustado": adj[i],
                       "volume": q["volume"][i]})
    ev = []
    for tipo, chave in (("dividendo", "dividends"), ("desdobramento", "splits")):
        for e in (r.get("events", {}).get(chave) or {}).values():
            d = datetime.fromtimestamp(e["date"] + tz, tz=timezone.utc).date().isoformat()
            if tipo == "dividendo":
                ev.append({"data": d, "tipo": "provento (por ação, ajustado a desdobramentos)", "valor": e["amount"]})
            else:
                ev.append({"data": d, "tipo": "desdobramento/grupamento", "valor": f"{e['numerator']}:{e['denominator']}"})
    return linhas, sorted(ev, key=lambda x: x["data"])


def main() -> None:
    quando = agora_iso()
    codigos = [c["ticker"] for c in carteira()]
    cfg_p = CONFIG / "empresas.yaml"
    cfg = (yaml.safe_load(cfg_p.read_text(encoding="utf-8")) or {}) if cfg_p.exists() else {}
    for tk in list(codigos):  # tickers de cada classe (ON e PN) usados no valor de mercado
        for t2 in ((cfg.get(tk) or {}).get("classes") or {}).values():
            if t2 not in codigos:
                codigos.append(t2)
    codigos.append("^BVSP")
    falhas = []
    for tk in codigos:
        cod = tk if tk.startswith("^") else f"{tk}.SA"
        nome = "IBOV" if tk == "^BVSP" else tk
        try:
            linhas, ev = _serie(cod)
        except Exception as e:  # noqa: BLE001
            falhas.append(f"{tk}: {e}")
            continue
        for l in linhas:
            l.update(fonte=FONTE, data_extracao=quando)
        escrever_csv(MERCADO / "precos" / f"{nome}.csv", linhas,
                     ["data", "fechamento", "fechamento_ajustado", "volume", "fonte", "data_extracao"])
        escrever_csv(MERCADO / "eventos" / f"{nome}.csv", ev, ["data", "tipo", "valor"])
        print(f"  {nome}: {len(linhas)} pregões, {len(ev)} eventos")
        time.sleep(1)
    (MERCADO / "ultima_coleta.txt").write_text(quando + "\n" + "\n".join(falhas), encoding="utf-8")
    if falhas:
        print("Falhas:", *falhas, sep="\n  ")
