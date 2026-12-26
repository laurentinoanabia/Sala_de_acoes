---
empresa: PRIO
titulo: Relatório Anual 2026
subsetor: Petróleo, gás e biocombustíveis
data: 25 de dezembro de 2026. Dados até o 3T26; preços até 23/12/2026
precos_ate: 2026-12-23
---
{% set u = {
'dv':'https://www.suno.com.br/noticias/prio-prio3-dividendos-recompra-acoes-2027/','dv2':'https://visnoinvest.com.br/news/17350/prio-prio3-aprova-dividendos-de-r-14558-por-acao-data-com-em-30-12','dv3':'https://www.spacemoney.com.br/investimentos/acoes/prio-cancela-acoes-tesouraria-recompra-dividendos','sp':'https://investidor10.com.br/acoes/link_comunicado/PRIO3/53932/',
'r4':'https://api.mziq.com/mzfilemanager/v2/d/cecb3d3e-6bd6-4edd-b9b3-3cacde780cac/dfdc92c8-df52-f944-821b-e87eada61de5?origin=2',
'r2':'https://api.mziq.com/mzfilemanager/v2/d/cecb3d3e-6bd6-4edd-b9b3-3cacde780cac/92a74c23-4a5f-3a21-9da2-72a4fbc7982c?origin=2',
'g2':'https://analisa.genialinvestimentos.com.br/acoes/PRIO3/prio-prio3-resultado-2t26-hat-trick-geracao-de-caixa-lifting-cost-e-recompra-de-acoes/',
'g3':'https://analisa.genialinvestimentos.com.br/acoes/PRIO3/Prio-PRIO3--Detalhes-da-Teleconferencia-do-resultado-3T26-200k-bpde-dividendos-e-producao/',
'gd':'https://analisa.genialinvestimentos.com.br/acoes/PRIO3/PRIO-PRIO3--Investor-Day-2026-200-mil-barris-por-dia-e-um-novo-ciclo-de-geracao-de-valor-via-dividendos',
'in':'https://investnews.com.br/negocios/prio-tele-4t25-prio3-wahoo/','i10':'https://investidor10.com.br/noticias/lucro-da-prio-prio3-explode-707-com-producao-recorde-e-brent-mais-caro-123695/',
'su':'https://www.suno.com.br/noticias/prio3-producao-novembro-2026/','mv':'https://www.mixvale.com.br/2026/12/21/xp-mantem-compra-da-prio3-e-reduz-preco-alvo-para-r-76/',
'im27':'https://www.infomoney.com.br/?p=3427088','av':'https://www.ativovirtual.com.br/avnews/artigos/prio3-custo-por-barril-cai-55-e-da-lastro-a-lucro-de-us-521-milhoes','mi':'https://melhorinvestimento.net/noticias/lucro-da-prio-prio3-3t26'} %}
{% set P = preco('PRIO3') %}{% set L = 'ltm:3T26' %}{% set vmb = vm()/1000 %}
{% set fcl = (v(L,'fco')-v(L,'capex'))/1000 %}

# PRIO em 2026: o ano em que a promessa virou barril

<p class="lide">A PRIO passou anos prometendo Wahoo e comprando Peregrino. Em 2026 os dois chegaram ao resultado: a produção dobrou, o custo por barril caiu mais da metade e a dívida deixou de assustar. A pergunta mudou. Antes era se a empresa conseguiria crescer; agora é o que fará com o caixa quando parar de crescer.</p>

{{ b.kpis([[pct(P/entrada-1,1),'PRIO3 no ano, de R$ ' ~ num(entrada) ~ ' para R$ ' ~ num(P) ~ '. Terceira melhor da carteira'],
['191,6 mil','barris por dia no 3T26, contra cerca de 88 mil um ano antes'],
['US$ 7,9','custo de extração por barril no 3T26. Era US$ 17,4 no 3T25'],
['1,1x','dívida líquida sobre EBITDA ajustado, contra 1,5x em junho']]) }}

### O ano em seis conclusões

1. **O crescimento foi físico.** Quatro poços de Wahoo e mais 40% de Peregrino explicam quase todo o salto. O preço do petróleo só ampliou o efeito.
2. **O custo caiu por escala.** Mais barris dividem os mesmos navios e equipes. É a vantagem mais durável do ano.
3. **O lucro de 2025 era enganoso, e o de 2026 também tem truques.** O 1T26 lucrou R$ {{ bi(v('trimestre:1T26','lucro_liquido')) }} bilhões com ajuda de R$ {{ bi(v('trimestre:1T26','ir_cs')) }} bilhão de imposto positivo. O EBIT conta melhor a história.
4. **A dívida se paga rápido, mas ainda há uma conta.** Faltam os 20% finais de Peregrino, com desembolso perto de US$ 500 milhões.
5. **O imposto de exportação virou custo fixo.** Foram US$ 114 milhões no 2T26 e cerca de US$ 101 milhões no 3T26.
6. **O próximo teste é a disciplina.** A administração fala em produção acima de 200 mil barris em 2027 e estável até meados de 2028. Sem novo projeto, o valor virá de dividendo e recompra, e o primeiro passo veio em 23 de dezembro: R$ 1,15 bilhão.

{{ b.leitura('A PRIO entregou o que dependia dela, e isso é raro no setor. O mercado reconheceu, mas devolveu parte da alta quando o petróleo recuou. Com o crescimento perto do platô, a ação deixa de ser uma aposta em execução e passa a ser uma aposta em preço do barril e distribuição de caixa. São riscos diferentes, e o segundo não está nas mãos da empresa.') }}

## 1. A empresa e o que ela faz de diferente

A PRIO compra campos marítimos maduros que as grandes já não querem, liga poços próximos à mesma estrutura e corta custo. O nome técnico é ***tieback***: em vez de uma plataforma nova, um poço novo é conectado por duto a um navio que já existe. O custo fixo não muda; o volume, sim.

São quatro polos: **Peregrino** (o maior), **cluster Valente** (Frade e Wahoo), **Albacora Leste** e **cluster Bravo** (Polvo e Tubarão Martelo). Toda a produção é de óleo, quase toda exportada. Por isso a empresa ganha com dólar e Brent altos e não tem o problema da Petrobras com preço de combustível.

{{ b.tabela('Produção por polo, em mil barris por dia', ['Polo','2T26','3T26','Novembro (prévia)'], [
['Peregrino','74,5','80,6','81,1'],['Cluster Valente (Frade e Wahoo)','61,1','73,4','67,4'],['Albacora Leste','22,1','24,3','23,4'],['Cluster Bravo','14,3','13,3','15,5'],['**Total**','**172,0**','**191,6**','**~187,4**']],
'Fontes: release do 2T26; Genial e Melhor Investimento (3T26); Suno, 04/12 (novembro, não auditado). Em novembro a soma dos polos dá 187,4 mil, mas a prévia informa 193,0 mil de total; a diferença não foi explicada na fonte.') }}

## 2. Linha do tempo de 2026

{{ b.linha_tempo([
['10/03','4T25: prejuízo de US$ 185 mi, com Peregrino parado em parte do trimestre','Fecha um 2025 fraco: EBITDA −17% e lucro −77% em dólar'],
['12/03','Entra em vigor o imposto de exportação de 12% sobre o petróleo','Leva parte do ganho da guerra'],
['Março e abril','Primeiro óleo de Wahoo; terceiro poço em abril','Projeto esperado havia anos, travado por licença'],
['Março a maio','Falhas em bomba, em linha de gás de Frade (três poços) e em Albacora Leste','Mostra a fragilidade de campos maduros'],
['Junho','Quarto poço de Wahoo, 40 mil barris por dia; quitação de título de US$ 168,7 mi','Projeto completo e dívida menor'],
['15/06','Acordo inicial entre Estados Unidos e Irã derruba o Brent','PRIO3 cai 6,9%'],
['27/07','Estados Unidos suspendem campanha aérea; Brent −8,7%','PRIO3 cai 5,3%'],
['04/08','2T26: 172 mil barris por dia, custo de US$ 8,9 e EBITDA de US$ 879 mi','Primeiro trimestre com Wahoo quase inteiro'],
['Outubro','Vence os blocos Magnetita e Hematita em leilão da ANP','Começa a buscar o próximo ciclo'],
['04/11','3T26: produção e custo recordes; lucro de US$ 521 mi','Confirma a tese; a ação cai com o petróleo no dia'],
['07/12','Encontro com investidores: acima de 200 mil barris em 2027','Sem política de dividendos formal'],
['23/12','Aprova R$ 1,15 bi em dividendos (R$ 1,4558 por ação), cancela 82,5 milhões de ações e abre nova recompra','Recebe quem tiver a ação em 30/12; pagamento em 21/01/2027'],
]) }}

## 3. A ação: subiu com o barril, sustentou com o volume

{{ b.acao([('2026-03-18',1),('2026-03-31',2),('2026-06-15',3),('2026-07-27',4),('2026-08-10',5),('2026-11-04',6),('2026-12-11',7)]) }}

{{ b.movimentos([['2026-03-18','Petróleo em alta com a guerra. Não localizei notícia própria'],['2026-03-31','Queda contra a alta do índice; sem causa própria localizada'],['2026-06-15','Acordo inicial entre Estados Unidos e Irã'],['2026-07-27','Suspensão da campanha aérea; Brent −8,7%'],['2026-08-10','Dias depois do 2T26. Não localizei gatilho único'],['2026-11-04','Petróleo recua; o balanço saiu depois do fechamento'],['2026-12-11','Não localizei causa']]) }}

A PRIO3 bateu a máxima de R$ 73,80 em 23 de outubro e foi das poucas que subiram naquele mês (+17,4%), quando a bolsa despencou. O motivo é o mesmo da defesa da Petrobras em 26/10, só que mais forte: receita em dólar, custo em parte em reais, nenhum controle estatal. No dia do tombo, variou {{ dia('PRIO3','2026-10-26') }}, contra {{ dia('IBOV','2026-10-26') }} do Ibovespa.

{{ b.setor() }}

## 4. Operação: dividir o custo por mais barris

<div class="dois" markdown="1">
<div class="fig" markdown="1">
Produção média, mil barris por dia

{{ colunas(['2025','4T25','2T26','3T26'], [('Produção', [106.4,128.0,172.0,191.6])], casas=0, w=250, h=150, destaque=[3]) }}
</div>
<div class="fig" markdown="1">
Custo de extração, US$ por barril

{{ colunas(['3T25','4T25','2T26','3T26'], [('Custo', [17.4,12.5,8.9,7.9])], casas=1, w=250, h=150, destaque=[3]) }}
</div>
</div>
<p class="nota">Fontes: releases do 4T25 e 2T26; Genial (3T26). A produção do 4T25 é a soma dos campos, cálculo próprio.</p>

Em Peregrino, a empresa trocou diesel por gás depois de reparar o gasoduto, o que baixou o custo de um campo de óleo pesado e caro. Foi também de lá que veio o susto de 2025: a ANP interditou o navio-plataforma entre 15 de agosto e 17 de outubro.

**O desconto importa.** O óleo da PRIO é pesado e vendido abaixo do Brent: US$ 7,45 por barril no 3T26, já com frete, e a administração espera algo próximo de dois dígitos no 4T26. Com 17,2 milhões de barris vendidos por trimestre, cada dólar a mais de desconto custa US$ 17 milhões. É a primeira linha a olhar no próximo balanço ({{ b.fonte('Genial, teleconferência do 3T26', u.g3) }}).

## 5. Resultado: olhe o EBIT, não o lucro

{{ b.trimestres(1) }}

{{ b.dre('A base está em reais; a empresa divulga em dólar.') }}

O lucro líquido de nove meses subiu {{ num((v('9M26','lucro_liquido')/v('9M25','lucro_liquido')-1)*100,0) }}%. O EBIT saiu de R$ {{ bi(v('9M25','ebit')) }} bilhão para R$ {{ bi(v('9M26','ebit')) }} bilhões, mais de cinco vezes. A diferença está no imposto. Em nove meses de 2025, a empresa registrou R$ {{ bi(v('9M25','ir_cs')) }} bilhões de **imposto positivo**, crédito fiscal que virou lucro sem entrar no caixa. Sem ele, o resultado de 2025 teria sido praticamente zero. **Comparar lucro com lucro esconde a melhora real de 2026.**

A margem EBITDA foi de {{ pct(v('9M25','ebitda')/v('9M25','receita_liquida'),1,False) }} para {{ pct(v('9M26','ebitda')/v('9M26','receita_liquida'),1,False) }}. Hoje, de cada R$ 100 de venda, cerca de R$ {{ num(v('trimestre:3T26','ebitda')/v('trimestre:3T26','receita_liquida')*100,0) }} sobram antes de juros, impostos e depreciação. É a maior margem do Setor Básico.

## 6. Balanço

{{ b.balanco() }}

{{ b.indices({'liq_corrente':'confortável','endiv_geral':'reflete campos comprados com dívida','comp_endiv':'curto prazo cresceu em 2026','dl_ebitda':'de 3,3x para 1,1x em nove meses','margem_ebitda':'recupera com escala','margem_liquida':'2024 inflado por crédito fiscal','roe':'2024 também inflado','roic':'sete vezes o de 2025','lpa':'ainda abaixo de 2024','ciclo_financeiro':'mais óleo a receber'}) }}

O imobilizado e o intangível somam {{ pct((v('saldo:2026-09-30','imobilizado')+v('saldo:2026-09-30','intangivel'))/v('saldo:2026-09-30','ativo_total'),0,False) }} do ativo. São campos comprados, e o valor deles depende de reservas e de preço. O ponto de atenção da KPMG no exercício de 2025 foi a **provisão para abandono**: o dinheiro que um dia será gasto para fechar poços e retirar equipamentos. Quem compra campo velho compra também essa obrigação, e uma estimativa baixa demais hoje vira prejuízo amanhã. Os relatórios saíram sem ressalva.

## 7. Caixa e dívida

{{ b.caixa('Não houve dividendo no período; as recompras somaram cerca de US$ 71 milhões no 3T26, conforme a teleconferência.') }}

{{ b.divida() }}

A dívida líquida em dólar caiu de US$ 4,04 bilhões para US$ 3,46 bilhões em um trimestre. O custo médio é de 6,4% ao ano, e o prazo médio, de 2,7 anos. Se a compra final de Peregrino fechar, a companhia espera terminar o ano com cerca de US$ 3,8 bilhões. A meta é chegar a cerca de uma vez o EBITDA no fim de 2027, supondo Brent de US$ 60, e distribuir o excesso.

**A distribuição começou.** Em 23 de dezembro, o conselho aprovou R$ 1,4558 por ação, {{ pct(1.4558/P,1,False) }} do preço daquele dia. A ação fica sem direito ao dividendo em 4 de janeiro, e o pagamento sai em 21 de janeiro de 2027. Também cancelou 82,5 milhões de ações que estavam em tesouraria e autorizou recomprar até 74,3 milhões ({{ b.fonte('Suno', u.dv) }}; {{ b.fonte('Visno Invest', u.dv2) }}). Cancelar ação que já estava em tesouraria não muda o lucro por ação, porque ela já não contava. O que muda é a garantia de que não volta ao mercado.

## 8. Preço: quanto caixa a ação entrega

{{ b.multiplos() }}

{{ b.tabela('Exercício: caixa livre sobre o valor de mercado', ['Medida','R$ bilhões','% do valor de mercado'], [
['Caixa operacional menos capex, 12 meses', num(fcl,1), pct(fcl/vmb,1,False)],
['3T26 multiplicado por quatro', num((v('trimestre:3T26','fco')-v('trimestre:3T26','capex'))*4/1000,1), pct((v('trimestre:3T26','fco')-v('trimestre:3T26','capex'))*4/1000/vmb,1,False)],
['3T26 anualizado com Brent US$ 20 menor', num((v('trimestre:3T26','fco')-v('trimestre:3T26','capex'))*4/1000 - 17.2*4*20*5.18*0.75/1000,1), pct(((v('trimestre:3T26','fco')-v('trimestre:3T26','capex'))*4/1000 - 17.2*4*20*5.18*0.75/1000)/vmb,1,False)]],
'Cálculo próprio. Valor de mercado de 23/12: R$ ' ~ num(vmb,1) ~ ' bilhões. O corte de Brent aplica US$ 20 a 17,2 milhões de barris por trimestre, câmbio de R$ 5,18, e supõe que 25% da perda seja compensada por menos imposto. Não desconta juros nem a compra final de Peregrino.') }}

Mesmo com o barril US$ 20 abaixo dos US$ 94 do 3T26, sobraria caixa expressivo em relação ao preço. É por isso que a XP projeta cerca de US$ 2,3 bilhões de distribuições em 2027. **Projeção de corretora não é anúncio da empresa**: o que foi aprovado até agora é R$ 1,15 bilhão, e no encontro de dezembro ainda não havia política formal ({{ b.fonte('Mix Vale, 21/12', u.mv) }}). Preços-alvo encontrados: XP, R$ 76 (cortado de R$ 78); Genial, R$ 73; Ativa, R$ 68.

## 9. Controvérsias e pontos de cuidado

- **Imposto de exportação.** A empresa recolhe e provisiona os 12%. Segundo a administração, nenhuma decisão judicial suspende a cobrança. Não há data de fim.
- **Licenças.** Novos poços em Albacora Leste dependem do Ibama. O histórico de Wahoo mostra que isso pode levar anos.
- **Interdição de Peregrino em 2025.** Já resolvida, mas prova que um único navio parado derruba o resultado da empresa inteira: Peregrino é 42% da produção.
- **Falhas de equipamento.** O ano teve quatro ocorrências relevantes. A eficiência de Albacora Leste ficou em cerca de 89% no 3T26.
- **Governança.** Não localizei processo sancionador ou escândalo em 2026 nas fontes lidas. A falta de uma regra de dividendos é a principal cobrança: o pagamento de janeiro é um evento, não uma política.

## 10. Diagnóstico e o que falta para fechar 2026

{{ b.regua({'cresc_receita':'Volume dobrou','margem_ebitda':'Custo por barril de US$ 7,9','roic':'Capital novo começou a render','dl_ebitda':'Caiu rápido, antes da última parcela','liq_corrente':'Caixa de R$ 6,4 bilhões','retorno':'Terceira melhor da carteira'}, 'Regular', 'Sem escândalo, mas sem política formal de dividendos') }}

{{ b.lados(['Produção de quase 200 mil barris por dia, com custo de US$ 7,9.','Dívida em queda rápida.','Receita em dólar e sem controle estatal.','Blocos novos para depois de 2028.'],
['Um produto só, um preço só: Brent.','Concentração em Peregrino.','Imposto de exportação e desconto maior no 4T26.','Produção estável até 2028, sem novo projeto aprovado.']) }}

### Três cenários para 2027

- **Brent entre US$ 70 e US$ 80, produção acima de 200 mil.** A empresa cumpre a meta de dívida e começa a distribuir com regularidade.
- **Brent abaixo de US$ 60.** O custo baixo mantém a operação lucrativa, mas a distribuição fica para depois.
- **Parada longa em Peregrino.** É o risco próprio da PRIO, independente do petróleo. 2025 é o exemplo.

### Ficha para completar com o 4T26

{{ b.ficha([['Produção (mil barris/dia)','128,0','191,6 (3T26)'],['Custo de extração (US$/barril)','12,5','7,9 (3T26)'],['Desconto ao Brent (US$/barril)','7,73','7,45 (3T26)'],['Dívida líquida (US$ bi)','n.d.','3,46']]) }}

**Perguntas para o fechamento:**

1. A compra dos 20% finais de Peregrino fechou em dezembro ou ficou para janeiro? Por quanto?
2. Depois do primeiro dividendo, a empresa adotou uma política formal?
3. O desconto ao Brent chegou a dois dígitos?
4. A provisão para abandono mudou com os novos ativos?
5. As reservas certificadas repuseram o que foi produzido?

{{ b.indicacao('A PRIO teve o melhor desempenho operacional da carteira e divide com a Petrobras o topo da régua entre as petroleiras. O acompanhamento deve olhar desconto ao Brent, eficiência de Peregrino e a política de dividendos. A leitura pioraria com uma parada longa ou com aquisição cara antes de a dívida chegar à meta; melhoraria com distribuição recorrente anunciada em regra, e não em evento.') }}

## 11. Fontes, critérios e divergências

{{ b.fontes('KPMG, sem ressalva; provisão para abandono como principal assunto de auditoria', [
['Resultados e operação',[['Genial, 2T26',u.g2],['Genial, teleconferência do 3T26',u.g3],['Melhor Investimento',u.mi],['Ativo Virtual',u.av],['InvestNews, 4T25',u['in']],['Suno, produção de novembro',u.su]]],
['Encontro com investidores, dividendos e preços-alvo',[['Suno, 23/12',u.dv],['Visno Invest, 23/12',u.dv2],['SpaceMoney, 23/12',u.dv3],['Genial',u.gd],['Mix Vale',u.mv],['Investidor10',u.i10]]],
['Crédito e petróleo',[['S&P, 02/12',u.sp],['InfoMoney, 27/07',u.im27]]]],
['**Lucro do 3T26:** US$ 521 milhões ou US$ 516,6 milhões, conforme a fonte. Em reais, pela CVM, R$ ' ~ bi(v('trimestre:3T26','lucro_liquido')) ~ ' bilhões.',
'**EBITDA ajustado do 3T26:** US$ 1,07 bilhão ou US$ 1,09 bilhão.',
'**Dividendo de dezembro.** Confirmado em 25/12 por três veículos que reproduzem o fato relevante de 23/12, com os mesmos valores e datas. A primeira edição o tratava como não confirmado.',
'**Parcela final de Peregrino:** cerca de US$ 500 milhões na teleconferência; US$ 1,1 bilhão em relatório anterior da Genial. O ITR do 2T26 explica: US$ 1.117 milhões é o preço-base de janeiro de 2024, do qual se desconta o caixa gerado desde então. A S&P também trabalha com cerca de US$ 500 milhões.',
'**Release do 3T26:** não localizado; os números do trimestre vêm da Genial e da imprensa.',
'**Custo de extração do 3T25:** US$ 17,4 no release do 4T25; US$ 17,6 pela variação informada no 3T26.'],
['PRIO: ' ~ b.fonte('release do 4T25', u.r4) ~ ' e ' ~ b.fonte('release do 2T26', u.r2) ~ '.']) }}
