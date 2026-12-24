---
empresa: Vale
titulo: Relatório Anual 2026
subsetor: Mineração
data: 24 de dezembro de 2026. Dados até o 3T26; preços até 23/12/2026
precos_ate: 2026-12-23
---
{% set u = {'saf':'https://oespecialista.safra.com.br/analise/vale-resultados-geracao-caixa-3t26/','gui':'https://guiadoinvestidor.com.br/mercado/vale3-despenca-no-lucro-ve-margens-encolherem-e-recebe-recomendacao-neutra-veja-o-que-preocupa-analistas/','t1':'https://t1e1.com.br/vale3-em-queda-o-que-aconteceu-e-o-que-esperar/','op':'https://opetroleo.com.br/vale-vale3-esta-barata-acoes-caem-e-mineradora-revela-o-que-pode-acontecer-com-os-dividendos/','op2':'https://opetroleo.com.br/vale-vale3-despenca-551-e-acende-alerta-sobre-dividendos-e-recuperacao-em-2027/','bl':'https://www.bloomberglinea.com.br/negocios/vale-tem-lucro-de-us-19-bi-em-2025-com-baixa-contabil-de-us-35-bi-no-canada/','im4':'https://www.infomoney.com.br/mercados/vale-vale3-resultados-quarto-trimestre-2025/','im3':'https://www.infomoney.com.br/mercados/vale-vale3-balanco-3t26/','inv':'https://investnews.com.br/negocios/vale-interrompe-operacoes-em-duas-unidades-de-minas-gerais-apos-vazamentos-e-suspensao-de-alvaras/','mpf':'https://www.mpf.mp.br/comunicacao/noticias/2026/mpf-pede-bloqueio-de-r-1-bilhao-da-vale-e-interrupcao-de-atividades-apos-vazamento-em-mina/56da8cf73f3ae1229f7c4db07c9132e0397307-65e892.pdf','br':'https://brapi.dev/news/vale-preve-desembolsos-com-barragens-de-us-2-9-bi-em-2026-1fd33290','ac':'https://acionista.com.br/vale-vale3-apresenta-estrategia-com-foco-em-cobre-e-minerio-de-ferro/','nf':'https://neofeed.com.br/negocios/na-vale-o-cobre-comeca-a-ganhar-protagonismo/','si':'https://statusinvest.com.br/noticias/dois-motores-de-crescimento-vale-cobre/','rel':'https://filemanager-cdn.mziq.com/published/53207d1c-63b4-48f1-96b7-19869fae19fe/d490a890-ba8d-416e-b946-f9d8aa133cb1','gen':'https://analisa.genialinvestimentos.com.br/acoes/VALE3/Vale-VALE3--Resultado-do-3T26-EBITDA-em-Linha-Lucro-Frustra-Caixa-Forte/'} %}
{% set P = preco('VALE3') %}{% set L = 'ltm:3T26' %}{% set vmb = vm()/1000 %}

# Vale em 2026: o cobre cresceu, o minério apertou

<p class="lide">A Vale vendeu o mesmo volume de minério de ferro, por um preço menor e com um custo maior. Cobre e níquel fizeram o contrário e dobraram de peso no resultado. A empresa segue lucrativa e com dívida controlada, mas a ação caiu 24% porque o minério ainda paga a maior parte da conta.</p>

{{ b.kpis([[pct(P/entrada-1,1),'VALE3 no ano, de R$ ' ~ num(entrada) ~ ' para R$ ' ~ num(P)],
['US$ 85,1','por tonelada de minério fino no 3T26, 10% menos que um ano antes'],
['+21%','no custo total por tonelada (all-in), para US$ 60,4'],
['US$ 1,1 bi','de EBITDA em metais básicos no 3T26, contra US$ 0,7 bi']]) }}

### O ano em seis conclusões

1. **O aperto veio dos dois lados.** O preço do minério caiu US$ 9,3 por tonelada em um ano, e o custo caixa subiu US$ 2,4.
2. **O cobre virou o segundo motor.** Vendido a US$ 15.314 por tonelada, 56% acima do 3T25, já responde por cerca de US$ 1 bilhão de EBITDA por trimestre.
3. **O prejuízo de 2025 foi contábil.** A baixa de níquel no Canadá e de créditos fiscais derrubou o 4T25 e distorce todos os índices de 12 meses.
4. **O caixa continua forte.** Foram R$ {{ bi(v('9M26','fco')) }} bilhões gerados pela operação em nove meses, e R$ {{ bi(v('9M26','dividendos_pagos')) }} bilhões pagos aos acionistas.
5. **Janeiro trouxe de volta a memória de Brumadinho.** Duas estruturas transbordaram em Minas no dia em que o desastre fez sete anos.
6. **2027 não promete mais minério.** A meta de produção é menor que a de 2026: 325 a 340 milhões de toneladas.

{{ b.leitura('A Vale não teve um ano ruim de gestão. Teve um ano ruim de preço e de custo, com um bom ano em cobre no meio. O erro mais comum é olhar o preço sobre lucro de mais de cem vezes e achar que a ação está cara: esse número está contaminado pela baixa contábil do fim de 2025. O risco verdadeiro é outro. Se o minério ficar perto de US$ 85 e o custo total perto de US$ 60, a folga que paga dividendo, reparação e o crescimento em cobre fica bem mais estreita.') }}

## 1. A empresa: o que ela vende e o que move o lucro

A Vale tem dois negócios. O primeiro é **minério de ferro**, extraído em Minas Gerais e no Pará e vendido sobretudo para siderúrgicas da China. O segundo é a **Vale Base Metals**, de cobre e níquel, com minas no Brasil, no Canadá e na Indonésia.

{{ b.tabela('EBITDA por negócio, em US$ bilhões', ['Negócio','3T25','3T26','Variação'], [['Minério de ferro',num(2.633/(1-0.337),2),'2,63','−34%'],['Metais básicos','0,69','1,11','+61%'],['Total proforma, com outros','4,40','3,51','−20%']], 'Fontes: release do 3T26; Safra; Guia do Investidor. O minério do 3T25 é cálculo próprio a partir da variação informada. A diferença para o total são despesas corporativas e outros.') }}

**Quatro variáveis explicam quase tudo:** o preço do minério, definido na prática pela demanda chinesa; o dólar, que aumenta a receita em reais; o frete, porque o Brasil fica mais longe da China que a Austrália; e o custo caixa, chamado de **C1**, que é o gasto da mina ao porto, sem frete nem royalties.

## 2. Linha do tempo de 2026

{{ b.linha_tempo([
['25/01','Transbordamento na Cava Área 18, mina de Fábrica, com cerca de 260 mil m³, e outro evento na mina de Viga','Mesma data do rompimento de Brumadinho, em 2019'],
['26/01','Congonhas suspende alvarás, e as duas unidades param','Cerca de 8 milhões de toneladas por ano, 2,4% da meta'],
['30/01','MPF pede bloqueio de R$ 1 bi da Vale e revisão técnica','Disputa judicial e pressão sobre licenças'],
['11/02','Ação fecha a R$ 90,09, máxima do ano','O minério e o cobre ainda ajudavam'],
['12/02','4T25: prejuízo de US$ 3,8 bi, com baixa de US$ 3,5 bi em níquel no Canadá','Perda contábil, sem saída de caixa'],
['26/10','Ação sobe 4,0% no dia em que a bolsa cai 13,9%','Receita em dólar funciona como proteção'],
['29/10','3T26: lucro de US$ 1,26 bi, queda de 53%, e caixa livre recorrente de US$ 1,37 bi','Custo e preço pioram; caixa resiste'],
['30/10','Diretor financeiro diz que dividendo extraordinário em 2026 é improvável','Retira uma expectativa do mercado'],
['18/11','BTG corta o alvo de R$ 90 para R$ 75','Projeta retorno menor ao acionista em 2027'],
['24/11','VALE3 cai 5,5%','China fraca, oferta de Simandou e custos'],
['01/12','Vale Day: metas para 2027 e plano de 1 milhão de toneladas de cobre em 2040','O crescimento muda de metal'],
]) }}

## 3. A ação: quase 40% abaixo da máxima

{{ b.acao([('2026-02-03',1),('2026-04-29',2),('2026-07-08',3),('2026-10-26',4),('2026-10-30',5),('2026-11-24',6),('2026-12-14',7)]) }}

{{ b.movimentos([['2026-02-03','Não localizei causa'],['2026-04-29','Não localizei causa em fonte aberta'],['2026-07-08','Não localizei causa'],['2026-10-26','Segundo turno: dólar dispara, e exportadora se beneficia'],['2026-10-30','Pregão seguinte ao 3T26: caixa agradou'],['2026-11-24','Demanda chinesa fraca, novo minério da Guiné e corte de alvos'],['2026-12-14','Não localizei causa']]) }}

Da máxima de R$ 90,09, em 11 de fevereiro, à mínima de R$ 54,59, em 16 de dezembro, a queda foi de {{ num((1-54.59/90.09)*100,0) }}%. O caminho foi gradual, o que combina mais com revisão de expectativas do que com um choque único.

O dia 26 de outubro ensina algo útil para a carteira. A bolsa caiu 13,9%, e a Vale subiu. Quem vende em dólar ganha quando o real perde valor. **Exportadora não diversifica o risco da empresa, mas diversifica o risco Brasil.**

{{ b.setor() }}

## 4. Operação: de onde veio o aperto

{{ b.tabela('Indicadores operacionais', ['','3T25','2T26','3T26','Em um ano'], [
['Vendas de minério (milhões de t)','86,0','79,7','86,3','+0,3%'],
['Preço realizado dos finos (US$/t)','94,4','95,0','85,1','−10%'],
['Custo caixa C1, sem terceiros (US$/t)','20,7','24,1','23,1','+12%'],
['Custo total all-in, finos e pelotas (US$/t)',num(60.4/1.206,1),'n.d.','60,4','+21%'],
['EBITDA proforma (US$ bi)','4,40','4,07','3,51','−20%'],
['Margem EBITDA proforma','42%','39%','33%','−9 p.p.']],
'Fontes: release do 3T26 e boletim executivo do 3T26. All-in do 3T25: cálculo próprio a partir da variação de 20,6% informada pelo Safra.') }}

{% set aperto = (94.4-85.1)+(23.1-20.7) %}
{% set efeito = aperto*86.3/1000 %}
{% set quedamin = 2.633/(1-0.337)-2.633 %}
{{ b.tabela('Exercício: quanto do tombo do minério vem de preço e custo caixa', ['Passo','Conta','Resultado'], [
['Preço menor','94,4 − 85,1','US$ 9,3 por tonelada'],
['C1 maior','23,1 − 20,7','US$ 2,4 por tonelada'],
['Aperto por tonelada','9,3 + 2,4','US$ '~num(aperto,1)],
['Vezes o volume','86,3 milhões de toneladas','US$ '~num(efeito,2)~' bilhão'],
['Queda real do EBITDA de minério','US$ '~num(2.633/(1-0.337),2)~' bi para US$ 2,63 bi','US$ '~num(quedamin,2)~' bilhão'],
['Parte explicada','','cerca de '~num(efeito/quedamin*100,0)~'%']],
'Cálculo próprio e aproximado: aplica o preço dos finos a todo o volume vendido, inclusive pelotas.') }}

O que sobra vem principalmente de frete, combustível e real mais forte, citados pelos analistas. **É aqui que a Vale perde para as concorrentes australianas:** cada aumento de frete pesa mais numa viagem mais longa. Para reduzir esse risco, a empresa protegeu cerca de 67% do combustível de navio de 2027, a perto de US$ 78 por barril.

**O cobre salvou o trimestre.** O volume caiu 4%, mas o preço subiu 56%. Como o cobre sai junto com ouro e outros metais, a venda desses subprodutos cobre todo o gasto, e o custo all-in ficou negativo em US$ 175 por tonelada. É ótimo, mas depende de dois preços altos ao mesmo tempo.

### Metas

{{ b.tabela('O que a empresa promete', ['','2026','2027','Longo prazo'], [
['Minério de ferro (milhões de t)','335 a 345, no piso','325 a 340','340 a 360 em 2030'],
['Cobre (mil t)','360 a 380, metade de cima','385 a 405','cerca de 800 em 2036; 1.000 em 2040'],
['Níquel (mil t)','185 a 200, metade de cima','185 a 205','210 a 250 em 2030'],
['C1 do minério (US$/t)','n.d.','22,0 a 23,5','cerca de 20 em 2030'],
['Custo all-in do minério (US$/t)','n.d.','58 a 64','n.d.'],
['Capex (US$ bi)','cerca de 5,4','5,3 a 5,7','cerca de 6 em 2028']],
'Fontes: Acionista e NeoFeed, Vale Day de 01/12/2026; release do 3T26.') }}

A própria meta de custo all-in para 2027 não promete alívio: o meio da faixa, US$ 61, é igual ao custo atual.

## 5. Resultado

{{ b.trimestres(0) }}

{{ b.dre('A base está em reais; a empresa divulga em dólar.') }}

{% set mlt = v('9M26','lucro_controladores') %}
**Preste atenção à linha do custo.** O lucro bruto de nove meses caiu {{ num((1-v('9M26','lucro_bruto')/v('9M25','lucro_bruto'))*100,0) }}%, e o EBIT, {{ num((1-v('9M26','ebit')/v('9M25','ebit'))*100,0) }}%. O volume não faltou. O que faltou foi margem: a receita em reais subiu {{ num((v('9M26','receita_liquida')/v('9M25','receita_liquida')-1)*100,1) }}%, e o custo dos produtos, {{ num((v('9M26','custos')/v('9M25','custos')-1)*100,1) }}%.

**O imposto também pesou.** Em nove meses de 2025, a alíquota efetiva foi de {{ num(-v('9M25','ir_cs')/v('9M25','lair')*100,0) }}%. Em 2026, foi de {{ num(-v('9M26','ir_cs')/v('9M26','lair')*100,0) }}%, ainda abaixo da nominal de 34%. Parte da queda do lucro é, portanto, a volta de um imposto que em 2025 quase não apareceu.

**O 4T25 em linguagem simples.** A Vale havia registrado as minas de níquel do Canadá por um valor que supunha níquel mais caro. Quando reduziu essa expectativa, precisou diminuir o ativo em US$ 3,5 bilhões. Também baixou US$ 2,8 bilhões de créditos fiscais que não esperava mais usar e aumentou em US$ 449 milhões a provisão ligada à Samarco. Resultado: prejuízo contábil de US$ 3,8 bilhões num trimestre com EBITDA de US$ 4,8 bilhões. O dinheiro não saiu agora. **Saiu lá atrás, quando os ativos foram comprados.**

## 6. Balanço

{{ b.balanco('O patrimônio caiu no 4T25 com a baixa de ativos e os dividendos declarados.') }}

{{ b.indices({'liq_corrente':'ativo de curto prazo pouco acima do passivo','endiv_geral':'mais da metade é capital de terceiros','dl_ebitda':'subiu porque o EBITDA do 4T25 foi negativo','margem_ebitda':'contaminada pela baixa do 4T25','margem_liquida':'idem','roe':'sem leitura útil neste ano','roic':'era próximo de 19% em 2024','ciclo_financeiro':'fornecedores financiam mais','lpa':'deprimido pelo 4T25','vpa':'caiu com a baixa contábil'}) }}

**Os índices de 12 meses enganam aqui.** Eles somam o 4T25, com a perda extraordinária, aos nove meses de 2026. Quando o 4T26 entrar e o 4T25 sair, dívida sobre EBITDA, ROE e margem vão melhorar bastante **mesmo que nada mude na operação**. Não confunda isso com recuperação.

A conta de fornecedores subiu de R$ {{ bi(v('saldo:2025-12-31','fornecedores')) }} bilhões para R$ {{ bi(v('saldo:2026-09-30','fornecedores')) }} bilhões em nove meses. Isso ajudou o caixa operacional. Se voltar ao normal, tira caixa do 4T26.

**Auditor.** A PwC revisou o 3T26 sem ressalva.

## 7. Caixa e dívida

{{ b.caixa('Dividendos e JCP incluem o pagamento feito no 1T26, relativo a 2025.') }}

O caixa operacional cobriu o investimento e deixou R$ {{ bi(v('9M26','fco')-v('9M26','capex')) }} bilhões. A empresa distribuiu R$ {{ bi(v('9M26','dividendos_pagos')) }} bilhões, mais do que isso. A diferença veio do caixa, que caiu de R$ {{ bi(v('saldo:2025-12-31','caixa_aplicacoes')) }} bilhões para R$ {{ bi(v('saldo:2026-09-30','caixa_aplicacoes')) }} bilhões. **Dá para fazer uma vez, não todo ano.** É a melhor explicação para a administração chamar de improvável um dividendo extraordinário.

{{ b.divida('A dívida líquida expandida da empresa, de US$ 16,4 bilhões, soma os compromissos com Brumadinho e Samarco.',0) }}

{{ b.tabela('Duas medidas de dívida em setembro de 2026', ['Medida','US$ bilhões','O que inclui'], [['Dívida líquida','13,1','Empréstimos e arrendamentos menos caixa, critério da empresa'],['Dívida líquida expandida','16,4','A anterior mais as obrigações de reparação'],['Faixa-alvo da expandida','10 a 20','Válida até o fim de 2027']], 'Fontes: release do 3T26; NeoFeed. A empresa informa alavancagem de 0,8x o EBITDA de 12 meses.') }}

A reparação ainda é um custo relevante: cerca de US$ 2,9 bilhões em 2026 e US$ 2,2 bilhões em 2027. Só essa redução libera US$ 700 milhões no próximo ano.

## 8. Preço

{{ b.multiplos('O P/L de 12 meses não tem leitura, porque o lucro inclui a baixa do 4T25.') }}

{% set anual = v('9M26','lucro_controladores')*4/3 %}
{{ b.tabela('Exercício: P/L sem a distorção do 4T25', ['Conta','Valor'], [
['Lucro atribuído dos nove meses de 2026','R$ '~bi(v('9M26','lucro_controladores'))~' bilhões'],
['Levado a 12 meses, no mesmo ritmo','R$ '~bi(anual)~' bilhões'],
['No ritmo do 3T26, o pior do ano','R$ '~bi(v('trimestre:3T26','lucro_controladores')*4)~' bilhões'],
['Valor de mercado em 23/12/2026','R$ '~num(vmb,1)~' bilhões'],
['P/L no ritmo dos nove meses',num(vm()/anual,1)~'x'],
['P/L no ritmo do 3T26',num(vm()/(v('trimestre:3T26','lucro_controladores')*4),1)~'x']],
'Cálculo próprio. É uma conta de ritmo, não uma projeção: o lucro da Vale depende do minério e do câmbio.') }}

{{ b.tabela('Preços-alvo encontrados', ['Casa','Data','Alvo','Visão da casa'], [['Eleven','29/10','R$ 94,40','Neutra'],['Safra','até 24/11','R$ 83','Compra'],['Itaú BBA','até 24/11','R$ 77','Neutra'],['BTG Pactual','18/11','R$ 75, antes R$ 90','Compra']], 'Fontes: Guia do Investidor; T1E1. São opiniões das casas, não deste relatório. Os prazos dos alvos variam.') }}

## 9. Controvérsias

- **Transbordamentos de 25 de janeiro.** A Agência Nacional de Mineração interditou a Cava Área 18, e o órgão ambiental mineiro autuou a empresa. O MPF alega que uma estrutura foi construída fora do que a licença previa e que a Vale avisou as autoridades cerca de 10 horas depois, quando o limite é de duas ({{ b.fonte('petição do MPF, 30/01', u.mpf) }}). A Vale diz que os eventos não envolveram barragens de rejeito e que não alteravam a meta do ano ({{ b.fonte('InvestNews', u.inv) }}). Segundo a {{ b.fonte('Bloomberg Línea', u.bl) }}, três de quatro pedidos de bloqueio haviam sido rejeitados até fevereiro. **Não localizei a decisão final.** A mina de Fábrica voltou a operar.
- **Mariana e Brumadinho.** Os desembolsos previstos são de US$ 1,2 bilhão para Samarco e US$ 900 milhões para Brumadinho em 2026, com queda até 2030 ({{ b.fonte('Brapi', u.br) }}). A ação coletiva na Inglaterra gerou a provisão adicional do 4T25.
- **Barragens a montante.** Das 30 estruturas do programa, 19 haviam sido eliminadas até setembro, e nenhuma estava no nível máximo de emergência ({{ b.fonte('Status Invest', u.si) }}). O risco diminui, mas não acabou.
- **Conselho.** Um dos sites lidos cita renúncia no conselho de administração, sem detalhes. Não confirmei.

## 10. Diagnóstico e o que falta para fechar 2026

{{ b.regua({'cresc_receita':'Volume estável; preço menor','margem_ebitda':'Inclui a baixa do 4T25','roic':'Idem; sem ela seria bem maior','dl_ebitda':'Denominador deprimido','liq_corrente':'Caixa usado em dividendos','retorno':'Minério e custo pesaram'}, 'Regular', 'Reparação avança, mas houve novo incidente em janeiro') }}

{{ b.lados(['Cobre com EBITDA em alta e metas de crescimento.','Caixa operacional de R$ '~bi(v('9M26','fco'))~' bilhões em nove meses.','Receita em dólar protege contra choques no Brasil.','Gasto com reparação começa a cair em 2027.'],
['Custo total por tonelada subiu 21% em um ano.','Dependência da China e nova oferta da Guiné.','Dividendo de 2026 pago em parte com o caixa.','Incidentes ambientais podem parar minas e travar licenças.']) }}

### Três cenários para 2027

- **Minério perto de US$ 100 e custo no piso da meta.** A folga volta, e o excesso de caixa pode virar dividendo ou recompra.
- **Minério perto de US$ 85 e custo de US$ 60.** É o retrato do 3T26. Paga o investimento e o dividendo mínimo, com pouco excesso.
- **Minério abaixo de US$ 80 com Simandou em plena rampa.** O cobre segura o resultado, mas não substitui o minério.

### Ficha para completar com o 4T26

{{ b.ficha([['Preço dos finos (US$/t)','95,4','85,1 (3T26)'],['C1 sem terceiros (US$/t)','21,3','23,6'],['Dívida líquida expandida (US$ bi)','15,6','16,4']], 'Preço, C1 e dívida: releases, Bloomberg Línea, Guia do Investidor e Acionista. O C1 de 21,3 é de 2025 inteiro.') }}

**Perguntas para o fechamento:**

1. A produção de 2026 ficou no piso de 335 milhões de toneladas, como a empresa indicou?
2. Houve novo teste de valor nos ativos de níquel, com nova baixa?
3. O C1 do ano terminou acima da meta?
4. A conta de fornecedores voltou ao normal e consumiu caixa?
5. Qual foi o dividendo declarado e quanto veio do lucro recorrente?

{{ b.indicacao('A Vale combina balanço administrável com um ciclo adverso no minério. O acompanhamento deve se concentrar no custo all-in, no preço realizado e no ritmo do cobre. A leitura melhoraria com custo caindo para o piso da meta de 2027; pioraria com minério abaixo de US$ 85 por vários trimestres ou com novo incidente operacional em Minas Gerais.') }}

## 11. Fontes, critérios e divergências

{{ b.fontes('PwC, sem ressalva', [
['Resultados',[['Release do 3T26',u.rel],['InfoMoney, 3T26',u.im3],['Genial',u.gen],['Safra',u.saf],['Guia do Investidor',u.gui],['InfoMoney, 4T25',u.im4],['Bloomberg Línea, 4T25',u.bl]]],
['Ação e alvos',[['T1E1, 24/11',u.t1],['O Petróleo, 03/11',u.op],['O Petróleo, 24/11',u.op2]]],
['Estratégia',[['Acionista, 08/12',u.ac],['NeoFeed, 01/12',u.nf],['Status Invest',u.si]]],
['Meio ambiente',[['MPF, petição de 30/01',u.mpf],['InvestNews',u.inv],['Brapi, reparações',u.br]]]],
['**Lucro de 2025:** US$ 1,9 bilhão no consolidado e US$ 2,3 bilhões atribuído aos acionistas.',
'**Lucro do 3T26:** queda de 53% sobre o reportado e de 54% sobre o proforma.',
'**Economia de custos até 2027:** US$ 1 bilhão (NeoFeed) ou US$ 3,3 bilhões anualizados (Status Invest). Não resolvi.',
'**Vendas de cobre do 3T26:** 86 mil toneladas, com queda de 4% (release) ou 12% (Safra). Usei a do release.',
'**1T26 e 2T26:** não localizei fonte aberta com o detalhamento operacional do 1T26.']) }}
