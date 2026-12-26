---
empresa: Suzano
titulo: Relatório Anual 2026
subsetor: Papel e celulose
data: 25 de dezembro de 2026. Dados até o 3T26; preços até 23/12/2026
precos_ate: 2026-12-23
---
{% set u = {'rel':'https://s201.q4cdn.com/761980458/files/doc_financials/2026/q3/2026-09-ITR_Suzano_PT.pdf','g1':'https://analisa.genialinvestimentos.com.br/acoes/suzb3/Suzano-SUZB3--Resultado-do-3T26-Em-Linha-O-Arbex-Compensa-o-Custo-Maior/','g2':'https://analisa.genialinvestimentos.com.br/acoes/SUZB3/Suzano-SUZB3---Tematica-Estimativas-Maiores-Elevam-o-Alvo-Compra-Segue/','bp':'https://bpmoney.com.br/negocios/empresas-na-bolsa/suzano-suzb3-lucro-2-08-bilhoes-3t26-custo-celulose/','ic':'https://investirecocaresocomecar.com.br/suzb3-3t26-arbex-margem/','mi':'https://melhorinvestimento.net/noticias/lucro-da-suzano-suzb3-3t26','mi2':'https://melhorinvestimento.net/noticias/acoes-exportadoras-caem-dolar-trabuco','mt':'https://www.moneytimes.com.br/suzano-suzb3-reporta-lucro-liquido-de-r-21-bilhoes-no-3t26-avanco-de-6-pads/','bb':'https://investalk.bb.com.br/noticias/mercado/SUZB3-bb-analisa-o-resultado-do-3T26','xp':'https://conteudos.xpi.com.br/acoes/relatorios/suzano-suzb3-todas-as-atencoes-voltadas-para-a-integracao-da-arbex-seguida-pela-desalavancagem-revisao-do-3t26/','rp':'https://ricoaospoucos.com.br/artigos/por-que-suzb3-cai-hoje-com-o-preco-da-celulose-mais-alto-dez-2026','r4':'https://s201.q4cdn.com/761980458/files/doc_news/2026/02/Release/Release-de-Resultados_4T25_PT.pdf'} %}
{% set P = preco('SUZB3') %}{% set L = 'ltm:3T26' %}{% set vmb = vm()/1000 %}
{% set S26 = 'saldo:2026-09-30' %}

# Suzano em 2026: comprou lenço de papel e mais uma camada de dívida

<p class="lide">A maior produtora de celulose do mundo resolveu ficar mais perto do consumidor. Comprou 51% do negócio global de papéis da Kimberly-Clark, bateu recorde de receita e viu a dívida subir de novo. O lucro de R$ 8,2 bilhões impressiona, mas quase metade do resultado antes de impostos veio do câmbio e dos derivativos, e não das fábricas.</p>

{{ b.kpis([[pct(P/entrada-1,1),'SUZB3 no ano, de R$ ' ~ num(entrada) ~ ' para R$ ' ~ num(P)],
['+36%','de receita no 3T26, com a entrada da Arbex'],
['34%','de margem EBITDA ajustada, contra 43% um ano antes'],
['3,7x','dívida líquida sobre EBITDA, em dólar']]) }}

### O ano em seis conclusões

1. **A Suzano mudou de perfil.** A **Arbex**, sociedade com a Kimberly-Clark, entrou no balanço em 1º de julho e trouxe papel higiênico, lenços e toalhas.
2. **Cresceu em receita e perdeu margem.** Produto de consumo vende mais estável, mas ganha menos por real vendido que a celulose.
3. **O lucro depende do dólar.** O resultado financeiro somou R$ {{ bi(v('9M26','resultado_financeiro')) }} bilhões positivos em nove meses, quase tanto quanto o operacional.
4. **A operação piorou.** O EBIT caiu {{ num((1-v('9M26','ebit')/v('9M25','ebit'))*100,0) }}% em nove meses.
5. **O custo escapou da meta.** A orientação de R$ 800 por tonelada subiu para cerca de R$ 825.
6. **A ação foi uma proteção contra o risco Brasil.** Subiu 10,1% no dia em que a bolsa caiu 13,9%.

{{ b.leitura('A Suzano é uma empresa excelente em produzir celulose barata e um investimento difícil de ler. O câmbio mexe na receita, no custo e na dívida ao mesmo tempo, em direções opostas. Minha recomendação de leitura é simples: ignore o lucro líquido trimestral e acompanhe EBITDA, custo por tonelada e dívida em dólar. Por esses três, 2026 foi um ano de investimento, não de colheita. A Arbex só terá valido a pena se a margem subir e a dívida cair em 2027.') }}

## 1. A empresa: eucalipto, celulose e agora banheiro e cozinha

A Suzano planta eucalipto e o transforma em **celulose de fibra curta**, matéria-prima de papéis. Exporta quase tudo, em dólar. O eucalipto cresce rápido no Brasil, e por isso ela está entre as produtoras de menor custo do mundo.

{{ b.tabela('De onde veio o EBITDA ajustado do 3T26', ['Negócio','EBITDA (R$ mi)','Em um ano','O que explica'], [
['Celulose','4.805','+5%','Preço 13% maior em dólar'],['Bens de consumo, com a Arbex','803','R$ 83 mi no 3T25','R$ 694 milhões vêm da Arbex'],['Papel e embalagens','277','−48%','Problemas na fábrica de Pine Bluff, nos EUA'],['**Consolidado**','**5.674**','**+9%**','A Genial cita R$ 210 mi de vendas internas ainda eliminadas']],
'Fontes: ITR e release do 3T26; Genial. A soma dos negócios passa do consolidado por causa de eliminações entre eles.') }}

**Um cuidado com os 51%.** A Suzano soma 100% da receita, do EBITDA e da dívida da Arbex, mas só 51% do lucro é dela. A parte da sócia aparece como participação de não controladores, que passou de R$ {{ num(v('saldo:2026-06-30','nao_controladores'),0) }} milhões para R$ {{ num(v(S26,'nao_controladores'),0) }} milhões.

## 2. Linha do tempo de 2026

{{ b.linha_tempo([
['11/02','SUZB3 sobe 13,3%','Maior alta diária do ano, em torno do resultado do 4T25'],
['26/02','Fecha a R$ 58,98, máxima do ano','Quatro meses depois, faria a mínima'],
['1T26','Lucro de R$ 4,3 bi','Dólar em queda reduz a dívida em reais'],
['29/06','Fecha a R$ 39,68, mínima do ano','Real forte reduz a receita esperada'],
['01/07','Começa a consolidar a Arbex','Desembolso de US$ 1,3 bi e US$ 0,9 bi de dívida herdada'],
['26/10','SUZB3 sobe 10,1% com a disparada do dólar','A exportadora vira refúgio'],
['05/11','3T26: receita recorde de R$ 16,5 bi. Eleva a meta de custo do ano','Resultado perto do esperado; custo pior'],
['27/11','Dólar recua de R$ 5,74 para perto de R$ 5,53. SUZB3 cai 5,3%','O refúgio funciona nos dois sentidos'],
['01/12','Reajusta a celulose: US$ 20 a mais na China e US$ 50 na Europa','Oferta menor na Ásia'],
['02/12','Informa que cada R$ 0,10 no dólar vale R$ 670 mi de EBITDA','Dá a medida da dependência cambial'],
]) }}

## 3. A ação: um dólar com fábrica

{{ b.acao([('2026-02-11',1),('2026-04-07',2),('2026-06-26',3),('2026-10-05',4),('2026-10-26',5),('2026-11-12',6),('2026-11-27',7)]) }}

{{ b.movimentos([['2026-02-11','Período do resultado do 4T25; não confirmei o gatilho. Klabin também subiu'],['2026-04-07','Não localizei causa'],['2026-06-26','Não localizei causa'],['2026-10-05','Primeiro turno: real se fortalece, e a exportadora perde'],['2026-10-26','Segundo turno: dólar vai de R$ 5,04 a R$ 5,50'],['2026-11-12','Não localizei causa'],['2026-11-27','Dólar cai após a indicação do novo ministro da Fazenda']]) }}

Compare os itens 4 e 5. Quando a bolsa subiu 7,7%, a Suzano caiu. Quando a bolsa despencou, ela subiu. O beta de {{ num(ind('ltm','LTM 3T26','beta'),2) }} é o menor da carteira. **Ação com beta baixo reduz a oscilação do conjunto, mesmo que ela sozinha oscile bastante.**

{{ b.setor() }}

## 4. Operação: preço ajudou, custo e câmbio não

{{ b.tabela('Indicadores operacionais', ['','3T25','2T26','3T26','Em um ano'], [
['Vendas de celulose (milhões de t)','3,23','2,96','3,19','−1%'],
['Preço líquido de exportação (US$/t)','~523','~603','591','+13%'],
['Custo caixa sem paradas (R$/t)','801','843','825','+3%'],
['EBITDA ajustado (R$ bi)','5,20','4,70','5,67','+9%'],
['Margem EBITDA ajustada','43%','41%','34%','−9 p.p.']],
'Fontes: ITR e release do 3T26; BPMoney. "~": cálculo próprio pelas variações informadas.') }}

{{ b.tabela('Exercício: o que R$ 0,10 a mais no dólar faz com a Suzano', ['Efeito','Conta','Resultado'], [
['Sobre a dívida, na hora','US$ 14,7 bi × R$ 0,10','R$ 1,47 bi a mais de dívida'],
['Sobre o EBITDA, em um ano','Sensibilidade informada pela empresa','R$ 0,67 bi a mais'],
['Tempo para compensar','1,47 ÷ 0,67','pouco mais de dois anos'],
['Efeito na alavancagem em reais','EBITDA e dívida sobem juntos','quase neutro no longo prazo']],
'Cálculo próprio. Sensibilidade de R$ 670 milhões: apresentação da companhia de 02/12, citada pela Genial.') }}

**É aqui que muita gente se confunde.** Quando o dólar sobe, a dívida em reais cresce imediatamente e o balanço mostra perda. O ganho de receita vem aos poucos. Por isso a empresa pode ter prejuízo contábil num trimestre que, na prática, a deixou melhor. Foi o que aconteceu em 2024. Em 2026, vale o contrário: **o lucro de nove meses veio de um dólar que caiu, e isso não ajuda a operação.**

**A Arbex ainda não provou nada.** O negócio de consumo teve receita de R$ 5,0 bilhões e, depois da depreciação, prejuízo operacional de R$ 121 milhões no trimestre ({{ b.fonte('Investir e Coçar', u.ic) }}). O plano de eficiência começa no 4T26.

## 5. Resultado

{{ b.trimestres(1) }}

{{ b.dre('A Arbex entra na conta a partir do 3T26; por isso a receita não é comparável com a de um ano antes.') }}

{% set op = v('9M26','ebit')*0.66 %}
{{ b.tabela('Exercício: o lucro sem o câmbio e os derivativos', ['Nove meses','2025','2026','Variação'], [
['Lucro líquido reportado (R$ mi)',num(v('9M25','lucro_liquido'),0),num(v('9M26','lucro_liquido'),0),varia(v('9M26','lucro_liquido'),v('9M25','lucro_liquido'))],
['EBIT (R$ mi)',num(v('9M25','ebit'),0),num(v('9M26','ebit'),0),varia(v('9M26','ebit'),v('9M25','ebit'))],
['EBIT menos imposto de 34% (R$ mi)',num(v('9M25','ebit')*0.66,0),num(op,0),varia(v('9M26','ebit'),v('9M25','ebit'))]],
'Cálculo próprio. A última linha é o resultado da operação antes de qualquer custo de dívida. O lucro recorrente de verdade seria menor, pois ainda faltaria pagar os juros.') }}

No 3T26, a empresa registrou ganho de R$ 2,5 bilhões em derivativos, quase todo de marcação a mercado, segundo a {{ b.fonte('Genial', u.g1) }}. **Marcação a mercado** é a atualização do valor de um contrato que ainda não venceu. É lucro no papel, que pode sumir no trimestre seguinte.

## 6. Balanço

{{ b.balanco('A Arbex aumentou imobilizado, intangível, fornecedores e estoques no 3T26.') }}

{{ b.indices({'liq_corrente':'confortável','endiv_geral':'sete de cada dez reais são de terceiros','dl_ebitda':'EBITDA tem só um trimestre de Arbex','margem_ebitda':'cairá mais com um ano inteiro de Arbex','margem_liquida':'depende do câmbio','roe':'inflado por ganho cambial','roic':'metade do nível de 2023','lpa':'idem ao ROE','vpa':'sobe com o ganho cambial'}) }}

O retorno sobre o capital, de {{ pct(ind('ltm','LTM 3T26','roic'),1,False) }}, é o número que mais merece atenção. A fábrica de Ribas do Rio Pardo e a Arbex aumentaram o capital investido. O lucro operacional ainda não acompanhou. ROE de {{ pct(ind('ltm','LTM 3T26','roe'),0,False) }} e ROIC de 5% na mesma empresa mostram o tamanho do efeito financeiro.

**Auditor.** A PwC revisou o 3T26 sem ressalva.

## 7. Caixa e dívida

{{ b.caixa('"Outros invest." inclui a compra da participação na Arbex.') }}

A operação pagou o investimento e deixou R$ {{ bi(v('9M26','fco')-v('9M26','capex')) }} bilhões em nove meses. A aquisição consumiu mais do que isso, e a dívida líquida subiu.

{{ b.divida('A empresa acompanha a dívida em dólar: US$ 14,7 bilhões e 3,7x o EBITDA; com um ano inteiro de Arbex, 3,4x.',0) }}

**A meta e a distância.** A empresa promete US$ 11 bilhões de dívida e menos de 2,5x em 2027 ou 2028, sem contar a Arbex. Saindo de US$ 14,7 bilhões, precisaria reduzir perto de US$ 3,7 bilhões, embora os dois números não sejam totalmente comparáveis. Com caixa livre próximo de R$ 2,6 bilhões por trimestre, ou US$ 0,5 bilhão, levaria cerca de sete trimestres. É possível, se nada piorar e se não houver outra compra.

## 8. Preço

{{ b.multiplos('') }}

O P/L de {{ num(hoje('p_l'),1) }}x parece baixo porque o lucro inclui o ganho cambial. O EV/EBITDA, de {{ num(hoje('ev_ebitda'),1) }}x, é mais confiável e está no mesmo nível dos últimos anos. **O mercado não está pagando pela Arbex, nem punindo por ela.**

{{ b.tabela('Preços-alvo encontrados', ['Casa','Data','Alvo','Visão da casa'], [['Genial','15/12','R$ 69,50','Compra'],['Mediana de 17 casas, segundo a Genial','08/12','R$ 66,00','n.d.'],['BTG Pactual','até 01/12','R$ 70,00','Compra']], 'Fontes: Genial; Rico aos Poucos. São opiniões das casas, não deste relatório.') }}

A própria Genial mostra a fragilidade desses alvos. Com dólar de R$ 5,73 constante, o valor dela cairia para R$ 56. Com o dólar em R$ 5,50, para R$ 50, abaixo do preço de quando escreveu. **O alvo da Suzano é, no fundo, uma previsão de câmbio.**

## 9. Controvérsias

- **Compra grande com dívida alta.** A Arbex adiou a queda da dívida que o mercado esperava depois da fábrica de Ribas. A empresa argumenta que o negócio estabiliza os resultados.
- **Qualidade do lucro.** Não há irregularidade em registrar ganho com derivativos. O problema é usá-lo para avaliar a gestão.
- **Metas revistas.** O custo caixa ficou acima da orientação original, em parte por dólar e petróleo mais altos que o previsto.
- Não localizei investigação, multa relevante ou escândalo envolvendo a empresa em 2026 nas fontes lidas.

## 10. Diagnóstico e o que falta para fechar 2026

{{ b.regua({'cresc_receita':'Um trimestre de Arbex ajudou','margem_ebitda':'Celulose de baixo custo','roic':'Capital cresceu mais que o lucro','dl_ebitda':'Aquisição','liq_corrente':'Caixa amplo','retorno':'Segue o dólar'}, 'Forte', 'Sem controvérsia localizada; metas claras, ainda que revistas') }}

{{ b.lados(['Entre os menores custos de celulose do mundo.','Receita em dólar protege a carteira.','Consumo pode suavizar o ciclo.','Dívida de longo prazo e caixa alto.'],
['Dívida subiu em vez de cair.','Margem menor com a Arbex.','Lucro líquido pouco informativo.','Integração complexa em vários países.']) }}

### Três cenários para 2027

- **Dólar perto de R$ 5,50 e celulose em alta.** Mais caixa e dívida em queda. O custo indicado pela empresa, de R$ 787 por tonelada, ajuda.
- **Real forte e celulose estável.** Lucro contábil alto e operação fraca, como no primeiro semestre de 2026.
- **Excesso de oferta de celulose.** A Arbex amortece uma parte, mas a dívida para de cair.

### Ficha para completar com o 4T26

{{ b.ficha([['Dívida líquida (US$ bi)','n.d.','14,7'],['Custo caixa sem paradas (R$/t)','n.d.','825 (3T26)']], 'Dívida e custo: ITR e release do 3T26.') }}

**Perguntas para o fechamento:**

1. A dívida líquida terminou o ano abaixo de US$ 14 bilhões, como prometido?
2. O custo caixa do ano ficou em R$ 825?
3. A Arbex teve lucro operacional no 4T26?
4. Quanto do lucro do trimestre veio de câmbio e derivativos?
5. Pine Bluff voltou ao normal?

{{ b.indicacao('A Suzano funciona na carteira como exposição ao dólar e à celulose, com dívida elevada. O acompanhamento deve se concentrar no custo por tonelada, na margem da Arbex e na dívida em dólar. A leitura melhoraria com dívida abaixo de 3x; pioraria com real forte e celulose em queda ao mesmo tempo.') }}

## 11. Fontes, critérios e divergências

{{ b.fontes('PwC, sem ressalva', [
['Resultados',[['ITR e release do 3T26',u.rel],['BPMoney',u.bp],['Genial, 3T26',u.g1],['BB Investimentos',u.bb],['XP',u.xp],['Money Times',u.mt],['Melhor Investimento',u.mi],['Investir e Coçar',u.ic],['Release do 4T25',u.r4]]],
['Câmbio, preço e alvos',[['Genial, 15/12',u.g2],['Melhor Investimento, 27/11',u.mi2],['Rico aos Poucos, 01/12',u.rp]]]],
['**Preço da celulose no 3T26:** US$ 591 é o preço de exportação, e US$ 588, o de todas as vendas. As duas fontes estavam certas.',
'**Dívida líquida:** R$ 76,3 bilhões (empresa) e R$ 76,7 bilhões (base da CVM).',
'**Capex do 3T26:** R$ 7,3 bilhões com a compra da Arbex (BB) ou R$ 2,9 bilhões sem ela (XP). A base da CVM traz R$ 2,7 bilhões.',
'**Caixa livre do 3T26:** R$ 2,6 bilhões no critério ajustado da empresa, antes de expansão e dividendos, ou cerca de R$ 1,7 bilhão (XP). Com a compra da Arbex, foi negativo em R$ 3,0 bilhões.',
'**1T26:** o lucro de R$ 4,3 bilhões vem da base da CVM; não localizei cobertura detalhada.',
'**Release:** lido em 25/12/2026. Confirmou receita, EBITDA, custo, dívida e alavancagem. No 2T26, a alavancagem era de 3,3x em reais e 3,4x em dólar.']) }}
