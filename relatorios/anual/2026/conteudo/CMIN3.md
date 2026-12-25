---
empresa: CSN Mineração
titulo: Relatório Anual 2026
subsetor: Mineração
data: 24 de dezembro de 2026. Dados até o 3T26; preços até 23/12/2026
precos_ate: 2026-12-23
---
{% set u = {'rel':'https://filemanager-cdn.mziq.com/published/9e56a180-7ba5-412d-ab60-44ca855d1d3d/a2d0d95f-8012-49d1-9e50-034a1dd9d540','mm':'https://monitormercantil.com.br/csn-mineracao-cmin3-resultado-do-3t26-dinamicas-e-perspectivas/','rm':'https://revistamineracao.com.br/2026/11/13/csn-mineracao-registra-prejuizo-de-r-356-milhoes-no-3t26/','op':'https://opetroleo.com.br/csn-mineracao-cmin3-tem-prejuizo-de-r-356-milhoes-e-possivel-venda-de-ativos-preocupa-investidores/','av':'https://www.ativovirtual.com.br/avnews/artigos/csn-mineracao-cmin3-tem-prejuizo-de-r-356-milhoes-no-3-trimestre-de-2026','xp':'https://conteudos.xpi.com.br/acoes/relatorios/csn-mineracao-cmin3-desempenho-operacional-ainda-aguarda-um-ambiente-mais-favoravel-revisao-do-3t26/','im':'https://www.infomoney.com.br/mercados/csn-e-csn-mineracao-caem-forte-apos-resultados-do-3t26-ficarem-abaixo-do-esperado/','mb':'https://www.montebravo.com.br/blog/institucional/resultado-csn-e-csn-mineracao-3t26/'} %}
{% set P = preco('CMIN3') %}{% set L = 'ltm:3T26' %}{% set vmb = vm()/1000 %}
{% set S26 = 'saldo:2026-09-30' %}{% set S25 = 'saldo:2025-12-31' %}{% set S24 = 'saldo:2024-12-31' %}

# CSN Mineração em 2026: a margem que o frete levou

<p class="lide">A CSN Mineração começou 2025 com mais de R$ 5 bilhões de caixa líquido. Terminou setembro de 2026 devendo R$ 2,5 bilhões. No caminho, comprou uma fatia de ferrovia da própria controladora, devolveu dinheiro a clientes que haviam pagado adiantado e viu o lucro por tonelada encolher a cada trimestre.</p>

{{ b.kpis([[pct(P/entrada-1,1),'CMIN3 no ano, de R$ ' ~ num(entrada) ~ ' para R$ ' ~ num(P)],
['−79%','no EBITDA ajustado do 3T26 em um ano, para R$ 414 milhões'],
['US$ 36,8','de frete por tonelada até a China, 57% mais caro em um ano'],
['−R$ 356 mi','de resultado no 3T26, com provisão ligada a uma arbitragem']]) }}

### O ano em seis conclusões

1. **A margem desabou.** A receita por tonelada caiu de US$ 65,7 para US$ 40,1, enquanto o custo caixa subiu para US$ 26,0.
2. **O volume também falhou.** A meta de produção foi cortada de 45 a 47 para 39 a 41 milhões de toneladas.
3. **O caixa mudou de lado.** Em 21 meses, a posição financeira piorou R$ {{ num((v(S26,'divida_liquida')-v(S24,'divida_liquida'))/1000,1) }} bilhões.
4. **A controladora está na história.** A CSN, muito endividada, recebeu R$ 3,35 bilhões da CSN Mineração por ações da MRS em dezembro de 2025.
5. **A provisão surpreendeu.** A XP a estimou em R$ 777 milhões. O comunicado da empresa não informou o valor.
6. **A ação caiu menos do que o resultado.** Recuou {{ num(-(P/entrada-1)*100,1) }}%, com a ajuda de um programa de recompra que tirou 64,5 milhões de ações do mercado.

{{ b.leitura('A CSN Mineração ainda aparece bem em rentabilidade e dívida nos números de 12 meses. É uma fotografia antiga. Trimestre a trimestre, o retrato é de deterioração: EBITDA ajustado de R$ 2,0 bilhões, depois R$ 1,0 bilhão, depois R$ 0,4 bilhão. O projeto que pode mudar isso só começa a operar em 2028. Até lá, a empresa precisa investir com um lucro bem menor, sob o controle de um acionista que precisa de dinheiro.') }}

## 1. A empresa: minério, trem e porto

A CSN Mineração extrai minério de ferro em Congonhas, Minas Gerais, sobretudo na mina **Casa de Pedra**. Também compra minério de produtores menores para revender. Leva a carga pela ferrovia **MRS**, da qual é sócia, até o terminal **Tecar**, no porto de Itaguaí, e exporta principalmente para a Ásia. É controlada pela CSN (CSNA3).

**O ponto fraco dessa estrutura é o frete.** A empresa recebe o preço do minério entregue na China e paga a viagem. Quando o navio encarece, a diferença sai da receita dela. As australianas, mais perto do cliente, sofrem menos.

## 2. Linha do tempo de 2026

{{ b.linha_tempo([
['Dez/2025','Compra ações da MRS que pertenciam à CSN por R$ 3,35 bi e chega a 29,91%','O caixa sobe para a controladora'],
['18/05','CMIN3 cai 9,3%','No dia seguinte, faz a mínima do ano, R$ 4,08'],
['20/05','Começa a recompra de ações; o papel sobe 10,3%','A empresa vira compradora do próprio papel'],
['27/07','Limite da recompra vai a 100 milhões de ações','Sustenta o preço, consome caixa'],
['10/09','CMIN3 fecha a R$ 6,99, máxima do ano','Alta de 32% desde a entrada'],
['Setembro','Reduz a meta de produção e eleva a de custo','Reconhece um ano pior do que o planejado'],
['Fim do 3T','Para temporariamente o minério de baixo teor na planta de Pires','Com frete alto, esse minério não paga a viagem'],
['12/11','3T26: prejuízo de R$ 356 mi e provisão de arbitragem','A ação cai 3,7% no pregão seguinte'],
['10/12','Cade aprova a venda da CSN Cimentos, da controladora, à Huaxin','Alivia a CSN e reduz a pressão sobre a controlada'],
]) }}

## 3. A ação: volátil e com comprador próprio

{{ b.acao([('2026-05-18',1),('2026-05-20',2),('2026-07-10',3),('2026-09-14',4),('2026-10-26',5),('2026-11-04',6),('2026-11-13',7)]) }}

{{ b.movimentos([['2026-05-18','Não localizei causa'],['2026-05-20','Início do programa de recompra'],['2026-07-10','Não localizei causa'],['2026-09-14','Não localizei causa do dia; no mesmo mês, a empresa cortou a meta de produção'],['2026-10-26','Segundo turno: queda geral. Caiu menos que a bolsa'],['2026-11-04','Não localizei causa'],['2026-11-13','Pregão seguinte ao 3T26']]) }}

**Recompra ajuda quem fica, se o dinheiro sobra.** A empresa gastou R$ 324 milhões até setembro. No mesmo período de nove meses, o caixa operacional foi negativo em R$ {{ num(-v('9M26','fco'),0) }} milhões. Ou seja, a recompra saiu do caixa acumulado, não da geração do ano.

{{ b.setor() }}

## 4. Operação: a conta de uma tonelada

{{ b.tabela('Indicadores operacionais', ['','3T25','2T26','3T26','Em um ano'], [
['Produção com compras de terceiros (milhões de t)','11,9','10,9','9,97','−16%'],
['Vendas (milhões de t)','12,4','11,9','11,65','−6%'],
['Índice do minério, 61% de ferro (US$/t)','102,0','105,3','96,9','−5%'],
['Frete Tubarão a Qingdao (US$/t)','23,4','34,0','36,8','+57%'],
['Receita líquida por tonelada (US$)','65,7','49,1','40,1','−39%'],
['Custo caixa C1 (US$/t)','21,1','24,0','26,0','+23%'],
['EBITDA ajustado (R$ bi)','~2,0','1,02','0,41','−79%'],
['Margem EBITDA ajustada','45%','35,5%','17,7%','−28 p.p.']],
'Fonte: release do 3T26. Produção, vendas e receita por tonelada do 3T25 e do 2T26 são cálculo próprio a partir das variações informadas.') }}

<div class="dois" markdown="1">
<div class="fig" markdown="1">
Receita líquida e custo C1, US$ por tonelada

{{ colunas(['3T25','2T26','3T26'], [('Receita', [65.7,49.1,40.1]),('C1', [21.1,24.0,26.0])], casas=0, w=250, h=150) }}
</div>
<div class="fig" markdown="1">
Diferença entre as duas, US$ por tonelada

{{ colunas(['3T25','2T26','3T26'], [('Diferença', [44.6,25.1,14.1])], casas=1, w=250, h=150, destaque=[2]) }}
</div>
</div>
<p class="nota">Fonte: release do 3T26; diferença, cálculo próprio. O C1 mede a produção própria; a compra de minério de terceiros e outras despesas não estão nele.</p>

{% set f25 = 102.03-23.36 %}{% set f26 = 96.92-36.79 %}
{{ b.tabela('Exercício: quem levou a receita por tonelada', ['US$ por tonelada','3T25','3T26','Diferença'], [
['Índice do minério na China','102,0','96,9',num(96.92-102.03,1)],
['Frete','−23,4','−36,8',num(23.36-36.79,1)],
['Preço equivalente no porto brasileiro',num(f25,1),num(f26,1),num(f26-f25,1)],
['Qualidade, ajustes de preço e hedge',num(65.7-f25,1),num(40.06-f26,1),num((40.06-f26)-(65.7-f25),1)],
['Receita líquida por tonelada','65,7','40,1',num(40.06-65.7,1)]],
'Cálculo próprio com dados do release. A quarta linha é resíduo: reúne desconto por teor, umidade, reajuste de preços provisórios e proteção financeira.') }}

O frete, sozinho, responde por cerca de metade da queda da receita por tonelada. O índice do minério, por um quinto. **A empresa ficou mais pobre sem que o minério ficasse muito mais barato.** É também por isso que parou a planta de Pires: minério de teor baixo paga o mesmo frete e vale menos.

**A saída prometida é o P15.** O projeto processa itabirito, um minério pobre, e o transforma em produto de alto teor, que tem prêmio de preço. Deve acrescentar 15 a 16,5 milhões de toneladas por ano, com início em 2028 e plena operação em 2029 ({{ b.fonte('Monitor Mercantil', u.mm) }}). A {{ b.fonte('Monte Bravo', u.mb) }} estima investimento de cerca de R$ 2,7 bilhões só em 2027.

## 5. Resultado

{{ b.trimestres(1) }}

{{ b.dre('A receita contábil inclui frete e difere da "receita líquida ajustada" do release, de R$ 2,34 bilhões no 3T26.') }}

A receita de nove meses caiu {{ num((1-v('9M26','receita_liquida')/v('9M25','receita_liquida'))*100,0) }}%, e o EBIT, {{ num((1-v('9M26','ebit')/v('9M25','ebit'))*100,0) }}%. Quando a receita cai e boa parte do custo é fixa, o lucro cai muito mais. Isso se chama **alavancagem operacional**, e funciona nos dois sentidos.

**Ajustado e reportado contam histórias diferentes no 3T26.** O EBITDA ajustado foi positivo, R$ 414 milhões. O contábil, negativo, R$ {{ num(v('trimestre:3T26','ebitda'),0) }} milhões. A maior parte da diferença é a provisão da arbitragem sobre contratos de fornecimento de minério. Excluir a provisão faz sentido para medir a operação do trimestre. Mas, se a perda se confirmar, ela será paga em dinheiro, e o ajuste não protege o acionista.

O resultado financeiro melhorou R$ {{ num((v('9M26','resultado_financeiro')-v('9M25','resultado_financeiro'))/1000,1) }} bilhão em nove meses, puxado pelo câmbio sobre o caixa em dólar. Sem essa ajuda, o prejuízo antes de impostos seria maior.

## 6. Balanço

{{ b.balanco('') }}

{{ b.indices({'liq_corrente':'era 2,36x em 2024; hoje falta ativo de curto prazo','liq_seca':'idem','endiv_geral':'quase quatro quintos com terceiros','dl_ebitda':'baixa, mas era caixa líquido','margem_ebitda':'caiu dez pontos em um ano','roe':'ainda alto, porque o patrimônio é pequeno','roic':'inclui o 4T25, mais forte','ciclo_financeiro':'negativo: recebe antes de pagar','lpa':'metade do nível de 2024','vpa':'reduzido pelos dividendos'}) }}

**Uma dívida que não se chama dívida.** Parte do dinheiro que a empresa recebeu veio de **pré-pagamentos**: clientes pagam hoje por minério que será entregue depois. No balanço, isso aparece como obrigação com clientes, fora de "empréstimos". Quando a empresa entrega o minério sem renovar o contrato, o caixa cai, porque a receita já havia sido recebida. No 3T26, essa devolução ficou entre R$ 1,2 bilhão e R$ 1,4 bilhão, conforme a fonte. **Quem olha só a dívida bancária não vê esse compromisso.**

A liquidez corrente de {{ num(ind('ltm','LTM 3T26','liq_corrente'),2) }}x diz que há menos ativos do que obrigações para os próximos 12 meses. Não significa falta de caixa imediata, pois ainda há R$ {{ bi(v(S26,'caixa_aplicacoes')) }} bilhões disponíveis e parte do passivo se paga com minério. Mas em 2024 havia mais que o dobro de folga.

**Auditor.** A Forvis Mazars revisou o 3T26 sem ressalva.

## 7. Caixa e dívida

{{ b.caixa('') }}

O ano inteiro está neste gráfico. A operação consumiu caixa, o investimento consumiu mais, e nenhum dividendo foi pago em nove meses. **O dividendo era o principal atrativo da ação:** em 2024, a empresa pagou R$ {{ bi(v('anual:2024','dividendos_pagos')) }} bilhões.

{{ b.divida('A empresa publica 0,63x no 3T26 e 0,23x no 2T26, com critério próprio.') }}

{% set d0 = v(S24,'divida_liquida') %}{% set d1 = v(S26,'divida_liquida') %}
{{ b.tabela('Exercício: para onde foram R$ '~num((d1-d0)/1000,1)~' bilhões em 21 meses', ['De dezembro de 2024 a setembro de 2026','R$ bilhões'], [
['Caixa gerado pela operação','+'~num((v('anual:2025','fco')+v('9M26','fco'))/1000,1)],
['Investimento (capex)','−'~num((v('anual:2025','capex')+v('9M26','capex'))/1000,1)],
['Dividendos e JCP pagos','−'~num((v('anual:2025','dividendos_pagos')+v('9M26','dividendos_pagos'))/1000,1)],
['Compra das ações da MRS','−3,35'],
['Recompra de ações','−0,3'],
['Câmbio, arrendamentos e outros',num(-((d1-d0)/1000) - ((v('anual:2025','fco')+v('9M26','fco')-v('anual:2025','capex')-v('9M26','capex')-v('anual:2025','dividendos_pagos')-v('9M26','dividendos_pagos'))/1000 -3.35-0.324),1,True)],
['**Piora da posição líquida**','**−'~num((d1-d0)/1000,1)~'**']],
'Cálculo próprio com a base da CVM e dados da imprensa para MRS e recompra. A última parcela antes do total é resíduo.') }}

A geração operacional de quase dois anos não pagou nem um terço do investimento. O resto veio do colchão. Esse colchão está perto do fim, e o investimento mais pesado do P15 ainda vai começar.

## 8. Preço

{{ b.multiplos('') }}

O P/L subiu porque o lucro caiu mais rápido que a ação. No ritmo de EBITDA ajustado do 3T26, de R$ 414 milhões, seriam R$ {{ num(0.4143*4,1) }} bilhões por ano. Sobre isso, o EV de cerca de R$ {{ num(vmb+v(S26,'divida_liquida')/1000,0) }} bilhões daria {{ num((vmb+v(S26,'divida_liquida')/1000)/(0.4143*4),0) }}x. É um trimestre ruim multiplicado por quatro, não uma previsão. Serve para mostrar **quanta recuperação já está no preço.** Parte dela tem nome: o valor que o mercado atribui ao P15.

A XP mantém visão neutra. A Monte Bravo espera dividendos menores. Não localizei preços-alvo em fonte aberta.

## 9. Controvérsias

- **A compra da MRS.** Uma controlada com caixa comprou ativo de uma controladora sem caixa, por R$ 3,35 bilhões ({{ b.fonte('O Petróleo', u.op) }}). A ferrovia é estratégica para a mineradora, e o negócio pode ter preço justo. Não localizei laudo nem manifestação de comitê independente nas fontes lidas. É a primeira coisa a conferir nas notas sobre partes relacionadas.
- **A arbitragem.** O comunicado cita a provisão, mas não diz valor, contraparte nem linha do resultado. A XP cita R$ 777 milhões. Uma perda dessa ordem, maior que o EBITDA ajustado do trimestre, pedia mais transparência.
- **Risco da controladora.** A CSN tem dívida líquida de R$ 44,9 bilhões. O novo presidente dela disse que vendas de ativos serão avaliadas caso a caso. O minoritário da CMIN3 não decide sobre dividendos, venda de participação nem novos negócios com o grupo.
- **Metas.** O corte de cerca de seis milhões de toneladas e o aumento da meta de custo no mesmo ano reduzem a confiança nas próximas projeções.

## 10. Diagnóstico e o que falta para fechar 2026

{{ b.regua({'cresc_receita':'A maior queda da carteira','margem_ebitda':'Em queda a cada trimestre','roic':'Alto, mas olha para trás','dl_ebitda':'Dívida ainda pequena','liq_corrente':'Caixa consumido e pré-pagamentos','retorno':'Recompra segurou o preço'}, 'Fraco', 'Negócio grande com a controladora e provisão sem valor divulgado') }}

{{ b.lados(['Mina, ferrovia e porto integrados.','Dívida baixa em relação ao EBITDA de 12 meses.','P15 pode elevar volume e qualidade.','Venda de ativos da CSN reduz a pressão sobre a controlada.'],
['Margem por tonelada caiu a um terço em um ano.','Investimento alto antes de o projeto gerar caixa.','Provisão de arbitragem sem detalhes.','Interesses da controladora podem divergir dos do minoritário.']) }}

### Três cenários para 2027

- **Frete volta a US$ 25.** Devolveria cerca de US$ 12 por tonelada, quase dobrando a diferença entre receita e C1.
- **Frete e minério parados.** EBITDA baixo, investimento alto e dívida em alta, com dividendo mínimo.
- **Minério abaixo de US$ 90 com frete caro.** O P15 poderia atrasar ou exigir mais dívida.

### Ficha para completar com o 4T26

{{ b.ficha([['Custo C1 (US$/t)','n.d.','26,0 (3T26)'],['Produção com terceiros (milhões de t)','n.d.','9,97 (3T26)']], 'C1 e produção: release do 3T26.') }}

**Perguntas para o fechamento:**

1. Qual é o valor da provisão da arbitragem na nota explicativa, e quem é a outra parte?
2. Qual é o saldo restante dos contratos de pré-pagamento?
3. A produção ficou dentro de 39 a 41 milhões de toneladas?
4. Houve novo dividendo ou novo negócio com a CSN?
5. O cronograma e o orçamento do P15 foram mantidos?

{{ b.indicacao('A CSN Mineração tem bons ativos e um momento operacional fraco, com risco de governança acima da média da carteira. O acompanhamento deve se concentrar no frete, na diferença entre receita e C1 e nas transações com a controladora. A leitura melhoraria com frete menor e provisão esclarecida; pioraria com nova queda do caixa antes do P15.') }}

## 11. Fontes, critérios e divergências

{{ b.fontes('Forvis Mazars, sem ressalva', [
['Resultados',[['Release do 3T26',u.rel],['Revista Mineração',u.rm],['Ativo Virtual',u.av],['InfoMoney',u.im]]],
['Análises',[['XP',u.xp],['Monte Bravo',u.mb],['Monitor Mercantil, 19/11',u.mm]]],
['Controladora e MRS',[['O Petróleo, 16/11',u.op]]]],
['**Lucro do 3T25:** R$ 669 milhões no release e R$ 696 milhões na CVM e na imprensa.',
'**Fluxo de caixa livre do 3T26:** positivo em R$ 37 milhões (ajustado, release) ou negativo em R$ 212 milhões (InfoMoney).',
'**Pré-pagamentos amortizados no 3T26:** R$ 1,2 bilhão (Monitor Mercantil) ou cerca de R$ 1,4 bilhão (boletim executivo).',
'**Dívida líquida:** R$ 2,5 bilhões na base da CVM e R$ 2,9 bilhões no release.',
'**Metas de produção e custo:** citadas por analistas; o release lido não as traz.',
'**Provisão de R$ 777 milhões:** estimativa citada pela XP, sem confirmação da empresa.']) }}
