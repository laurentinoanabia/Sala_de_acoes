---
empresa: Usiminas
titulo: Relatório Anual 2026
subsetor: Siderurgia
data: 25 de dezembro de 2026. Dados até o 3T26; preços até 23/12/2026
precos_ate: 2026-12-23
---
{% set u = {'rel':'https://filemanager-cdn.mziq.com/published/5dcf459c-823d-4c02-ac4b-a2aa54a63486/315a34c3-b9e9-4f1f-b9ca-c065968a97c1','im':'https://www.infomoney.com.br/mercados/usiminas-usim5-analise-resultados-terceiro-trimestre-2026-desempenho-acoes/','i10':'https://investidor10.com.br/noticias/usiminas-usim5-reverte-prejuizo-e-lucra-r-243-milhoes-no-3t26-123612/','bp':'https://bpmoney.com.br/mercado/acoes/usiminas-usim5-cai-7-balanco-fraco-3t26/','ic':'https://investirecocaresocomecar.com.br/usim5-antidumping-aco-china-laminado-quente/','ic2':'https://investirecocaresocomecar.com.br/usim5-lucro-3-trimestre-2026/','mi':'https://melhorinvestimento.net/noticias/usiminas-usim5-resultados-terceiro-trimestre-2026','xp':'https://conteudos.xpi.com.br/acoes/relatorios/usiminas-usim5-trimestre-fraco-com-perspectiva-desafiadora-a-frente-revisao-do-3t26/','cl':'https://clickpetroleoegas.com.br/usiminas-cai-8-59-lucro-3t26-aco-importado-phsn84','tb':'https://timesbrasil.com.br/brasil/cade-aprova-acordo-que-muda-composicao-acionaria-da-usiminas/','dc':'https://diariodocomercio.com.br/negocios/cade-aprova-venda-participacoes-grupo-nsc-usiminas-ternium/'} %}
{% set P = preco('USIM5') %}{% set L = 'ltm:3T26' %}{% set vmb = vm()/1000 %}
{% set S26 = 'saldo:2026-09-30' %}

# Usiminas em 2026: a proteção veio, o preço do aço não

<p class="lide">A Usiminas dobrou de valor até junho, na onda das barreiras contra o aço chinês. Depois devolveu tudo e mais um pouco. A proteção foi aprovada, mas o aço continuou chegando por outros países. A empresa não tem problema de dívida. Tem problema de margem.</p>

{{ b.kpis([[pct(P/entrada-1,1),'USIM5 no ano, de R$ ' ~ num(entrada) ~ ' para R$ ' ~ num(P)],
['−62%','da máxima de R$ 12,04, em 02/06, ao fechamento de 23/12'],
['9%','de margem EBITDA ajustada no 3T26, contra 12% no 2T26'],
['R$ 0,5 bi','de caixa líquido: tem mais dinheiro do que dívida']]) }}

### O ano em seis conclusões

1. **O lucro voltou, com ajuda do imposto.** Foram R$ {{ num(v('9M26','lucro_liquido')/1000,2) }} bilhão em nove meses, dos quais R$ {{ num(v('trimestre:1T26','ir_cs'),0) }} milhões vieram de imposto positivo no 1T26.
2. **A operação melhorou e parou de melhorar.** O EBITDA subiu até o 2T26 e caiu 27% no 3T26.
3. **A ação fez uma viagem de ida e volta.** Subiu 101% até 2 de junho e termina o ano abaixo do ponto de partida.
4. **A proteção tem furos.** O antidumping vale para a China. O aço do Vietnã, da Coreia e do Egito não estava coberto.
5. **O controle mudou.** A Nippon Steel deixa a empresa, e o grupo Ternium passa a ter 71% das ações com voto.
6. **A bolsa avalia a empresa a uma fração do patrimônio.** O P/VP é de {{ num(hoje('p_vp'),2) }}x.

{{ b.leitura('A Usiminas é o contrário da CSN. O balanço aguenta anos ruins, e o negócio ainda não mostra anos bons. Preço de um quarto do patrimônio chama a atenção, mas o patrimônio só vale o que rende, e aqui rende pouco: retorno sobre o capital de 4%. Quem comprou em junho pagou pela proteção comercial como se ela já fosse lucro. A lição do ano é essa: medida anunciada não é margem entregue.') }}

## 1. A empresa: aço plano para carros, máquinas e construção

A Usiminas fabrica **aços planos**, como chapas e bobinas, nas usinas de Ipatinga (MG) e Cubatão (SP). O setor automotivo comprou 38% das vendas internas no 3T26. A empresa também vende minério de ferro por meio da **Mineração Usiminas**.

{{ b.tabela('EBITDA ajustado por negócio, em R$ milhões', ['Negócio','2T26','3T26','Margem no 3T26'], [['Siderurgia','688','538','10%'],['Mineração','71','19','3%'],['**Consolidado**','**761**','**558**','**9%**']], 'Fonte: release do 3T26. O 2T26 da siderurgia, segundo a XP, teve cerca de R$ 70 milhões não recorrentes.') }}

**Por que a importação dói tanto aqui.** Aço plano é um produto padronizado. Se a chapa importada chega mais barata, o cliente troca de fornecedor. A Usiminas precisa baixar o preço ou perder volume, com o custo do forno quase igual nos dois casos.

## 2. Linha do tempo de 2026

{{ b.linha_tempo([
['Janeiro','Cade aprova, em definitivo, a venda das ações da Nippon Steel e da Mitsubishi ao grupo Ternium','Muda o controle'],
['12/02','Antidumping de cinco anos sobre aço laminado a frio e revestido da China','Início da alta da ação'],
['Abril','1T26: lucro de R$ 896 mi, com crédito de imposto de R$ 412 mi','Metade do lucro não veio da operação'],
['02/06','USIM5 fecha a R$ 12,04, máxima do ano','O mercado antecipa margens maiores'],
['30/07','Ação cai 9,3%','Mês do 2T26; não confirmei o gatilho'],
['3T26','Para temporariamente uma planta de minério','Preço baixo e frete alto'],
['30/10','3T26: EBITDA abaixo do esperado. Ação cai 8,6%','Custo sobe e preço não acompanha'],
['26/11','Governo aprova antidumping para laminado a quente da China','Proteção mais ampla; tarifa ainda sem valor publicado'],
['11/12','UBS BB corta o alvo de R$ 12 para R$ 5,25','Cita o aço vietnamita'],
['15/12','USIM5 fecha a R$ 4,40, mínima do ano','Abaixo do preço de antes do antidumping'],
]) }}

## 3. A ação: subiu com a expectativa, caiu com o resultado

{{ b.acao([('2026-04-27',1),('2026-05-14',2),('2026-06-02',3),('2026-07-30',4),('2026-08-24',5),('2026-10-26',6),('2026-10-30',7)]) }}

{{ b.movimentos([['2026-04-27','Período do resultado do 1T26; não confirmei o gatilho'],['2026-05-14','Não localizei causa; devolveu quase tudo no dia seguinte'],['2026-06-02','Alta geral das siderúrgicas'],['2026-07-30','Período do resultado do 2T26; não confirmei o gatilho'],['2026-08-24','Não localizei causa'],['2026-10-26','Segundo turno: queda geral'],['2026-10-30','Resultado do 3T26 abaixo do esperado']]) }}

**O antidumping já estava no preço.** A ação valia R$ 6,03 em 12 de fevereiro, dia da primeira medida. Em 26 de novembro, com a segunda aprovada, valia R$ 5,15 ({{ b.fonte('Investir e Coçar', u.ic) }}). A empresa ganhou as duas disputas que pediu, e o investidor perdeu dinheiro no intervalo. **O que move a ação é a diferença entre o que acontece e o que já se esperava.**

{{ b.setor() }}

## 4. Operação: preço parado, custo andando

{{ b.tabela('Indicadores operacionais', ['','3T25','2T26','3T26','Em um ano'], [
['Vendas de aço (mil t)','1.104','989','1.034','−6%'],
['Custo do produto por tonelada de aço (R$)','n.d.','4.737','4.849','n.d.'],
['Vendas de minério (milhões de t)','2,50','2,47','2,01','−20%'],
['EBITDA ajustado (R$ mi)','434','761','558','+29%'],
['Margem EBITDA ajustada','7%','12%','9%','+2 p.p.']],
'Fonte: release do 3T26.') }}

{% set et = 538/1.034 %}
{{ b.tabela('Exercício: quanto sobra por tonelada de aço', ['Conta','Resultado'], [
['EBITDA da siderurgia no 3T26 ÷ toneladas vendidas','538 ÷ 1,034 = R$ '~num(et,0)~' por tonelada'],
['No 2T26, sem os R$ 70 mi não recorrentes','618 ÷ 0,989 = R$ '~num(618/0.989,0)~' por tonelada'],
['Efeito de R$ 100 a mais no preço por tonelada','+R$ '~num(1.034*100,0)~' milhões por trimestre'],
['Em relação ao EBITDA da siderurgia','+'~num(103/538*100,0)~'%'],
['Custo por tonelada subiu no trimestre','R$ '~num(4849-4737,0)],
['Peso dessa alta sobre o volume','−R$ '~num((4849-4737)*1.034,0)~' milhões']],
'Cálculo próprio e aproximado, com volume constante.') }}

Uma alta de R$ 100 por tonelada, cerca de 2% do preço, aumentaria o resultado do aço em quase um quinto. É por isso que o mercado reagiu tão forte à promessa de proteção. E é por isso que a queda também foi forte quando o custo subiu pouco mais que esses R$ 100.

**O aço muda de rota.** As importações brasileiras caíram 15% de janeiro a setembro, mas subiram 35% em setembro. A empresa citou Vietnã, Coreia do Sul e Egito. O presidente já havia alertado em abril para a triangulação, em que o aço chinês passa por outro país. Há ainda uma importação menos visível: a de carros e peças prontos, que tiram demanda sem aparecer na estatística do aço.

## 5. Resultado

{{ b.trimestres(1) }}

{{ b.dre('O 3T25 inclui baixa de R$ 2,2 bilhões em ativos e R$ 1,4 bilhão de imposto, quase todo diferido.') }}

{% set lr = v('9M26','lair') %}
**A comparação com 2025 engana.** O prejuízo de R$ {{ num(-v('trimestre:3T25','lucro_liquido')/1000,1) }} bilhões no 3T25 foi quase todo contábil: a empresa reconheceu que suas usinas valiam menos e baixou créditos fiscais. Sair desse número para um lucro não é uma virada operacional na mesma medida.

O lucro bruto conta melhor a história. Subiu {{ num((v('9M26','lucro_bruto')/v('9M25','lucro_bruto')-1)*100,0) }}%, mesmo com receita {{ num((1-v('9M26','receita_liquida')/v('9M25','receita_liquida'))*100,0) }}% menor. O custo caiu mais do que as vendas. Essa melhora é real, mas perdeu força: o lucro bruto do 3T26 foi R$ {{ num(v('trimestre:2T26','lucro_bruto')-v('trimestre:3T26','lucro_bruto'),0) }} milhões menor que o do 2T26.

{{ b.tabela('Exercício: o lucro com imposto normal', ['Nove meses de 2026','R$ milhões'], [
['Lucro antes de impostos',num(lr,0)],['Imposto registrado',num(v('9M26','ir_cs'),0,True)],['Lucro líquido reportado',num(v('9M26','lucro_liquido'),0)],['Imposto à alíquota de 34%','−'~num(lr*0.34,0)],['**Lucro com imposto normal**','**'~num(lr*0.66,0)~'**']],
'Cálculo próprio. Serve para comparar trimestres; não substitui o número oficial.') }}

## 6. Balanço

{{ b.balanco('') }}

{{ b.indices({'liq_corrente':'cinco vezes o que vence em um ano','endiv_geral':'baixo para o setor','dl_ebitda':'negativa: caixa maior que a dívida','margem_ebitda':'melhor que 2025, ainda baixa','roe':'muito abaixo do juro básico','roic':'idem','ciclo_financeiro':'mais de três meses de giro','lpa':'com crédito de imposto','vpa':'quase quatro vezes o preço'}) }}

O caixa e a dívida têm tamanho parecido, perto de R$ {{ num(v(S26,'caixa_aplicacoes')/1000,1) }} e R$ {{ num((v(S26,'emprestimos_cp')+v(S26,'emprestimos_lp'))/1000,1) }} bilhões. Quase toda a dívida é de longo prazo. **A empresa pode esperar.** Entre as siderúrgicas da carteira, é a que menos depende de crédito.

**Mas sobra estoque e falta retorno.** Há R$ {{ bi(v(S26,'estoques')) }} bilhões em estoques, cerca de um trimestre de vendas. E o ROIC de {{ pct(ind('ltm','LTM 3T26','roic'),1,False) }} indica que o capital renderia mais em um título público. Se isso persistir, novas baixas de ativos são possíveis.

**Auditor.** A EY revisou o 3T26 sem ressalva.

## 7. Caixa e dívida

{{ b.caixa('"Outros invest." é, na maior parte, dinheiro transferido para aplicações financeiras, que continua na empresa.') }}

A operação gerou R$ {{ num(v('9M26','fco'),0) }} milhões, e o investimento usou R$ {{ num(v('9M26','capex'),0) }} milhões. Sobrou pouco, mas sobrou. A empresa reduziu o teto de investimento do ano para R$ 1,4 bilhão ({{ b.fonte('Investidor10', u.i10) }}).

O release conta a mesma história por trimestre: o caixa livre foi de R$ 613 milhões no 3T25, R$ 35 milhões no 2T26 e cerca de −R$ 36 milhões no 3T26 ({{ b.fonte('release do 3T26', u.rel) }}). **A empresa não está queimando caixa, mas parou de acumular.**

{{ b.divida('Os picos e valores negativos refletem o EBITDA contábil de 2025, com a baixa de ativos.') }}

Os dividendos foram simbólicos: R$ {{ num(v('9M26','dividendos_pagos'),0) }} milhões em nove meses, em parte pagos por controladas. Não localizei dividendo nem JCP da Usiminas declarado no 3T26.

## 8. Preço

{{ b.multiplos('') }}

{% set an = v('9M26','lair')*0.66*4/3 %}
O P/L de {{ num(hoje('p_l'),1) }}x parece muito baixo, mas o lucro inclui o crédito de imposto. Com imposto normal e no ritmo dos nove meses, o lucro anual seria de R$ {{ num(an/1000,1) }} bilhão, antes da parte dos minoritários, e o P/L, de {{ num(vm()/an,1) }}x. Ainda é baixo. O mercado está dizendo que não acredita na continuidade desse lucro.

{{ b.tabela('Preços-alvo encontrados', ['Casa','Alvo','Visão da casa'], [['JPMorgan','R$ 10,50','Compra'],['Morgan Stanley','R$ 8,80','Neutra'],['Bradesco BBI','R$ 8,50','Neutra'],['Itaú BBA','R$ 8,00','Neutra'],['UBS BB, em 11/12','R$ 5,25, antes R$ 12','n.d.']], 'Fontes: InfoMoney e BPMoney, 30/10; Investir e Coçar. São opiniões das casas, não deste relatório. As quatro primeiras são anteriores à queda de novembro e dezembro.') }}

A distância entre R$ 5,25 e R$ 10,50 mostra o tamanho da incerteza. São analistas olhando os mesmos números e discordando sobre uma única variável: quanto do aço importado a proteção vai barrar.

## 9. Controvérsias

- **Troca de controle.** O grupo Ternium compra 153,1 milhões de ordinárias da Nippon Steel e da Mitsubishi por cerca de US$ 2,06 cada. Passará a controlar 71,02% das ordinárias ({{ b.fonte('Diário do Comércio', u.dc) }}). Não localizei a data de conclusão. A Ternium negou à CVM a intenção de fechar o capital.
- **Quem tem USIM5 não vota.** Com um controlador dono de 71% dos votos e ação a um quarto do patrimônio, a proteção do minoritário é um tema a acompanhar.
- **CSN.** A concorrente foi acionista relevante por anos e era obrigada a vender. O Cade discutiu multa em 2025. A participação atual não foi localizada.
- **Dependência de decisão pública.** Parte do valor da empresa está nas mãos de órgãos de defesa comercial.

## 10. Diagnóstico e o que falta para fechar 2026

{{ b.regua({'cresc_receita':'Preço e volume menores','margem_ebitda':'Melhorou, mas segue baixa','roic':'Não paga o custo do capital','dl_ebitda':'Caixa líquido','liq_corrente':'Muita folga','retorno':'Devolveu a alta do primeiro semestre'}, 'Regular', 'Controle concentrado e em transição; sem escândalo localizado') }}

{{ b.lados(['Mais caixa do que dívida.','Antidumping aprovado para três grupos de aço.','Preço muito abaixo do patrimônio.','Custos menores que em 2025.'],
['Margem voltou a cair no 3T26.','Importação por outros países.','Retorno sobre o capital de 4%.','Orientação fraca para o 4T26.']) }}

### Três cenários para 2027

- **Proteção ampliada e preço em alta.** Cada R$ 100 por tonelada soma cerca de R$ 400 milhões por ano. A alavancagem operacional trabalha a favor.
- **Proteção com furos.** Margens de um dígito e ação barata por mais tempo.
- **Demanda fraca e juro alto.** Nova baixa de ativos, sem risco de liquidez.

### Ficha para completar com o 4T26

{{ b.ficha([['EBITDA ajustado (R$ mi)','417',num(558+761,0)~' (2T e 3T26)'],['Vendas de aço (mil t)','n.d.','1.034 (3T26)']], 'EBITDA ajustado: Investidor10 e Investir e Coçar.') }}

**Perguntas para o fechamento:**

1. Qual foi a tarifa definida para o laminado a quente?
2. Houve novo teste de valor das usinas, com baixa?
3. A Ternium concluiu a compra? Haverá oferta aos minoritários?
4. O preço por tonelada subiu com a proteção?
5. A empresa voltou a pagar dividendos?

{{ b.indicacao('A Usiminas tem balanço forte e resultado fraco. O acompanhamento deve se concentrar no preço do aço, nas importações por país de origem e nos próximos passos do controlador. A leitura melhoraria com margem acima de 12% por dois trimestres; pioraria com novas baixas de ativos ou avanço das importações.') }}

## 11. Fontes, critérios e divergências

{{ b.fontes('EY, sem ressalva', [
['Resultados',[['Release do 3T26',u.rel],['InfoMoney',u.im],['Investidor10',u.i10],['BPMoney',u.bp],['Melhor Investimento',u.mi],['Investir e Coçar',u.ic2],['XP',u.xp],['Click Petróleo e Gás',u.cl]]],
['Comércio exterior',[['Investir e Coçar, 26/11',u.ic]]],
['Controle',[['Times Brasil, 07/01',u.tb],['Diário do Comércio',u.dc]]]],
['**Caixa líquido:** R$ 471 milhões (empresa) e R$ 566 milhões (base da CVM). A diferença vem do critério de dívida.',
'**Custo por tonelada no 3T26:** alta de 2,4%, de R$ 4.737 para R$ 4.849, segundo o release. A BPMoney publicou 3,3%.',
'**Proteção à China:** a medida para laminado a quente foi aprovada em 26/11; a tarifa por tonelada não constava nas fontes.',
'**Release:** lido em 25/12/2026. Corrigiu as vendas de aço para 1.034 mil toneladas (antes, 1.030 mil, da imprensa) e confirmou EBITDA, dívida e caixa.',
'**Relatório do UBS BB:** citado por terceiros; não foi lido.']) }}
