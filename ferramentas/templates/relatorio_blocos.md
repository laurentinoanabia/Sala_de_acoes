{# Blocos comuns dos relatórios anuais. Todos leem a base CVM; o texto da empresa entra em volta. #}
{% macro fonte(txt, url) %}<a href="{{ url }}">{{ txt }}</a>{% endmacro %}

{% macro acao(eventos, h=185) %}
<div class="fig" markdown="1">
{{ TK }} e Ibovespa, com a entrada da carteira = 100

{{ linhas_tempo([(TK, indice(TK, entrada), LARANJA), ('Ibovespa', indice('IBOV', 160539), CINZA)], eventos, h=h) }}
<p class="nota">Base: preço de entrada do Monitor (R$ {{ num(entrada) }}; Ibovespa em 160.539 pontos), que é o fechamento de 02/01/2026. Sem proventos. Fonte: Yahoo Finance, fechamentos até 23/12/2026.</p>
</div>
{% endmacro %}

{% macro setor() %}
<div class="fig" markdown="1">
Retorno em 2026 das 20 ações do Setor Básico

{{ barras_h(retornos(), TK) }}
<p class="nota">Variação do preço, sem proventos, da entrada da carteira a 23/12/2026. O Ibovespa variou {{ pct(preco('IBOV')/160539-1, 1) }}. Fontes: Monitor 2026 e Yahoo Finance.</p>
</div>
{% endmacro %}

{% macro trimestres(casas=1) %}
{% set q = ['4T24','1T25','2T25','3T25','4T25','1T26','2T26','3T26'] %}
<div class="dois" markdown="1">
<div class="fig" markdown="1">
Receita líquida por trimestre, R$ bilhões

{{ colunas(q, [('Receita', tri('receita_liquida', q))], casas=casas, w=250, h=150) }}
</div>
<div class="fig" markdown="1">
EBITDA contábil por trimestre, R$ bilhões

{{ colunas(q, [('EBITDA', tri('ebitda', q))], casas=casas, w=250, h=150, cor_neg=LARANJA) }}
</div>
</div>
<p class="nota">Fonte: DFP e ITR (CVM), via base fundamentalista. EBITDA contábil = EBIT + depreciação e amortização, sem os ajustes que a empresa faz no release. O 4T é a diferença entre o ano e os nove meses.</p>
{% endmacro %}

{% macro dre(nota='') %}
<div class="tab n" markdown="1">
Demonstração do resultado, em R$ milhões

| | 9M25 | 9M26 | Variação | 3T25 | 2T26 | 3T26 |
|---|---|---|---|---|---|---|
{% for nome, l in [('Receita líquida','receita_liquida'),('Custo dos produtos e serviços','custos'),('**Lucro bruto**','lucro_bruto'),('Despesas e outras receitas','despesas_operacionais'),('**EBIT**','ebit'),('Resultado financeiro','resultado_financeiro'),('**Resultado antes de impostos**','lair'),('Imposto de renda e CSLL','ir_cs'),('**Lucro líquido**','lucro_liquido'),('Atribuído aos acionistas','lucro_controladores'),('EBITDA contábil','ebitda')] %}
{% if v('9M26',l) is not none %}
| {{ nome }} | {{ mi(v('9M25',l)) }} | {{ mi(v('9M26',l)) }} | {{ varia(v('9M26',l), v('9M25',l)) }} | {{ mi(v('trimestre:3T25',l)) }} | {{ mi(v('trimestre:2T26',l)) }} | {{ mi(v('trimestre:3T26',l)) }} |
{% endif %}
{% endfor %}
{% if v('9M26','receita_liquida') %}
{% for nome, l in [('Margem bruta','lucro_bruto'),('Margem EBITDA contábil','ebitda')] %}
| {{ nome }} |{% for p in ['9M25','9M26'] %} {{ pct(v(p,l)/v(p,'receita_liquida'),1,False) }} |{% endfor %} {{ num((v('9M26',l)/v('9M26','receita_liquida')-v('9M25',l)/v('9M25','receita_liquida'))*100,1,True) }} p.p. |{% for p in ['trimestre:3T25','trimestre:2T26','trimestre:3T26'] %} {{ pct(v(p,l)/v(p,'receita_liquida'),1,False) }} |{% endfor %}

{% endfor %}
{% endif %}
<p class="nota">Fonte: ITR (CVM), via base fundamentalista. Quando a linha muda de sinal ou parte de valor negativo, a variação está em R$ milhões. {{ nota }}</p>
</div>
{% endmacro %}

{% macro balanco(nota='') %}
{% set S26 = 'saldo:2026-09-30' %}{% set S25 = 'saldo:2025-12-31' %}{% set S24 = 'saldo:2024-12-31' %}
<div class="tab n" markdown="1">
Balanço patrimonial, em R$ milhões. AV é o peso sobre o ativo total; AH, a variação desde dezembro de 2025

| | Dez/24 | Dez/25 | Set/26 | AV set/26 | AH |
|---|---|---|---|---|---|
{% for nome, l in [('**Ativo total**','ativo_total'),('Ativo circulante','ativo_circulante'),('Caixa e aplicações','caixa_aplicacoes'),('Contas a receber','contas_receber'),('Estoques','estoques'),('Realizável a longo prazo','realizavel_lp'),('Investimentos','investimentos'),('Imobilizado','imobilizado'),('Intangível','intangivel'),('Passivo circulante','passivo_circulante'),('Fornecedores','fornecedores'),('Empréstimos de curto prazo','emprestimos_cp'),('Passivo não circulante','passivo_nao_circulante'),('Empréstimos de longo prazo','emprestimos_lp'),('**Patrimônio líquido**','patrimonio_liquido')] %}
{% if v(S26,l) %}
| {{ nome }} | {{ mi(v(S24,l)) }} | {{ mi(v(S25,l)) }} | {{ mi(v(S26,l)) }} | {{ pct(v(S26,l)/v(S26,'ativo_total'),1,False) }} | {{ varia(v(S26,l), v(S25,l)) }} |
{% endif %}
{% endfor %}

<p class="nota">Fonte: DFP 2024 e 2025 e ITR do 3T26 (CVM), via base fundamentalista. {{ nota }}</p>
</div>
{% endmacro %}

{% macro indices(leitura={}, nota='') %}
<div class="tab n ult" markdown="1">
Índices de balanço e rentabilidade

| Índice | 2023 | 2024 | 2025 | 12 meses até 3T26 | Leitura |
|---|---|---|---|---|---|
{% for nome, i, t in [('Liquidez corrente','liq_corrente','x'),('Liquidez seca','liq_seca','x'),('Liquidez geral','liq_geral','x'),('Endividamento geral','endiv_geral','p'),('Composição do endividamento','comp_endiv','p'),('Dívida líquida/EBITDA','dl_ebitda','x'),('Margem EBITDA','margem_ebitda','p'),('Margem líquida','margem_liquida','p'),('ROE','roe','p'),('ROIC','roic','p'),('Giro do ativo','giro_ativo','x'),('Ciclo financeiro (dias)','ciclo_financeiro','d'),('LPA (R$)','lpa','r'),('VPA (R$)','vpa','r')] %}
{% if ind('ltm','LTM 3T26',i) is not none or i in ('roe',) %}
| {{ nome }} |{% for tp, pe in [('anual','2023'),('anual','2024'),('anual','2025'),('ltm','LTM 3T26')] %} {{ fmt(ind(tp,pe,i), t) }} |{% endfor %} {{ leitura.get(i,'') }} |
{% endif %}
{% endfor %}

<p class="nota">Fonte: base fundamentalista (CVM), critérios do Guia Consolidado; dívida só com empréstimos e debêntures, sem arrendamentos. ‡ lucro ou patrimônio negativo; n.d.: não disponível ou sem sentido. {{ nota }}</p>
</div>
{% endmacro %}

{% macro caixa(nota='') %}
{% set c = ponte_caixa() %}
<div class="fig" markdown="1">
Para onde foi o caixa, 9M26, em R$ bilhões

{{ cascata(c, casas=1, h=205) }}
<p class="nota">Fonte: demonstração dos fluxos de caixa do ITR do 3T26, via base fundamentalista. "Outros invest." reúne aplicações financeiras, compra e venda de ativos; "Dívida e outros", captações, pagamentos de dívida, arrendamentos, recompras e câmbio sobre o caixa. {{ nota }}</p>
</div>
{% endmacro %}

{% macro divida(nota='', casas=1) %}
{% set ds = ['2024-12-31','2025-06-30','2025-12-31','2026-03-31','2026-06-30','2026-09-30'] %}{% set rs = ['Dez/24','Jun/25','Dez/25','Mar/26','Jun/26','Set/26'] %}
<div class="dois" markdown="1">
<div class="fig" markdown="1">
Dívida bruta por prazo, R$ bilhões

{{ empilhadas(rs, [('Até um ano', saldos('emprestimos_cp', ds)), ('Acima de um ano', saldos('emprestimos_lp', ds))], casas=casas, w=250, h=160) }}
</div>
<div class="fig" markdown="1">
Dívida líquida sobre EBITDA contábil de 12 meses (vezes)

{{ colunas(rs, [('x', dl_ebitda(['4T24','2T25','4T25','1T26','2T26','3T26']))], casas=1, w=250, h=160) }}
</div>
</div>
<p class="nota">Fonte: DFP e ITR (CVM), via base fundamentalista. Só empréstimos e debêntures, sem arrendamentos; difere da alavancagem que a empresa publica quando o critério dela é outro. {{ nota }}</p>
{% endmacro %}

{% macro multiplos(nota='') %}
<div class="tab n" markdown="1">
Preço em relação ao resultado e ao patrimônio

| Múltiplo | Fim de 2023 | Fim de 2024 | Fim de 2025 | {{ data_preco() }} | {{ ate_curto }} |
|---|---|---|---|---|---|
{% for nome, i, t in [('P/L','p_l','x'),('P/VP','p_vp','x'),('EV/EBITDA','ev_ebitda','x'),('Dividend yield (pago em 12 meses)','dy','p'),('Beta (2 anos, semanal)','beta','r')] %}
| {{ nome }} |{% for tp, pe in [('anual','2023'),('anual','2024'),('anual','2025'),('ltm','LTM 3T26')] %} {{ fmt(sem_neg(i, ind(tp,pe,i)), t) }} |{% endfor %} {{ fmt(sem_neg(i, hoje(i)), t) if i != 'beta' else '' }} |
{% endfor %}

<p class="nota">Cálculo próprio, com lucro, EBITDA e patrimônio contábeis de 12 meses (CVM) e preços do Yahoo Finance. A última coluna usa o preço de {{ ate_curto }} e o mesmo resultado de 12 meses até o 3T26 (valor de mercado: R$ {{ num(vm()/1000, 1) }} bilhões). EV = valor de mercado + dívida líquida + não controladores. ‡ negativo; n.d.: sem sentido com lucro, EBITDA ou patrimônio negativo. {{ nota }}</p>
</div>
{% endmacro %}

{% macro regua(porque, gov, gov_porque) %}
<div class="tab" markdown="1">
{{ meta.empresa }} diante das outras empresas do Setor Básico

| Critério (12 meses até o 3T26) | {{ TK }} | Posição | Nota | Por quê |
|---|---|---|---|---|
{% for c in regua_linhas() %}
| {{ c.nome }} | {{ c.valor }} | {{ c.posicao }} | {{ c.nota }} | {{ porque.get(c.id, '') }} |
{% endfor %}
| Governança e controvérsias | n.a. | n.a. | {{ gov }} | {{ gov_porque }} |

<p class="nota">Fonte: base fundamentalista (CVM) e Yahoo Finance. Nota pela posição: terço de cima, forte; do meio, regular; de baixo, fraco. A comparação é entre as empresas da carteira: "forte" quer dizer melhor que as outras, não necessariamente boa. Petrobras conta uma vez nos critérios contábeis; a Bradespar, sem receita própria, fica fora de receita e margem. Governança é avaliação qualitativa.</p>
</div>
{% endmacro %}

{% macro ficha(extras=[], nota='') %}
<div class="tab n" markdown="1">

| Indicador | 4T25 | 9M26 | 4T26 | 2026 |
|---|---|---|---|---|
{% for nome, l in [('Receita líquida (R$ mi)','receita_liquida'),('EBITDA contábil (R$ mi)','ebitda'),('EBIT (R$ mi)','ebit'),('Resultado financeiro (R$ mi)','resultado_financeiro'),('Lucro atribuído (R$ mi)','lucro_controladores'),('Caixa operacional (R$ mi)','fco')] %}
{% if v('9M26',l) is not none %}
| {{ nome }} | {{ mi(v('trimestre:4T25',l)) }} | {{ mi(v('9M26',l)) }} | | |
{% endif %}
{% endfor %}
| Dívida líquida no fim do período (R$ mi) | {{ mi(v('saldo:2025-12-31','divida_liquida')) }} | {{ mi(v('saldo:2026-09-30','divida_liquida')) }} | | |
{% for e in extras %}
| {{ e|join(' | ') }} | | |
{% endfor %}

<p class="nota">Fonte: base fundamentalista (CVM), salvo indicação. {{ nota }}</p>
</div>
{% endmacro %}


{% macro kpis(itens) %}
<div class="kpis">
{% for n, t in itens %}
<div><b>{{ n }}</b><span>{{ t }}</span></div>
{% endfor %}
</div>
{% endmacro %}

{% macro leitura(txt, rotulo='Leitura do analista') %}
<div class="leitura" markdown="1">
**{{ rotulo }}.** {{ txt }}
</div>
{% endmacro %}

{% macro linha_tempo(linhas, nota='Fontes por evento na seção 11.') %}
<div class="tab longa linha" markdown="1">

| Data | O que aconteceu | Por que importa |
|---|---|---|
{% for d, o, p in linhas %}
| {{ d }} | {{ o }} | {{ p }} |
{% endfor %}

<p class="nota">{{ nota }}</p>
</div>
{% endmacro %}

{% macro movimentos(linhas, nota='') %}
<div class="tab" markdown="1">

| | Data | Variação no dia | Ibovespa | Gatilho |
|---|---|---|---|---|
{% for d, g in linhas %}
| {{ loop.index }} | {{ d[8:10] }}/{{ d[5:7] }} | {{ dia(TK, d) }} | {{ dia('IBOV', d) }} | {{ g }} |
{% endfor %}

<p class="nota">Preços: Yahoo Finance. Comparar com o Ibovespa mostra se o movimento foi da empresa ou do mercado. {{ nota }}</p>
</div>
{% endmacro %}

{% macro tabela(titulo, cab, linhas, nota='', cls='n') %}
<div class="tab {{ cls }}" markdown="1">
{{ titulo }}

| {{ cab|join(' | ') }} |
|{% for c in cab %}---|{% endfor %}

{% for l in linhas %}
| {{ l|join(' | ') }} |
{% endfor %}

<p class="nota">{{ nota }}</p>
</div>
{% endmacro %}

{% macro lados(favor, contra) %}
<div class="dois" markdown="1">
<div markdown="1">

### A favor

{% for x in favor %}
- {{ x }}
{% endfor %}

</div>
<div markdown="1">

### Contra

{% for x in contra %}
- {{ x }}
{% endfor %}

</div>
</div>
{% endmacro %}

{% macro indicacao(txt) %}
<div class="leitura" markdown="1">
**Indicação.** {{ txt }} Exercício acadêmico, sem recomendação de investimento.
</div>
{% endmacro %}

{% macro fontes(auditor, links, divergencias, oficiais=[]) %}
<div class="fontes" markdown="1">

**Dados oficiais**

- CVM: DFP 2023 a 2025, ITR do 1T26, 2T26 e 3T26 e relatórios dos auditores ({{ auditor }}), via base fundamentalista da Sala de Ações (coleta de 24/12/2026).
{% for x in oficiais %}
- {{ x }}
{% endfor %}
- Preços: Yahoo Finance e Monitor 2026 da Sala de Ações. Boletim Executivo do 3T26 da Sala de Ações.

**Notícias e análises**

{% for tema, ls in links %}
- {{ tema }}: {% for t, u in ls %}{{ fonte(t, u) }}{{ '; ' if not loop.last else '.' }}{% endfor %}

{% endfor %}

**Divergências e limites**

- **Retorno no ano.** O preço de entrada do Monitor é o fechamento de 02/01/2026; o último pregão de 2025 foi 30/12. Os retornos não incluem proventos.
- **Choque de 26/10.** O Ibovespa caiu 13,9% no pregão seguinte ao segundo turno, com interrupção do pregão ({{ fonte('Genial', 'https://analisa.genialinvestimentos.com.br/macro-strategy/analises/maiores-quedas-diarias-ibovespa-historia/') }}). Subira 7,7% em 05/10, após o primeiro turno ({{ fonte('Money Times', 'https://www.moneytimes.com.br/ibovespa-5-10-26-apsa/') }}). Em todas as empresas, esses dois dias são lidos como movimento de mercado.
{% for x in divergencias %}
- {{ x }}
{% endfor %}
</div>
{% endmacro %}

{% macro tabela_txt(titulo, cab, linhas, nota='') %}{{ tabela(titulo, cab, linhas, nota, 'linha') }}{% endmacro %}
