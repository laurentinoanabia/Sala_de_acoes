---
empresa: Klabin
titulo: Relatório Anual 2026
subsetor: Papel e celulose
data: 24 de dezembro de 2026. Dados até o 3T26; preços até 23/12/2026
precos_ate: 2026-12-23
---
{% set u = {'rel':'https://investidor10.com.br/acoes/link_comunicado/KLBN11/51402/','im':'https://www.infomoney.com.br/mercados/klabin-klbn11-analise-resultados-terceiro-trimestre-2026-desempenho-acoes/','bb':'https://investalk.bb.com.br/noticias/mercado/KLBN11-bb-analisa-o-resultado-do-3T26','sm':'https://www.spacemoney.com.br/investimentos/acoes/klabin-lucro-acima-do-esperado-custo','mi':'https://melhorinvestimento.net/noticias/lucro-da-klabin-3t26','q1':'https://bpmoney.com.br/brasil/klabin-klbn11-reverte-lucro-e-tem-prejuizo-de-r-497-milhoes-no-1t26','ita':'https://opetroleo.com.br/klabin-klbn11-recebe-r-12-bilhao-do-itau-mas-divida-elevada-ainda-preocupa-investidores/','ge':'https://analisa.genialinvestimentos.com.br/acoes/KLBN11/Klabin-KLBN11--Flash-Explosao-de-Caldeira-Suspende-Otacilio-Costa-Negativo/','ge2':'https://analisa.genialinvestimentos.com.br/acoes/KLBN11/Klabin-KLBN11--Tematica-Preco-Cai-Mais-Rapido-que-o-Nosso-Alvo','nc':'https://ncnews.com.br/2026/11/18/explosao-klabin-11-feridos-video-sc/','av':'https://www.ativovirtual.com.br/avnews/artigos/klbn11-acidente-adia-evento-e-pressiona-o-ebitda','cap':'https://acionista.com.br/klabin-klbn4-reduz-previsao-de-capex-para-2026-a-r-31-bilhoes/','bba':'https://acionista.com.br/klabin-klbn11-recomendacao-itau-bba/','sf':'https://www.seudinheiro.com/2026/empresas/nem-a-celulose-salva-safra-perde-otimismo-com-klabin-klbn11-rebaixa-acao-e-corta-preco-alvo-pads/','xp':'https://conteudos.xpi.com.br/acoes/relatorios/klabin-klbn11-pressoes-de-curto-prazo-afetam-o-desempenho-de-custos-revisao-do-3t26/'} %}
{% set P = preco('KLBN11') %}{% set L = 'ltm:3T26' %}{% set vmb = vm()/1000 %}
{% set S26 = 'saldo:2026-09-30' %}

# Klabin em 2026: a colheita que atrasou

<p class="lide">Depois de anos construindo fábricas, 2026 deveria ser o começo da colheita: menos investimento, mais caixa, menos dívida. O custo subiu, uma caldeira explodiu em Santa Catarina, e a empresa precisou avisar o mercado de que o ano sairia mais caro. A ação caiu 26%, a maior parte depois de outubro.</p>

{{ b.kpis([[pct(P/entrada-1,1),'KLBN11 no ano, de R$ ' ~ num(entrada) ~ ' para R$ ' ~ num(P)],
['+12%','no custo caixa total por tonelada em um ano, para R$ 3.483'],
['11 feridos','na explosão da caldeira de Otacílio Costa, em 18/11, segundo a polícia'],
['3,3x','dívida líquida sobre EBITDA, em dólar']]) }}

### O ano em seis conclusões

1. **O lucro quase sumiu.** Foram R$ {{ num(v('9M26','lucro_liquido'),0) }} milhões em nove meses, {{ num((1-v('9M26','lucro_liquido')/v('9M25','lucro_liquido'))*100,0) }}% a menos, por causa do prejuízo do 1T26.
2. **O problema é custo, não venda.** Volume e preço foram estáveis ou melhores. O gasto por tonelada comeu a diferença.
3. **O acidente de novembro é o fato mais grave do ano.** Feriu trabalhadores, parou uma fábrica de cerca de 350 mil toneladas por ano e segue sem causa divulgada.
4. **A meta de custo caiu por terra.** Em 9 de dezembro, passou da faixa de R$ 3,2 a R$ 3,3 mil para R$ 3,5 mil por tonelada, sem contar o acidente.
5. **Parte da dívida mudou de nome.** A empresa levanta dinheiro vendendo fatias de florestas a investidores. A dívida cai, e a participação de terceiros no patrimônio sobe.
6. **O investimento está mesmo caindo.** De R$ 3,3 para R$ 3,1 bilhões em 2026. É a base do argumento otimista.

{{ b.leitura('A tese da Klabin não morreu, mas perdeu o prazo. O investimento pesado ficou para trás, e isso é um fato. O que não apareceu foi o caixa: na medida da própria empresa, sobraram R$ 73 milhões no 3T26. Para mim, o ponto que falta na maioria das análises é o das florestas. Quando somo a parte dos sócios financeiros à dívida, o aperto é maior do que os 3,3x sugerem.') }}

## 1. A empresa: da árvore à caixa de papelão

A Klabin planta pinus e eucalipto, faz celulose e papel e vende caixas, sacos e papel-cartão. É **integrada**: usa em casa boa parte do papel que produz. Isso a torna mais estável que a Suzano, porque alimentos e bebidas precisam de embalagem em qualquer cenário.

{{ b.tabela('Os três negócios no 3T26', ['Negócio','Receita (R$ mi)','Em um ano','Volume (mil t)'], [['Celulose','1.512','+6%','403'],['Papéis','1.887','+4%','379'],['Embalagens','2.009','−1%','283'],['**Total, com madeira e outros**','**5.566**','**+3%**','**1.064**']], 'Fonte: release do 3T26. A soma difere do total por madeira e outras receitas.') }}

**O que é uma unit.** KLBN11 reúne uma ação ordinária e quatro preferenciais. Por isso, lucro e patrimônio por unit são cinco vezes os por ação.

## 2. Linha do tempo de 2026

{{ b.linha_tempo([
['11/02','KLBN11 fecha a R$ 21,02, máxima do ano','Alta de 6%, junto com a Suzano'],
['1T26','Prejuízo de R$ 497 mi','Câmbio, parada geral de Monte Alegre e ativo biológico'],
['Junho','Aprova recompra de até 31,25 milhões de units','23% executado até setembro'],
['15/10','Alonga parte do financiamento do projeto Puma II','Menos vencimentos no curto prazo'],
['28/10','3T26: lucro acima do esperado, custo alto. A unit cai 6,4%','O mercado olhou o caixa, não o lucro'],
['06/11','Safra rebaixa a visão para neutra','Custo pressionado até o início de 2027'],
['18/11','Explosão na caldeira de recuperação de Otacílio Costa (SC)','Trabalhadores feridos e fábrica parada'],
['25/11','Adia o encontro anual com investidores','O evento de 09/12 ficou sem nova data'],
['09/12','Reduz o investimento de 2026 para R$ 3,1 bi e eleva o custo para R$ 3,5 mil por tonelada','A unit cai 4,8% no dia seguinte'],
['17/12','Itaú BBA passa a recomendar compra, com alvo menor: R$ 17','Avalia que a queda foi longe demais'],
['18/12','Recebe R$ 1,2 bi do Itaú por participação em floresta','Alívio de caixa'],
]) }}

## 3. A ação: queda concentrada no fim do ano

{{ b.acao([('2026-02-11',1),('2026-10-26',2),('2026-10-28',3),('2026-11-04',4),('2026-11-18',5),('2026-12-10',6),('2026-12-23',7)]) }}

{{ b.movimentos([['2026-02-11','Não confirmei o gatilho; a Suzano subiu 13,3% no mesmo dia'],['2026-10-26','Segundo turno: dólar sobe e favorece quem exporta'],['2026-10-28','Resultado do 3T26: custo acima do esperado'],['2026-11-04','Não localizei causa'],['2026-11-18','Explosão em Otacílio Costa, no início da tarde'],['2026-12-10','Pregão seguinte ao aviso de custo maior'],['2026-12-23','Não localizei causa']]) }}

Até 27 de outubro, a unit estava praticamente no zero a zero do ano. Três eventos levaram o resto: o custo do 3T26, a explosão e a nova meta de custo. **Os três dizem respeito à operação, não ao mercado.** De 23 de outubro a 23 de dezembro, a Suzano subiu cerca de 12%, com o dólar, e a Klabin caiu perto de 23%.

{{ b.setor() }}

## 4. Operação: para onde foi a margem

{{ b.tabela('Indicadores operacionais', ['','3T25','3T26','Variação'], [
['Volume vendido, sem madeira (mil t)','1.064','1.064','estável'],
['Celulose de fibra curta (US$/t)',num(623/1.18,0),'623','+18%'],
['Caixas de papelão (R$/t)',num(6730/1.03,0),'6.730','+3%'],
['Custo caixa total (R$/t)',num(3483/1.12,0),'3.483','+12%'],
['EBITDA ajustado (R$ mi)',num(1856/0.88,0),'1.856','−12%'],
['Margem EBITDA ajustada','39%','33%','−6 p.p.']],
'Fonte: release do 3T26. Os valores do 3T25 são cálculo próprio a partir das variações informadas.') }}

{% set dc = 3483-3483/1.12 %}{% set ec = dc*1.064 %}{% set de = 1856/0.88-1856 %}
{{ b.tabela('Exercício: o peso do custo no resultado', ['Passo','Conta','Resultado'], [
['Custo a mais por tonelada','3.483 − '~num(3483/1.12,0),'R$ '~num(dc,0)],
['Vezes o volume','1,064 milhão de toneladas','R$ '~num(ec,0)~' milhões'],
['Queda real do EBITDA','','R$ '~num(de,0)~' milhões'],
['Compensado por preço e mistura de produtos','','R$ '~num(ec-de,0)~' milhões'],
['Parte ligada ao El Niño','R$ 111 por tonelada','R$ '~num(111*1.064,0)~' milhões'],
['Parte ligada a insumos e frete','R$ 66 por tonelada','R$ '~num(66*1.064,0)~' milhões']],
'Cálculo próprio com dados do release. As duas últimas linhas são itens que a empresa considera pontuais.') }}

A empresa chama de pontuais cerca de R$ 177 dos R$ {{ num(dc,0) }} de aumento. **Mais da metade, portanto, não tem essa explicação.** É câmbio, inflação de insumos, parada programada e perda de eficiência. Se o custo ficasse nesse nível por um ano, o impacto seria de cerca de R$ {{ num(ec*4/1000,1) }} bilhão.

**O acidente.** Às 13h15 de 18 de novembro, a caldeira de recuperação CR-04 explodiu em Otacílio Costa. A polícia contou 11 feridos, 10 deles com queimaduras. A empresa falou em 10 colaboradores levados ao hospital ({{ b.fonte('NC News', u.nc) }}). Uma semana depois, um seguia internado ({{ b.fonte('Ativo Virtual', u.av) }}). A Genial estima perda de cerca de R$ 45 milhões de EBITDA por mês de parada total, antes do seguro ({{ b.fonte('Genial', u.ge) }}). O Safra, de 4% a 7% do EBITDA.

## 5. Resultado

{{ b.trimestres(1) }}

{{ b.dre('O EBITDA contábil inclui a variação de valor das florestas; o ajustado da empresa, não.') }}

**Por que o 1T26 foi tão ruim.** O lucro bruto foi de R$ {{ num(v('trimestre:1T26','lucro_bruto'),0) }} milhões, menos de um terço do trimestre seguinte. Parte veio da reavaliação do **ativo biológico**, que é a floresta em pé. A contabilidade atualiza o valor das árvores a cada trimestre, conforme preço da madeira, juro e plano de corte. Essa conta entra no resultado sem mexer no caixa. Outra parte foi real: a parada geral de Monte Alegre e o câmbio.

O EBITDA ajustado mostra um ano menos dramático: R$ 1,67 bilhão no 1T26, R$ 1,96 bilhão no 2T26 e R$ 1,86 bilhão no 3T26. É um ano mediano com um trimestre contabilmente péssimo.

## 6. Balanço

{{ b.balanco('') }}

{{ b.indices({'liq_corrente':'boa','endiv_geral':'três quartos com terceiros','dl_ebitda':'EBITDA contábil, com o 1T26 fraco','margem_ebitda':'dez pontos abaixo de 2025','roe':'derrubado pelo 1T26','roic':'metade do nível de 2024','ciclo_financeiro':'eficiente','lpa':'por unit','vpa':'por unit'}) }}

{% set nc = v(S26,'nao_controladores') %}{% set dl = v(S26,'divida_liquida') %}{% set e = v(L,'ebitda') %}
{{ b.tabela('Exercício: a dívida e os sócios das florestas', ['Em setembro de 2026','R$ milhões','Sobre o EBITDA de 12 meses'], [
['Dívida líquida, base da CVM',num(dl,0),num(dl/e,1)~'x'],
['Participação de não controladores',num(nc,0),num(nc/e,1)~'x'],
['**Soma**','**'~num(dl+nc,0)~'**','**'~num((dl+nc)/e,1)~'x**'],
['Aporte do Itaú em dezembro, ainda fora do balanço','1.200',num(1200/e,1)~'x']],
'Cálculo próprio, com valores contábeis. Nem toda participação de não controladores tem características de dívida; é preciso ler os contratos.') }}

**Por que somar as duas coisas?** Nos últimos anos, a Klabin criou empresas de floresta e vendeu parte a investidores financeiros. Contabilmente é patrimônio, não dívida. Economicamente, esses sócios esperam retorno, em geral antes do acionista de KLBN11. A participação deles passou de R$ {{ bi(v('saldo:2024-12-31','nao_controladores')) }} bilhões em 2024 para R$ {{ bi(nc) }} bilhões. Já são {{ num(nc/v(S26,'patrimonio_liquido')*100,0) }}% do patrimônio.

**Auditor.** A PwC revisou o 3T26 sem ressalva.

## 7. Caixa e dívida

{{ b.caixa('') }}

O caixa operacional da CVM, R$ {{ bi(v('9M26','fco')) }} bilhões, cobriu o investimento e os dividendos. Já o fluxo de caixa livre calculado pela empresa, que desconta mais itens, foi de R$ 73 milhões no 3T26 e R$ 40 milhões ajustado em 12 meses. **Os dividendos pagos, de R$ 1,0 bilhão em nove meses, saíram mais do caixa e das vendas de participação do que da sobra do ano.**

{{ b.divida('A empresa publica 3,3x, em dólar, com EBITDA ajustado.') }}

O prazo médio da dívida é de 82 meses, quase sete anos. Não há vencimento que ameace a empresa. O custo é outro assunto: 11,7% ao ano na parte em reais e dólar mais 5,2% no restante. É mais que o dobro do ROIC.

## 8. Preço

{{ b.multiplos('Lucro, patrimônio e preço por unit. O lucro de 12 meses inclui o prejuízo do 1T26.') }}

O P/L de {{ num(hoje('p_l'),0) }}x não tem leitura, porque o lucro está deprimido. O EV/EBITDA, de {{ num(hoje('ev_ebitda'),1) }}x, está acima do da Suzano. Paga-se mais pela estabilidade, que este ano não apareceu.

{{ b.tabela('Preços-alvo encontrados', ['Casa','Data','Alvo','Visão da casa'], [['Genial','21/12','R$ 18,75, antes R$ 20,00','Compra, antes neutra'],['Itaú BBA','17/12','R$ 17,00, antes R$ 21,00','Compra, antes neutra'],['Mediana de 14 casas, segundo a Genial','08/12','R$ 21,00','n.d.'],['Safra','06/11','R$ 20,60, antes R$ 21,40','Neutra, antes compra']], 'Fontes: Genial; Acionista; Seu Dinheiro. São opiniões das casas, não deste relatório.') }}

Repare no movimento de dezembro: duas casas melhoraram a recomendação **e** cortaram o alvo. A empresa vale menos do que elas pensavam, mas a ação caiu mais ainda.

## 9. Controvérsias

- **Segurança do trabalho.** A explosão de novembro está sob investigação, e a causa não foi divulgada. A apólice de riscos operacionais tem limite de R$ 3,7 bilhões e cobre danos e lucros cessantes. Não localizei menção a mortes. Acompanhar o laudo, eventual responsabilização e a retomada.
- **Comunicação de metas.** A empresa manteve a faixa de custo no 3T26, com os nove meses já no topo, e a revisou seis semanas depois.
- **Tarifas.** A exportação de sacos caiu 21% com medidas tarifárias, segundo o release.
- **Governança.** Controle familiar e estrutura de units no Nível 2 da B3. Não localizei investigação financeira ou escândalo contábil em 2026.

## 10. Diagnóstico e o que falta para fechar 2026

{{ b.regua({'cresc_receita':'Preço em dólar subiu, real se valorizou','margem_ebitda':'Custo e reavaliação de florestas','roic':'Fábricas novas ainda rendem pouco','dl_ebitda':'Fim do ciclo de investimento, sem folga','liq_corrente':'Caixa de R$ 9,5 bi','retorno':'Custo, acidente e meta revista'}, 'Regular', 'Acidente grave em apuração e meta revista; sem escândalo contábil') }}

{{ b.lados(['Investimento em queda até 2028.','Demanda estável por embalagem.','Dívida longa, sem aperto de prazo.','Nova caldeira de Monte Alegre deve reduzir custo.'],
['Custo por tonelada em alta.','Fábrica parada sem data de retorno.','Sócios financeiros com fatia crescente.','Caixa livre perto de zero em 2026.']) }}

### Três cenários para 2027

- **Custo volta à faixa de R$ 3,2 mil e a fábrica retorna no primeiro semestre.** O caixa livre aparece e a dívida cai abaixo de 3x.
- **Custo alto até meados do ano.** É a visão do Safra, que espera queda a partir do 2T27. A colheita atrasa mais um ano.
- **Parada longa e El Niño forte.** Novo corte de expectativa, com possível redução de dividendos.

### Ficha para completar com o 4T26

{{ b.ficha([['EBITDA ajustado (R$ mi)','n.d.','5.490'],['Custo caixa total (R$/t)','n.d.','3.345'],['Dívida líquida, critério da empresa (R$ bi)','n.d.','24,0']], 'Critérios da empresa: release do 3T26.') }}

**Perguntas para o fechamento:**

1. Qual foi a causa da explosão e quando a fábrica volta?
2. Quanto o seguro pagou e quanto entrou no resultado?
3. O custo do ano fechou em R$ 3,5 mil por tonelada?
4. Que direitos têm os sócios das empresas de floresta? Há recompra obrigatória?
5. A caldeira nova de Monte Alegre começou a operar?

{{ b.indicacao('A Klabin termina o ano com a tese de caixa livre adiada e um acidente em apuração. O acompanhamento deve se concentrar no custo por tonelada, na volta de Otacílio Costa e na participação dos sócios florestais. A leitura melhoraria com dois trimestres de custo em queda; pioraria com nova revisão de meta ou parada prolongada.') }}

## 11. Fontes, critérios e divergências

{{ b.fontes('PwC, sem ressalva', [
['Resultados',[['Release do 3T26',u.rel],['BB Investimentos',u.bb],['InfoMoney',u.im],['SpaceMoney',u.sm],['Melhor Investimento',u.mi],['XP',u.xp],['BPMoney, 1T26',u.q1]]],
['Acidente',[['Genial, 19/11',u.ge],['NC News, 18/11',u.nc],['Ativo Virtual, 26/11',u.av]]],
['Metas, floresta e alvos',[['Acionista, 10/12',u.cap],['O Petróleo, Itaú',u.ita],['Genial, 21/12',u.ge2],['Acionista, Itaú BBA',u.bba],['Seu Dinheiro, Safra',u.sf]]]],
['**Feridos:** 11 segundo a polícia; 10 colaboradores segundo a empresa.',
'**Lucro do 1T26:** prejuízo de R$ 497 milhões no consolidado e de R$ 530 milhões atribuído aos acionistas.',
'**Dívida líquida:** R$ 24,0 bilhões (empresa) e R$ 25,5 bilhões (base da CVM).',
'**Queda de 02/12 (3,6%):** não localizei causa.',
'**Caixa livre:** R$ 73 milhões no trimestre e R$ 40 milhões ajustado em 12 meses; a empresa usa critérios diferentes para os dois.']) }}
