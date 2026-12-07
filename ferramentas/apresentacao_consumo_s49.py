"""Monta a apresentação de 5 min do Setor Consumo (semana 49) sobre o Template24 da Sala de Ações."""
import copy, csv, statistics as st, sys
from pathlib import Path
from pptx import Presentation
from pptx.util import Emu, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION, XL_LABEL_POSITION
from pptx.opc.constants import RELATIONSHIP_TYPE as RT

RAIZ = Path("/home/user/Sala_de_acoes")
sys.path.insert(0, str(RAIZ / "ferramentas"))
from formatos import pct, num, ler_num  # noqa

TPL, OUT = sys.argv[1], sys.argv[2]
NAVY, AZUL, CIANO, CINZA, CLARO = (RGBColor(0x26, 0x32, 0x48), RGBColor(0x3F, 0x53, 0x78), RGBColor(0x2E, 0xB6, 0xE6),
                                   RGBColor(0x43, 0x43, 0x43), RGBColor(0xE8, 0xED, 0xF4))
POS, NEG, BRANCO = RGBColor(0x1F, 0x7A, 0x4A), RGBColor(0xC0, 0x39, 0x2B), RGBColor(0xFF, 0xFF, 0xFF)
FONTE = "Roboto Condensed"

# ---------- dados (Monitor, aba CONSUMO, atualização 03/12/2026) ----------
D = {}
for r in csv.DictReader(open(RAIZ / "boletins/semanal/dados/2026-12-03_CONSUMO.csv", encoding="utf-8")):
    e, m, s, a = (float(r[k]) for k in ("entrada", "mes_ant", "sem_ant", "atual"))
    D[r["ticker"]] = dict(nome=r["empresa"], sub=r["subsetor"], preco=a, sem=a / s - 1, mes=a / m - 1, ano=a / e - 1,
                          vol=float(r["vol_49"]) / float(r["vol_48"]) - 1)
ESC = ["LREN3", "SLCE3", "ABEV3", "FLRY3", "YDUQ3"]
setor = {k: st.mean(d[k] for d in D.values()) for k in ("sem", "mes", "ano")}
escol = {k: st.mean(D[t][k] for t in ESC) for k in ("sem", "mes", "ano")}
assert pct(setor["ano"]) == "−12,14%" and pct(escol["ano"]) == "+10,03%" and pct(escol["sem"]) == "−4,41%"
IBOV = dict(sem=-0.0332, mes=-0.0429, ano=0.0633)
CDI = dict(sem=0.0020, mes=0.0015, ano=0.1289)

prs = Presentation(TPL)
modelo = prs.slides[1]


def novo_slide(titulo):
    s = prs.slides.add_slide(modelo.slide_layout)
    for ph in list(s.placeholders):
        ph._element.getparent().remove(ph._element)
    for el in modelo.shapes._spTree.iterchildren():
        if el.tag.endswith("}nvGrpSpPr") or el.tag.endswith("}grpSpPr"):
            continue
        novo = copy.deepcopy(el)
        s.shapes._spTree.append(novo)
    for rel in modelo.part.rels.values():
        if rel.reltype == RT.IMAGE:
            rid = s.part.relate_to(rel.target_part, RT.IMAGE)
            for b in s.shapes._spTree.iter("{http://schemas.openxmlformats.org/drawingml/2006/main}blip"):
                if b.get("{http://schemas.openxmlformats.org/officeDocument/2006/relationships}embed") == rel.rId:
                    b.set("{http://schemas.openxmlformats.org/officeDocument/2006/relationships}embed", rid)
    for sh in s.shapes:
        if sh.has_text_frame and sh.text_frame.text.strip() == "TÍTULO 1":
            run = sh.text_frame.paragraphs[0].runs[0]
            run.text = titulo
            for r in sh.text_frame.paragraphs[0].runs[1:]:
                r.text = ""
            sh.width = Emu(6000000)
            if len(titulo) > 34:
                run.font.size = Pt(19)
    return s


def caixa(s, x, y, w, h, linhas, tam=12, cor=CINZA, fundo=None, anc=MSO_ANCHOR.TOP, alin=PP_ALIGN.LEFT):
    """linhas: lista de str ou lista de [(texto, {bold, cor, tam})]."""
    tb = s.shapes.add_textbox(Emu(x), Emu(y), Emu(w), Emu(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anc
    tf.margin_left = tf.margin_right = Emu(70000)
    tf.margin_top = tf.margin_bottom = Emu(40000)
    if fundo is not None:
        tb.fill.solid(); tb.fill.fore_color.rgb = fundo
    for i, ln in enumerate(linhas):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = alin
        p.space_after = Pt(4)
        partes = [(ln, {})] if isinstance(ln, str) else ln
        for txt, o in partes:
            r = p.add_run(); r.text = txt
            f = r.font; f.name = FONTE; f.size = Pt(o.get("tam", tam)); f.bold = o.get("bold", False)
            f.color.rgb = o.get("cor", cor)
    return tb


def tabela(s, x, y, w, cab, linhas, larg, destaque=(), tam=10.5, alt=230000, esq=(0,)):
    t = s.shapes.add_table(len(linhas) + 1, len(cab), Emu(x), Emu(y), Emu(w), Emu(alt * (len(linhas) + 1))).table
    for j, lw in enumerate(larg):
        t.columns[j].width = Emu(int(w * lw))
    for i in range(len(linhas) + 1):
        t.rows[i].height = Emu(alt)
        for j in range(len(cab)):
            cel = t.cell(i, j)
            cel.margin_top = cel.margin_bottom = Emu(15000)
            cel.margin_left = cel.margin_right = Emu(60000)
            cel.vertical_anchor = MSO_ANCHOR.MIDDLE
            v = cab[j] if i == 0 else linhas[i - 1][j]
            cor = BRANCO if i == 0 else CINZA
            if i and isinstance(v, float):
                cor = POS if v > 0 else NEG if v < 0 else CINZA
                v = pct(v)
            p = cel.text_frame.paragraphs[0]
            p.alignment = PP_ALIGN.LEFT if j in esq else PP_ALIGN.RIGHT
            r = p.add_run(); r.text = str(v)
            r.font.name = FONTE; r.font.size = Pt(tam); r.font.color.rgb = cor
            r.font.bold = i == 0 or (i - 1) in destaque
            cel.fill.solid()
            cel.fill.fore_color.rgb = NAVY if i == 0 else (CLARO if (i - 1) in destaque else BRANCO)
    return t


def fonte(s, txt):
    caixa(s, 250000, 4560000, 6900000, 300000, [txt], tam=8, cor=RGBColor(0x70, 0x70, 0x70))


def estilo_grafico(ch, tam=10):
    ch.font.name = FONTE; ch.font.size = Pt(tam); ch.font.color.rgb = CINZA


# ---------- 1. capa ----------
capa = prs.slides[0]
for sh in capa.shapes:
    if not sh.has_text_frame:
        continue
    t = sh.text_frame.text
    if t == "Título":
        sh.text_frame.paragraphs[0].runs[0].text = "Setor Consumo: Resumo da Semana"
        for r in sh.text_frame.paragraphs[0].runs[1:]: r.text = ""
    elif t == "SEMANA":
        sh.width = Emu(3000000); sh.left = Emu(1980000)
        sh.text_frame.paragraphs[0].runs[0].text = "SEMANA 49 · 27/11 a 03/12/2026"
        for r in sh.text_frame.paragraphs[0].runs[1:]: r.text = ""
    elif t == "Analista Acadêmico:":
        sh.text_frame.paragraphs[0].runs[-1].text = sh.text_frame.paragraphs[0].runs[-1].text + " Arthur Almeida"

# ---------- 2. momento do mercado ----------
s = novo_slide("MOMENTO DO MERCADO")
cd = CategoryChartData()
cd.categories = ["31/12/25", "31/10", "23/11", "26/11", "30/11", "03/12"]
cd.add_series("Ibovespa (pontos)", (160539, 165529, 164796, 176800, 178348, 170703))
gf = s.shapes.add_chart(XL_CHART_TYPE.LINE_MARKERS, Emu(250000), Emu(1250000), Emu(4600000), Emu(3250000), cd).chart
estilo_grafico(gf)
gf.has_legend = False
gf.has_title = True; gf.chart_title.text_frame.text = "Ibovespa no Monitor (pontos)"
gf.chart_title.text_frame.paragraphs[0].runs[0].font.size = Pt(11); gf.chart_title.text_frame.paragraphs[0].runs[0].font.bold = True
ser = gf.plots[0].series[0]
ser.format.line.color.rgb = AZUL; ser.format.line.width = Pt(2.5); ser.smooth = False
ser.marker.format.fill.solid(); ser.marker.format.fill.fore_color.rgb = CIANO
pl = gf.plots[0]; pl.has_data_labels = True
pl.data_labels.number_format = '#,##0'; pl.data_labels.number_format_is_linked = False
pl.data_labels.font.size = Pt(9); pl.data_labels.position = XL_LABEL_POSITION.ABOVE
va = gf.value_axis; va.minimum_scale = 155000; va.maximum_scale = 185000; va.has_major_gridlines = True
va.major_gridlines.format.line.color.rgb = RGBColor(0xE3, 0xE3, 0xE3); va.tick_labels.number_format = '#,##0'
va.tick_labels.number_format_is_linked = False
caixa(s, 5000000, 1500000, 3900000, 3000000, [
    [("No ano: alta. ", {"bold": True, "cor": NAVY}), ("Ibovespa +6,33% desde 31/12/2025.", {})],
    [("No curto prazo: sem tendência. ", {"bold": True, "cor": NAVY}),
     ("Subiu de 164,8 mil para 178,3 mil pontos entre 23/11 e 30/11 e devolveu 4,3% em 3 pregões de dezembro.", {})],
    [("Por quê? ", {"bold": True, "cor": NAVY}),
     ("Macro fiscal: em 03/12 o índice perdeu os 171 mil pontos e o dólar foi a R$ 5,68, depois que o governo descartou cortes em saúde e educação.", {})],
    [("Leitura: ", {"bold": True, "cor": CIANO}), ("mercado volátil, em correção dentro de um ano de alta.", {"bold": True})],
], tam=12.5)
fonte(s, "Fonte: Monitor 2026 (linha IBOVESPA; 31/10 da edição anterior). Notícias: Exame e InfoMoney, 03/12/2026.")

# ---------- 3. retornos ----------
s = novo_slide("QUAIS FORAM OS RETORNOS?")
linhas = [["Setor Consumo", setor["sem"], setor["mes"], setor["ano"]],
          ["Ibovespa", IBOV["sem"], IBOV["mes"], IBOV["ano"]],
          ["CDI (estimado)", "≈ +0,20%", "≈ +0,15%", "≈ +12,89%"]]
tabela(s, 300000, 1300000, 4700000, ["", "Semana", "Mês", "Ano"], linhas, [0.37, 0.21, 0.21, 0.21], destaque=(0,), tam=12, alt=300000)
rank = [["1º", "Energia", 0.0405], ["2º", "Básico", 0.0074], ["3º", "Financeiro", -0.0263],
        ["4º", "Imobiliário", -0.1059], ["5º", "Consumo", setor["ano"]]]
caixa(s, 300000, 2600000, 4700000, 300000, [[("Ranking dos setores no ano (Monitor)", {"bold": True, "cor": NAVY})]], tam=11)
tabela(s, 300000, 2880000, 4700000, ["", "Setor", "Ano"], rank, [0.15, 0.55, 0.30], destaque=(4,), tam=10.5, alt=245000, esq=(0, 1))
caixa(s, 5250000, 1400000, 3650000, 3100000, [
    [("−6,39% na semana", {"bold": True, "cor": NEG, "tam": 18})],
    "18 das 20 ações caíram; só a SLC subiu (+6,09%) e a Hapvida ficou estável.",
    "3,07 p.p. pior que o Ibovespa. O varejo de moda puxou a queda (−12,53%).",
    [("No ano, −12,14%: ", {"bold": True, "cor": NAVY}), ("último entre os setores, 18,47 p.p. atrás do Ibovespa e ~25 p.p. atrás do CDI.", {})],
], tam=12.5)
fonte(s, "Fonte: Monitor 2026, 03/12/2026 (Transp./Telecom. não atualizada). CDI estimado: 13,65% a.a. em dezembro; conferir no BCB.")

# ---------- 4. as escolhidas ----------
s = novo_slide("NOSSAS ESCOLHIDAS")
lin = [[f'{D[t]["nome"]} ({t})', D[t]["sem"], D[t]["mes"], D[t]["ano"]] for t in sorted(ESC, key=lambda t: -D[t]["ano"])]
lin += [["Média das 5 escolhidas", escol["sem"], escol["mes"], escol["ano"]],
        ["Setor Consumo (20 ações)", setor["sem"], setor["mes"], setor["ano"]],
        ["Ibovespa", IBOV["sem"], IBOV["mes"], IBOV["ano"]],
        ["CDI (estimado)", "≈ +0,20%", "≈ +0,15%", "≈ +12,89%"]]
tabela(s, 300000, 1300000, 5300000, ["Ação", "Semana", "Mês", "Ano"], lin, [0.46, 0.18, 0.18, 0.18], destaque=(5,), tam=11, alt=265000)
caixa(s, 5800000, 1450000, 3150000, 3000000, [
    [("+10,03% no ano", {"bold": True, "cor": POS, "tam": 20})],
    "As 5 escolhidas, com pesos iguais, batem com folga o setor (−12,14%) e o Ibovespa (+6,33%), mas ficam abaixo do CDI (≈ +12,89%).",
    [("Na semana, ", {}), ("−4,41%", {"bold": True, "cor": NEG}), (": caíram menos que o setor (−6,39%), mas mais que o Ibovespa (−3,32%).", {})],
], tam=12.5)
fonte(s, "Fonte: Monitor 2026, 03/12/2026. Carteira de pesos iguais desde 31/12/2025. Cálculo próprio.")

# ---------- 5. deu certo ou errado? ----------
s = novo_slide("DEU CERTO? POR QUÊ?")
caixa(s, 300000, 1300000, 4250000, 3200000, [
    [("Deu certo", {"bold": True, "cor": POS, "tam": 15})],
    [("Fleury +58,13% ", {"bold": True}), ("— lucro de R$ 264,3 milhões no 3T26 (+42,9%) e R$ 174,2 milhões em JCP aprovados.", {})],
    [("SLC Agrícola +20,08% ", {"bold": True}), ("— compra de terras no MT por R$ 669 milhões (03/11); Santander elevou para compra (01/12).", {})],
    [("Ambev +17,00% ", {"bold": True}), ("— lucro do 3T26 acima do esperado e recompra de até 190 milhões de ações, apesar da cerveja fraca no Brasil.", {})],
], tam=12)
caixa(s, 4700000, 1300000, 4250000, 3200000, [
    [("Deu errado", {"bold": True, "cor": NEG, "tam": 15})],
    [("Lojas Renner −31,91% ", {"bold": True}), ("— cortou o guidance no 2T26 por vendas fracas; juros longos altos pesam no varejo.", {})],
    [("YDUQS −13,13% ", {"bold": True}), ("— incorporação da Afya aprovada em 25/11: 569,6 milhões de ações novas; acionistas atuais ficam com 31%.", {})],
    [("Risco: ", {"bold": True, "cor": NAVY}), ("3 das 5 batem o CDI, mas Renner e YDUQS levam a média para baixo dele.", {})],
], tam=12)
fonte(s, "Fontes: Visno Invest e InfoMoney (Fleury); ADVFN e Money Times (SLC); InfoMoney e Investidor10 (Ambev); Suno (Renner); TV Sim Brasil, 26/11/2026 (YDUQS).")

# ---------- 6. por que não outras? ----------
s = novo_slide("E SE FOSSE O ASSAÍ?")
cd = CategoryChartData()
ordem = ["FLRY3", "ASAI3", "SLCE3", "ABEV3", "MGLU3", "YDUQ3", "LREN3"]
cd.categories = ordem
cd.add_series("Retorno no ano", [round(D[t]["ano"] * 100, 2) for t in ordem])
gf = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, Emu(250000), Emu(1250000), Emu(4700000), Emu(3250000), cd).chart
estilo_grafico(gf)
gf.has_legend = False
gf.has_title = True; gf.chart_title.text_frame.text = "Retorno no ano (%) · escolhidas x Assaí e Magazine Luiza"
gf.chart_title.text_frame.paragraphs[0].runs[0].font.size = Pt(11); gf.chart_title.text_frame.paragraphs[0].runs[0].font.bold = True
pl = gf.plots[0]; pl.gap_width = 60; pl.has_data_labels = True
pl.data_labels.number_format = '+0.0;−0.0'; pl.data_labels.number_format_is_linked = False; pl.data_labels.font.size = Pt(9)
gf.value_axis.has_major_gridlines = True; gf.value_axis.major_gridlines.format.line.color.rgb = RGBColor(0xE3, 0xE3, 0xE3)
gf.category_axis.tick_labels.font.size = Pt(9)
from pptx.enum.chart import XL_TICK_LABEL_POSITION
gf.category_axis.tick_label_position = XL_TICK_LABEL_POSITION.LOW
for i, t in enumerate(ordem):
    pt = pl.series[0].points[i]
    pt.format.fill.solid()
    pt.format.fill.fore_color.rgb = CIANO if t in ("ASAI3", "MGLU3") else (AZUL if D[t]["ano"] >= 0 else NEG)
caixa(s, 5150000, 1350000, 3800000, 3150000, [
    [("Assaí +47,94% no ano ", {"bold": True, "cor": NAVY}), ("(em azul-claro): 2ª melhor do setor, fora da carteira. Magazine Luiza: +12,34%.", {})],
    [("Na semana, o Assaí caiu −3,23% ", {"bold": True}), ("com volume +24,42%, sinal de pressão vendedora.", {})],
    [("Trocar Renner por Assaí ", {"bold": True}), ("teria levado a carteira de +10,03% para +26,00% no ano, acima do CDI (cálculo próprio).", {})],
    [("Para discutir: ", {"bold": True, "cor": CIANO}), ("a Renner parecia barata (P/VPA baixo). Preço baixo é oportunidade ou sinal ruim, como alerta o próprio Monitor?", {})],
], tam=12)
fonte(s, "Fonte: Monitor 2026, 03/12/2026. Cenário hipotético com pesos iguais.")

# ---------- 7. notícia, volume ou preço ----------
s = novo_slide("NOTÍCIA, VOLUME OU PREÇO?")
casos = [["Fleury (FLRY3)", "JCP de R$ 0,32 por ação; data-com em 03/12", "−3,50% na semana", "+47,61%", "Notícia puxou o volume antes da data-com"],
         ["SLC (SLCE3)", "01/12: Santander eleva para compra", "+6,09% na semana", "+33,54%", "Notícia, preço e volume juntos"],
         ["Azzas (AZZA3)", "Sem notícia localizada", "−15,79% na semana", "−20,48%", "Queda forte sem volume: movimento do setor"],
         ["Renner (LREN3)", "Sem notícia localizada", "−12,40% na semana", "+0,38%", "Preço caiu com volume estável"]]
tabela(s, 250000, 1300000, 8650000, ["Ação", "Notícia", "Preço", "Volume S49", "Leitura"], casos,
       [0.15, 0.31, 0.18, 0.11, 0.25], tam=10, alt=440000, esq=(0, 1, 4))
caixa(s, 250000, 3600000, 8650000, 900000, [
    [("Com notícia, o volume veio antes ou junto do preço; sem notícia, o preço caiu sem volume. ", {"bold": True, "cor": NAVY}),
     ("No varejo de moda, a queda foi do setor inteiro (provavelmente juros e câmbio), não de um fato de empresa.", {})],
], tam=12)
fonte(s, "Fontes: Monitor 2026 (volume em quantidade de ações); InfoMoney (Fleury); Money Times, 01/12/2026 (SLC).")

# ---------- 8. ações ou títulos + Graham ----------
s = novo_slide("AÇÕES OU TÍTULOS? A LEITURA DE GRAHAM")
caixa(s, 300000, 1300000, 4200000, 3200000, [
    [("Os números de 2026", {"bold": True, "cor": NAVY, "tam": 14})],
    [("CDI ≈ +12,89% ", {"bold": True}), ("ganhou do Setor Consumo (−12,14%), do Ibovespa (+6,33%) e das escolhidas (+10,03%).", {})],
    [("Mas 3 escolhidas ", {"bold": True}), ("(Fleury, SLC e Ambev) superaram o CDI; Renner e YDUQS derrubaram a média.", {})],
    [("Pergunta: ", {"bold": True, "cor": CIANO}), ("com juro de ~13,65% a.a., vale correr o risco do varejo, que mais sofre com juro alto?", {})],
], tam=12)
caixa(s, 4700000, 1300000, 4200000, 3200000, [
    [("Benjamin Graham, O Investidor Inteligente", {"bold": True, "cor": NAVY, "tam": 14})],
    [("Ações e títulos: ", {"bold": True}), ("o investidor defensivo mantém entre 25% e 75% em ações.", {})],
    [("Margem de segurança: ", {"bold": True}), ("Graham pede P/VP até 1,5. No Monitor (dado de 2023, desatualizado), SLC 1,59, Renner 1,65, Fleury 1,91 e Ambev 2,70: nenhuma passa.", {})],
    [("Sr. Mercado: ", {"bold": True}), ("a Renner ficou mais barata, mas o Monitor alerta: P/VPA baixo pode ser sinal ruim.", {})],
], tam=12, fundo=CLARO)
caixa(s, 300000, 4330000, 8600000, 260000, [[("Exercício acadêmico, sem recomendação de investimento.", {"bold": True, "cor": AZUL})]], tam=10.5, alin=PP_ALIGN.CENTER)

for sh in prs.slides[4].shapes:
    if sh.has_text_frame and sh.text_frame.text.startswith("Analistas Acadêmicos"):
        tf = sh.text_frame
        p2 = tf.paragraphs[1] if len(tf.paragraphs) > 1 else tf.add_paragraph()
        r = p2.add_run(); r.text = "Arthur Almeida (Setor Consumo)"
        r.font.name = FONTE; r.font.size = Pt(12); r.font.color.rgb = NAVY

# ---------- reordenar: capa, novos, encerramento; remover modelos ----------
lst = prs.slides._sldIdLst
ids = list(lst)
fim = ids[4]
for el in ids[1:4]:
    rid = el.get("{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id")
    prs.part.drop_rel(rid)
    lst.remove(el)
lst.remove(fim); lst.append(fim)
prs.save(OUT)
print("ok", OUT, len(prs.slides), "slides")
