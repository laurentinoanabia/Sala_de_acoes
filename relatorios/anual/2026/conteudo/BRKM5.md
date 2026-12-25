---
empresa: Braskem
titulo: Relatório Anual 2026
subsetor: Química
data: 24 de dezembro de 2026. Dados até o 3T26; preços até 23/12/2026
precos_ate: 2026-12-23
---
{% set P = preco('BRKM5') %}
{% set S26 = 'saldo:2026-09-30' %}{% set S25 = 'saldo:2025-12-31' %}{% set S24 = 'saldo:2024-12-31' %}
{% set vm = (451.669*preco('BRKM3') + 345.539*P)/1000 %}
{% set fx = 5.18 %}
{% macro fonte(txt, url) %}<a href="{{ url }}">{{ txt }}</a>{% endmacro %}

# Braskem em 2026: um trimestre excepcional não pagou a dívida

<p class="lide">A operação melhorou, mas quase dois terços do EBITDA do ano vieram de um único trimestre, inflado pela guerra no Oriente Médio. A companhia deixou de pagar juros no meio do ano, pediu recuperação extrajudicial em agosto e hoje negocia entregar ações aos credores. O acionista atual é quem mais perde nesse arranjo.</p>

<div class="kpis">
<div><b>{{ pct(P/7.75-1, 1) }}</b><span>BRKM5 no ano, de R$ 7,75 para R$ {{ num(P) }}. É a maior queda do Setor Básico</span></div>
<div><b>R$ 8,2 bi</b><span>EBITDA recorrente de janeiro a setembro, contra R$ 2,6 bi em 2025</span></div>
<div><b>6,36x</b><span>dívida líquida ajustada sobre EBITDA recorrente de 12 meses</span></div>
<div><b>−R$ {{ num(-v(S26,'patrimonio_liquido')/1000, 1) }} bi</b><span>patrimônio líquido em setembro: a empresa deve mais do que tem</span></div>
</div>

### O ano em seis conclusões

1. **O lucro de 2026 veio do câmbio.** A Braskem lucrou R$ {{ bi(v('9M26','lucro_liquido')) }} bilhões em nove meses, com R$ 3,6 bilhões de variação cambial. Sem ela, o resultado antes de impostos seria de −R$ 0,1 bilhão.
2. **O EBITDA foi concentrado.** O 2T26 rendeu R$ 5,3 bilhões, 64% dos nove meses. No 3T26, com os spreads de volta ao nível anterior à guerra, caiu 63%.
3. **O caixa não acompanhou.** Mesmo com R$ 8,2 bilhões de EBITDA, o caixa diminuiu R$ 4,5 bilhões no ano, porque o capital de giro consumiu R$ 8,0 bilhões.
4. **A dívida ficou exigível.** Em setembro, R$ {{ bi(v(S26,'emprestimos_cp')) }} bilhões em empréstimos estavam no passivo circulante, contra R$ {{ bi(v(S25,'emprestimos_cp')) }} bilhões em dezembro de 2025, por descumprimento de contratos.
5. **O controle mudou de mãos.** A Novonor saiu. O fundo assessorado pela IG4 tem 50,1% dos votos e divide o comando com a Petrobras, que tem 47,0%.
6. **Alagoas continua aberta.** A Justiça Federal recebeu denúncia criminal contra a empresa em junho, e a CVM processa 33 administradores e ex-administradores. A provisão restante é de R$ 3,2 bilhões.

<div class="leitura" markdown="1">
**Leitura do analista.** Em 2026 a Braskem deixou de ser uma tese sobre petroquímica e virou uma tese sobre reestruturação de dívida. O preço das ações novas, ainda não definido, importa mais para quem tem BRKM5 do que o spread do próximo trimestre. O que mudaria essa leitura está na última seção.
</div>

## 1. A empresa e quem manda nela

A Braskem produz eteno, propeno e outros químicos básicos e os transforma em resinas plásticas: polietileno (PE), polipropileno (PP) e PVC. Compra nafta, etano e propano, em boa parte da Petrobras, e vende para a indústria de plásticos. O ganho depende do **spread**, a diferença entre o preço da resina e o da matéria-prima. Os dois são internacionais, e a companhia controla pouco de ambos: por isso o resultado oscila tanto.

<div class="tab n" markdown="1">
Onde o EBITDA recorrente foi gerado, em R$ milhões

| Segmento | 9M25 | 9M26 | 1T26 | 2T26 | 3T26 |
|---|---|---|---|---|---|
| Brasil e América do Sul | 3.145 | 7.005 | 1.263 | 4.373 | 1.369 |
| Estados Unidos e Europa | −109 | 928 | 112 | 739 | 78 |
| México (Braskem Idesa) | −32 | 222 | −78 | 289 | 11 |
| Demais segmentos, corporativo e eliminações | −437 | 65 | −291 | −148 | 503 |
| **Consolidado** | **2.567** | **8.220** | **1.006** | **5.253** | **1.961** |

<p class="nota">Fonte: releases do 1T26, 2T26 e 3T26. A linha "demais" é a diferença entre o consolidado e os três segmentos. No 3T26 ela vale 26% do EBITDA, peso alto para uma linha pouco explicada.</p>
</div>

### Troca de controle

O Cade aprovou a operação em 6 de março, o contrato foi assinado em abril e a transferência terminou no início de junho. A IG4 havia comprado cerca de R$ 20 bilhões em dívidas da Novonor com cinco bancos e trocou esses créditos pelas ações ({{ fonte('Seu Dinheiro, 06/03', 'https://www.seudinheiro.com/2026/empresas/cade-aprova-sem-restricoes-a-transferencia-de-controle-da-braskem-para-a-gestora-ig4-lvgb/') }}; {{ fonte('Times Brasil, 04/06', 'https://timesbrasil.com.br/empresas-e-negocios/petrobras-e-ig4-assume-controle-de-braskem-apos-acordo-com-novonor/') }}).

<div class="tab n" markdown="1">

| Acionista | Votos | Capital total |
|---|---|---|
| Shine I, fundo assessorado pela IG4 | 50,11% | 34,33% |
| Petrobras | 47,03% | 36,15% |
| Demais (inclui 4% do capital, sem voto, da Novonor) | 2,86% | 29,52% |

<p class="nota">Fontes: fato relevante de 16/10/2026, via Atlas Público; Money Times, 23/09/2026. "Demais" é a diferença para 100%.</p>
</div>

Em 8 de junho, a presidente da Petrobras, Magda Chambriard, assumiu a presidência do conselho. Helcio Tokeshi, vindo da IG4, virou diretor-presidente, e Carlos Brandão, também da IG4, diretor financeiro ({{ fonte('InfoMoney, 09/06', 'https://www.infomoney.com.br/mercados/braskem-elege-magda-chambriard-como-presidente-do-conselho-e-helcio-tokeshi-como-ceo/') }}).

A oferta obrigatória aos minoritários não pagava em dinheiro. Oferecia debêntures da antiga controladora, com vencimento em 2090 e juros de 0,10% ao ano. Só 2.850 ações ordinárias e 17.133 preferenciais classe A aderiram ({{ fonte('Atlas Público, 16/10', 'https://atlaspublico.com.br/cvm/noticias/braskem-informa-resultado-do-leilao-da-opa-fip-shine-tera-92887') }}). Na prática, o minoritário não teve porta de saída em dinheiro na troca de controle.

**Por que importa:** a Petrobras é ao mesmo tempo acionista, principal fornecedora e, desde agosto, financiadora relevante do capital de giro. Isso ajuda na sobrevivência, mas cria conflito de interesses entre quem vende a matéria-prima, quem concede o crédito e quem decide pela Braskem.

## 2. Linha do tempo de 2026

<div class="tab longa linha" markdown="1">

| Data | O que aconteceu | Por que importa |
|---|---|---|
| 11/02 | Vem a público o processo da CVM contra 33 administradores e ex-administradores, sobre o caso Maceió | Risco pessoal para administradores e de imagem para a empresa |
| Março | Guerra no Oriente Médio encarece petróleo e nafta e restringe a oferta asiática | Origem do salto de spreads do 2T26 |
| 06/03 | Cade aprova a troca de controle | Destrava a saída da Novonor |
| 26/03 | Balanço de 2025: prejuízo de R$ 9,9 bi, com alerta da KPMG sobre continuidade | Patrimônio cai para −R$ 16,5 bi |
| 14/05 | 1T26: EBITDA de R$ 1,0 bi e lucro de R$ 1,4 bi, sustentado pelo câmbio | Alavancagem publicada de 16,8x |
| Início de junho | Conclusão da troca de controle; novo conselho e nova diretoria | IG4 e Petrobras assumem a reestruturação |
| 12/06 | Justiça Federal em Alagoas recebe, em parte, denúncia criminal do MPF | A empresa vira ré |
| 26/06 | Justiça de São Paulo suspende cobranças por 60 dias; S&P rebaixa a nota para D | Primeiro reconhecimento formal da crise |
| 14/08 | 2T26: EBITDA de R$ 5,3 bi. No mesmo dia, Fitch rebaixa para RD (calote restrito) | Melhor trimestre operacional e calote ao mesmo tempo |
| 17/08 | Braskem Idesa entra em Chapter 11 nos Estados Unidos | Plano corta mais de US$ 920 mi de dívida |
| 24/08 | Pedido de recuperação extrajudicial (US$ 10,9 bi), com 39,6% de adesão | Petrobras eleva o crédito comercial de R$ 350 mi para R$ 2,35 bi |
| 24/09 | Justiça proíbe novos aportes na Braskem Idesa, pacote de até US$ 800 mi | Atendeu a credores e ao Ministério Público de São Paulo |
| 09/11 | Não paga o vencimento da 18ª emissão de debêntures | Empresa alega proteção da recuperação |
| 12/11 | 3T26: EBITDA cai 63% e volta o prejuízo, de R$ 1,1 bi | Fim do efeito extraordinário |
| 23/11 | Acordo preliminar com credores que detêm a maioria da dívida | Conversão em ações e diluição |
| 15/12 | Justiça dá 30 dias para o plano definitivo e proteção até 20/06/2027 | Prazo cai em meados de janeiro de 2027 |
| 23/12 | Governo restabelece tarifa antidumping integral sobre PE dos EUA e do Canadá até 2031 | Ajuda preço e volume no Brasil em 2027 |

<p class="nota">Fontes por evento na seção 11. Datas de resultado conforme os releases da companhia.</p>
</div>

## 3. A ação: da alta de 29% num dia à maior queda do setor

<div class="fig" markdown="1">
BRKM5 e Ibovespa, com a entrada da carteira = 100

{{ linhas_tempo([('BRKM5', indice('BRKM5', 7.75), LARANJA), ('Ibovespa', indice('IBOV', 160539), CINZA)], [('2026-03-05',1),('2026-03-27',2),('2026-05-12',3),('2026-06-16',4),('2026-08-26',5),('2026-10-26',6),('2026-11-24',7)], h=185) }}
<p class="nota">Base: preço de entrada do Monitor (R$ 7,75; Ibovespa em 160.539 pontos). Fonte: Yahoo Finance, fechamentos até 23/12/2026.</p>
</div>

<div class="tab" markdown="1">

| | Data | Variação no dia | Gatilho |
|---|---|---|---|
| 1 | 05/03 | +16,9% | Guerra e expectativa de aprovação do Cade no mesmo período. Não localizei causa única |
| 2 | 27/03 | −10,8% | Prejuízo do 4T25 e alerta do auditor |
| 3 | 12/05 | +29,0% | JPMorgan eleva a recomendação; investidores vendidos recompram (*short squeeze*) |
| 4 | 16/06 | −9,2% | Repercussão da denúncia criminal em Alagoas |
| 5 | 25 e 26/08 | −13,1% e −14,4% | Pedido de recuperação extrajudicial. No dia 27, +19,9% com o aceite da Justiça |
| 6 | 26/10 | −23,6% | Queda geral da bolsa: Ibovespa −13,9%, com *circuit breaker*, no pregão seguinte ao 2º turno. A dívida em dólar pesou mais |
| 7 | 24/11 | −14,1% | Mercado calcula a diluição do acordo, depois de +11,9% na véspera |

<p class="nota">Fontes: Yahoo Finance (preços); InfoMoney, SpaceMoney, Money Times e Bloomberg Línea (gatilhos). A queda de 15,2% em 16/09 ficou sem causa localizada.</p>
</div>

Fora o tombo de 26 de outubro, que foi do mercado inteiro, as datas mostram um padrão: as altas vieram de expectativa, e as quedas, de informação concreta sobre a dívida. Em maio, no topo, o mercado olhava para o spread. Desde junho, olha para o balanço.

<div class="fig" markdown="1">
Retorno em 2026 das 20 ações do Setor Básico

{{ barras_h(retornos(), 'BRKM5') }}
<p class="nota">Variação do preço, sem proventos, da entrada da carteira a 23/12/2026. O Ibovespa variou {{ pct(preco('IBOV')/160539-1, 1) }}. Fontes: Monitor 2026 e Yahoo Finance.</p>
</div>

## 4. Operação: o spread explica quase tudo

<div class="fig" markdown="1">
Spreads em US$ por tonelada, do 1T25 ao 3T26

{{ paineis(['1T25','3T26'], [('Resinas, Brasil', [382,387,365,308,358,662,382]), ('Químicos, Brasil', [354,372,360,326,314,620,539]), ('PP, EUA e Europa', [373,377,361,347,368,469,402]), ('PE, México', [814,718,724,625,824,1425,921])]) }}
<p class="nota">Fonte: releases do 1T26, 2T26 e 3T26. O spread de resinas do 2T26 é o reapresentado no 3T26 (662; o release do 2T26 trazia 653). Escala própria em cada painel.</p>
</div>

O gráfico conta o ano. O spread de resinas no Brasil foi de US$ 382 por tonelada no 1T25, chegou a US$ 662 no 2T26 e voltou a exatos US$ 382 no 3T26. A guerra restringiu a matéria-prima do produtor asiático, que forma o preço mundial, e a resina subiu mais do que a nafta. Com o cessar-fogo, o efeito se desfez.

<div class="fig" markdown="1">
EBITDA recorrente por trimestre, em US$ milhões

{{ colunas(['4T24','1T25','2T25','3T25','4T25','1T26','2T26','3T26'], [('EBITDA', [102,224,74,150,109,192,1043,382])], destaque=[6], h=170) }}
<p class="nota">Fonte: releases da companhia (4T25 a 3T26). Em laranja, o trimestre do choque de oferta. Média dos sete demais: US$ 176 milhões.</p>
</div>

<div class="tab n" markdown="1">
Volumes e ocupação das fábricas

| Indicador | 9M25 | 9M26 | 1T26 | 2T26 | 3T26 |
|---|---|---|---|---|---|
| Ocupação das centrais, Brasil | 71% | 69% | 69% | 70% | 69% |
| Venda de resinas no Brasil (mil t) | 2.423 | 2.399 | 782 | 763 | 854 |
| Exportação de resinas (mil t) | 646 | 597 | 182 | 175 | 240 |
| Ocupação, EUA e Europa | 75% | 76% | 79% | 76% | 74% |
| Venda de PP, EUA e Europa (mil t) | 1.497 | 1.485 | 496 | 499 | 489 |
| Ocupação, México | 56% | 53% | 55% | 43% | 62% |
| Venda de PE, México (mil t) | 487 | 424 | 140 | 125 | 159 |

<p class="nota">Fonte: releases do 1T26, 2T26 e 3T26.</p>
</div>

Os volumes ficaram praticamente parados: a venda de resinas no Brasil caiu 1% em nove meses, e as centrais rodaram a 69%. O crescimento do EBITDA foi preço, não eficiência nem mercado. O México foi o ponto fraco, por falta de etano e de liquidez.

**Apoio público também pesou.** O Reiq, regime de créditos de PIS/Cofins do setor, subiu de 0,73% para 5,8% em março e reduziu o custo em cerca de R$ 1,2 bilhão nos nove meses (R$ 169 mi, R$ 578 mi e R$ 472 mi por trimestre). Isso equivale a 15% do EBITDA recorrente. O benefício tem teto orçamentário de R$ 2 bilhões em 2026 para todo o setor.

## 5. Resultado: de onde veio o lucro

<div class="tab n" markdown="1">
Demonstração do resultado, em R$ milhões

| | 9M25 | 9M26 | Variação | 3T25 | 2T26 | 3T26 |
|---|---|---|---|---|---|---|
{% for nome, l in [('Receita líquida','receita_liquida'),('Custo dos produtos vendidos','custos'),('**Lucro bruto**','lucro_bruto'),('Despesas e outras receitas','despesas_operacionais'),('**EBIT**','ebit'),('Resultado financeiro','resultado_financeiro'),('**Resultado antes de impostos**','lair'),('Imposto de renda e CSLL','ir_cs'),('**Lucro líquido**','lucro_liquido'),('Atribuído aos acionistas','lucro_controladores')] %}
| {{ nome }} | {{ mi(v('9M25',l)) }} | {{ mi(v('9M26',l)) }} | {{ var(v('9M26',l), v('9M25',l)) if l in ('receita_liquida','custos','lucro_bruto','despesas_operacionais') else num(v('9M26',l)-v('9M25',l), 0, True) }} | {{ mi(v('trimestre:3T25',l)) }} | {{ mi(v('trimestre:2T26',l)) }} | {{ mi(v('trimestre:3T26',l)) }} |
{% endfor %}
| Margem bruta | {{ pct(v('9M25','lucro_bruto')/v('9M25','receita_liquida'),1,False) }} | {{ pct(v('9M26','lucro_bruto')/v('9M26','receita_liquida'),1,False) }} | {{ num((v('9M26','lucro_bruto')/v('9M26','receita_liquida')-v('9M25','lucro_bruto')/v('9M25','receita_liquida'))*100,1,True) }} p.p. | {{ pct(v('trimestre:3T25','lucro_bruto')/v('trimestre:3T25','receita_liquida'),1,False) }} | {{ pct(v('trimestre:2T26','lucro_bruto')/v('trimestre:2T26','receita_liquida'),1,False) }} | {{ pct(v('trimestre:3T26','lucro_bruto')/v('trimestre:3T26','receita_liquida'),1,False) }} |

<p class="nota">Fonte: ITR (CVM), via base fundamentalista. Nas linhas que mudam de sinal, a variação está em R$ milhões.</p>
</div>

A receita subiu {{ num((v('9M26','receita_liquida')/v('9M25','receita_liquida')-1)*100, 1) }}% e o custo caiu {{ num((1-v('9M26','custos')/v('9M25','custos'))*100, 1) }}%. Parte desse alívio foi o câmbio médio, que passou de R$ 5,65 para R$ 5,15 por dólar. O lucro bruto quadruplicou, a partir de uma base muito baixa.

<div class="fig" markdown="1">
Do EBIT ao resultado antes de impostos, 9M26, em R$ bilhões

{{ cascata([('EBIT', 4.291, 'total'), ('Juros', -3.667, 'var'), ('Outras despesas|financeiras', -1.450, 'var'), ('Receitas|financeiras', 0.732, 'var'), ('Resultado sem|câmbio', -0.094, 'total'), ('Variação|cambial', 3.629, 'var'), ('Antes de|impostos', 3.534, 'total')], casas=1, h=190) }}
<p class="nota">Fontes: ITR do 3T26 (EBIT e resultado) e release do 3T26 (abertura do resultado financeiro). Diferenças de arredondamento de até R$ 1 milhão.</p>
</div>

**Esta é a conta mais importante do resultado.** O EBIT de R$ 4,3 bilhões pagou os juros e as demais despesas financeiras e não sobrou nada. O lucro apareceu porque o real se valorizou de R$ 5,50 para R$ 5,18, o que reduz em reais uma dívida que é 94% em dólar. É um ganho contábil, sem entrada de caixa, e se inverte se o dólar subir. No 3T26, com câmbio estável, o prejuízo voltou.

### O ponto de partida: por que 2025 fechou tão mal

O prejuízo de R$ 10,3 bilhões no 4T25 não saiu do caixa. A companhia deu baixa em créditos fiscais diferidos, por não demonstrar lucro futuro suficiente para usá-los (a linha de imposto foi de −R$ {{ num(-v('trimestre:4T25','ir_cs')/1000,1) }} bilhões no trimestre), e registrou perda de R$ 1,4 bilhão nos ativos da Braskem Idesa. A baixa é um recado: a própria administração deixou de contar com esses lucros. No fechamento de 2026, vale conferir se algum crédito foi reconstituído.

## 6. Balanço: a dívida que venceu de uma vez

<div class="tab n" markdown="1">
Balanço patrimonial, em R$ milhões. AV é o peso sobre o ativo total; AH, a variação desde dezembro de 2025

| | Dez/24 | Dez/25 | Set/26 | AV set/26 | AH |
|---|---|---|---|---|---|
{% for nome, l in [('**Ativo total**','ativo_total'),('Ativo circulante','ativo_circulante'),('Caixa e aplicações','caixa_aplicacoes'),('Contas a receber','contas_receber'),('Estoques','estoques'),('Realizável a longo prazo','realizavel_lp'),('Imobilizado','imobilizado'),('Passivo circulante','passivo_circulante'),('Fornecedores','fornecedores'),('Empréstimos de curto prazo','emprestimos_cp'),('Passivo não circulante','passivo_nao_circulante'),('Empréstimos de longo prazo','emprestimos_lp'),('**Patrimônio líquido**','patrimonio_liquido')] %}
| {{ nome }} | {{ mi(v(S24,l)) }} | {{ mi(v(S25,l)) }} | {{ mi(v(S26,l)) }} | {{ pct(v(S26,l)/v(S26,'ativo_total'),1,False) }} | {{ num(v(S26,l)-v(S25,l),0,True) if l=='patrimonio_liquido' else var(v(S26,l), v(S25,l)) }} |
{% endfor %}

<p class="nota">Fonte: DFP 2024 e 2025 e ITR do 3T26 (CVM). Contas a receber incluem clientes e outros créditos. No patrimônio líquido, negativo, a AH está em R$ milhões. Os empréstimos não incluem R$ 14,1 bilhões da Braskem Idesa, que a CVM mostra em outra linha do passivo circulante.</p>
</div>

<div class="fig" markdown="1">
Passivo por prazo, em R$ bilhões

{% set ds = ['2024-12-31','2025-09-30','2025-12-31','2026-03-31','2026-06-30','2026-09-30'] %}
{{ empilhadas(['Dez/24','Set/25','Dez/25','Mar/26','Jun/26','Set/26'], [('Circulante: vence em até um ano', saldos('passivo_circulante', ds)), ('Não circulante', saldos('passivo_nao_circulante', ds))], casas=1) }}
<p class="nota">Fonte: DFP e ITR (CVM), via base fundamentalista.</p>
</div>

O total quase não mudou; mudou o prazo. Ao descumprir cláusulas dos contratos de títulos, debêntures e empréstimos, a Braskem perdeu o direito de esperar o vencimento, e a norma contábil manda levar a dívida para o curto prazo. Isso não significa que R$ 82 bilhões serão cobrados amanhã, porque a Justiça suspendeu as cobranças. Significa que, sem acordo, eles podem ser.

Há dois auditores no ano. A KPMG assinou 2025 e os dois primeiros trimestres; a Deloitte assumiu no 3T26. Todos os relatórios saíram **sem ressalva**, mas com alerta de **incerteza relevante sobre a continuidade operacional**. São coisas diferentes: os números foram aceitos, e a dúvida é se a empresa continua de pé.

<div class="tab n ult" markdown="1">
Índices de balanço

| Índice | 2023 | 2024 | 2025 | 3T26 | Leitura |
|---|---|---|---|---|---|
{% for nome, i, t, leitura in [('Liquidez corrente','liq_corrente','x','38 centavos para cada R$ 1 que vence'),('Liquidez seca','liq_seca','x','sem estoques, piora'),('Liquidez geral','liq_geral','x','curto e longo prazo juntos'),('Endividamento geral','endiv_geral','p','passivo maior que o ativo'),('Composição do endividamento','comp_endiv','p','parcela de curto prazo'),('Margem EBITDA','margem_ebitda','p','recupera, com 2T26 atípico'),('Margem líquida','margem_liquida','p','carrega a baixa do 4T25'),('Giro do ativo','giro_ativo','x','estável'),('Ciclo financeiro (dias)','ciclo_financeiro','d','mais estoque e menos prazo do fornecedor')] %}
| {{ nome }} |{% for tp, pe in [('anual','2023'),('anual','2024'),('anual','2025'),('ltm','LTM 3T26')] %}{% set z = ind(tp,pe,i) %} {{ num(z,2)+'x' if t=='x' else (num(z*100,1)+'%' if t=='p' else num(z,0)) }} |{% endfor %} {{ leitura }} |
{% endfor %}
| LPA (R$) | {{ num(ind('anual','2023','lpa')) }} ‡ | {{ num(ind('anual','2024','lpa')) }} ‡ | {{ num(ind('anual','2025','lpa')) }} ‡ | {{ num(ind('ltm','LTM 3T26','lpa')) }} ‡ | prejuízo em 12 meses |
| VPA (R$) | {{ num(ind('anual','2023','vpa')) }} | {{ num(ind('anual','2024','vpa')) }} ‡ | {{ num(ind('anual','2025','vpa')) }} ‡ | {{ num(ind('ltm','LTM 3T26','vpa')) }} ‡ | negativo desde o 2T24 |

<p class="nota">Fonte: base fundamentalista (CVM); no 3T26, resultado de 12 meses. ‡ Lucro ou patrimônio negativo: ROE, P/L e P/VP perdem o sentido e não são apresentados. O ROE de 2026 sairia positivo (prejuízo dividido por patrimônio negativo), um falso bom sinal.</p>
</div>

## 7. Caixa: para onde foram R$ 8,2 bilhões de EBITDA

<div class="fig" markdown="1">
Do EBITDA recorrente à variação do caixa, 9M26, em R$ bilhões

{{ cascata([('EBITDA|recorrente', 8.220, 'total'), ('Capital|de giro', -8.029, 'var'), ('Capex', -1.992, 'var'), ('Juros|pagos', -1.953, 'var'), ('Alagoas', -0.910, 'var'), ('Arrenda-|mentos', -0.702, 'var'), ('Outros', -1.412, 'var'), ('Dívida|nova, líquida', 2.287, 'var'), ('Variação|do caixa', -4.491, 'total')], casas=1, h=215) }}
<p class="nota">Fonte: release do 3T26. Capex soma operacional e estratégico. "Outros" reúne impostos, garantias, aplicações financeiras, câmbio sobre o caixa, leniência e demais itens.</p>
</div>

Quase todo o EBITDA virou capital de giro. Os estoques e os valores a receber cresceram com a alta de preços, e os fornecedores encurtaram o prazo de quem estava em dificuldade: a conta caiu de R$ {{ bi(v(S24,'fornecedores')) }} bilhões em dezembro de 2024 para R$ {{ bi(v(S26,'fornecedores')) }} bilhões. Parte dessa queda, R$ 3,1 bilhões no 2T e no 3T26, foi reclassificação de cartas de crédito para empréstimos.

**O 3T26 parece melhor do que foi.** A geração operacional de R$ 2,2 bilhões inclui cerca de R$ 1,6 bilhão do crédito da Petrobras para matéria-prima e R$ 0,5 bilhão de redução de estoques. Sem os dois, seria de cerca de R$ 0,1 bilhão. Além disso, a empresa pagou só R$ 109 milhões de juros, contra R$ 1,28 bilhão de despesa no trimestre. O caixa cresceu porque a dívida deixou de ser paga.

<div class="dois" markdown="1">
<div class="fig" markdown="1">
Dívida líquida ajustada, US$ bilhões

{{ colunas(['Jun/25','Set/25','Mar/26','Jun/26','Set/26'], [('DL', [7.589,7.946,9.180,9.427,9.898])], casas=1, w=250, h=150) }}
</div>
<div class="fig" markdown="1">
Dívida líquida ajustada sobre EBITDA (vezes)

{{ colunas(['Jun/25','Set/25','Mar/26','Jun/26','Set/26'], [('x', [11.62,16.21,18.18,6.74,6.36])], casas=1, w=250, h=150) }}
</div>
</div>
<p class="nota">Fonte: releases do 2T26 e 3T26, sem Braskem Idesa e com arrendamentos. Dezembro de 2025 ficou fora: só localizei o valor na metodologia antiga (US$ 7,5 bilhões e 14,74x).</p>

A alavancagem caiu de 18,2x para 6,4x sem que a dívida diminuísse: ela subiu US$ 2,0 bilhões em 12 meses. A melhora é toda do denominador e tem prazo de validade. Quando o 2T26 sair da conta de 12 meses, em agosto de 2027, a alavancagem volta a subir se os spreads não reagirem.

**Quanto o mercado espera receber de volta.** O título de 2030 da Braskem valia 28,8% do valor de face em setembro, e o de 2050, 14,4%. O título de 2028 estava em 61,5%. Quem compra dívida, e recebe antes do acionista, já contava com perda grande.

## 8. A reestruturação e o que sobra para o acionista

O acordo preliminar de 23 de novembro cobre US$ 10,9 bilhões e não é definitivo. Os principais termos ({{ fonte('NeoFeed, 24/11', 'https://neofeed.com.br/negocios/a-braskem-ganhou-folego-no-acordo-com-credores-mas-falta-definir-a-que-preco-eles-podem-virar-socios/') }}; {{ fonte('InfoMoney, 24/11', 'https://www.infomoney.com.br/mercados/braskem-brkm5-cai-apos-forte-alta-com-acordo-que-pode-diluir-atuais-acionistas/') }}):

- **Menos dívida:** até US$ 3,6 bilhões a menos, por conversão em ações ou desconto de 30%.
- **Dinheiro novo:** oferta de ações de US$ 2,25 bilhões, com US$ 1,3 bilhão garantido pelos principais acionistas ou por terceiros. Quem subscrever paga 20% menos por ação do que os credores que converterem.
- **Dívida nova com garantia:** juros médios de 10,5% ao ano, capitalizáveis até dezembro de 2028 (com 2 p.p. a mais), e amortização a partir de 2031.
- **Quem não escolher** recebe um título para 2060 com juros de 1% ao ano.
- **Petrobras:** linha comercial de R$ 2,35 bilhões mantida até dezembro de 2031. A atual vence em 31/12/2026.

### Exercício: quanto o acionista atual ficaria com a empresa

O preço de conversão não foi definido. A tabela testa preços hipotéticos para mostrar a ordem de grandeza.

<div class="tab n" markdown="1">
Participação dos acionistas atuais depois da operação, se não subscreverem ações novas

| Preço de conversão (hipótese) | Converte US$ 1,8 bi | Converte US$ 3,6 bi |
|---|---|---|
{% for p in [2, 5, 10] %}
| R$ {{ num(p) }} |{% for c in [1.8, 3.6] %} {{ pct(797.208/(797.208 + c*fx*1000/p + 2.25*fx*1000/(0.8*p)), 1, False) }} |{% endfor %}

{% endfor %}
<p class="nota">Cálculo próprio, hipotético: 797,2 milhões de ações, dólar a R$ 5,18 (30/09), oferta de US$ 2,25 bilhões inteira e com 20% de desconto. Não considera direito de preferência, classes de ações nem conversões adicionais.</p>
</div>

Mesmo a R$ 10, mais de cinco vezes a cotação da BRKM5, o acionista atual ficaria com menos de um quarto da companhia. Perto do preço de mercado, ficaria com cerca de 5%. Isso ajuda a explicar por que a ação cai com um acordo que melhora a empresa: **o acordo salva a Braskem, não necessariamente quem já é sócio.**

### Exercício: quanto vale o patrimônio

<div class="tab n" markdown="1">
Valor da empresa menos dívida líquida ajustada, em US$ bilhões

| EBITDA anual | Hoje, a 5x | Hoje, a 6x | Hoje, a 7x | Depois do acordo, a 6x |
|---|---|---|---|---|
{% for e, n in [(1.0,'US$ 1,0 bi (hipótese da Fitch)'),(1.556,'US$ 1,56 bi (12 meses até set/26)'),(2.0,'US$ 2,0 bi (cenário otimista)')] %}
| {{ n }} |{% for m in [5,6,7] %} {{ num(e*m-9.898, 1, True) }} |{% endfor %} {{ num(e*6-(9.898-3.6-2.25), 1, True) }} |
{% endfor %}

<p class="nota">Cálculo próprio. O múltiplo de 5x é o da análise de recuperação da Fitch (ICIS, 30/06/2026); 6x e 7x são hipóteses. "Depois do acordo" supõe redução de US$ 3,6 bilhões e uso integral de US$ 2,25 bilhões para abater dívida, o melhor caso. O valor seria repartido com os novos sócios. Não desconta Alagoas (US$ 0,6 bilhão), nem cartas de crédito (US$ 0,9 bilhão).</p>
</div>

Aos preços de 23/12, as ações valem R$ {{ num(vm, 1) }} bilhões, ou US$ {{ num(vm/fx, 1) }} bilhão. Em cinco das nove combinações de hoje, o patrimônio vale menos que zero, inclusive nas mais próximas da realidade. A ação negocia como uma **opção**: vale algo pela chance de um cenário bom, não pelo que a empresa gera agora. Na revisão de 4 de novembro, antes do acordo, o Citi cortou o preço-alvo de R$ 4,50 para R$ 2,75 e escreveu que a maior parte do valor preservado iria para credores e novos investidores ({{ fonte('BPMoney, 05/11', 'https://bpmoney.com.br/negocios/empresas-na-bolsa/citi-corta-preco-alvo-braskem-brkm5-recomenda-venda/') }}).

### O que ainda pode travar o acordo

- **Adesão por empresa do grupo.** Em dezembro, a Braskem S.A. tinha 45,8%, abaixo dos 50% necessários, e a Braskem America Finance ficou sem a proteção judicial ({{ fonte('Gazeta Mercantil, 16/12', 'https://gazetamercantil.com/braskem-protecao-credores-recuperacao-extrajudicial') }}).
- **Braskem Idesa.** O plano do México foi confirmado nos Estados Unidos em 24 de setembro, mas depende de US$ 71 milhões que a Justiça brasileira impede a controladora de enviar. O fechamento foi adiado para o primeiro semestre de 2027.
- **Preço e governança.** Faltam o preço de conversão e os direitos de voto dos credores que virarem sócios.

## 9. Alagoas e outras controvérsias

A mineração de sal-gema em Maceió, encerrada em 2019, provocou o afundamento de bairros inteiros. A prefeitura fala em mais de 14 mil imóveis desocupados e cerca de 55 mil pessoas afetadas; outras fontes citam 60 mil. É o maior passivo social da companhia e o tema mais sensível do ano.

<div class="fig" markdown="1">
Saldo da provisão de Alagoas, em R$ milhões

{{ colunas(['Dez/24','Dez/25','Mar/26','Jun/26','Set/26'], [('Provisão', [5570,3503,3367,3247,3195])], h=150) }}
<p class="nota">Fonte: releases do 4T25 e do 3T26. Já foram provisionados R$ 18,2 bilhões desde o início, dos quais R$ 16,0 bilhões pagos ou reclassificados. O saldo inclui R$ 1,0 bilhão de ajuste a valor presente.</p>
</div>

- **Processo criminal.** Em 12 de junho, a 1ª Vara Federal de Alagoas recebeu em parte a denúncia do Ministério Público Federal contra a Braskem, ex-executivos e técnicos, por poluição qualificada, estudos ambientais supostamente falsos ou enganosos, extração irregular e dano ao patrimônio. Parte das condutas mais antigas prescreveu. Receber a denúncia abre o processo; **não é condenação**. A empresa diz que coopera e que se manifestará nos autos ({{ fonte('Jurinews, 15/06', 'https://jurinews.com.br/destaque-nacional/justica-federal-aceita-denuncia-contra-braskem-por-afundamento-do-solo-em-maceio') }}; {{ fonte('Movimento Econômico, 16/06', 'https://movimentoeconomico.com.br/estados/alagoas/2026/06/16/justica-aceita-denuncia-contra-braskem-e-ex-gestores-por-desastre-em-maceio/') }}).
- **CVM.** Processo sancionador contra 33 administradores e ex-administradores, sobre possíveis falhas ao informar o mercado dos riscos e impactos do caso. Em novembro foi enviado ao presidente da autarquia, sem julgamento ({{ fonte('BPMoney, 11/02', 'https://bpmoney.com.br/negocios/empresas/cvm-abre-processo-contra-33-ex-dirigentes-da-braskem/') }}; {{ fonte('Times Brasil, 20/11', 'https://timesbrasil.com.br/brasil/cvm-encaminha-a-otto-lobo-processo-contra-33-administradores-da-braskem/') }}).
- **Acordo com o Estado de Alagoas**, de novembro de 2025: R$ 1,2 bilhão, com R$ 139 milhões já pagos e o restante em dez parcelas anuais, a maior parte depois de 2030.
- **Disputa com credores.** O Ministério Público de São Paulo questionou a contagem das adesões e o envio de até US$ 800 milhões ao México. A Justiça bloqueou os aportes e cobrou explicações da Petrobras e do fundo da IG4. A Braskem recorreu ({{ fonte('Times Brasil, 25/09', 'https://timesbrasil.com.br/empresas-e-negocios/braskem-justica-proibe-us-800-milhoes-idesa-mexico-petrobras/') }}; {{ fonte('NeoFeed, 30/09', 'https://neofeed.com.br/negocios/ig4-resiste-a-novos-aportes-na-braskem-e-estreita-porta-para-resgate-da-petrobras/') }}).

**Efeito no balanço:** a provisão cobre o que a companhia consegue estimar. Uma condenação ou novos pedidos podem exigir complemento, como os R$ 172 milhões adicionados em 2026.

## 10. Diagnóstico e o que falta para fechar 2026

<div class="tab" markdown="1">
A Braskem diante das outras empresas do Setor Básico

| Critério (12 meses até o 3T26) | Braskem | Posição | Nota | Por quê |
|---|---|---|---|---|
| Crescimento da receita | −1,2% | 13ª de 18 | Fraco | Preço melhor não compensou o câmbio menor |
| Margem EBITDA | 12,7% | 14ª de 18 | Fraco | E ainda conta com o 2T26 |
| Retorno sobre o capital (ROIC) | 9,4% | 9ª de 19 | Regular | Depende de um trimestre |
| Dívida líquida/EBITDA (base CVM) | 4,8x | 17ª de 19 | Fraco | 6,36x no critério da empresa |
| Liquidez corrente | 0,38x | 19ª de 19 | Fraco | Dívida exigível |
| Retorno da ação no ano | {{ pct(P/7.75-1, 1) }} | 20ª de 20 | Fraco | Diluição esperada |
| Governança e controvérsias | n.a. | n.a. | Fraco | Calote, processo criminal e alerta do auditor |

<p class="nota">Fonte: base fundamentalista (CVM) e Yahoo Finance. Nota pela posição: terço de cima, forte; do meio, regular; de baixo, fraco. Petrobras conta uma vez nos critérios contábeis; a Bradespar, sem receita própria, fica fora de receita e margem. Governança é avaliação qualitativa. Esta régua será a mesma nas 20 empresas e servirá ao relatório de melhores e piores.</p>
</div>

<div class="dois" markdown="1">
<div markdown="1">

### A favor

- Tarifa antidumping integral até 2031 e Reiq maior.
- Petrobras como sócia, fornecedora e financiadora.
- Sem amortização da dívida nova até 2031, se o acordo for homologado.
- Posição dominante em resinas no Brasil.

</div>
<div markdown="1">

### Contra

- Excesso mundial de capacidade, sobretudo na Ásia.
- Diluição muito alta em quase qualquer preço.
- Caixa dependente do crédito da Petrobras e da suspensão dos juros.
- Passivo aberto em Alagoas e disputa judicial no México.

</div>
</div>

### Três cenários para 2027

- **Acordo homologado e spreads estáveis.** A empresa sobrevive com dívida menor, e o acionista atual fica com uma fatia pequena. É o caminho em negociação hoje.
- **Novo choque de oferta.** Outro trimestre como o 2T26 melhora o preço de conversão. É favorável, mas ninguém o controla.
- **Sem acordo até meados de janeiro.** A administração já disse que avaliaria alternativas. A mais dura é a recuperação judicial, com risco maior para o acionista.

### Ficha para completar com o 4T26

O resultado sai entre fevereiro e março de 2027. Estes são os números que decidem a leitura do ano.

<div class="tab n" markdown="1">

| Indicador | 4T25 | 9M26 | 4T26 | 2026 |
|---|---|---|---|---|
| Receita líquida (R$ mi) | {{ mi(v('trimestre:4T25','receita_liquida')) }} | {{ mi(v('9M26','receita_liquida')) }} | | |
| EBITDA recorrente (R$ mi) | 589 | 8.220 | | |
| Lucro atribuído (R$ mi) | {{ mi(v('trimestre:4T25','lucro_controladores')) }} | {{ mi(v('9M26','lucro_controladores')) }} | | |
| Variação cambial líquida (R$ mi) | | 3.629 | | |
| Geração operacional de caixa (R$ mi) | 71 | −1.794 | | |
| Capex corporativo (R$ mi; previsto no ano: 2.739) | | 1.553 | | |
| Dívida líquida ajustada (US$ mi) | 7.484 | 9.898 | | |
| Provisão de Alagoas (R$ mi) | 3.503 | 3.195 | | |

<p class="nota">A dívida de dezembro de 2025 está na metodologia antiga, sem arrendamentos. Geração de caixa do 4T25 conforme o release do 1T26.</p>
</div>

**Perguntas para o fechamento:**

1. O plano definitivo foi entregue no prazo? A que preço por ação?
2. A dívida continua no curto prazo ou voltou ao longo?
3. A linha de R$ 2,35 bilhões da Petrobras foi renovada depois de 31/12?
4. Houve nova baixa de ativos? Os testes anuais são no 4T.
5. O que a Deloitte escreveu no primeiro parecer anual?
6. O capex de R$ 1,2 bilhão que falta para a previsão foi gasto ou adiado?

A administração espera leve melhora no 4T26, com spreads de PE cerca de 7% e de PP cerca de 21% maiores no Brasil. Se o EBITDA repetisse o do 3T26, o ano fecharia perto de R$ 10,2 bilhões, três vezes os R$ 3,2 bilhões de 2025. É conta simples, não projeção.

<div class="leitura" markdown="1">
**Indicação.** A Braskem segue como ativo para acompanhamento, com foco no plano definitivo, no preço de conversão e na renovação do crédito da Petrobras. A melhora operacional de 2026 foi real, mas curta, e não alterou a estrutura de capital. A leitura mudaria com três sinais juntos: plano homologado com preço de conversão bem acima do mercado, EBITDA acima de US$ 300 milhões por trimestre sem choque externo e geração de caixa positiva sem o crédito da Petrobras. Exercício acadêmico, sem recomendação de investimento.
</div>

## 11. Fontes, critérios e divergências

<div class="fontes" markdown="1">

**Dados oficiais**

- CVM: DFP 2023 a 2025, ITR do 1T26, 2T26 e 3T26, relatórios dos auditores e parecer do Conselho Fiscal, via base fundamentalista da Sala de Ações (coleta de 24/12/2026).
- Braskem: {{ fonte('release do 3T26', 'https://filemanager-cdn.mziq.com/published/540b55c5-af99-45f7-a772-92665eb948e9/8d9a34a9-8176-41bc-9e7b-d4da1d60ece8') }}, {{ fonte('2T26', 'https://api.mziq.com/mzfilemanager/v2/d/540b55c5-af99-45f7-a772-92665eb948e9/c1f2dfbc-ca3a-8c28-d561-aa7a2d9d4b9a?origin=2') }}, {{ fonte('1T26', 'https://api.mziq.com/mzfilemanager/v2/d/540b55c5-af99-45f7-a772-92665eb948e9/27623ae0-0f56-06b3-27be-b780218f681e?origin=2') }} e {{ fonte('4T25', 'https://www.bolsasymercados.es/dam/descargas/latibex/avisos-hr/2026/20260327-braskem-release-4t25-eng.pdf') }}; {{ fonte('teleconferência do 3T26', 'https://equibles.com/stocks/bak/calls/2026-q3') }} (transcrição de terceiros).
- Preços: Yahoo Finance e Monitor 2026 da Sala de Ações.

**Notícias da linha do tempo, além das citadas no texto**

- Notas de crédito: {{ fonte('ICIS, 30/06', 'https://www.icis.com/explore/resources/news/2026/06/30/11220728/brazil-s-braskem-credit-rating-cut-as-debt-negotiations-on-60-day-standstill/') }}. Recuperação extrajudicial: {{ fonte('Seu Dinheiro, 24/08', 'https://www.seudinheiro.com/2026/empresas/mais-uma-braskem-brkm5-entra-com-pedido-de-recuperacao-extrajudicial-com-mais-de-us-10-bilhoes-em-divida-giov/') }}. Crédito da Petrobras: {{ fonte('Boletim Nacional, 27/08', 'https://boletimnacional.com.br/2026/08/27/petrobras-eleva-em-r-2-bilhoes-limite-de-credito-para-a-braskem/') }}.
- Braskem Idesa: {{ fonte('ElevenFlo, atualizado em 24/12', 'https://elevenflo.com/cases/braskem-idesa-s-a-p-i-18429/analysis') }}. Debêntures não pagas: {{ fonte('Gazeta Mercantil, 23/11', 'https://gazetamercantil.com/braskem-brkm5-alta-acordo-credores-aporte-petrobras') }}. Acordo: {{ fonte('Times Brasil, 24/11', 'https://timesbrasil.com.br/empresas-e-negocios/braskem-acordo-credores-reducao-divida/') }}. Prazo judicial: {{ fonte('BPMoney, 18/12', 'https://bpmoney.com.br/negocios/empresas-na-bolsa/braskem-brkm5-ganha-30-dias-plano-recuperacao-extrajudicial/') }}. Antidumping: {{ fonte('Visno Invest, 23/12', 'https://visnoinvest.com.br/news/17357/braskem-brkm5-tem-antidumping-de-polietileno-mantido-ate-2031') }}.
- Movimentos da ação: InfoMoney ({{ fonte('19/06', 'https://www.infomoney.com.br/mercados/braskem-brkm5-do-salto-em-maio-a-forte-queda-em-junho-o-que-aconteceu-com-a-acao/') }}), {{ fonte('SpaceMoney, 12/05', 'https://www.spacemoney.com.br/noticias/braskem-brkm5-alta-29-jpmorgan-short-squeeze/') }}, {{ fonte('Bloomberg Línea, 25/10', 'https://www.bloomberglinea.com.br/negocios/credores-e-acionistas-da-braskem-se-aproximam-de-acordo-segundo-fontes/') }}, {{ fonte('Money Times, 23/09', 'https://www.moneytimes.com.br/braskem-brkm5-vira-alvo-de-disputa-mp-questiona-processo-e-credores-cobram-petrobras-petr4-e-ig4-lmrs/') }}.

**Divergências e limites**

- **Retorno no ano.** O preço de entrada do Monitor (R$ 7,75) é o fechamento de 02/01/2026. O último pregão de 2025 foi 30/12, a R$ 7,89; por essa base a queda seria de {{ num((1-P/7.89)*100, 1) }}%.
- **Alavancagem.** A empresa informa 6,36x, sem a Braskem Idesa e em dólar. A base CVM dá 4,8x, porque inclui o EBITDA do México mas não a dívida dele, que fica em outra linha. O número da empresa é o mais fiel.
- **Capex.** No ITR do 2T26, os rótulos do fluxo de caixa estão trocados entre "imobilizado" e "reserva de controladas". O capex trimestral deste relatório vem dos releases.
- **Conclusão da troca de controle:** 3 ou 4 de junho, conforme a fonte. **Dívida na recuperação:** US$ 10,8 a 10,9 bilhões, ou R$ 52 a 56,5 bilhões, conforme a fonte e o câmbio.
- **Aporte de US$ 1,3 bilhão.** Parte da imprensa o atribui à Petrobras. Os termos falam em garantia dos principais acionistas ou de terceiros.
- **Não localizados:** prazo e custo médios da dívida em setembro e texto da nota 1 do ITR, citada pelos auditores.
</div>
