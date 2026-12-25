---
empresa: Gerdau
titulo: Relatório Anual 2026
subsetor: Siderurgia
data: 25 de dezembro de 2026. Dados até o 3T26; preços até 23/12/2026
precos_ate: 2026-12-23
---
{% set u = {'rel':'https://filemanager-cdn.mziq.com/published/21e1d193-5cab-456d-8bb8-f00a49a43c1c/ad84e33d-7178-4ce5-9e2c-47e44d74261e','pl':'https://plotos.com.br/gerdau-ggbr4-resultados-3t26/','mm':'https://monitormercantil.com.br/ianalise-gerdau-ggbr4/','op':'https://opetroleo.com.br/gerdau-ggbr4-tem-lucro-de-r-152-bilhao-no-3o-trimestre-de-2026-mas-brasil-preocupa/','i10':'https://investidor10.com.br/noticias/gerdau-ggbr4-fecha-producao-de-aco-em-cidade-mineira-entenda-os-motivos-123685/','q3':'https://quartr.com/events/gerdau-s-a-ggbr4-q3-2026_ofG2Wj76','bp':'https://bpmoney.com.br/mercado/acoes/gerdau-ggbr4-goau4-dividendos-valor-data-dezembro-2026/','mt':'https://moneytimes.com.br/retorno-em-dose-dupla-gerdau-e-metalurgica-rnda/','fb':'https://forbes.com.br/forbes-money/2026/08/gerdau-cancela-milhoes-acoes/','br':'https://brapi.dev/news/gerdau-mantem-guidance-aprova-r-667-mi-em-dividendos-e-tem-ebitda-bb006a39','br2':'https://brapi.dev/news/gerdau-reduz-capex-de-2026-para-r-4-4-bilhoes-e-preve-2cc668d3','av':'https://www.ativovirtual.com.br/avnews/artigos/gerdau-76-do-ebitda-vem-dos-eua-e-redefine-o-risco-da-acao','ad':'https://www.analisedeacoes.com/noticias/gerdau-ggbr4-registra-lucro-de-1-52-bilhao-no-3-trimestre-de-2026-alta-de-39-7/','ic':'https://investirecocaresocomecar.com.br/usim5-antidumping-aco-china-laminado-quente/'} %}
{% set P = preco('GGBR4') %}{% set L = 'ltm:3T26' %}{% set vmb = vm()/1000 %}

# Gerdau em 2026: uma siderúrgica brasileira que ganha dinheiro nos Estados Unidos

<p class="lide">A Gerdau foi a siderúrgica que atravessou bem 2026. A tarifa americana sobre o aço importado, que prejudica quem exporta para lá, protege quem já produz lá dentro. Três quartos do resultado vêm da América do Norte. O Brasil, sede da empresa, virou o lado fraco.</p>

{{ b.kpis([[pct(P/entrada-1,1),'GGBR4 no ano, de R$ ' ~ num(entrada) ~ ' para R$ ' ~ num(P)],
['76%','do EBITDA do 3T26 veio da América do Norte'],
['27,7%','de margem na América do Norte, contra 10,7% no Brasil'],
['0,58x','de dívida líquida sobre EBITDA ajustado']]) }}

### O ano em seis conclusões

1. **O lucro voltou.** Em nove meses, foram R$ {{ bi(v('9M26','lucro_controladores')) }} bilhões atribuídos aos acionistas, {{ num((v('9M26','lucro_controladores')/v('9M25','lucro_controladores')-1)*100,0) }}% a mais que em 2025.
2. **Sem vender mais aço.** O volume do 3T26 caiu 5,6% em um ano. O ganho veio de preço, sobretudo nos Estados Unidos.
3. **O caixa acompanhou o lucro.** A operação gerou R$ {{ bi(v('9M26','fco')) }} bilhões, e o investimento caiu para R$ {{ bi(v('9M26','capex')) }} bilhões.
4. **O Brasil encolheu.** A empresa encerrará a produção de aço em Divinópolis, pressionada por minério caro e aço importado.
5. **O acionista recebeu mais.** Os dividendos cresceram a cada trimestre, e ações recompradas foram canceladas.
6. **O risco mudou de país.** Um corte de tarifas em Washington hoje importa mais para a Gerdau do que uma decisão em Brasília.

{{ b.leitura('A Gerdau tem o balanço mais sólido entre as produtoras de aço que ainda lucram bem, e fez o básico certo: investiu menos, gerou caixa e devolveu parte. A dúvida é a duração. A margem americana de 27,7% está no maior nível em quatro anos e depende de uma política comercial. Se ela voltar ao patamar de um ano atrás, mais de um quinto do EBITDA desaparece. É uma empresa boa num momento muito bom, e as duas coisas não devem ser confundidas.') }}

## 1. A empresa: aço de sucata, perto do cliente

A Gerdau produz sobretudo **aços longos**, como vergalhões e perfis, usados em construção e infraestrutura. Também faz aços especiais para a indústria automotiva. Boa parte sai de **fornos elétricos que derretem sucata**, e não de altos-fornos com minério e carvão. Isso exige menos capital e permite ligar e desligar a produção com mais facilidade.

{{ b.tabela('De onde veio o resultado do 3T26', ['Região','Receita (R$ bi)','EBITDA (R$ mi)','Margem','Margem no 3T25'], [
['América do Norte','10,51','2.912','27,7%','19,8%'],['Brasil','6,95','741','10,7%','9,9%'],['América do Sul','1,44','160','11,1%','17,0%'],['**Consolidado ajustado**','**18,69**','**3.771**','**20,2%**','**15,2%**']],
'Fonte: release do 3T26. A soma das regiões difere do consolidado por eliminações e despesas corporativas.') }}

## 2. Linha do tempo de 2026

{{ b.linha_tempo([
['23/02','4T25: baixa contábil de R$ 1,96 bi em ativos no Brasil. Nova recompra de até 55 milhões de preferenciais','Reconhece que as usinas brasileiras valem menos'],
['02/07','Fitch melhora a perspectiva do rating para positiva','Custo de dívida pode cair'],
['04/08','Cancela 7,1 milhões de ações','Cada ação restante fica com fatia maior'],
['31/08','Linha de crédito global sobe para US$ 1,125 bi','Reserva de liquidez'],
['21/10','GGBR4 fecha a R$ 26,52, máxima do ano','Antes do resultado'],
['22/10','S&P também passa a perspectiva para positiva','Segunda agência a melhorar a visão'],
['26/10','3T26: EBITDA ajustado de R$ 3,77 bi, alta de 38%, e dividendo de R$ 0,34','EBITDA acima e lucro abaixo do esperado'],
['04/11','Anuncia o fim da produção de aço em Divinópolis (MG)','Troca aço de minério por aço de sucata'],
['26/11','Governo aprova antidumping de cinco anos para aço laminado a quente da China','Alívio possível no Brasil em 2027'],
['30/11','Corta o capex de 2026 para R$ 4,4 bi e prevê R$ 4,2 bi em 2027','Mais caixa livre'],
['15/12','Paga R$ 667 mi em dividendos','Antecipação do mínimo do ano'],
]) }}

## 3. A ação: subiu no pior dia da bolsa

{{ b.acao([('2026-03-03',1),('2026-06-02',2),('2026-06-18',3),('2026-09-02',4),('2026-10-26',5),('2026-10-29',6),('2026-12-02',7)]) }}

{{ b.movimentos([['2026-03-03','Não localizei causa; o setor caiu junto'],['2026-06-02','Alta geral das siderúrgicas; não localizei gatilho'],['2026-06-18','Não localizei causa'],['2026-09-02','Não localizei causa'],['2026-10-26','Segundo turno: dólar dispara e favorece a receita externa'],['2026-10-29','Recuperação após dois dias de queda pós-resultado'],['2026-12-02','Dois dias após o novo plano de investimento; relação não confirmada']]) }}

Em 26 de outubro, o Ibovespa caiu 13,9%, e a Gerdau subiu {{ dia('GGBR4','2026-10-26') }}. O mercado a tratou como empresa americana. No dia seguinte, já com o balanço conhecido, caiu {{ dia('GGBR4','2026-10-27')|replace('−','') }}: o EBITDA agradou, mas o lucro ajustado de R$ 1,52 bilhão ficou abaixo do R$ 1,77 bilhão esperado ({{ b.fonte('Brapi', u.br) }}).

{{ b.setor() }}

## 4. Operação: dois países, duas empresas

<div class="dois" markdown="1">
<div class="fig" markdown="1">
Margem EBITDA na América do Norte, %

{{ colunas(['3T25','2T26','3T26'], [('Margem', [19.8,25.7,27.7])], casas=1, w=250, h=150, destaque=[2]) }}
</div>
<div class="fig" markdown="1">
Margem EBITDA no Brasil, %

{{ colunas(['3T25','2T26','3T26'], [('Margem', [9.9,10.5,10.7])], casas=1, w=250, h=150, destaque=[2]) }}
</div>
</div>
<p class="nota">Fontes: release do 3T26; Plotos; Monitor Mercantil. Os dois gráficos têm escalas próprias.</p>

**Por que a tarifa ajuda.** Os Estados Unidos cobram imposto alto sobre aço estrangeiro. Com menos concorrência de fora, o preço interno sobe. As usinas americanas da Gerdau vendem por esse preço, com custo de sucata local. No 3T26, o preço subiu cerca de US$ 70 por tonelada em um trimestre.

**Por que o Brasil sofre.** O aço que não entra nos Estados Unidos procura outro destino. As vendas brasileiras caíram 14,6% em volume em um ano. A usina de Divinópolis, que usa minério, não conseguiu matéria-prima a preço competitivo ({{ b.fonte('Investidor10', u.i10) }}).

{% set corte = 10.51*(0.277-0.198) %}
{{ b.tabela('Exercício: e se a margem americana voltar ao nível de um ano atrás', ['Passo','Conta','Resultado'], [
['Perda de margem','27,7% − 19,8%','7,9 p.p.'],
['Sobre a receita da região','7,9% × R$ 10,51 bi','R$ '~num(corte,2)~' bi por trimestre'],
['Em relação ao EBITDA consolidado',num(corte,2)~' ÷ 3,77',num(corte/3.77*100,0)~'%'],
['Margem brasileira necessária para compensar','(0,741 + '~num(corte,2)~') ÷ 6,95',num((0.741+corte)/6.95*100,1)~'%']],
'Cálculo próprio, com receita constante. Mostra dependência, não previsão.') }}

O Brasil teria de mais que dobrar a margem para compensar. O antidumping ajuda, mas a tarifa ainda não havia sido publicada nas fontes lidas ({{ b.fonte('Investir e Coçar', u.ic) }}).

**O que vem aí.** A mina de Miguel Burnier, em Minas Gerais, deve começar no 4T26 e reduzir a compra de minério de terceiros. Em Midlothian, no Texas, a parada para ampliação pesa no 4T26 e acrescenta cerca de 150 mil toneladas por ano.

{{ b.tabela('Vendas de aço, em mil toneladas', ['Região','3T25','2T26','3T26','Em um ano'], [['Brasil','1.582','1.352','1.351','−14,6%'],['América do Norte','1.293','1.347','1.313','+1,5%'],['América do Sul','289','282','309','+6,9%'],['**Consolidado**','**3.087**','**2.908**','**2.914**','**−5,6%**']], 'Fonte: release do 3T26. A soma passa do total por causa das vendas entre regiões.') }}

A tabela separa as duas histórias: nos Estados Unidos o volume quase não mudou e o preço fez o resultado; no Brasil faltou volume, e ele parou de cair só no último trimestre.

## 5. Resultado

{{ b.trimestres(1) }}

{{ b.dre('') }}

A receita quase não mudou. O custo caiu {{ num((1-v('9M26','custos')/v('9M25','custos'))*100,1) }}%, e isso bastou para o lucro bruto crescer {{ num((v('9M26','lucro_bruto')/v('9M25','lucro_bruto')-1)*100,0) }}%. Numa empresa com margem bruta entre 11% e 16%, **uma pequena mudança de preço ou custo vira uma grande mudança de lucro.** Vale para cima e para baixo.

**O 4T25 distorce a comparação.** A baixa de R$ 1,96 bilhão em ativos brasileiros não consumiu caixa, mas gerou prejuízo contábil naquele trimestre. O lucro ajustado de 2025 foi de R$ 3,38 bilhões; o reportado, de R$ 1,42 bilhão ({{ b.fonte('Monitor Mercantil', u.mm) }}). O ajuste é legítimo para entender o ano. Só não esqueça que a baixa representa **dinheiro investido no passado que não vai voltar.**

## 6. Balanço

{{ b.balanco('') }}

{{ b.indices({'liq_corrente':'quase três vezes o que vence em um ano','endiv_geral':'mais capital próprio que de terceiros','dl_ebitda':'baixa, mesmo com a baixa contábil do 4T25','margem_ebitda':'reduzida pelo 4T25','roe':'idem','roic':'era 15,6% em 2023','ciclo_financeiro':'três meses de dinheiro parado no giro','lpa':'melhora em 2026','vpa':'acima do preço da ação'}) }}

{% set eaj = v(L,'ebitda')+1960 %}
**Refazendo a conta sem a baixa.** O EBITDA contábil de 12 meses é de R$ {{ num(v(L,'ebitda'),0) }} milhões. Somando de volta R$ 1.960 milhões, chega a cerca de R$ {{ num(eaj,0) }} milhões, margem de {{ pct(eaj/v(L,'receita_liquida'),1,False) }}. A posição da Gerdau na régua melhoraria em margem e retorno. Na mesma linha, os outros índices de 12 meses vão subir quando o 4T25 sair da conta.

**O capital de giro cresceu.** Estoques e clientes consumiram caixa em nove meses, em parte compensados por fornecedores, que subiram para R$ {{ bi(v('saldo:2026-09-30','fornecedores')) }} bilhões. Estoque alto com preço caindo é um risco clássico de siderúrgica.

**Auditor.** A PwC revisou o 3T26 sem ressalva.

## 7. Caixa e dívida

{{ b.caixa('') }}

O caixa livre, operação menos investimento, saiu de R$ {{ num((v('9M25','fco')-v('9M25','capex'))/1000,1) }} bilhão em nove meses de 2025 para R$ {{ num((v('9M26','fco')-v('9M26','capex'))/1000,1) }} bilhões em 2026. Cerca de um terço da melhora veio de gerar mais, e o resto, de investir menos. Os dividendos usaram R$ {{ num(v('9M26','dividendos_pagos'),0) }} milhões, e a recompra, R$ 344 milhões até outubro. Pelo critério da empresa, o caixa livre foi de R$ 1,69 bilhão em nove meses, dos quais R$ 1,44 bilhão só no 3T26 ({{ b.fonte('release do 3T26', u.rel) }}).

{{ b.divida('O critério da empresa, com EBITDA ajustado, dá 0,58x.') }}

Quase toda a dívida vence depois de um ano. A Gerdau conseguiria pagar toda a dívida líquida com menos de um ano de EBITDA. É folga rara nesta carteira.

## 8. Preço

{{ b.multiplos('O lucro de 12 meses inclui a baixa do 4T25.') }}

{% set an = v('9M26','lucro_controladores')*4/3 %}
No ritmo dos nove meses de 2026, o lucro anual seria de R$ {{ bi(an) }} bilhões, e o P/L, de {{ num(vm()/an,1) }}x. A ação também é negociada abaixo do patrimônio: {{ num(hoje('p_vp'),2) }}x. O mercado paga pouco porque acha que o lucro atual está perto do topo do ciclo. **Em empresa cíclica, P/L baixo costuma aparecer quando o lucro está alto demais para durar.** A XP tinha visão positiva e alvo de R$ 30 ({{ b.fonte('Ativo Virtual', u.av) }}).

## 9. Controvérsias

- **Divinópolis.** A empresa vai encerrar a produção de aço, transferir parte dos funcionários e oferecer capacitação aos demais. Não divulgou número de demissões nem prazo.
- **Dependência de política comercial.** O bom resultado americano vem em parte de uma decisão de governo, que pode mudar.
- **Garantias a parte relacionada.** Havia R$ 601,6 milhões em garantias à Gerdau Corsa, associada no México ({{ b.fonte('Monitor Mercantil', u.mm) }}).
- **Governança.** A Gerdau está no Nível 1 da B3, não no Novo Mercado, e a família controla por meio da Metalúrgica Gerdau. Não localizei investigação ou escândalo em 2026.

## 10. Diagnóstico e o que falta para fechar 2026

{{ b.regua({'cresc_receita':'Preço maior, volume menor','margem_ebitda':'Inclui a baixa do 4T25','roic':'Idem','dl_ebitda':'Dívida baixa e longa','liq_corrente':'Muito ativo de curto prazo','retorno':'Resultado americano e recompra'}, 'Forte', 'Sem escândalo localizado e com ratings em melhora; controle familiar é o limite') }}

{{ b.lados(['Usinas americanas protegidas por tarifa.','Dívida baixa e caixa livre em alta.','Dividendos crescentes e cancelamento de ações.','Preço abaixo do valor patrimonial.'],
['Três quartos do EBITDA em uma região.','Margem americana perto do topo recente.','Brasil com volume em queda.','Capital de giro crescendo.']) }}

### Três cenários para 2027

- **Tarifa mantida e antidumping efetivo no Brasil.** Margem americana alta e recuperação doméstica. Melhor combinação.
- **Tarifa mantida, Brasil parado.** É o retrato de 2026: bom resultado, concentrado.
- **Acordo comercial que reduza a tarifa.** Perda próxima da calculada na seção 4, sem compensação rápida.

### Ficha para completar com o 4T26

{{ b.ficha([['Margem EBITDA América do Norte','n.d.','27,7% (3T26)'],['Margem EBITDA Brasil','n.d.','10,7% (3T26)']], 'Margens: release do 3T26.') }}

**Perguntas para o fechamento:**

1. Quanto a parada de Midlothian tirou da margem americana?
2. O encerramento de Divinópolis gerou nova baixa contábil?
3. Miguel Burnier começou a produzir no 4T26?
4. O capital de giro devolveu caixa no fim do ano?
5. Fitch ou S&P elevaram o rating?

{{ b.indicacao('A Gerdau fecha 2026 entre as empresas mais equilibradas da carteira. O acompanhamento deve se concentrar na margem da América do Norte, na política tarifária americana e na recuperação do Brasil. A leitura melhoraria com margem brasileira acima de 12%; pioraria com queda da tarifa ou novo acúmulo de estoques.') }}

## 11. Fontes, critérios e divergências

{{ b.fontes('PwC, sem ressalva', [
['Resultados',[['Release do 3T26',u.rel],['Plotos',u.pl],['O Petróleo',u.op],['Análise de Ações',u.ad],['Quartr, 3T26',u.q3],['Ativo Virtual, visão da XP',u.av]]],
['Capital e dividendos',[['BPMoney',u.bp],['Money Times',u.mt],['Forbes',u.fb],['Brapi, dividendos',u.br],['Brapi, capex',u.br2]]],
['Contexto e riscos',[['Monitor Mercantil',u.mm],['Investidor10, Divinópolis',u.i10],['Investir e Coçar, antidumping',u.ic]]]],
['**Lucro do 3T26:** R$ 1,56 bilhão reportado e R$ 1,52 bilhão ajustado. O ajuste exclui R$ 60 milhões de recuperação de créditos.',
'**Capex de nove meses:** R$ 3,46 bilhões na base da CVM, que soma imobilizado (3,33) e intangível (0,13). A Quartr cita só o imobilizado. O release traz R$ 3,1 bilhões, por competência.',
'**Orientação de capex de 2026:** R$ 4,7 bilhões até novembro e R$ 4,4 bilhões depois.',
'**Monitor Mercantil e Quartr:** textos produzidos com apoio de inteligência artificial. Usei os números que batem com outras fontes, e os demais com indicação.',
'**Release:** lido em 25/12/2026. Confirmou receita, EBITDA por região, lucro, dívida e dividendos.']) }}
