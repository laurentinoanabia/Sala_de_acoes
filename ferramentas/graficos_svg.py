"""Gráficos em SVG (sem dependências) para os relatórios em PDF.

Regras: um eixo por gráfico, uma cor por série, rótulo direto só onde ajuda, grade discreta.
Todas as funções recebem valores já calculados e devolvem uma string <svg>.
"""
from __future__ import annotations

import datetime as dt
import math
from html import escape

from formatos import num

AZUL, LARANJA, CINZA = "#2f68c0", "#c2571a", "#a9b3c1"
TINTA, TINTA2, GRADE = "#1b2430", "#5b6675", "#e3e8ef"


def _t(x, y, s, tam=9, cor=TINTA2, ancora="start", peso=400):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{tam}" fill="{cor}" text-anchor="{ancora}" '
            f'font-weight="{peso}">{escape(str(s))}</text>')


def _svg(w, h, corpo, titulo=""):
    return (f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{escape(titulo)}" '
            f'xmlns="http://www.w3.org/2000/svg">{"".join(corpo)}</svg>')


def _ticks(lo, hi, n=4):
    bruto = (hi - lo) / n or 1
    mag = 10 ** math.floor(math.log10(bruto))
    passo = next(m * mag for m in (1, 2, 2.5, 5, 10) if m * mag >= bruto)
    a, b = math.floor(lo / passo), math.ceil(hi / passo)
    return [i * passo for i in range(a, b + 1)]


def _barra(x, y0, y1, larg, cor):
    """Coluna da linha de base y0 até y1, com a ponta arredondada."""
    h = abs(y1 - y0)
    r = min(3, h, larg / 2)
    s = 1 if y1 < y0 else -1
    return (f'<path fill="{cor}" d="M{x:.1f},{y0:.1f} L{x:.1f},{y1 + s * r:.1f} Q{x:.1f},{y1:.1f} {x + r:.1f},{y1:.1f} '
            f'L{x + larg - r:.1f},{y1:.1f} Q{x + larg:.1f},{y1:.1f} {x + larg:.1f},{y1 + s * r:.1f} L{x + larg:.1f},{y0:.1f} Z"/>')


def _legenda(itens, x=0, y=9):
    out = []
    for nome, cor in itens:
        out.append(f'<rect x="{x}" y="{y - 7}" width="8" height="8" rx="2" fill="{cor}"/>')
        out.append(_t(x + 12, y, nome, 9, TINTA2))
        x += 26 + len(nome) * 4.9
    return out


def colunas(rotulos, series, casas=0, w=520, h=190, destaque=None, sufixo="", cor_neg=None):
    """series: [(nome, valores)] (1 a 3). `destaque`: índices pintados em laranja (série única)."""
    vals = [v for _, vs in series for v in vs if v is not None]
    lo, hi = min(0, min(vals)), max(0, max(vals))
    folga = (hi - lo) * .1
    lo, hi = (lo - folga if lo < 0 else 0), (hi + folga if hi > 0 else 0)
    topo = 20 if len(series) > 1 else 8
    base = h - 18
    y = lambda v: topo + (hi - v) / (hi - lo) * (base - topo)
    cores = [AZUL, LARANJA, CINZA]
    c = _legenda([(n, cores[i]) for i, (n, _) in enumerate(series)]) if len(series) > 1 else []
    banda = w / len(rotulos)
    larg = min(30 if len(series) == 1 else 26, banda * .74 / len(series))
    for i, r in enumerate(rotulos):
        x0 = banda * i + (banda - larg * len(series) - 2 * (len(series) - 1)) / 2
        for k, (_, vs) in enumerate(series):
            v = vs[i]
            if v is None:
                continue
            cor = cores[k]
            if len(series) == 1 and ((destaque and i in destaque) or (cor_neg and v < 0)):
                cor = cor_neg or LARANJA
            x = x0 + k * (larg + 2)
            c.append(_barra(x, y(0), y(v), larg, cor))
            c.append(_t(x + larg / 2, y(v) + (-4 if v >= 0 else 11), num(v, casas) + sufixo, 9, TINTA, "middle", 600))
        c.append(_t(banda * i + banda / 2, h - 4, r, 9, TINTA2, "middle"))
    c.append(f'<line x1="0" x2="{w}" y1="{y(0):.1f}" y2="{y(0):.1f}" stroke="{TINTA2}" stroke-width=".8"/>')
    return _svg(w, h, c)


def empilhadas(rotulos, partes, casas=0, w=520, h=200):
    """partes: [(nome, valores)] empilhadas; rótulo dentro quando cabe, total no topo."""
    cores = [LARANJA, AZUL, CINZA]
    tot = [sum(p[1][i] for p in partes) for i in range(len(rotulos))]
    topo, base = 32, h - 18
    esc = (base - topo) / max(tot)
    c = _legenda([(n, cores[i]) for i, (n, _) in enumerate(partes)])
    banda = w / len(rotulos)
    larg = min(46, banda * .7)
    for i, r in enumerate(rotulos):
        x, yb = banda * i + (banda - larg) / 2, base
        for k, (_, vs) in enumerate(partes):
            alt = vs[i] * esc
            c.append(f'<rect x="{x:.1f}" y="{yb - alt:.1f}" width="{larg:.1f}" height="{max(alt - 1.5, 0):.1f}" fill="{cores[k]}"/>')
            if alt > 15:
                c.append(_t(x + larg / 2, yb - alt / 2 + 3, num(vs[i], casas), 9, "#fff", "middle", 600))
            yb -= alt
        c.append(_t(x + larg / 2, yb - 4, num(tot[i], casas), 9, TINTA, "middle", 600))
        c.append(_t(x + larg / 2, h - 4, r, 9, TINTA2, "middle"))
    return _svg(w, h, c)


def cascata(itens, casas=1, w=520, h=210):
    """itens: [(rótulo, valor, tipo)], tipo 'total' (do zero) ou 'var' (variação). Rótulo aceita '|' para quebrar."""
    acum, segs = 0, []
    for r, v, tipo in itens:
        ini = 0 if tipo == "total" else acum
        acum = ini + v
        segs.append((r, v, tipo, ini, acum))
    lo = min(0, *(min(s[3], s[4]) for s in segs))
    hi = max(0, *(max(s[3], s[4]) for s in segs))
    f = (hi - lo) * .09
    lo, hi = lo - f, hi + f
    topo, base = 4, h - 28
    y = lambda v: topo + (hi - v) / (hi - lo) * (base - topo)
    banda = w / len(segs)
    larg = min(38, banda * .72)
    c = [f'<line x1="0" x2="{w}" y1="{y(0):.1f}" y2="{y(0):.1f}" stroke="{TINTA2}" stroke-width=".8"/>']
    for i, (r, v, tipo, a, b) in enumerate(segs):
        x = banda * i + (banda - larg) / 2
        cor = "#4a5667" if tipo == "total" else (AZUL if v >= 0 else LARANJA)
        ya, yb = y(max(a, b)), y(min(a, b))
        c.append(f'<rect x="{x:.1f}" y="{ya:.1f}" width="{larg:.1f}" height="{max(yb - ya, 1):.1f}" rx="2" fill="{cor}"/>')
        acima = v >= 0
        c.append(_t(x + larg / 2, ya - 4 if acima else yb + 11, num(v, casas, sinal=tipo != "total"), 9, TINTA, "middle", 600))
        if i < len(segs) - 1:
            c.append(f'<line x1="{x + larg:.1f}" x2="{x + banda:.1f}" y1="{y(b):.1f}" y2="{y(b):.1f}" stroke="{CINZA}" stroke-width=".8"/>')
        for k, linha in enumerate(r.split("|")):
            c.append(_t(x + larg / 2, h - 15 + k * 10, linha, 8.3, TINTA2, "middle"))
    return _svg(w, h, c)


def linhas_tempo(series, eventos=(), w=520, h=230, casas=0):
    """series: [(nome, [(data ISO, valor)], cor)]; eventos: [(data ISO, número)] marcados na 1ª série."""
    pts = [v for _, s, _ in series for _, v in s]
    tk = _ticks(min(0, min(pts)), max(pts))
    lo, hi = tk[0], tk[-1]
    d = lambda s: dt.date.fromisoformat(s).toordinal()
    x0, x1 = d(series[0][1][0][0]), d(series[0][1][-1][0])
    esq, dirt, topo, base = 26, w - 70, 14, h - 18
    X = lambda s: esq + (d(s) - x0) / (x1 - x0) * (dirt - esq)
    Y = lambda v: topo + (hi - v) / (hi - lo) * (base - topo)
    c = []
    for t in tk:
        c.append(f'<line x1="{esq}" x2="{dirt}" y1="{Y(t):.1f}" y2="{Y(t):.1f}" stroke="{GRADE}" stroke-width="1"/>')
        c.append(_t(esq - 5, Y(t) + 3, num(t, casas), 8.5, TINTA2, "end"))
    ano = series[0][1][-1][0][:4]
    for m, nome in enumerate("jan fev mar abr mai jun jul ago set out nov dez".split(), 1):
        s = f"{ano}-{m:02d}-01"
        if x0 <= d(s) <= x1:
            c.append(_t(X(s) + (dirt - esq) / 24, h - 4, nome, 8.5, TINTA2, "middle"))
    # rótulos finais afastados quando as séries terminam próximas
    yr = {}
    for nome, s, _ in sorted(series, key=lambda z: -z[1][-1][1]):
        yr[nome] = max(Y(s[-1][1]), max(yr.values(), default=-99) + 25)
    for nome, s, cor in reversed(series):
        c.append('<polyline fill="none" stroke="%s" stroke-width="1.8" stroke-linejoin="round" points="%s"/>' % (
            cor, " ".join(f"{X(a):.1f},{Y(b):.1f}" for a, b in s)))
        ult = s[-1]
        c.append(f'<circle cx="{X(ult[0]):.1f}" cy="{Y(ult[1]):.1f}" r="3.5" fill="{cor}" stroke="#fff" stroke-width="1.5"/>')
        c.append(_t(dirt + 8, yr[nome] + 3, nome, 9, TINTA, "start", 600))
        c.append(_t(dirt + 8, yr[nome] + 14, num(ult[1], 0), 9, TINTA2))
    mapa = dict(series[0][1])
    datas = [a for a, _ in series[0][1]]
    for data, n in eventos:
        dd = next(a for a in datas if a >= data)
        xx, yy = X(dd), Y(mapa[dd])
        c.append(f'<circle cx="{xx:.1f}" cy="{yy:.1f}" r="7" fill="#fff" stroke="{TINTA}" stroke-width="1"/>')
        c.append(_t(xx, yy + 3, n, 8.5, TINTA, "middle", 700))
    return _svg(w, h, c)


def paineis(rotulos, series, casas=0, w=520, h=120, colunas_=4):
    """Pequenos múltiplos: uma linha por painel, todos começando do zero, com início, pico e fim rotulados."""
    c, pw = [], w / colunas_
    lin = math.ceil(len(series) / colunas_)
    alt = h
    for k, (nome, vs) in enumerate(series):
        ox, oy = (k % colunas_) * pw, (k // colunas_) * alt
        c.append(_t(ox + 2, oy + 10, nome, 9, TINTA, "start", 600))
        a, b, t, bs = ox + 12, ox + pw - 20, oy + 28, oy + alt - 18
        hi = max(vs)
        X = lambda i: a + i / (len(vs) - 1) * (b - a)
        Y = lambda v: bs - v / hi * (bs - t)
        c.append(f'<line x1="{a - 8}" x2="{b + 8}" y1="{bs}" y2="{bs}" stroke="{TINTA2}" stroke-width=".7"/>')
        c.append('<polyline fill="none" stroke="%s" stroke-width="1.8" stroke-linejoin="round" points="%s"/>' % (
            AZUL, " ".join(f"{X(i):.1f},{Y(v):.1f}" for i, v in enumerate(vs))))
        for i in sorted({0, vs.index(hi), len(vs) - 1}):
            c.append(f'<circle cx="{X(i):.1f}" cy="{Y(vs[i]):.1f}" r="3" fill="{AZUL}" stroke="#fff" stroke-width="1.2"/>')
            desce = i == len(vs) - 1 and vs[i - 1] > vs[i]  # rótulo final abaixo da linha que cai
            c.append(_t(X(i) + (4 if desce else 0), Y(vs[i]) + (13 if desce else -6), num(vs[i], casas), 8.5, TINTA, "middle", 600))
        c.append(_t(a, bs + 11, rotulos[0], 8, TINTA2, "middle"))
        c.append(_t(b, bs + 11, rotulos[-1], 8, TINTA2, "middle"))
    return _svg(w, alt * lin, c)


def barras_h(itens, destaque, casas=1, sufixo="%", w=520, passo=13, sinal=True):
    """itens: [(rótulo, valor)] já ordenados; destaque: rótulo (ou lista de rótulos) em laranja."""
    vals = [v for _, v in itens]
    lo, hi = min(0, min(vals)), max(0, max(vals))
    esq, dirt = 100, w - 45
    X = lambda v: esq + (v - lo) / (hi - lo) * (dirt - esq)
    c = []
    for i, (r, v) in enumerate(itens):
        y, alvo = i * passo, r in destaque if isinstance(destaque, (list, tuple)) else r == destaque
        a, b = sorted((X(0), X(v)))
        c.append(f'<rect x="{a:.1f}" y="{y + 2}" width="{max(b - a, 1):.1f}" height="{passo - 4}" rx="2" fill="{LARANJA if alvo else CINZA}"/>')
        c.append(_t(0, y + passo - 4, r, 8.8, TINTA if alvo else TINTA2, "start", 700 if alvo else 400))
        c.append(_t(X(v) + (4 if v >= 0 else -4), y + passo - 4, num(v, casas, sinal) + sufixo, 8.8, TINTA,
                    "start" if v >= 0 else "end", 700 if alvo else 400))
    c.append(f'<line x1="{X(0):.1f}" x2="{X(0):.1f}" y1="0" y2="{len(itens) * passo}" stroke="{TINTA2}" stroke-width=".8"/>')
    return _svg(w, len(itens) * passo + 2, c)


def dispersao(pontos, eixo_x, eixo_y, w=520, h=300, ajuste=None):
    """pontos: [(rótulo, x, y, cor)]; ajuste: {rótulo: (dx, dy, âncora)} para desfazer sobreposição de rótulos."""
    esq, base, topo, dirt = 34, h - 30, 16, w - 24
    tx, ty = _ticks(min(p[1] for p in pontos), max(p[1] for p in pontos), 5), _ticks(min(0, *(p[2] for p in pontos)), max(p[2] for p in pontos), 5)
    X = lambda v: esq + (v - tx[0]) / (tx[-1] - tx[0]) * (dirt - esq)
    Y = lambda v: base - (v - ty[0]) / (ty[-1] - ty[0]) * (base - topo)
    c = [f'<line x1="{esq}" x2="{dirt}" y1="{Y(t):.1f}" y2="{Y(t):.1f}" stroke="{TINTA2 if t == 0 else GRADE}" stroke-width=".8"/>' for t in ty]
    c += [_t(esq - 5, Y(t) + 3, num(t, 0), 8.8, TINTA2, "end") for t in ty] + [_t(X(t), base + 13, num(t, 0), 8.8, TINTA2, "middle") for t in tx]
    if tx[0] < 0 < tx[-1]:
        c.append(f'<line x1="{X(0):.1f}" x2="{X(0):.1f}" y1="{topo}" y2="{base}" stroke="{TINTA2}" stroke-width=".8"/>')
    c += [_t(0, 8, eixo_y, 8.8), _t(dirt, h - 3, eixo_x, 8.8, TINTA2, "end")]
    for r, x, y, cor in pontos:
        dx, dy, a = (ajuste or {}).get(r, (7, 3, "start"))
        c.append(f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="4.5" fill="{cor}" stroke="#fff" stroke-width="1.5"/>')
        c.append(_t(X(x) + dx, Y(y) + dy, r, 8.6, TINTA, a))
    return _svg(w, h, c)
