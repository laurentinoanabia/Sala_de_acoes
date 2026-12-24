---
empresa: Sabesp
titulo: Relatório Anual 2026
subsetor: Saneamento
data: 24 de dezembro de 2026. Dados até o 3T26; preços até 23/12/2026
precos_ate: 2026-12-23
---
{% set u = {'rel':'https://filemanager-cdn.mziq.com/published/9e47ee51-f833-4a23-af98-2bac9e54e0b3/0893b718-acaa-4fb8-af6e-629cd24dd620','ge':'https://analisa.genialinvestimentos.com.br/acoes/SBSP3/Sabesp-SBSP3--Teleconferencia-3T26-Remuneracao-regulatoria-dos-investimentos-normalizacao-de-custos-e-2027/','tc':'https://stockanalysis.com/quote/bvmf/SBSP3/transcripts/665647-q3-2026/','im':'https://www.infomoney.com.br/mercados/sabesp-sbsp3-resultados-terceiro-trimestre-2026/','ic':'https://investirecocaresocomecar.com.br/sabesp-sbsp3-sobe-7-capex-4t26/','icl':'https://iclnoticias.com.br/crise-sabesp-apos-privatizacao/','cm1':'https://www.correiodamanha.com.br/nacional/sao-paulo/2026/03/269044-multas-a-sabesp-somam-rs-232-mi-em-2025.html','cm2':'https://www.correiodamanha.com.br/nacional/sao-paulo/estado-de-sao-paulo/2026/09/320175-arsesp-aplica-rs-299-milhoes-em-multas-a-sabesp-por-falhas-no-saneamento.html','bp':'https://bpmoney.com.br/negocios/empresas/sabesp-privatizacao-queixas-disparam-247-reclamacoes-sp/','tvt':'https://tvtnews.com.br/sabesp-privatizada-ja-acumula-6-mortes-em-obras/','ebc':'https://www.ebc.com/pt/forex/sbsp3-por-que-a-sabesp-caiu-apos-o-balanco-do-2t26','ai':'https://agenciainfra.com/blog/sabesp-tera-reajuste-medio-de-62-nas-tarifas-a-partir-de-janeiro/','pa':'https://www.panabee.com/news/sabesp-tariffs-set-for-6-2-consumer-adjustment-as-equilibrium-rate-rises-21-6','ac':'https://acionista.com.br/preco-alvo-da-sabesp-sbsp3-sobe-e-analistas-mudam-de-opiniao-o-que-esta-acontecendo/','sd':'https://www.seudinheiro.com/2026/empresas/sabesp-sbsp3-decepcionou-no-2t26-mas-acao-ainda-pode-subir-40-xp-revela-o-que-falta-para-destravar-a-alta-miql/'} %}
{% set P = preco('SBSP3') %}{% set L = 'ltm:3T26' %}{% set vmb = vm()/1000 %}

# Sabesp em 2026: eficiência no balanço, fila no Procon

<p class="lide">Dois anos depois da privatização, a Sabesp é uma empresa mais rentável e mais contestada. Investe quase R$ 12 bilhões em nove meses, gasta menos com pessoal e entrega margem acima de 60%. Também acumula reclamações, multas e mortes em obras. As duas histórias são verdadeiras, e a segunda pode custar caro à primeira.</p>

{{ b.kpis([[pct(P/entrada-1,1),'SBSP3 no ano, de R$ ' ~ num(entrada) ~ ' para R$ ' ~ num(P)],
['R$ 12,0 bi','investidos em nove meses, de uma meta de pelo menos R$ 18 bi no ano'],
['61%','de margem EBITDA ajustada no 3T26, contra 59% um ano antes'],
['+229%','em reclamações no Procon-SP, de 2023 a novembro de 2026']]) }}

### O ano em seis conclusões

1. **A operação melhorou.** O EBITDA ajustado do 3T26 subiu 14%, para R$ 3,6 bilhões, com custos crescendo só 2%.
2. **O lucro caiu.** Foram R$ {{ bi(v('9M26','lucro_liquido')) }} bilhões em nove meses, {{ num((1-v('9M26','lucro_liquido')/v('9M25','lucro_liquido'))*100,0) }}% a menos. Pesaram a dívida maior e um ganho de precatórios em 2025 que não se repetiu.
3. **O investimento é gigantesco, e a dívida acompanha.** A dívida líquida subiu R$ {{ num((v('saldo:2026-09-30','divida_liquida')-v('saldo:2025-12-31','divida_liquida'))/1000,1) }} bilhões em nove meses.
4. **O serviço virou problema público.** Há multas, comissões de vereadores e queixas de cobrança e falta d'água.
5. **O reajuste de 2027 saiu:** 6,2% para o consumidor, com um fundo estadual cobrindo a diferença até os 21,6% calculados pela fórmula.
6. **A ação terminou perto de onde começou,** depois de subir 33% até abril e devolver quase tudo.

{{ b.leitura('A Sabesp é o melhor exemplo da carteira de como lucro e reputação andam em velocidades diferentes. A tese financeira é boa: receita regulada, custo em queda e base de ativos crescendo. Mas concessão é um contrato político. Se a qualidade percebida não melhorar, a conta chega por multa, por revisão de regra ou por pressão sobre a tarifa. Eu acompanharia as reclamações com a mesma disciplina com que acompanho a margem.') }}

## 1. A empresa: água, esgoto e um contrato até 2060

A Sabesp atende a capital e boa parte dos municípios paulistas. Foi privatizada em julho de 2024. A **Equatorial** é a acionista de referência, e o Estado ficou com cerca de 18%.

{{ b.tabela('Os números do negócio no 3T26', ['','3T26','Em um ano'], [
['Volume faturado','1,10 bilhão de m³','+1,1%'],['Ligações de água','9,5 milhões','+0,1%'],['Ligações de esgoto','8,3 milhões','+0,1%'],['Tarifa residencial média','R$ 4,32 por m³','+7,0%'],['Funcionários próprios','9.057','−2,7%'],['Obras contratadas','R$ 44,2 bi','n.d.']],
'Fontes: release do 3T26; boletim executivo do 3T26.') }}

**Como uma empresa de saneamento ganha dinheiro.** Ela investe em redes e estações. O regulador, a **Arsesp**, reconhece esse investimento na **base de ativos** e permite cobrar uma tarifa que remunere o capital. Se investir bem e gastar menos que o previsto, ganha mais. Se investir e não for reconhecida, perde.

## 2. Linha do tempo de 2026

{{ b.linha_tempo([
['18/03','Balanço das multas da Arsesp em 2025: R$ 232 mi, sujeitas a recurso','A fiscalização continua dura após a privatização'],
['28/04','Aprova o desdobramento de 1 ação em 5','Preços antigos precisam ser divididos por 5'],
['Maio','Explosão no Jaguaré, em São Paulo, com duas mortes, segundo a TVT','Custo de R$ 38 mi lançado no 3T26'],
['2T26','Passa a consolidar a EMAE','Usinas e reservatórios; ajuste nos números'],
['13/08','2T26: lucro cai 31% e margem recua para 58%. A ação cai 7%','Custos e inadimplência acima do esperado'],
['17/09','Arsesp aplica R$ 29,9 mi em multas','Falhas em estações de esgoto e metas antigas'],
['05/11','3T26 com custos controlados. A ação sobe 7% no dia seguinte','Primeira melhora clara de margem no ano'],
['06/11','Itapeva decreta calamidade por surto de doença intestinal','Origem não estabelecida'],
['16/11','Arsesp autoriza regime excepcional de abastecimento em áreas da Grande São Paulo','Reconhece problema de oferta'],
['01/12','Reajuste médio de 6,2% a partir de janeiro de 2027','A fórmula do contrato indicava 21,6%'],
]) }}

## 3. A ação: três quedas e uma recuperação

{{ b.acao([('2026-04-20',1),('2026-07-29',2),('2026-08-13',3),('2026-10-05',4),('2026-10-26',5),('2026-11-06',6),('2026-11-26',7)]) }}

{{ b.movimentos([['2026-04-20','Máxima do ano, dias antes do desdobramento'],['2026-07-29','Não localizei causa'],['2026-08-13','Resultado do 2T26: margem menor, custo e inadimplência maiores'],['2026-10-05','Primeiro turno: queda do dólar e dos juros longos'],['2026-10-26','Segundo turno: disparada dos juros longos'],['2026-11-06','Resultado do 3T26 e recomendação elevada pelo BB'],['2026-11-26','Dia de forte alta da bolsa; Bradesco BBI elevou o alvo para R$ 36']]) }}

**Por que a queda de 21% em um dia?** A receita da Sabesp está distante no tempo, espalhada por décadas de concessão. Quando o juro longo sobe, o valor de hoje dessa receita cai muito. Ela ainda tem dívida em CDI: cada ponto a mais na Selic tira cerca de R$ 200 milhões do lucro anual, segundo a teleconferência.

{{ b.setor() }}

## 4. Operação: a conta que fecha e a que falta

{{ b.tabela('Resultado ajustado da empresa', ['R$ milhões','3T25','3T26','Variação'], [
['Receita líquida, sem construção','5.468','5.958','+9,0%'],['Custos e despesas','2.270','2.325','+2,4%'],['EBITDA ajustado','3.206','3.648','+13,8%'],['Margem EBITDA ajustada','58,6%','61,2%','+2,6 p.p.'],['Resultado financeiro ajustado','−754','−1.312','+74,0%'],['Lucro líquido ajustado','1.284','1.107','−13,8%'],['Investimento','3.980','4.528','+13,8%']],
'Fonte: release do 3T26. O investimento do 3T25 é cálculo próprio pela variação informada.') }}

A tabela conta a história inteira. O EBITDA cresceu R$ 442 milhões, e a despesa financeira cresceu R$ 558 milhões. **A melhora da operação foi menor do que o custo de financiar o investimento.** Isso é esperado numa fase de obras. Vira problema se a tarifa demorar a reconhecer o que foi construído.

{{ b.tabela('Exercício: do investimento à tarifa', ['Passo','Valor'], [
['Meta mínima de investimento em 2026','R$ 18,0 bi'],['Feito em nove meses','R$ 12,0 bi'],['Falta para o 4T26','R$ 6,0 bi, ou 33% acima do 3T26'],['Parcela que a empresa espera reconhecer no ano','cerca de dois terços: R$ 12 bi'],['Fica para depois','R$ 6 bi, financiados sem retorno no período'],['Custo de carregar R$ 6 bi a 14% ao ano','R$ 0,84 bi por ano']],
'Cálculo próprio com metas da teleconferência. A taxa de 14% é hipótese próxima do CDI, não dado da empresa.') }}

**Quanto falta para universalizar.** Até setembro, a empresa cumpriu 118% da meta de novas ligações de água para 2024 a 2026 e 103% da de esgoto. No tratamento de esgoto, estava em 89%. É o ponto a vigiar no 4T26.

**O reajuste de 6,2% esconde um mecanismo.** A tarifa calculada pela fórmula subiria 21,6%. O consumidor paga 6,2%, e a diferença sai do **Fausp**, fundo abastecido com dinheiro da privatização ({{ b.fonte('Agência iNFRA', u.ai) }}; {{ b.fonte('Panabee', u.pa) }}). A empresa recebe a tarifa cheia. O risco é o fundo acabar antes de a eficiência aparecer. Não localizei o saldo atual nas fontes lidas.

## 5. Resultado

{{ b.trimestres(1) }}

{{ b.dre('A receita total inclui receita de construção, que tem custo quase igual e não gera margem. Por isso a margem contábil é menor que a ajustada.') }}

{{ b.tabela('Exercício: do lucro reportado ao ajustado, 3T26', ['R$ milhões','Valor'], [
['Lucro reportado','1.388'],['(−) Atualização do ativo financeiro da concessão','−30'],['(−) Itens não recorrentes, líquidos de imposto','−224'],['(−) Efeito da EMAE','−27'],['**Lucro ajustado**','**1.107**']],
'Fonte: release do 3T26. Os não recorrentes incluem créditos de imposto de R$ 300 milhões e de R$ 78 milhões, menos R$ 38 milhões do Jaguaré.') }}

**A comparação com 2025 exige cuidado.** O 3T25 teve ganho de cerca de R$ 1,5 bilhão com precatórios, que são dívidas judiciais do governo. O resultado financeiro contábil daquele trimestre foi positivo em R$ {{ num(v('trimestre:3T25','resultado_financeiro'),0) }} milhões. Sem esse efeito, a queda do lucro seria bem menor, próxima dos 14% do número ajustado.

## 6. Balanço

{{ b.balanco('A maior parte dos ativos está em concessão: intangível, ativo de contrato e ativo financeiro. Por isso o imobilizado é pequeno.') }}

{{ b.indices({'liq_corrente':'melhor que em 2024','dl_ebitda':'subindo com as obras','margem_ebitda':'com receita de construção','margem_liquida':'juros maiores','roe':'bom, em queda','roic':'2024 teve ganho não recorrente','ciclo_financeiro':'curto','lpa':'ajustado pelo desdobramento','vpa':'ajustado pelo desdobramento'}) }}

**Auditor.** A EY revisou o 3T26 sem ressalva.

## 7. Caixa e dívida

{{ b.caixa('O capex da CVM inclui pagamentos e juros capitalizados; o investimento informado pela empresa foi de R$ 12,0 bilhões.') }}

A operação gerou R$ {{ bi(v('9M26','fco')) }} bilhões e o investimento consumiu R$ {{ bi(v('9M26','capex')) }} bilhões. Faltaram R$ {{ bi(v('9M26','capex')-v('9M26','fco')) }} bilhões, cobertos por dívida e pelo caixa. **Uma empresa de saneamento em expansão queima caixa por projeto, não por fraqueza.** O que importa é o retorno do que foi construído.

{{ b.divida('A empresa informa 2,7x, com dívida líquida de R$ 38,6 bilhões, prazo médio de 6,2 anos e custo próximo do CDI.') }}

## 8. Preço

{{ b.multiplos('Preços e números por ação ajustados pelo desdobramento de 1 para 5. Os preços de fim de ano aparecem como na época.') }}

{{ b.tabela('Preços-alvo encontrados', ['Casa','Data','Alvo','Visão da casa'], [['Bradesco BBI','26/11','R$ 36,00, antes R$ 35,00','Compra'],['Genial','06/11','R$ 40,00','Compra'],['BB Investimentos','06/11','R$ 35,00, antes R$ 23,80','Compra, antes venda'],['XP','04/09','R$ 36,80','Compra']], 'Fontes: Acionista; Genial; Seu Dinheiro. São opiniões das casas, não deste relatório.') }}

A empresa também aprovou R$ 2,64 bilhões em JCP, ou R$ 0,752 brutos por ação. Isso equivale a {{ num(0.752/P*100,1) }}% do preço atual. O dividendo não é o motivo principal para ter Sabesp nesta fase.

## 9. Controvérsias

{{ b.tabela('Reclamações e multas', ['Indicador','Antes','Depois','Fonte'], [
['Reclamações no Procon-SP','8.974 em 2023','29.565 até 11/11/2026','ICL Notícias'],['Queixas de cobrança no Procon-SP','2.833 em 2023','12.453 em 2026','BPMoney'],['Queixas de falta d’água na Arsesp','743 em 2023','1.597 em 2025','ICL Notícias'],['Multas da Arsesp','R$ 58,7 mi em 2023','R$ 232 mi em 2025','Correio da Manhã']],
'As multas admitem recurso e nem todas se referem a fatos posteriores à privatização. O BPMoney traz base e totais ligeiramente diferentes no Procon.') }}

- **Mortes em obras.** A {{ b.fonte('TVT News', u.tvt) }}, ligada ao movimento sindical, contabilizou seis mortes em cerca de dois anos, entre trabalhadores e moradores. O BPMoney traz o mesmo total. As responsabilidades não estavam definidas nas fontes lidas.
- **Itapeva.** O município decretou calamidade em novembro por surto de criptosporidiose, com milhares de atendimentos. A empresa anunciou R$ 50 milhões em obras. A origem não foi estabelecida, e exames posteriores não acharam o parasita ({{ b.fonte('ICL Notícias', u.icl) }}).
- **Cobrança.** A empresa trabalha com cerca de R$ 290 milhões de devoluções a clientes em 2026, segundo a teleconferência.
- **O outro lado.** A Sabesp diz que as queixas no Procon caíram 46% entre março e outubro, atribui o aumento ao volume de obras, com 1.100 frentes simultâneas, e nega ter cortado equipes de manutenção. Afirma cumprir as metas do contrato.
- **Regime de trabalho.** Sindicatos citam queda de cerca de metade do quadro próprio. O Ministério Público do Trabalho apura denúncias de assédio em planos de demissão, segundo a TVT.

As duas séries de reclamação podem ser verdadeiras ao mesmo tempo: caíram desde março e seguem muito acima de 2023.

## 10. Diagnóstico e o que falta para fechar 2026

{{ b.regua({'cresc_receita':'Tarifa e receita de construção','margem_ebitda':'Custos sob controle','roic':'Bom para um negócio regulado','dl_ebitda':'Dívida financia as obras','liq_corrente':'Caixa de R$ 9,2 bi','retorno':'Quase igual ao Ibovespa'}, 'Fraco', 'Multas, mortes em obras e queixas em alta desde 2023') }}

{{ b.lados(['Margem em alta com custo controlado.','Base de ativos cresce rápido.','Receita previsível e corrigida por contrato.','Metas de ligação de água e esgoto cumpridas.'],
['Serviço contestado e risco político.','Dívida cresce mais que o EBITDA.','Investimento só vira tarifa depois.','Sensível a juros longos.']) }}

### Três cenários para 2027

- **Juro cai e as obras são reconhecidas.** Lucro volta a crescer, e a ação responde por dois caminhos.
- **Investimento segue forte e o juro não cai.** EBITDA cresce, lucro fica parado e a dívida se aproxima de 3x.
- **Crise de serviço.** Mais multas, disputa sobre o contrato e tarifa contestada.

### Ficha para completar com o 4T26

{{ b.ficha([['EBITDA ajustado (R$ mi)','n.d.','n.d.'],['Investimento informado pela empresa (R$ bi)','n.d.','12,0'],['Dívida líquida informada pela empresa (R$ bi)','n.d.','38,6']], 'Investimento e dívida: release e teleconferência do 3T26.') }}

**Perguntas para o fechamento:**

1. O investimento do ano chegou a R$ 18 bilhões?
2. Quanto desse valor entrou na base de ativos?
3. A meta de tratamento de esgoto passou de 100%?
4. As reclamações continuaram caindo?
5. Qual é o saldo do Fausp e por quantos anos ele cobre a diferença de tarifa?

{{ b.indicacao('A Sabesp combina execução financeira consistente com um risco social e regulatório que cresceu em 2026. O acompanhamento deve se concentrar no investimento reconhecido, na dívida e nas reclamações. A leitura melhoraria com lucro crescendo junto do EBITDA; pioraria com nova escalada de multas ou mudança nas regras da tarifa.') }}

## 11. Fontes, critérios e divergências

{{ b.fontes('EY, sem ressalva', [
['Resultados',[['Release do 3T26',u.rel],['Teleconferência do 3T26',u.tc],['Genial',u.ge],['InfoMoney',u.im],['Investir e Coçar',u.ic],['EBC, 2T26',u.ebc]]],
['Tarifa e alvos',[['Agência iNFRA',u.ai],['Panabee',u.pa],['Acionista',u.ac],['Seu Dinheiro, XP',u.sd]]],
['Serviço, multas e acidentes',[['ICL Notícias',u.icl],['BPMoney',u.bp],['Correio da Manhã, 18/03',u.cm1],['Correio da Manhã, 17/09',u.cm2],['TVT News',u.tvt]]]],
['**EBITDA ajustado do 3T26:** alta de 13,8% (release) ou 15,2% (InfoMoney). Usei o release.',
'**Procon-SP:** alta de 229% (ICL) ou 247% (BPMoney), com bases de 2023 diferentes.',
'**Surto de Itapeva:** a ICL situa em setembro a novembro de 2026; o BPMoney cita surto em 2025. Usei a ICL, que data o decreto.',
'**Dívida líquida:** R$ 38,6 bilhões (empresa) e R$ 37,3 bilhões (base da CVM).',
'**Reajuste:** a composição de 6,2% e 21,6% vem de imprensa que cita o fato relevante; não li a deliberação da Arsesp.']) }}
