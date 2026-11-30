"""Formatação de números no padrão brasileiro, usada por todas as ferramentas."""

from __future__ import annotations

import math

MENOS = "−"  # sinal de menos tipográfico (−), como nos boletins


def _sem_valor(x) -> bool:
    return x is None or (isinstance(x, float) and math.isnan(x))


def num(x, casas: int = 2, sinal: bool = False) -> str:
    """1234.5 -> '1.234,50'. Com sinal=True: '+1.234,50' / '−1.234,50'."""
    if _sem_valor(x):
        return "—"
    s = f"{abs(x):,.{casas}f}".replace(",", "X").replace(".", ",").replace("X", ".")
    if x < 0 and s.strip("0,.") != "":
        return MENOS + s
    if sinal and x > 0:
        return "+" + s
    return s


def pct(x, casas: int = 2, sinal: bool = True) -> str:
    """0.0702 -> '+7,02%'. Recebe fração (0,07 = 7%)."""
    if _sem_valor(x):
        return "—"
    return num(x * 100, casas, sinal) + "%"


def pp(x, casas: int = 2) -> str:
    """Diferença em pontos percentuais; recebe fração. 0.0258 -> '2,58 p.p.'"""
    if _sem_valor(x):
        return "—"
    return num(abs(x) * 100, casas) + " p.p."


def brl(x, casas: int = 2) -> str:
    return "R$ " + num(x, casas)


def vezes(x, casas: int = 1) -> str:
    """Múltiplos: 2.5 -> '2,5x'."""
    return num(x, casas) + "x"


def ler_num(s) -> float | None:
    """Converte texto do Monitor/planilha para float.

    Aceita '1.234,56', '4,58%', 'R$ 21,26', '+7,28%', '−25,43%', '160.539'.
    Percentuais voltam como fração (4,58% -> 0.0458). Erros de planilha
    (#DIV/0!, #REF!, vazio) voltam como None.
    """
    if s is None:
        return None
    if isinstance(s, (int, float)):
        return float(s)
    t = str(s).strip()
    if not t or t.startswith("#"):
        return None
    eh_pct = t.endswith("%")
    t = t.replace("R$", "").replace("%", "").replace(MENOS, "-").replace(" ", "")
    t = t.replace(".", "").replace(",", ".")
    try:
        v = float(t)
    except ValueError:
        return None
    return v / 100 if eh_pct else v
