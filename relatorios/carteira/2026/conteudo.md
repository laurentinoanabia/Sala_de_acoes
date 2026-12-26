---
empresa: As cinco escolhas da carteira
titulo: Relatório da Carteira 2026
subsetor: carteira de cinco ações
data: 26 de dezembro de 2026. Balanços até o 3T26; preços até 23/12/2026
precos_ate: 2026-12-23
---
{% set nm = {'PRIO3':'PRIO','CSMG3':'Copasa','SBSP3':'Sabesp','RECV3':'PetroReconcavo','KLBN11':'Klabin'} %}
{% macro x1(z) %}{{ 'n.d.' if z is none else num(z,1) ~ 'x' }}{% endmacro %}
{% macro p1(z, s=True) %}{{ 'n.d.' if z is none else pct(z,1,s) }}{% endmacro %}

# As cinco escolhas da carteira: estudo e hipóteses de troca

<p class="lide">Foram escolhas boas, mas não as melhores. A carteira ganhou do Ibovespa e da média do setor em 2026 e perdeu do CDI. <b>A carteira continua com as cinco: nenhuma troca foi decidida.</b> O estudo aponta PRIO e Sabesp como as mais fáceis de defender, a PetroReconcavo sob condição, e testa duas hipóteses: Gerdau no lugar da Copasa e Ultrapar no lugar da Klabin.</p>

<div class="kpis"><div><b>{{ p1(x.carteira.total) }}</b><span>carteira em 2026, com proventos</span></div><div><b>{{ p1(x.setor.total) }}</b><span>média das 20 ações, com proventos</span></div><div><b>{{ p1(x.ibov) }}</b><span>Ibovespa</span></div><div><b>{{ pct(x.cdi,2) }}</b><span>CDI</span></div></div>

<div class="tab" markdown="1">
A leitura do estudo, ação por ação

| Escolha | Leitura do estudo | Retorno em 2026 | Por quê | O que mudaria a leitura |
|---|---|---|---|---|
| PRIO (PRIO3) | **Manter** | {{ p1(x.total.PRIO3) }} | Dobrou a produção, cortou o custo por barril em mais da metade e custa {{ x1(x.hoje.PRIO3.ev_ebitda) }} o EBITDA | Parada longa em Peregrino ou Brent abaixo de US$ 60 |
| Sabesp (SBSP3) | **Manter** | {{ p1(x.total.SBSP3) }} | Retorno de {{ pct(x.hoje.SBSP3.roic,0,False) }} sobre o capital; a tarifa reconhece a obra depois | Obra não reconhecida na tarifa ou crise de serviço |
| PetroReconcavo (RECV3) | **Manter, sob condição** | {{ p1(x.total.RECV3) }} | Deve pouco e paga proventos, mas a produção cai | Mais dois trimestres de queda na produção |
| Copasa (CSMG3) | **Hipótese em estudo: Gerdau** | {{ p1(x.total.CSMG3) }} | O preço correu na frente do lucro: {{ x1(x.hoje.CSMG3.p_l) }} o lucro de 12 meses | Margem acima de 43% já no 4T26 |
| Klabin (KLBN11) | **Hipótese em estudo: Ultrapar, após o 4T26** | {{ p1(x.total.KLBN11) }} | Retorno de {{ pct(x.hoje.KLBN11.roic,1,False) }} sobre o capital e dívida de {{ x1(x.hoje.KLBN11.dl_ebitda) }} o EBITDA | Meta de custo de 2027 abaixo de R$ 3,3 mil por tonelada |

<p class="nota">Retornos da entrada da carteira (02/01/2026) a 23/12/2026, com proventos. A leitura é um exercício de estudo e não altera a carteira.</p>
</div>

## 1. O resultado do ano

A variação do preço conta só uma parte. Com os proventos a que a carteira teve direito, o ano sobe de {{ p1(x.carteira.preco) }} para **{{ p1(x.carteira.total) }}**. O CDI rendeu {{ pct(x.cdi,2) }}, sem oscilar.

- **A PetroReconcavo não perdeu dinheiro.** Quem tinha a ação em 08/01 ganhou direito a R$ 1,02 em três parcelas: dezembro de 2026, 2027 e 2028. Sem as duas parcelas que faltam receber, ela ficaria em −0,3% e a carteira, em +10,2%.
- **A Klabin não rendeu provento a quem entrou em janeiro.** O R$ 1,1 bilhão pago em 2026 era de quem tinha a ação em 15/12/2025.

<div class="tab n" markdown="1">
Retorno de cada escolha

| Ação | Só preço | Com proventos | Contribuição para a carteira |
|---|---|---|---|
{% for t in F %}
| {{ t }} | {{ p1(x.preco[t]) }} | {{ p1(x.total[t]) }} | {{ num(x.total[t]*20,1,True) }} p.p. |
{% endfor %}
| **Carteira** | **{{ p1(x.carteira.preco) }}** | **{{ p1(x.carteira.total) }}** | |
| Média das 20 ações | {{ p1(x.setor.preco) }} | {{ p1(x.setor.total) }} | |
| Ibovespa | {{ p1(x.ibov) }} | {{ p1(x.ibov) }} | |

<p class="nota">Pesos iguais na entrada, sem rebalancear. Valores brutos de imposto, sem reinvestimento, contados pela data em que o direito nasceu. O Ibovespa já incorpora proventos. Fontes: Monitor 2026 e Yahoo Finance; cálculo próprio.</p>
</div>

<div class="fig" markdown="1">
Carteira e Ibovespa em 2026, entrada = 100

{{ linhas_tempo([('Carteira', x.series.carteira, LARANJA), ('Ibovespa', x.series.ibov, CINZA)], [('2026-10-26','1')], h=190) }}
<p class="nota">Só preço. (1) 26/10: o juro longo disparou depois do segundo turno; a média das cinco caiu {{ pct(-x.dias['2026-10-26'].media,1,False) }} no dia, e o Ibovespa, {{ pct(-x.dias['2026-10-26'].IBOV,1,False) }}. Fonte: Yahoo Finance.</p>
</div>

## 2. As cinco diante das 20

As escolhas ocupam o 4º, 5º, 9º, 10º e 16º lugares em retorno com proventos. Nenhuma está entre as quatro piores.

### As melhores, sabendo o fim da história

Com uma só ação da Petrobras, as cinco melhores teriam sido **Ultrapar, Petrobras, PRIO, Copasa e Metalúrgica Gerdau**: {{ p1(x.melhores.total) }} com proventos. A carteira acertou duas. Essa lista serve de régua, não de cobrança: ninguém podia conhecê-la em janeiro.

{% set ord = x.total.items()|sort(attribute='1', reverse=True) %}
{% set ns = namespace(l=[]) %}{% for t, v_ in ord %}{% set ns.l = ns.l + [(t, v_*100)] %}{% endfor %}
<div class="fig" markdown="1">
Retorno em 2026 das 20 ações, com proventos (em laranja, a carteira)

{{ barras_h(ns.l, F, passo=12) }}
<p class="nota">Da entrada da carteira a 23/12/2026. Fontes: Monitor 2026 e Yahoo Finance; cálculo próprio.</p>
</div>

<div class="tab n densa" markdown="1">
Preço e fundamento das 20, na mesma ordem

| Ação | EV/EBITDA | ROIC | Dívida líquida/EBITDA | Só preço em 2026 |
|---|---|---|---|---|
{% for t, v_ in ord %}
| {{ '**' ~ t ~ '**' if t in F else t }} | {{ x1(x.hoje[t].ev_ebitda) }} | {{ p1(x.hoje[t].roic, False) }} | {{ x1(x.hoje[t].dl_ebitda) }} | {{ p1(x.preco[t]) }} |
{% endfor %}

<p class="nota">Doze meses até o 3T26, preço de 23/12/2026. Bradespar e Cosan são holdings, e os múltiplos delas dizem pouco. Dívida negativa indica caixa líquido. Fonte: base fundamentalista (CVM).</p>
</div>

### As melhores, com o que se sabia em janeiro

A pergunta justa é outra. Seis regras simples foram aplicadas aos balanços do 3T25, os últimos publicados na data da entrada, e cada uma “comprou” as suas cinco primeiras.

<div class="tab" markdown="1">
O que cada regra teria rendido

| Regra de janeiro | As cinco que ela escolheria | Com proventos |
|---|---|---|
{% set rg = namespace(l=[]) %}{% for k, z in x.regras.items() %}{% set rg.l = rg.l + [(k, z.acoes|join(', '), z.total)] %}{% endfor %}
{% for k, a, z in (rg.l + [('**Nossa carteira**', F|join(', '), x.carteira.total)])|sort(attribute='2', reverse=True) %}
| {{ k }} | {{ a }} | {{ p1(z) }} |
{% endfor %}

<p class="nota">Dezenove ações, com uma só da Petrobras; 12 meses até o 3T25 e preço de 02/01/2026. O valor de mercado de janeiro usa o número de ações de setembro de 2026, por aproximação. As regras foram escolhidas em dezembro, já conhecendo o ano.</p>
</div>

- **As ausências mais difíceis de defender são Ultrapar e Petrobras.** Quatro das seis regras já apontavam cada uma delas em janeiro.
- **As cinco também eram defensáveis.** Cada uma aparece em pelo menos uma regra. A Klabin entrava só pelo caixa livre; a Sabesp e a Copasa, só pela alta recente.
- **Um ano não prova que uma regra funciona.** A distância entre elas mostra quanto o resultado depende do ano.

## 3. Foi escolha ou sorte?

Um pouco dos dois, e o acerto foi de setor, não de empresa.

**Todas as carteiras possíveis.** Há {{ num(x.combos.n,0) }} formas de escolher 5 das 20 ações com pesos iguais. A carteira ficou acima de {{ pct(x.combos.acima_preco,0,False) }} delas em preço e de {{ pct(x.combos.acima_total,0,False) }} com proventos. Só {{ pct(x.combos.cdi,0,False) }} venceram o CDI.

**Setor contra empresa.** Só em preço, a carteira superou a média das 20 em {{ num((x.carteira.preco-x.setor.preco)*100,1) }} p.p. A escolha dos subsetores somou {{ num(x.atribuicao.alocacao*100,1,True) }} p.p.: mais saneamento e petróleo, nada de siderurgia, Cosan e Braskem. A escolha das empresas dentro de cada subsetor tirou {{ num(-x.atribuicao.selecao*100,1) }} p.p., sobretudo porque a Klabin caiu mais que a Suzano.

## 4. São cinco ações, mas três apostas

Sabesp e Copasa andam juntas (correlação diária de {{ num(x.corr.san,2) }}), e PRIO e PetroReconcavo também ({{ num(x.corr.oleo,2) }}). Na prática, a carteira tem três apostas.

<div class="tab n ult" markdown="1">
De onde vem o risco

| Aposta | Peso inicial | Parte do risco | Do que depende |
|---|---|---|---|
| Saneamento | 40% | {{ pct(x.parte_risco.SBSP3+x.parte_risco.CSMG3,1,False) }} | Juro longo e regulador |
| Petróleo | 40% | {{ pct(x.parte_risco.PRIO3+x.parte_risco.RECV3,1,False) }} | Brent |
| Papel e celulose | 20% | {{ pct(x.parte_risco.KLBN11,1,False) }} | Dólar e custo industrial |

</div>

<div class="tab n" markdown="1">
Três dias ruins

| Dia | CSMG3 | SBSP3 | PRIO3 | RECV3 | KLBN11 | Média | Ibovespa |
|---|---|---|---|---|---|---|---|
{% for d, n in [('2026-10-26','26/10, juro longo'),('2026-06-15','15/06, petróleo'),('2026-12-11','11/12, petróleo')] %}
| {{ n }} | {% for t in ['CSMG3','SBSP3','PRIO3','RECV3','KLBN11','media','IBOV'] %}{{ p1(x.dias[d][t]) }} | {% endfor %}

{% endfor %}

<p class="nota">Variação do fechamento no dia. Parte do risco: contribuição para a variância diária em 2026, com pesos iguais. Fonte: Yahoo Finance; cálculo próprio.</p>
</div>

**A Klabin custou retorno, mas protegeu.** Foi a única das cinco a subir em 26/10.

## 5. O que o preço já exige

Na Copasa, o lucro por ação caiu 10% em 2026 e o múltiplo subiu 48%: o mercado pagou mais por menos lucro. Na PRIO, o lucro quase triplicou e o múltiplo caiu pela metade.

<div class="tab n" markdown="1">
Múltiplos em 23/12/2026

| | {{ F|join(' | ') }} |
|---|---|---|---|---|---|
| P/L | {% for t in F %}{{ x1(x.hoje[t].p_l) }} | {% endfor %}

| P/VP | {% for t in F %}{{ num(x.hoje[t].p_vp,2) }}x | {% endfor %}

| P/L × P/VP (Graham: até 22,5) | {% for t in F %}{{ num(x.hoje[t].p_l*x.hoje[t].p_vp,1) }} | {% endfor %}

| EV/EBITDA | {% for t in F %}{{ x1(x.hoje[t].ev_ebitda) }} | {% endfor %}

| ROIC | {% for t in F %}{{ p1(x.hoje[t].roic,False) }} | {% endfor %}

| Dívida líquida/EBITDA | {% for t in F %}{{ x1(x.hoje[t].dl_ebitda) }} | {% endfor %}

| Caixa livre/valor de mercado | {% for t in F %}{{ p1(x.hoje[t].fcfy) }} | {% endfor %}


<p class="nota">Doze meses até o 3T26. Caixa livre = caixa operacional menos investimento. Pela medida da própria Klabin, que desconta mais itens, o caixa livre dela foi de só R$ 40 milhões. Fonte: base fundamentalista (CVM); cálculo próprio.</p>
</div>

Pelo critério de Graham, só PRIO e PetroReconcavo passam. O filtro foi feito para indústrias maduras: castiga concessões em obra e favorece petróleo em ano de preço alto. Serve de alerta, não de veredito.

{% set ra_ = namespace(a=[], b=[], n=[]) %}{% for t in ['RECV3','PRIO3','SBSP3','CSMG3','KLBN11'] %}{% set ra_.n = ra_.n + [nm[t]] %}{% set ra_.a = ra_.a + [x.hoje[t].roe*100] %}{% set ra_.b = ra_.b + [x.roe_exigido[t]*100] %}{% endfor %}
<div class="fig" markdown="1">
Retorno sobre o patrimônio: o que a empresa entregou e o que o preço exige, em %

{{ colunas(ra_.n, [('ROE em 12 meses', ra_.a), ('ROE que o preço exige', ra_.b)], casas=1, h=175) }}
<p class="nota">O modelo inverte o P/VP: ROE exigido = crescimento + P/VP × (custo de capital − crescimento). Custo de capital de 17%, com o DI de 2031 em 13,56%. Crescimento permanente, por hipótese: 7% no saneamento, 5% na Klabin, zero na PRIO e −3% na PetroReconcavo. Bom para comparar, ruim para dar preço-alvo.</p>
</div>

## 6. As cinco, uma a uma

### PRIO: a melhor empresa, agora presa ao barril

- **O que é mérito.** A produção foi de cerca de 88 mil para 191,6 mil barris por dia, e o custo de extração, de US$ 17,4 para US$ 7,9.
- **O que é preço.** O caixa do 3T26, anualizado, equivale a 34% do valor de mercado com Brent a US$ 94. Com US$ 64, cairia para perto de 17%.
- **Ponto fraco.** O crescimento perde força até 2028, e Peregrino responde por 42% da produção.
- **Leitura.** É a escolha mais fácil de defender, pelo custo por barril, que é da empresa, e não pela alta da ação.

### Sabesp: a melhor das duas de saneamento

- **O que funciona.** O EBITDA ajustado do 3T26 cresceu 14%, com custos subindo 2%.
- **O que incomoda.** Esse ganho foi de R$ 442 milhões, e a despesa financeira cresceu R$ 558 milhões. O lucro só volta a crescer quando a obra entrar na tarifa.
- **Risco próprio.** As queixas no Procon-SP foram de 8.974 em 2023 para 29.565 em 2026, até novembro.
- **Leitura.** Tem ROIC maior, dívida menor e múltiplo mais baixo que a Copasa.

### PetroReconcavo: barata no lucro, nem tanto no caixa

- **O que atrai.** Negocia a {{ num(x.hoje.RECV3.p_vp,2) }}x o patrimônio e deve pouco. Nenhuma controvérsia relevante foi localizada.
- **O que o P/L esconde.** O lucro de 12 meses foi de R$ 613 milhões, com ganhos de derivativos; o caixa livre, de R$ 267 milhões.
- **O problema real.** A produção caiu 11% em um ano, e o investimento, mais da metade. O efeito desse corte costuma aparecer com atraso.
- **Leitura.** O desconto tem motivo. A posição se sustenta com produção perto de 24 mil barris por dia.

### Copasa: a tese é boa, o preço já sabe

- **O que mudou.** A Equatorial comprou 30% em junho. As perdas de água caíram de 37,3% para 34,9%.
- **A conta que importa.** Para o P/L da Copasa apenas igualar o da Sabesp, com o preço parado, ela precisa fechar cerca de 35% da distância de margem entre as duas.
- **O sinal de dezembro.** O reajuste de 7,74% veio acima dos 4,3% que o Citi esperava, e a ação caiu mais de 4%. O motivo citado foi a outorga de Belo Horizonte ter ficado fora da base que remunera a empresa.
- **O outro lado.** Bradesco BBI (R$ 78), XP (R$ 75,60) e JPMorgan (R$ 68) têm alvos acima dos R$ 57,66 de 23/12. A leitura deste relatório é mais cautelosa que a das três casas.

### Klabin: a que mais precisa de defesa

- **O que deu errado.** O custo por tonelada subiu 12%, uma caldeira explodiu em novembro e a meta de custo foi revista.
- **O que o balanço não mostra de cara.** Investidores financeiros têm R$ 6,6 bilhões nas empresas de floresta. Com isso, a alavancagem vai de 3,5x para 4,4x o EBITDA.
- **O preço ainda conta com a volta.** Ele exige ROE perto de {{ pct(x.roe_exigido.KLBN11,0,False) }}. O de 2025 foi 23%, e o atual é {{ pct(x.hoje.KLBN11.roe,0,False) }}.
- **Leitura.** Hoje ela se justifica como proteção, até o 4T26. A tese de geração de caixa ainda não apareceu.

## 7. As hipóteses de troca

**São simulações, não decisões: a carteira segue com as cinco.** A hipótese sobre a Copasa se apoia no preço de hoje. A da Klabin depende da meta de custo dela e da margem da Ipiranga no 4T26, que sai entre fevereiro e março de 2027.

{% set cand = [('PRIO3',LARANJA),('CSMG3',LARANJA),('SBSP3',LARANJA),('RECV3',LARANJA),('KLBN11',LARANJA),('GGBR4',AZUL),('UGPA3',AZUL),('PETR4',AZUL)] %}
{% set dp = namespace(l=[]) %}{% for t, c_ in cand %}{% set dp.l = dp.l + [(t, x.hoje[t].ev_ebitda, x.hoje[t].roic*100, c_)] %}{% endfor %}
<div class="fig" markdown="1">
Preço e retorno: a carteira (laranja) e as ações comparadas (azul)

{{ dispersao(dp.l, 'EV/EBITDA (mais caro →)', 'ROIC, em %', h=230, ajuste={'CSMG3': (-7, 3, 'end')}) }}
<p class="nota">Doze meses até o 3T26, preço de 23/12/2026. Quanto mais alto e mais à esquerda, mais retorno por menos preço. A Gerdau não ganha por retorno: interessa por dívida baixa e receita fora do Brasil. Fonte: base fundamentalista (CVM).</p>
</div>

### Hipótese 1: Gerdau no lugar da Copasa

- **Por que questionar a Copasa.** Ela e a Sabesp são quase a mesma aposta, e a Copasa é a mais cara das duas com o retorno menor.
- **Por que olhar a Gerdau.** Deve {{ x1(x.hoje.GGBR4.dl_ebitda) }} o EBITDA, custa {{ num(x.hoje.GGBR4.p_vp,2) }}x o patrimônio e ganha a maior parte do resultado na América do Norte. No choque de 26/10, subiu 0,9%.
- **O contra.** A margem americana depende de tarifa. O ROIC, de {{ pct(x.hoje.GGBR4.roic,1,False) }}, é baixo. O P/L de {{ x1(x.hoje.GGBR4.p_l) }} inclui uma baixa contábil do 4T25; no ritmo de 2026, seria 8,6x.

### Hipótese 2: Ultrapar no lugar da Klabin

- **Por que não ter pressa.** A Klabin é a proteção da carteira. Com a Ultrapar no lugar dela e sem a Gerdau, a queda de 26/10 teria sido de {{ pct(-x.risco.so_ultrapar.choque,1,False) }}, e não de {{ pct(-x.risco.atual.choque,1,False) }}.
- **Por que olhar a Ultrapar.** Tem ROIC de {{ pct(x.hoje.UGPA3.roic,1,False) }}, dívida de {{ x1(x.hoje.UGPA3.dl_ebitda) }} o EBITDA e caixa livre de {{ pct(x.hoje.UGPA3.fcfy,1,False) }} do preço.
- **O contra.** Já subiu {{ pct(x.preco.UGPA3,0,False) }}, com margem da Ipiranga em cerca de R$ 338 por m³, contra R$ 144 um ano antes. Com R$ 235, o EV/EBITDA iria a 4,8x, ainda abaixo do da Klabin. Créditos de imposto inflaram o lucro, e há apurações abertas sobre preço e ICMS.

### E se a PetroReconcavo falhar?

A alternativa a estudar seria a Petrobras: mesma exposição ao petróleo, {{ x1(x.hoje.PETR4.ev_ebitda) }} o EBITDA e ROIC de {{ pct(x.hoje.PETR4.roic,1,False) }}. Ela entraria no lugar da PetroReconcavo, não ao lado, para não somar uma terceira aposta no barril. O risco a aceitar é o político.

<div class="tab n" markdown="1">
O efeito simulado no risco

| Carteira | Oscilação anual em 2026 | Dia 26/10 | Oscilação em 2024 e 2025 |
|---|---|---|---|
{% for n, k in [('Atual','atual'),('Simulação: Gerdau no lugar da Copasa','gerdau'),('Simulação: as duas hipóteses','duas')] %}
| {{ n }} | {{ p1(x.risco[k].vol,False) }} | {{ p1(x.risco[k].choque) }} | {{ p1(x.risco[k].vol_ant,False) }} |
{% endfor %}

<p class="nota">Oscilação = desvio-padrão dos retornos diários, anualizado, com pesos iguais todos os dias.</p>
</div>

**A proteção apareceu em 2026, ano de choque eleitoral, e não nos dois anos anteriores.** Por isso o argumento principal das hipóteses é preço e balanço. As duas teriam rendido mais em 2026, mas isso não conta a favor delas: foram escolhidas já sabendo o resultado.

<div class="tab" markdown="1">
O que olhar no 4T26

| Ação | Indicador | Reforça a tese | Enfraquece a tese |
|---|---|---|---|
| PRIO3 | Desconto do óleo e política de dividendos | Desconto abaixo de US$ 10 e regra formal | Compra cara antes de reduzir a dívida |
| SBSP3 | Investimento reconhecido na tarifa | Dois terços ou mais dos R$ 18 bilhões | Dívida perto de 3x o EBITDA |
| RECV3 | Produção sem a parada da Bahia | 24 mil barris por dia ou mais | Abaixo de 23 mil, com capex baixo |
| CSMG3 | Perdas de água, custo e outorga de BH | Margem acima de 43% | Dívida acima de 3x sem ganho de margem |
| KLBN11 | Custo por tonelada e volta da fábrica | Meta de 2027 abaixo de R$ 3,3 mil | Nova revisão de meta ou parada sem data |

<p class="nota">Os limites são propostas e podem ser ajustados pelo grupo.</p>
</div>

<div class="leitura" markdown="1">
**Indicação.** Manter as cinco e seguir estudando. PRIO e Sabesp têm a defesa mais forte; PetroReconcavo, Copasa e Klabin voltam à análise com o 4T26. Nenhuma troca foi decidida. Exercício acadêmico, sem recomendação de investimento.
</div>

## 8. Limites e fontes

- **Entrada.** O preço “31/12/2025” do Monitor é o fechamento de 02/01/2026.
- **Motivo original das escolhas.** Não há registro de por que as cinco foram escolhidas. As teses são reconstrução e precisam ser conferidas com o grupo.
- **Amostra curta.** Um ano descreve 2026; não prova habilidade nem falta dela.
- **Boletins em revisão.** Os do 3T26 de PRIO, Copasa, Klabin e Ultrapar ainda têm esse selo.
- **Belo Horizonte.** A SpaceMoney cita R$ 1,3 bilhão de outorgas fora da base; o Ativo Virtual cita R$ 301 milhões. A nota da agência não foi lida.

<div class="fontes" markdown="1">
- Dados da casa: base fundamentalista (CVM), preços do Yahoo Finance, Monitor 2026 e relatórios anuais de cada empresa, que trazem as fontes originais dos dados operacionais, no [repositório da Sala de Ações](https://github.com/laurentinoanabia/Sala_de_acoes). Os resultados numéricos estão em `relatorios/carteira/2026/resultados.json`.
- [CDI, Portal de Finanças](https://www.portaldefinancas.com/juros/cdi/diaria/2026) · [mercado em 23/12, Exame](https://exame.com/invest/mercados/ibovespa-hoje-23-12-2026/) · [Copasa, SpaceMoney](https://www.spacemoney.com.br/investimentos/acoes/copasa-revisao-tarifaria-divide-bancos-acao-cai) e [Ativo Virtual](https://www.ativovirtual.com.br/avnews/artigos/csmg3-tarifa-sobe-774-e-acao-recua-o-que-muda) · [Klabin, Portal Celulose](https://portalcelulose.com.br/klabin-projeta-custo-caixa-de-r-35-mil-por-tonelada-em-2026-e-reduz-investimentos/)
- Dividendos: [PetroReconcavo, Visno Invest](https://visnoinvest.com.br/news/11036/petroreconcavo-recv3-aprova-r-300-mi-em-dividendos-r-1023968-por-acao-com-pagamentos-em-dezembro-de-2026-2027-e-2028) · [Klabin, Dados de Mercado](https://www.dadosdemercado.com.br/acoes/klbn11/dividendos)
</div>
