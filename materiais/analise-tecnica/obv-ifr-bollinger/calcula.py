"""Calcula OBV, IFR (14, Wilder) e Bandas de Bollinger (20, 2) para ALOS3 e TIMS3.
Entrada: precos_volume.csv (Yahoo Finance, fechamento e volume diário). Saída: indicadores.csv.
OBV começa em zero no primeiro pregão da janela (30/10/2025); o nível é arbitrário, só a direção importa."""
import csv, math, sys
INI, FIM = '2025-10-30', '2026-10-30'
src = sys.argv[1] if len(sys.argv) > 1 else 'precos_volume.csv'
dados = {}
for r in csv.DictReader(open(src)):
    dados.setdefault(r['ticker'], []).append((r['data'], float(r['fechamento']), int(r['volume'])))
macd = {}
for r in csv.DictReader(open('../macd-alos3-tims3/serie.csv')):
    macd[(r['ticker'], r['data'])] = (float(r['macd']), float(r['sinal']), float(r['histograma']))
out = []
for t, s in dados.items():
    c = [x[1] for x in s]
    # IFR de Wilder
    ag = al = None; ifr = [None]*len(c)
    for i in range(1, len(c)):
        g = max(c[i]-c[i-1], 0); l = max(c[i-1]-c[i], 0)
        if i < 14: ag = (ag or 0)+g; al = (al or 0)+l; continue
        if i == 14: ag = (ag+g)/14; al = (al+l)/14
        else: ag = (ag*13+g)/14; al = (al*13+l)/14
        ifr[i] = 100 if al == 0 else 100-100/(1+ag/al)
    obv = 0
    for i, (d, p, v) in enumerate(s):
        if i < 19: continue
        jan = c[i-19:i+1]; mm = sum(jan)/20; dp = math.sqrt(sum((x-mm)**2 for x in jan)/20)
        sup, inf = mm+2*dp, mm-2*dp
        if d < INI or d > FIM: continue
        if d > INI: obv += v if p > c[i-1] else (-v if p < c[i-1] else 0)
        m = macd.get((t, d), (None,)*3)
        out.append([t, d, f'{p:.2f}', v, obv, f'{ifr[i]:.1f}', f'{mm:.2f}', f'{sup:.2f}', f'{inf:.2f}',
                    f'{(p-inf)/(sup-inf):.2f}', f'{(sup-inf)/mm*100:.1f}', *m])
with open('indicadores.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['ticker','data','fechamento','volume','obv','ifr14','mm20','banda_sup','banda_inf','pct_b','largura_pct','macd','sinal','histograma'])
    w.writerows(out)
print(len(out))
