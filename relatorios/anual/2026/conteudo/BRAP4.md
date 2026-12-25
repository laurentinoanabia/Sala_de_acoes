---
empresa: Bradespar
titulo: Relatório Anual 2026
subsetor: Mineração (holding)
data: 24 de dezembro de 2026. Dados até o 3T26; preços até 23/12/2026
precos_ate: 2026-12-23
---
{% set u = {'v1':'https://visnoinvest.com.br/news/16034','v2':'https://visnoinvest.com.br/news/16569','v3':'https://visnoinvest.com.br/news/17258/bradespar-brap4-tem-novo-presidente-do-conselho-apos-saida-de-trabuco','ts':'https://tsumoney.com.br/2026/04/07/bradespar-brap4/','op':'https://opetroleo.com.br/bradespar-brap4-e-vale-vale3-dividendos-de-r-073-e-risco-bilionario-preocupam-investidores/','ic':'https://investirecocaresocomecar.com.br/brap3-ou-brap4/','ic2':'https://investirecocaresocomecar.com.br/brap4-dividendos-jcp-novembro-2026/','i10':'https://investidor10.com.br/acoes/brap4/','tb':'https://timesbrasil.com.br/empresas-e-negocios/trabuco-assume-presidencia-do-conselho-da-bradespar/','ac':'https://acionista.com.br/bradespar-brap4-atualiza-acionistas-sobre-acao-judicial-com-litel-participacoes/','qt':'https://quartr.com/events/bradespar-s-a-brap3-q3-2026_FVL9y7cj','tm':'https://trademap.com.br/noticias/news-8593906'} %}
{% set P = preco('BRAP4') %}{% set P3 = preco('BRAP3') %}{% set PV = preco('VALE3') %}
{% set nv = 163.354595 %}{% set cx = 515.2-321 %}{% set anav = nv*PV+cx %}{% set desc = 1-vm()/anav %}

# Bradespar em 2026: a Vale com desconto, e o motivo do desconto

<p class="lide">A Bradespar tem um único ativo relevante: ações da Vale. Em dezembro, a bolsa avaliava a holding por muito menos do que essas ações valem. Parece barganha, mas existe uma razão. Há processos bilionários, sem provisão, que podem mudar a conta.</p>

{{ b.kpis([[pct(P/entrada-1,1),'BRAP4 no ano, de R$ ' ~ num(entrada) ~ ' para R$ ' ~ num(P)],
[num(desc*100,0) ~ '%','de desconto em 23/12 sobre o valor das ações da Vale mais o caixa (estimativa própria)'],
['−61%','no lucro do 3T26, para R$ 173 milhões'],
['zero','de dívida financeira']]) }}

### O ano em seis conclusões

1. **O resultado é o da Vale, em miniatura.** O lucro de nove meses caiu {{ num((1-v('9M26','lucro_liquido')/v('9M25','lucro_liquido'))*100,0) }}%, para R$ {{ num(v('9M26','lucro_liquido'),0) }} milhões.
2. **O desconto aumentou.** Era de 28,8% na média de 2024 e 33,2% na de 2025. Passou de 36% em novembro.
3. **A ação caiu um pouco mais que a Vale.** Foram {{ pct(P/entrada-1,1) }}, contra {{ pct(PV/72.38-1,1) }} de VALE3.
4. **O dividendo é bom, mas emprestado.** A holding só repassa o que a Vale distribui.
5. **O processo da Litel voltou ao tribunal do Rio.** O STJ anulou parte da decisão anterior em outubro. A disputa segue aberta.
6. **O conselho teve três presidentes em seis meses.** Luiz Carlos Trabuco entrou em junho e saiu em dezembro para assumir o Ministério da Fazenda.

{{ b.leitura('Comprar a Vale com desconto não é ganho certo. O desconto só vira dinheiro se alguém distribuir as ações, vender o ativo ou resolver os processos, e não encontrei nenhum plano assim. Enquanto isso, o acionista tem uma Vale com mais dividendo por real investido e com um risco jurídico que a Vale não tem. A pergunta certa não é se o desconto é grande, mas se ele paga por esse risco.') }}

## 1. A empresa: uma casca com ações da Vale

A Bradespar nasceu para guardar participações ligadas ao Bradesco. Hoje tem **163.354.595 ações da Vale**, 3,84% do capital sem as ações em tesouraria ({{ b.fonte('Visno Invest', u.v1) }}). Não produz nem vende nada, e por isso não tem receita. Seu resultado vem da **equivalência patrimonial**: ela reconhece como lucro 3,84% do lucro da Vale, mesmo sem receber esse dinheiro.

{{ b.tabela('Quem controla (ações ordinárias)', ['Acionista','Participação nas ON'], [['Cidade de Deus','36,74%'],['NCF','24,87%'],['Fundação Bradesco','14,88%'],['Nova Cidade de Deus','1,37%'],['**Grupo ligado ao Bradesco**','**77,9%**']], 'Fonte: Investir e Coçar, com base no Formulário de Referência de 2026.') }}

**BRAP3 ou BRAP4.** A preferencial recebe 10% mais dividendo, mas tem direito a 80% do preço numa venda de controle, contra 100% da ordinária. A preferencial fechou a R$ {{ num(P) }}, e a ordinária, a R$ {{ num(P3) }}.

## 2. Linha do tempo de 2026

{{ b.linha_tempo([
['13/03','Paga R$ 0,89 por BRAP4 em dividendos e JCP declarados em 2025','Repasse do que a Vale distribuiu'],
['17/04','BRAP4 fecha a R$ 25,49, máxima do ano','Um mês antes do lucro do 1T26, de R$ 554 mi'],
['15/06','Luiz Carlos Trabuco assume a presidência do conselho','Substitui Denis Dumont Faraco'],
['16/10','STJ anula decisão do tribunal do Rio sobre embargos no caso Litel e devolve o processo','A disputa continua sem fim à vista'],
['10/11','Aprovados R$ 321 mi em proventos: R$ 76 mi em dividendos e R$ 245 mi em JCP','R$ 0,84 bruto por BRAP4'],
['12/11','3T26: lucro de R$ 173 mi, queda de 61%. BRAP4 cai 5,7%, já sem direito ao provento','Cerca de 4,3 pontos da queda são o próprio provento'],
['27/11','Trabuco aceita convite para o Ministério da Fazenda','Nova troca no conselho'],
['18/12','Alexandre Glüher assume a presidência do conselho','Terceiro presidente do ano'],
['22/12','BRAP4 fecha a R$ 14,82, mínima do ano','Segue a Vale, com desconto maior'],
]) }}

## 3. A ação: a Vale com um passo a mais

<div class="fig" markdown="1">
BRAP4, VALE3 e Ibovespa, com a entrada da carteira = 100

{{ linhas_tempo([('BRAP4', indice('BRAP4', 20.08), LARANJA), ('VALE3', indice('VALE3', 72.38), AZUL), ('Ibovespa', indice('IBOV', 160539), CINZA)], [('2026-02-03',1),('2026-03-03',2),('2026-04-29',3),('2026-10-26',4),('2026-11-12',5),('2026-11-24',6),('2026-12-14',7)], h=195) }}
<p class="nota">Base: preços de entrada do Monitor, fechamentos de 02/01/2026. Sem proventos. Fonte: Yahoo Finance, até 23/12/2026.</p>
</div>

{{ b.movimentos([['2026-02-03','VALE3 subiu '~dia('VALE3','2026-02-03')~'; não localizei causa'],['2026-03-03','VALE3 variou '~dia('VALE3','2026-03-03')],['2026-04-29','VALE3 variou '~dia('VALE3','2026-04-29')],['2026-10-26','Segundo turno; VALE3 subiu '~dia('VALE3','2026-10-26')~' com o dólar'],['2026-11-12','Primeiro dia sem direito a R$ 0,84 de proventos'],['2026-11-24','VALE3 variou '~dia('VALE3','2026-11-24')~': China, Guiné e custos'],['2026-12-14','VALE3 variou '~dia('VALE3','2026-12-14')]]) }}

Quase todo grande movimento da Bradespar é um movimento da Vale. A exceção conta a história do ano: em 26 de outubro, a Vale subiu 4,0%, e a Bradespar, só {{ dia('BRAP4','2026-10-26') }}. Num dia de fuga de risco no Brasil, o mercado quis a exportadora, não a holding brasileira que a possui.

{{ b.setor() }}

## 4. O desconto: a conta principal desta empresa

{{ b.tabela('Exercício: quanto vale o que a Bradespar tem', ['Passo','Conta','R$ milhões'], [
['Ações da Vale','163,35 milhões × R$ '~num(PV),num(nv*PV,0)],
['Caixa de setembro, já sem os R$ 321 mi pagos em 23/11','515 − 321',num(cx,0)],
['**Valor líquido dos ativos**','',num(anav,0)],
['Valor de mercado da Bradespar','ON a R$ '~num(P3)~' e PN a R$ '~num(P),num(vm(),0)],
['**Desconto**','1 − '~num(vm(),0)~' ÷ '~num(anav,0),num(desc*100,1)~'%']],
'Cálculo próprio, em 23/12/2026. Supõe que a Vale não pagou nada à holding depois de setembro e não desconta os processos. A empresa publica o próprio cálculo no boletim mensal.') }}

<div class="fig" markdown="1">
Desconto da Bradespar sobre o valor dos ativos, em %

{{ colunas(['Média 2024','Média 2025','15/10/26','30/10/26','13/11/26','23/12/26'], [('Desconto', [28.8,33.2,33.2,34.1,36.9,(desc*100)|round(1)])], casas=1, h=160, destaque=[5]) }}
<p class="nota">Fontes: boletins da Bradespar, conforme Visno Invest e Investir e Coçar; 23/12, cálculo próprio.</p>
</div>

**De onde vem um desconto de holding?** De quatro lugares: as despesas da própria holding, o imposto que ela pagaria se vendesse o ativo, a falta de controle do minoritário sobre a distribuição e os riscos que só ela carrega. As despesas são pequenas, R$ 32,9 milhões em nove meses, ou menos de 0,5% do ativo por ano. Por isso o último item parece pesar mais.

{% set perda = 3020+820 %}
{{ b.tabela('Exercício: e se os processos fossem perdidos por inteiro', ['','R$ milhões'], [
['Valor líquido dos ativos',num(anav,0)],
['Ação da Litel, valor citado pela imprensa','−3.020'],
['Disputa fiscal no Carf, valor citado pela imprensa','−820'],
['Valor no pior caso',num(anav-perda,0)],
['Valor de mercado atual',num(vm(),0)],
['Desconto ou prêmio nesse caso',pct(vm()/(anav-perda)-1,1)]],
'Cálculo próprio. Os valores dos processos vêm de um único artigo de opinião (Tsumoney, abril de 2026) e não foram conferidos no Formulário de Referência. Não inclui imposto sobre eventual venda de ações para pagar.') }}

Se esses valores estiverem certos, **o mercado já embute no preço quase toda a perda possível.** Se a Bradespar ganhar, o desconto tende a cair. Se perder tudo, a ação não estaria barata hoje. É uma aposta jurídica dentro de uma aposta em minério.

## 5. Resultado

<div class="dois" markdown="1">
<div class="fig" markdown="1">
Lucro líquido por trimestre, R$ milhões

{% set q = ['4T24','1T25','2T25','3T25','4T25','1T26','2T26','3T26'] %}{% set lq = [] %}{% for x in q %}{% set _ = lq.append(v('trimestre:'~x,'lucro_liquido')) %}{% endfor %}
{{ colunas(q, [('Lucro', lq)], casas=0, w=250, h=150, cor_neg=LARANJA) }}
</div>
<div class="fig" markdown="1">
Lucro da Vale atribuído aos acionistas, R$ bilhões

{{ colunas(['4T25','1T26','2T26','3T26'], [('Vale', [-21.0,10.0,6.8,6.4])], casas=1, w=250, h=150, cor_neg=LARANJA) }}
</div>
</div>
<p class="nota">Fonte: DFP e ITR das duas empresas (CVM), via base fundamentalista.</p>

{% set linhas = [] %}{% for n,l in [('Resultado das operações (equivalência menos despesas)','ebit'),('Resultado financeiro','resultado_financeiro'),('Imposto de renda e CSLL','ir_cs'),('**Lucro líquido**','lucro_liquido')] %}{% set _ = linhas.append([n,mi(v('9M25',l)),mi(v('9M26',l)),varia(v('9M26',l),v('9M25',l)),mi(v('trimestre:3T25',l)),mi(v('trimestre:2T26',l)),mi(v('trimestre:3T26',l))]) %}{% endfor %}
{{ b.tabela('Demonstração do resultado, em R$ milhões', ['','9M25','9M26','Variação','3T25','2T26','3T26'], linhas, 'Fonte: ITR individual (CVM), via base fundamentalista. A empresa não tem receita de vendas; não há lucro bruto nem margem.') }}

**Confira a conta você mesma.** O lucro da Vale atribuído aos acionistas no 3T26 foi de R$ 6.436 milhões. Vezes 3,84%, dá R$ {{ num(6436*0.0384,0) }} milhões. A equivalência publicada foi de R$ 250,5 milhões. É essa a mecânica inteira do resultado.

O prejuízo de R$ {{ num(-v('trimestre:4T25','lucro_liquido'),0) }} milhões no 4T25 também veio de lá: reflete o prejuízo da Vale com a baixa de níquel e de créditos fiscais. As despesas de pessoal e administrativas foram de R$ 13,0 milhões no 3T26, contra cerca de R$ 8 milhões um ano antes. Subiram muito em percentual e quase nada diante do ativo.

## 6. Balanço

{{ b.balanco('Balanço individual. "Investimentos" é a participação na Vale pelo valor contábil.') }}

{{ b.indices({'liq_corrente':'sobra caixa para tudo que vence em um ano','liq_geral':'idem','endiv_geral':'praticamente sem passivo','dl_ebitda':'negativa: tem caixa, não dívida','roe':'inclui o prejuízo do 4T25','roic':'idem','lpa':'reduzido pelo 4T25','vpa':'patrimônio a valor contábil'}, 'Margens, giro e ciclo não se aplicam: não há receita.') }}

**O que o balanço não mostra.** A participação aparece pelo valor contábil, que segue o patrimônio da Vale, e não pelo preço de bolsa. E os processos classificados como perda **possível** ficam fora do balanço, só em nota explicativa. Pela regra contábil, provisão só é obrigatória quando a perda é **provável**. Balanço limpo não é o mesmo que risco zero.

**Auditor.** A Baker Tilly 4Partners revisou o 3T26 sem ressalva.

## 7. Caixa e proventos

{{ b.caixa('O caixa operacional da holding são os dividendos e JCP que ela recebe da Vale.') }}

Em nove meses, entraram R$ {{ num(v('9M26','fco'),0) }} milhões e saíram R$ {{ num(v('9M26','dividendos_pagos'),0) }} milhões. O caixa cresceu para R$ 515 milhões, e boa parte foi paga em 23 de novembro.

{{ b.tabela('Proventos por ação BRAP4', ['Pagamento','Tipo','R$ por ação, bruto'], [['24/11/2025','JCP','0,81'],['30/12/2025','Dividendo','0,66'],['13/03/2026','Dividendo e JCP','0,89'],['23/11/2026','Dividendo e JCP','0,84']], 'Fontes: Investir e Coçar; Investidor10. O JCP tem 17,5% de imposto retido, segundo a mesma fonte.') }}

Em 2026, o acionista da preferencial recebeu R$ {{ num(0.2102+0.6753+0.1997+0.6438,2) }} brutos por ação, ou {{ pct((0.2102+0.6753+0.1997+0.6438)/entrada,1,False) }} do preço de entrada. Somado à queda do preço, o ano fecha perto de {{ pct(P/entrada-1+(0.2102+0.6753+0.1997+0.6438)/entrada,0) }}. **Dividendo alto suaviza a perda, mas não a transforma em ganho.**

## 8. Preço

{{ b.multiplos('O P/L usa o lucro de 12 meses, que inclui o prejuízo do 4T25.') }}

Para a Bradespar, P/L e EV/EBITDA dizem pouco. Os dois números que importam são o desconto da seção 4 e o preço da Vale. Por isso, qualquer opinião sobre BRAP4 começa por uma opinião sobre VALE3 (veja o relatório da Vale, nesta mesma série). Não localizei relatórios de corretoras sobre a Bradespar em 2026.

## 9. Controvérsias

- **Litel.** A ação trata de uma cobrança entre antigos sócios da Vale. Em 16 de outubro, o STJ anulou o julgamento do tribunal do Rio sobre os embargos apresentados pela Bradespar e mandou julgá-los de novo. A decisão ainda admite recurso ({{ b.fonte('Acionista, 19/10', u.ac) }}). A {{ b.fonte('Tsumoney', u.ts) }} estima a causa em R$ 3,02 bilhões e diz que a companhia a classifica como perda possível.
- **Carf.** Disputa de cerca de R$ 820 milhões, segundo a mesma fonte, sobre a dedução fiscal de uma indenização de R$ 1,42 bilhão paga em 2019 à Elétron. Não localizei a situação atual.
- **Trocas no conselho.** O executivo que presidia o conselho saiu para chefiar o Ministério da Fazenda a partir de 2027. Deixou o cargo antes da posse. Registro o fato por causa da frequência das trocas, sem apontar irregularidade.

## 10. Diagnóstico e o que falta para fechar 2026

{{ b.regua({'roic':'Prejuízo da Vale no 4T25 ainda no cálculo','dl_ebitda':'Não tem dívida','liq_corrente':'Caixa muito maior que as contas','retorno':'Vale em queda e desconto maior'}, 'Regular', 'Sem irregularidade, mas com processos grandes e três presidentes do conselho') }}

{{ b.lados(['Nenhuma dívida e despesa baixa.','Mais ações da Vale por real investido.','Preferencial com 10% mais dividendo.','Resolução dos processos poderia reduzir o desconto.'],
['Um único ativo, ligado ao minério de ferro.','Processos bilionários sem provisão.','Nenhum plano encontrado para reduzir o desconto.','Minoritário não controla a distribuição.']) }}

### Três cenários para 2027

- **Vale se recupera e o processo anda bem.** Ganho duplo: ativo mais caro e desconto menor.
- **Vale parada e processo indefinido.** O retorno se resume ao dividendo.
- **Derrota no caso Litel.** A holding poderia ter de vender ações da Vale para pagar, com imposto sobre o ganho.

### Ficha para completar com o 4T26

{{ b.tabela('', ['Indicador','4T25','9M26','4T26','2026'], [
['Resultado das operações (R$ mi)',mi(v('trimestre:4T25','ebit')),mi(v('9M26','ebit')),'',''],
['Lucro líquido (R$ mi)',mi(v('trimestre:4T25','lucro_liquido')),mi(v('9M26','lucro_liquido')),'',''],
['Caixa (R$ mi)',mi(v('saldo:2025-12-31','caixa_aplicacoes')),mi(v('saldo:2026-09-30','caixa_aplicacoes')),'',''],
['Proventos declarados (R$ mi)',mi(v('trimestre:4T25','proventos_declarados')),mi(v('9M26','proventos_declarados')),'321 já aprovados',''],
['Desconto sobre os ativos','33,2% (média de 2025)','34,1% (30/10)','','']], 'Fonte: base fundamentalista (CVM) e boletins da empresa.') }}

**Perguntas para o fechamento:**

1. Qual é o valor atualizado da ação da Litel nas notas da DFP?
2. O Carf decidiu a disputa de R$ 820 milhões?
3. Quanto a Vale declarou no fim do ano e quanto cabe à Bradespar?
4. O desconto de dezembro ficou acima da média de 2025, como a conta indica?
5. O novo conselho falou em recompra ou em distribuição de ações da Vale?

{{ b.indicacao('A Bradespar é uma forma indireta de acompanhar a Vale, com mais dividendo e um risco jurídico próprio. O acompanhamento deve se concentrar no desconto, no caso Litel e nos proventos da Vale. A leitura melhoraria com decisão favorável ou provisão definida; pioraria com reclassificação da perda para provável.') }}

## 11. Fontes, critérios e divergências

{{ b.fontes('Baker Tilly 4Partners, sem ressalva', [
['Resultados',[['TradeMap, 3T26',u.tm],['Quartr, 3T26',u.qt],['Investidor10',u.i10]]],
['Desconto e participação',[['Visno Invest, 03/11',u.v1],['Visno Invest, 16/11',u.v2],['Investir e Coçar',u.ic]]],
['Proventos',[['Investir e Coçar',u.ic2],['O Petróleo',u.op]]],
['Processos',[['Acionista, 19/10',u.ac],['Tsumoney, opinião',u.ts]]],
['Conselho',[['Times Brasil, 15/06',u.tb],['Visno Invest, 18/12',u.v3]]]],
['**Valores dos processos:** só uma fonte secundária, de opinião. Conferir no Formulário de Referência antes de usar.',
'**Desconto de dezembro:** uma manchete de 16/12 cita 37,6%. Meu cálculo de 23/12 usa preço e caixa diferentes.',
'**Quartr:** resumo gerado por inteligência artificial; os números usados batem com a base da CVM.',
'**Balanço individual:** a empresa não publica demonstração consolidada com valores.',
'**Fato relevante de 21/12:** localizado apenas o registro, sem conteúdo.']) }}
