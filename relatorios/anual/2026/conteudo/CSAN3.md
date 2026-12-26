---
empresa: Cosan
titulo: Relatório Anual 2026
subsetor: Holding
data: 25 de dezembro de 2026. Dados até o 3T26; preços até 23/12/2026
precos_ate: 2026-12-23
---
{% set u = {'rel':'https://filemanager-cdn.mziq.com/published/6aa68515-2422-4cc4-bafa-8870ccdfedb0/05ad783c-0ca9-4263-ac70-42576f7bcc04','nf':'https://neofeed.com.br/negocios/o-saldao-da-cosan-chega-a-rumo-e-ainda-nao-acabou/','nfe':'https://neofeed.com.br/negocios/na-cosan-duvidas-sobre-raizen-e-desinvestimentos-colocam-balanco-em-segundo-plano/en/','su':'https://www.suno.com.br/noticias/csan3-cosan-vende-10-da-rumo-cofco/','sd':'https://www.seudinheiro.com/2026/empresas/ometto-esta-desmontando-o-proprio-imperio-o-plano-da-cosan-csan3-para-finalmente-destravar-valor-para-a-acao-miql/','ci':'https://seudinheiro.com/2026/empresas/citi-eleva-cosan-csan3-para-compra-mas-deixou-um-pe-atras-o-que-ainda-pode-dar-trabalho-a-holding-de-rubens-ometto-miql','bp':'https://bpmoney.com.br/negocios/empresas-na-bolsa/cosan-csan3-lucra-190-milhoes-3t26-reduz-divida-troca-ceo-2027/','sm':'https://www.spacemoney.com.br/investimentos/cosan-resultado-troca-ceo-analistas','ac':'https://acionista.com.br/resultado-cosan-3t26-lucro-divida/','ac2':'https://acionista.com.br/csan3-perde-quase-metade-do-valor-e-agora/','op':'https://opetroleo.com.br/cosan-csan3-volta-a-lucrar-mas-divida-de-r-95-bilhoes-coloca-recuperacao-a-prova/','xp':'https://conteudos.xpi.com.br/acoes/relatorios/cosan-csan3-resultados-do-4t25-aumento-de-capital-queda-da-divida-liquida/','cnn':'https://www.cnnbrasil.com.br/economia/money/mercado/acoes-recuam-mais-de-50-em-dia-de-circuit-breaker-veja-maiores-perdas/','icl':'https://iclnoticias.com.br/economia/ministerio-publico-cita-farma-conde/','bpi':'https://bpmoney.com.br/mercado/cosan-csan3-rumo-rail3-e-comgas-dizem-nao-ter-sido-notificadas-sobre-investigacao-do-mp-sp/','acg':'https://acionista.com.br/comgas-cgas5-se-pronuncia-sobre-apuracao-do-icms/'} %}
{% set P = preco('CSAN3') %}{% set L = 'ltm:3T26' %}{% set vmb = vm()/1000 %}

# Cosan em 2026: vendendo o império para pagar o império

<p class="lide">A Cosan passou o ano desmontando o que levou duas décadas para montar. Vendeu fatias de gás, de ferrovia, de terras e um porto, e a dívida da holding caiu quase à metade. Mesmo assim perdeu 47% do valor num único dia de outubro. Com alavancagem alta, o juro manda mais no preço do que os trilhos e os gasodutos.</p>

{{ b.kpis([[pct(P/entrada-1,1),'CSAN3 no ano, de R$ ' ~ num(entrada) ~ ' para R$ ' ~ num(P)],
['−46,7%','em 26/10, a maior queda do setor no pregão seguinte ao segundo turno'],
['R$ 9,5 bi','dívida líquida da holding em setembro, contra R$ 18,2 bi um ano antes'],
['0,3x','cobertura de juros: em 12 meses, os dividendos recebidos pagaram só 30% dos juros da holding']]) }}

### O ano em seis conclusões

1. **O plano é vender e pagar.** Em 2026 saíram parte da Compass, terras da Radar, o Porto São Luís e 10% da Rumo.
2. **Funcionou na dívida, ainda não no caixa.** A holding recebe das controladas menos do que paga de juros.
3. **O lucro de R$ 190 milhões do 3T26 tem uma ajuda contábil.** A participação na Raízen já vale zero no balanço, e os prejuízos dela deixaram de aparecer.
4. **A ação virou uma aposta em juros.** Subiu 23,8% no dia em que o mercado esperou juro menor e caiu 46,7% no dia em que esperou maior.
5. **O comando troca de mãos.** Marcelo Martins sai em 4 de janeiro de 2027, depois de cerca de 20 anos no grupo, sem sucessor definitivo.
6. **Uma investigação de ICMS entrou na nota do auditor.** É suspeita sobre Rumo e Comgás, sem acusação formal nas fontes lidas.

{{ b.leitura('Os ativos da Cosan são bons: Rumo e Compass geram caixa e têm concessões longas. O problema está entre os ativos e o acionista, e se chama dívida da holding. A venda para a COFCO é o passo mais importante do ano porque mexe justamente aí. Mas cada ativo vendido também é um dividendo a menos. A conta só fecha se a dívida cair mais rápido do que a renda.') }}

## 1. A empresa: como funciona uma holding endividada

A Cosan não vende nada diretamente. Tem participações em **Rumo** (ferrovias), **Compass** (gás, dona da Comgás), **Moove** (lubrificantes), **Radar** (terras) e **Raízen** (açúcar, etanol e postos Shell, em sociedade com a Shell). A receita da holding são os dividendos que essas empresas pagam. A despesa são os juros da dívida que fez para comprá-las.

{{ b.tabela('Controladas no 3T26', ['Empresa','EBITDA (R$ mi)','Variação em um ano','Lucro (R$ mi)'], [['Rumo','2.217','−4%','439'],['Compass','1.637','+22%','591'],['Moove','435','+21%','n.d.'],['Radar','117','+11%','n.d.'],['Raízen','fora do resultado','valor contábil zero','n.d.']], 'Fontes: BPMoney, 14/11; SpaceMoney; Acionista. EBITDA ajustado na Rumo.') }}

**Alavancagem dupla.** Rumo e Compass têm as próprias dívidas. A holding tem outra por cima. Quando o juro sobe, os lucros das controladas caem, os dividendos caem e a despesa da holding sobe, tudo ao mesmo tempo. É por isso que CSAN3 se mexe muito mais que RAIL3.

## 2. Linha do tempo de 2026

{{ b.linha_tempo([
['Nov/2025','Aumento de capital de R$ 10,5 bi, com BTG Pactual, Perfin e a holding da família Ometto','Diluiu, mas evitou o pior'],
['09/03','4T25: prejuízo de R$ 5,8 bi no trimestre. A Cosan decide não aportar na Raízen','Aceita perder participação para não perder caixa'],
['Maio','Oferta de ações da Compass rende cerca de R$ 2,3 bi à Cosan','Controle mantido; dívida amortizada'],
['14/08','2T26: prejuízo de R$ 320 mi. Sai da bolsa de Nova York, troca o diretor financeiro, encerra a Radar II e vende o Porto São Luís por R$ 300 mi','Simplificação da estrutura'],
['03/09','Operação do Ministério Público paulista cita Rumo e Comgás em caso de ICMS','As empresas dizem não ter sido notificadas'],
['05/10','CSAN3 sobe 23,8% após o primeiro turno','Aposta em juro menor'],
['26/10','CSAN3 cai 46,7% após o segundo turno','Juros longos sobem cerca de 2,5 pontos'],
['13/11','3T26: lucro de R$ 190 mi e anúncio da saída do diretor-presidente','Guilherme Penin assume como interino'],
['Novembro','Radar vende terras por R$ 808 mi','Mais caixa para dívida'],
['09/12','Vende 10% da Rumo à chinesa COFCO por R$ 3,42 bi','Maior venda do ano; metade depende do Cade'],
['18/12','Raízen informa a conclusão de sua recuperação extrajudicial','Credores viram sócios; a Cosan é diluída'],
]) }}

## 3. A ação: um termômetro de juros

{{ b.acao([('2026-06-03',1),('2026-08-19',2),('2026-10-05',3),('2026-10-26',4),('2026-11-11',5),('2026-11-26',6),('2026-12-10',7)]) }}

{{ b.movimentos([['2026-06-03','Não localizei causa'],['2026-08-19','Dias depois do plano de simplificação de 14/08'],['2026-10-05','Primeiro turno: aposta em juro menor'],['2026-10-26','Segundo turno: dólar e juros longos disparam'],['2026-11-11','Recuperação antes do balanço; não localizei gatilho único'],['2026-11-26','Alta geral da bolsa'],['2026-12-10','Dia seguinte à venda de 10% da Rumo']]) }}

**Por que caiu 47% quando a bolsa caiu 14%?** Pense numa empresa com ativos de R$ 30 e dívida de R$ 20. O acionista tem R$ 10. Se os ativos perdem 15%, ou R$ 4,50, o acionista perde 45%. A Cosan não tem exatamente esses números, mas o mecanismo é esse. No dia, somaram-se juro e dólar em alta e fuga de risco ({{ b.fonte('CNN Brasil', u.cnn) }}; {{ b.fonte('Acionista', u.ac2) }}).

{{ b.setor() }}

## 4. O plano: o que foi vendido e o que resolve

{{ b.tabela('Principais entradas de caixa ligadas ao plano', ['Operação','Quando','R$ bilhões','Situação'], [
['Oferta de ações da Compass','Maio','2,3','Concluída'],['Porto São Luís','Agosto','0,3','Mais até R$ 50 mi condicionados'],['Terras da Radar','Novembro','0,8','Anunciada; valor da venda, não da parcela da Cosan'],['Rumo, 4,99%, a R$ 18,00','Dezembro','1,67','Fechada'],['Rumo, 5,01%, a R$ 18,79 mais correção','2027','1,75','Depende do Cade']],
'Fontes: NeoFeed; Seu Dinheiro, 17/08; Suno, 09/12. O NeoFeed estima em cerca de R$ 2,7 bilhões o total das vendas de terras da Radar em 2026.') }}

{{ b.tabela('Exercício: o que a venda da Rumo muda na conta da holding', ['','Antes','Depois das duas etapas'], [
['Dívida líquida, base ampla (R$ bi)','12,6','9,2'],
['Juros anuais a 15% (R$ bi)', num(12.6*0.15,1), num(9.2*0.15,1)],
['Dividendos esperados em 2026 (R$ bi)','1,3 a 1,8','menores, com menos Rumo'],
['Cobertura aproximada', num(1.3/(12.6*0.15),1)~'x a '~num(1.8/(12.6*0.15),1)~'x', num(1.3/(9.2*0.15),1)~'x a '~num(1.8/(9.2*0.15),1)~'x']],
'Cálculo próprio. A taxa de 15% é hipótese, próxima do CDI mais um adicional. Dívida pela base da Suno, que inclui o financiamento ligado à Rumo. Dividendos: orientação da empresa, conforme Seu Dinheiro; em nove meses entraram R$ 469 milhões, segundo o release.') }}

**A cobertura publicada é pior que a da tabela.** No release, os dividendos de 12 meses somam R$ 507 milhões, e os juros líquidos pagos, R$ 1.706 milhões: 0,3x. A empresa mantém a previsão de 0,8x a 1,2x para dezembro. Como só R$ 34 milhões entraram no 3T26, a meta depende de dividendos grandes no 4T26 ({{ b.fonte('release do 3T26', u.rel) }}).

A venda tira a holding da zona de perigo, mas não a deixa confortável. Para cobrir os juros com folga, falta reduzir mais a dívida ou o juro cair. Por isso a imprensa trata a liquidação como inacabada ({{ b.fonte('NeoFeed', u.nf) }}).

## 5. Resultado

{{ b.trimestres(1) }}

{{ b.dre('O EBITDA contábil inclui o resultado das participações, e por isso ficou negativo no 4T25.') }}

{% set eq = 0 %}
O EBIT de nove meses subiu {{ num((v('9M26','ebit')/v('9M25','ebit')-1)*100,0) }}%, mas quase toda a melhora está em “despesas e outras receitas”, que inclui as participações. No 3T25, elas haviam custado quase R$ 1 bilhão; no 3T26, renderam R$ 69 milhões.

**Cuidado com esse ganho.** A contabilidade manda reconhecer a parte da Cosan no lucro ou prejuízo da Raízen até o investimento chegar a zero. Chegou. Daí em diante, a Raízen pode perder o que for sem que apareça aqui. O resultado melhora porque a perda anterior já foi total, **não porque a Raízen se recuperou.**

A linha dos juros continua a mais pesada: R$ {{ num(-v('9M26','resultado_financeiro')/1000,1) }} bilhões em nove meses, {{ num(-v('9M26','resultado_financeiro')/v('9M26','ebit')*100,0) }}% do EBIT. E, do lucro consolidado de R$ {{ num(v('trimestre:3T26','lucro_liquido'),0) }} milhões no 3T26, só R$ 190 milhões ficaram com o acionista da Cosan. O resto é dos sócios minoritários das controladas.

## 6. Balanço

{{ b.balanco('Os sócios não controladores das empresas do grupo detêm R$ ' ~ bi(v('saldo:2026-09-30','nao_controladores')) ~ ' bilhões do patrimônio.') }}

{{ b.indices({'liq_corrente':'boa no consolidado, não na holding','endiv_geral':'três quartos financiados por terceiros','dl_ebitda':'alta; inclui a dívida das controladas','margem_ebitda':'distorcida pelas perdas da Raízen','roe':'sem leitura útil: patrimônio encolheu demais','roic':'abaixo de qualquer taxa de juros','lpa':'prejuízo em 12 meses','vpa':'era R$ 11,22 em 2023'}) }}

O valor patrimonial por ação caiu de R$ {{ num(ind('anual','2023','vpa'),2) }} para R$ {{ num(ind('ltm','LTM 3T26','vpa'),2) }}. Parte é prejuízo, parte é diluição do aumento de capital. É o retrato mais curto do que aconteceu com quem ficou.

**O que o auditor escreveu.** A PwC revisou o 3T26 sem ressalva, mas incluiu uma **ênfase**: chamou atenção para apurações independentes em andamento sobre liberação e transferência de créditos de ICMS em São Paulo, ligadas a Rumo e Comgás. Até a data, não havia impacto financeiro identificado, e o efeito futuro não pode ser determinado. Ênfase não é reprovação. É o auditor avisando que há um assunto que o leitor precisa conhecer. Ela não existia no 2T26.

## 7. Caixa e dívida

{{ b.caixa('"Dívida e outros" reflete o pagamento de dívida com o dinheiro captado no fim de 2025.') }}

{{ b.divida('Consolidado: inclui as dívidas de Compass, Moove e outras controladas.') }}

O consolidado mostra R$ {{ bi(v('saldo:2026-09-30','divida_liquida')) }} bilhões de dívida líquida, dos quais só R$ 9,5 bilhões são da holding na medida publicada. As dívidas das controladas são pagas pelo caixa delas. Para o acionista, o risco maior está na menor das duas. O custo médio dela é de CDI mais 1,14%, com prazo de seis anos: o problema é o tamanho dos juros, não um vencimento próximo.

## 8. Preço

{{ b.multiplos('O P/VP alto não indica ação cara: indica patrimônio contábil muito reduzido.') }}

Os múltiplos tradicionais não funcionam aqui. O correto é a **soma das partes**: valor de mercado de cada participação, menos a dívida da holding, menos um desconto. O Citi, ao elevar a recomendação em 16 de dezembro, usou Rumo a R$ 18 e Compass a R$ 38 e chegou a R$ 4,75 por ação, com desconto de 14% ({{ b.fonte('Seu Dinheiro', u.ci) }}). O Bradesco BBI tinha alvo de R$ 4, e o Goldman Sachs, posição neutra. Não montei a soma das partes porque não localizei, em fonte aberta, as participações atualizadas depois das vendas. É o cálculo mais útil para fazer com o formulário de referência de 2027.

## 9. Controvérsias

- **ICMS em São Paulo.** Em 3 de setembro, o Ministério Público paulista cumpriu buscas contra 47 pessoas e empresas, em apuração sobre pagamento de propina para acelerar créditos de ICMS. Reportagens citam mensagens sobre créditos da Rumo e transferências à Comgás ({{ b.fonte('ICL Notícias, 04/09', u.icl) }}). Cosan, Rumo e Comgás disseram não ter sido notificadas. A Rumo abriu apuração interna com assessores externos ({{ b.fonte('BPMoney, 04/09', u.bpi) }}). **Não localizei denúncia nem decisão contra as empresas.**
- **Raízen.** A Cosan não acompanhou o aporte, e os credores converteram dívida em ações numa recuperação de cerca de R$ 65 bilhões. Para o acionista da Cosan, o investimento foi praticamente perdido. Ainda sobrou uma conta: em outubro, um acordo tributário encerrou contingências federais de cerca de R$ 3,2 bilhões, anteriores à sociedade com a Shell e de responsabilidade econômica da Cosan. A parte dela é de cerca de R$ 1,1 bilhão, paga quase toda com créditos e com perto de R$ 200 milhões em dinheiro. Falta a homologação ({{ b.fonte('release do 3T26', u.rel) }}).
- **COFCO é cliente da Rumo e agora sócia.** Foi criado comitê independente para tratar de conflitos, com acordo de 20 anos ({{ b.fonte('Suno', u.su) }}).
- **Troca simultânea** de presidente e de diretor financeiro em menos de seis meses, no meio do plano.

## 10. Diagnóstico e o que falta para fechar 2026

{{ b.regua({'cresc_receita':'Menos ativos no grupo','margem_ebitda':'Ainda carrega perdas de 2025','roic':'Não paga o custo da dívida','dl_ebitda':'Segunda mais alta da carteira','liq_corrente':'Caixa das controladas','retorno':'Juro alto pesa mais em quem deve mais'}, 'Fraco', 'Perda na Raízen, ênfase do auditor e troca de comando') }}

{{ b.lados(['Dívida da holding quase à metade em um ano.','Ativos com contratos longos: ferrovia e gás.','Venda da Rumo com comprador estratégico.','Estrutura mais simples.'],
['Dividendos não cobrem os juros.','Cada venda reduz a renda futura.','Apuração de ICMS sem prazo.','Sem diretor-presidente definitivo.']) }}

### Três cenários para 2027

- **Cade aprova a segunda etapa e o juro cai devagar.** Dívida perto de R$ 9 bilhões e cobertura melhor. É o plano da empresa.
- **Juro longo continua alto.** A Cosan precisa vender mais, com menos poder de negociação.
- **Mudança política ou fiscal que derrube o juro.** A ação sobe mais que a bolsa, pelo mesmo mecanismo que a derrubou.

### Ficha para completar com o 4T26

{{ b.ficha([['Dívida líquida da holding (R$ bi)','9,7','9,5'],['Cobertura de juros da holding','0,9x','0,3x (3T26)']], '3T26: release. Dezembro de 2025: NeoFeed e XP, critério da empresa.') }}

**Perguntas para o fechamento:**

1. A cobertura chegou à faixa de 0,8x a 1,2x prometida para o fim de 2026?
2. Houve nova baixa de ativos no 4T, como em 2025?
3. A PwC manteve a ênfase sobre o ICMS no parecer anual?
4. Que ganho ou perda contábil saiu da venda da Rumo?
5. Quem será o diretor-presidente definitivo?

{{ b.indicacao('A Cosan fez progresso real na dívida, mas segue entre as situações financeiras mais frágeis da carteira. O acompanhamento deve se concentrar na cobertura de juros da holding, na aprovação do Cade e na apuração de ICMS. A leitura melhoraria com cobertura acima de uma vez sem novas vendas; pioraria com juro longo em alta ou com acusação formal contra as controladas.') }}

## 11. Fontes, critérios e divergências

{{ b.fontes('PwC, sem ressalva; ênfase no 3T26 sobre apurações de ICMS, nota 2.1.11', [
['Resultados',[['Release do 3T26',u.rel],['BPMoney, 3T26',u.bp],['Acionista, 3T26',u.ac],['SpaceMoney',u.sm],['O Petróleo',u.op],['XP, 4T25',u.xp],['NeoFeed, 4T25',u.nfe]]],
['Vendas e plano',[['NeoFeed',u.nf],['Suno',u.su],['Seu Dinheiro, agosto',u.sd],['Seu Dinheiro, Citi',u.ci]]],
['Queda de 26/10',[['CNN Brasil',u.cnn],['Acionista',u.ac2]]],
['ICMS',[['ICL Notícias',u.icl],['BPMoney',u.bpi],['Acionista, Comgás',u.acg]]]],
['**Dívida líquida da holding:** R$ 9,5 bilhões (medida publicada) ou R$ 12,6 bilhões (com financiamento ligado à Rumo). Depois da venda, R$ 9,2 bilhões partindo da segunda.',
'**Dívida de dezembro de 2025:** R$ 9,7 bilhões (NeoFeed) ou R$ 16,3 bilhões (XP, com ações preferenciais resgatáveis).',
'**Aumento de capital de 2025:** R$ 10,3 ou R$ 10,5 bilhões, conforme a fonte.',
'**Raízen:** a conclusão da recuperação e o valor de R$ 65 bilhões foram lidos em manchetes.',
'**EBITDA do 3T26:** R$ 4,20 bilhões reportado e R$ 4,36 bilhões ajustado, segundo o release, lido em 25/12/2026.',
'**Exemplo de alavancagem da seção 3:** números ilustrativos, não são da Cosan.']) }}
