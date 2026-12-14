"""Caminhos, leitura da carteira e utilidades comuns da base fundamentalista."""
from __future__ import annotations

import csv
import hashlib
import io
import time
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
DADOS = RAIZ / "dados"
CVM = DADOS / "cvm"
BRUTOS = CVM / "brutos"
MERCADO = DADOS / "mercado"
BASE = DADOS / "base"
CARTEIRA = RAIZ / "carteira" / "basico.csv"
CONFIG = RAIZ / "ferramentas" / "fundamentos" / "config"

URL_CVM = "https://dados.cvm.gov.br/dados/CIA_ABERTA"
UA = "Mozilla/5.0 (compatible; SalaDeAcoes-UFPB/1.0; +https://github.com/laurentinoanabia/Sala_de_acoes)"


def agora_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def carteira() -> list[dict]:
    with open(CARTEIRA, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def baixar(url: str, tentativas: int = 4) -> tuple[bytes, dict]:
    """Baixa uma URL com novas tentativas. Devolve (conteúdo, cabeçalhos)."""
    ultimo = None
    for i in range(tentativas):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=300) as r:
                return r.read(), dict(r.headers)
        except Exception as e:  # noqa: BLE001
            ultimo = e
            if getattr(e, "code", None) == 404:
                raise
            time.sleep(5 * (i + 1))
    raise RuntimeError(f"falha ao baixar {url}: {ultimo}")


def sha256(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def ler_csv_cvm(b: bytes) -> csv.DictReader:
    """Arquivos da CVM: separador ';', codificação latin-1."""
    return csv.DictReader(io.StringIO(b.decode("latin-1")), delimiter=";")


def escrever_csv(caminho: Path, linhas: list[dict], campos: list[str]) -> None:
    caminho.parent.mkdir(parents=True, exist_ok=True)
    with open(caminho, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=campos, delimiter=";", extrasaction="ignore")
        w.writeheader()
        w.writerows(linhas)


def ler_csv(caminho: Path) -> list[dict]:
    with open(caminho, encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter=";"))
