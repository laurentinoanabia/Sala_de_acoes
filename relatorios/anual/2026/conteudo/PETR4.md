---
empresa: Petrobras
titulo: Relatório Anual 2026
subsetor: Petróleo, gás e biocombustíveis
data: 25 de dezembro de 2026. Dados até o 3T26; preços até 23/12/2026
precos_ate: 2026-12-23
---
{% set u = {
'sec':'https://www.sec.gov/Archives/edgar/data/1119639/000129281426005252/pbrrmf3q26usd_6k.htm',
'mt':'https://www.moneytimes.com.br/o-ano-em-que-tudo-deu-certo-para-petrobras-petr4-por-que-as-acoes-da-petroleira-saltaram-cerca-de-40-em-2026-bdap/',
'ac1':'https://acionista.com.br/petrobras-petr4-alta-2026/','op':'https://opetroleo.com.br/petrobras-petr4-despenca-na-bolsa-acoes-ficaram-baratas-ou-ainda-podem-cair-mais/',
'ce':'https://cenarioenergia.com.br/2026/11/11/petrobras-lucra-r-398-bilhoes-no-3t26-e-eleva-projecao-de-producao-para-ate-34-milhoes-de-boed/',
'ac2':'https://acionista.com.br/petrobras-petr4-recordes-no-3t26/','en':'https://economicnewsbrasil.com.br/2026/11/11/lucro-petrobras-terceiro-trimestre-2026/',
'bl':'https://www.bloomberglinea.com.br/negocios/petrobras-eleva-investimentos-a-us-122-bi-apos-alta-do-petroleo/','ac3':'https://acionista.com.br/petrobras-petr4-aprova-plano-de-us-122-bi-ate-2031/',
'dc':'https://diariodocomercio.com.br/economia/petrobras-investimentos-dividendos/','cm':'https://www.correiodamanha.com.br/colunistas/paulo-cappelli/2026/11/336964-tcu-alerta-para-risco-de-uso-politico-da-petrobras-no-governo-lula.html',
'tcu':'https://portal.tcu.gov.br/imprensa/noticias/tribunal-de-contas-da-uniao-avalia-indicadores-financeiros-da-petrobras','tb':'https://timesbrasil.com.br/brasil/tcu-adia-por-30-dias-analise-sobre-politica-de-precos-da-petrobras/',
'nc':'https://www.novacana.com/noticias/magda-chambriard-equilibra-efeitos-guerra-combustiveis-objetivos-petrobras-220426','im8':'https://www.infomoney.com.br/?p=3284289','im27':'https://www.infomoney.com.br/?p=3427088'} %}
{% set P = preco('PETR4') %}{% set P3 = preco('PETR3') %}
{% set L = 'ltm:3T26' %}

# Petrobras em 2026: ano recorde, com a conta política no fim

<p class="lide">Produção recorde encontrou petróleo caro, e a Petrobras lucrou em nove meses mais do que em todo o ano de 2025. A ação chegou a quase dobrar. Depois vieram o segundo turno, um plano de investimentos maior e a dúvida de sempre: quanto desse caixa chega ao acionista. Quase um terço do preço evaporou desde outubro.</p>

{{ b.kpis([[pct(P/entrada-1,1), 'PETR4 no ano, de R$ ' ~ num(entrada) ~ ' para R$ ' ~ num(P) ~ '. PETR3: ' ~ pct(dict(retornos())['PETR3']/100,1)],
['R$ ' ~ bi(v('9M26','lucro_controladores')) ~ ' bi', 'lucro em nove meses, contra R$ ' ~ bi(v('anual:2025','lucro_controladores')) ~ ' bi em todo o ano de 2025'],
['3,51 mi', 'de barris de óleo equivalente por dia no 3T26, recorde da companhia'],
[num(ind('ltm','LTM 3T26','dl_ebitda'),2) ~ 'x', 'dívida líquida sobre EBITDA de 12 meses, contra ' ~ num(ind('anual','2024','dl_ebitda'),2) ~ 'x no fim de 2024']]) }}

### O ano em seis conclusões

1. **O resultado veio de volume e de preço, juntos.** A produção de óleo subiu 12% em um ano, e o barril, 40%. É a melhor combinação possível, e só a primeira metade depende da empresa.
2. **O lucro reportado conta menos do que a operação.** No 3T26, R$ 8,1 bilhões de eventos exclusivos separam o lucro reportado (R$ 39,75 bilhões) do ajustado (R$ 47,9 bilhões).
3. **O caixa é real.** O caixa operacional de nove meses foi de R$ {{ bi(v('9M26','fco')) }} bilhões, mais do que o dobro do capex.
4. **O endividamento caiu pelo lado certo.** A dívida líquida recuou R$ {{ bi(v('saldo:2025-12-31','divida_liquida')-v('saldo:2026-09-30','divida_liquida')) }} bilhões no ano e o EBITDA cresceu.
5. **O novo plano gasta mais.** São US$ 122 bilhões de 2027 a 2031, 12% acima do anterior, com dividendos ordinários previstos de US$ 55 a 60 bilhões.
6. **O risco político voltou ao preço.** Troca no conselho, demissão de diretor e auditoria do TCU sobre a política de preços ocuparam o noticiário tanto quanto os recordes.

{{ b.leitura('A Petrobras de 2026 é uma empresa operacionalmente forte com desconto de governança. O mercado paga poucas vezes o lucro porque duvida de duas coisas: que o petróleo continue nesse nível e que o dinheiro seja distribuído. As duas dúvidas são razoáveis. O que o ano provou foi a capacidade de produzir; o que ele não provou foi a disciplina de capital com petróleo mais barato.') }}

## 1. A empresa e quem manda nela

A Petrobras extrai petróleo e gás, quase tudo no pré-sal, refina e vende combustíveis. É, portanto, **integrada**: quando o barril sobe, a exploração ganha, mas o refino só repassa se a empresa reajustar o preço na bomba. Essa segunda decisão é a mais política da companhia. Desde maio de 2023 ela não segue mais a paridade de importação, isto é, o preço que o produto importado teria no Brasil.

A União controla a empresa com a maioria das ações ordinárias (PETR3). As preferenciais (PETR4) têm prioridade nos dividendos, mas não votam na maior parte dos temas. São {{ num(7442.2/1000,2) }} bilhões de ordinárias e {{ num(5446.5/1000,2) }} bilhões de preferenciais em circulação. Os números contábeis deste relatório valem para as duas.

**O comando mudou no meio da crise.** Em março, com o barril acima de US$ 100, a presidente Magda Chambriard avisou o então presidente do conselho, Bruno Moretti, que os combustíveis precisariam de reajuste. No fim do mês, Moretti foi para o Ministério do Planejamento. Em abril, a assembleia elegeu Guilherme Mello presidente do conselho, e o diretor Claudio Schlosser saiu depois de o presidente Lula criticar um leilão de gás com preço acima da referência ({{ b.fonte('NovaCana, 22/04', u.nc) }}). Um pacote federal de subsídio ao diesel, ao querosene de aviação e ao gás de cozinha aliviou a pressão sobre a empresa.

**Por que importa:** um diretor deixou o cargo por vender gás caro demais, na visão do controlador. Para quem investe, esse é o risco a precificar, e não aparece em nenhum índice de balanço.

## 2. Linha do tempo de 2026

{{ b.linha_tempo([
['Fim de fevereiro','Ataques dos Estados Unidos e de Israel ao Irã; o Brent sai de cerca de US$ 60 para mais de US$ 100','Muda o patamar de receita do ano'],
['Março e abril','Troca no comando do conselho, pacote de subsídios aos combustíveis e saída de um diretor','Mostra como o governo reage ao petróleo caro'],
['08/04','Cessar-fogo de duas semanas: Brent −13,3%, a US$ 94,75','Primeira prova de que o preço era de guerra'],
['Maio','P-79 entra em operação em Búzios','Sustenta o crescimento de volume'],
['19/05','TCU julga as contas de 2024: capex 39% abaixo do plano e dividendos 88% acima','Cobra coerência entre plano e execução'],
['15/06','Acordo inicial entre Estados Unidos e Irã; Brent a US$ 83','PETR4 cai 5,1% no dia'],
['Agosto','Poço Morpho, na costa do Amapá, encontra hidrocarbonetos','Abre nova fronteira, ainda sem reserva provada'],
['23/09','TCU adia por 30 dias o processo sobre a política de preços','Tema segue aberto em plena campanha'],
['05/10','Ação sobe 8,2% após o primeiro turno; valor de mercado recorde, de R$ 751 bi','Mercado antecipa mudança de governo'],
['26/10','Reeleição de Lula: Ibovespa −13,9%; PETR4 −8,2%','Desfaz a aposta eleitoral'],
['10/11','3T26: lucro de R$ 39,75 bi, abaixo do consenso; produção recorde','Guidance de produção sobe'],
['23/11','Plano 2027–2031 de US$ 122 bi e dividendo extraordinário de R$ 15,6 bi','Mais investimento e pagamento pontual no mesmo dia'],
['23/11','TCU aponta “risco do uso político” nos preços e dá 120 dias para rever a norma','Não afirma que houve interferência'],
['23/12','Pagamento do extraordinário, de R$ 1,21 por ação','Alivia o retorno do ano'],
]) }}

## 3. A ação: de R$ 59,68 para R$ {{ num(P) }}

{{ b.acao([('2026-03-02',1),('2026-04-08',2),('2026-06-15',3),('2026-10-05',4),('2026-10-26',5),('2026-11-04',6),('2026-11-26',7)]) }}

{{ b.movimentos([
['2026-03-02','Guerra contra o Irã, iniciada no fim de fevereiro, dispara o petróleo'],
['2026-04-08','Cessar-fogo derruba o Brent em 13,3%'],
['2026-06-15','Acordo inicial entre Estados Unidos e Irã'],
['2026-10-05','Reação ao primeiro turno'],
['2026-10-26','Reação ao segundo turno, com *circuit breaker*'],
['2026-11-04','Queda antes do balanço. Investidor10 cita recuo do petróleo de cerca de 8% no período'],
['2026-11-26','Alta geral da bolsa']]) }}

A ação reagiu a três coisas: ao barril, à eleição e ao plano de investimentos. Em novembro caiu cerca de 21%, com Brent menor, capex maior e dúvida sobre o dividendo extraordinário ({{ b.fonte('O Petróleo', u.op) }}). Repare no movimento 5: no pior dia da bolsa em seis anos, a PETR4 caiu menos que o índice, porque o dólar mais alto favorece quem vende petróleo.

{{ b.setor() }}

## 4. Operação: mais barris, refino cheio

{{ b.tabela('Indicadores operacionais', ['Indicador','3T25','2T26','3T26'], [
['Óleo e LGN (mi de barris/dia)','~2,53','~2,70','2,83'],
['Produção total (mi de boe/dia)','~3,14','~3,34','3,51'],
['Uso da capacidade de refino','n.d.','91%','99%'],
['Brent médio (US$/barril)','69,07','104,52','97,00'],
['Custo de extração (US$/boe)','6,30','6,33','6,12'],
['EBITDA sem eventos exclusivos (R$ bi)','~65,1','~100,6','94,5'],
['Fluxo de caixa livre (R$ bi)','~27,0','~38,6','34,0'],
['Dívida líquida (US$ bi)','59,1','60,4','57,8'],
['Dívida bruta (US$ bi), teto de 75','70,7','70,8','70,0']],
'Fontes: relatório da empresa à SEC; InfoMoney, Suno, Cenário Energia e Economic News Brasil. Custo de extração sem arrendamentos nem participação governamental. "~": cálculo próprio pelas variações informadas. n.d.: não localizado.') }}

A produção cresceu com as plataformas P-78 e P-79, em Búzios, e Alexandre de Gusmão, em Mero. O refino operou a 99% da capacidade, com recorde de diesel (769 mil barris por dia). Num ano de combustível caro, produzir diesel em casa em vez de importar vale muito: protege a margem e reduz a pressão por reajuste. A orientação de produção de 2026 subiu para 3,3 a 3,4 milhões de boe por dia ({{ b.fonte('Cenário Energia, 11/11', u.ce) }}).

**O barril custa US$ 6 ou US$ 23?** As duas respostas estão no mesmo relatório. Tirar o óleo do poço custa US$ 6,12, e no pré-sal, US$ 4,48. Somando o aluguel das plataformas e o que vai para o governo em royalties e participação especial, são US$ 23,36. No 2T26, com o petróleo mais caro, eram US$ 26,56. **Boa parte do custo sobe e desce com o preço, e isso amortece a queda** ({{ b.fonte('Petrobras, relatório à SEC', u.sec) }}).

**Quanto vale um dólar no barril.** Com 2,8 milhões de barris por dia, cada US$ 10 a menos no Brent tira cerca de US$ {{ num(2.8*365*10/1000,0) }} bilhões por ano da receita potencial de óleo, antes de impostos, participações e do efeito no refino. É conta própria, bruta, e serve para dimensionar o risco: o plano da empresa supõe US$ 74 em 2027 e US$ 70 depois, contra os US$ 97 do 3T26.

## 5. Resultado: onde o lucro apareceu

{{ b.trimestres(0) }}

{{ b.dre() }}

A receita de nove meses cresceu {{ num((v('9M26','receita_liquida')/v('9M25','receita_liquida')-1)*100,0) }}%, e o lucro bruto, {{ num((v('9M26','lucro_bruto')/v('9M25','lucro_bruto')-1)*100,0) }}%. Isso se chama **alavancagem operacional**: o custo de tirar um barril do mar quase não muda com o preço, então o aumento cai quase inteiro no lucro. O efeito funciona igual na descida.

O resultado financeiro tirou parte do brilho. Em 2025 a valorização do real havia rendido ganho cambial grande; em 2026 a linha caiu de R$ {{ bi(v('9M25','resultado_financeiro')) }} bilhões para R$ {{ bi(v('9M26','resultado_financeiro')) }} bilhões. Por isso o EBIT subiu {{ num((v('9M26','ebit')/v('9M25','ebit')-1)*100,0) }}% e o lucro, {{ num((v('9M26','lucro_controladores')/v('9M25','lucro_controladores')-1)*100,0) }}%. **O avanço de 2026 é mais operacional do que o de 2025.**

### O refino ganhou mais que o pré-sal em um ano

{{ b.tabela('EBITDA ajustado por segmento, em US$ milhões', ['Segmento','3T25','2T26','3T26','Diferença em um ano'], [
['Exploração e produção','10.922','15.874','12.686','+1.764'],
['Refino, transporte e comercialização','1.269','3.562','5.880','**+4.611**'],
['Gás e energias de baixo carbono','203','419','521','+318'],
['**Consolidado**','**11.728**','**18.615**','**16.703**','**+4.975**']],
'Fonte: relatório da empresa à SEC. A soma passa do consolidado por despesas corporativas e eliminações entre segmentos.') }}

Este quadro muda a leitura do trimestre. O Brent foi 40% maior que no 3T25, mas o segmento que mais acrescentou resultado foi o refino. A exploração até recuou em relação ao 2T26, junto com o barril. Refinar a 99% da capacidade, com diesel caro, explica boa parte. **É um ganho menos seguro que o do pré-sal,** porque depende da margem do combustível, que é o preço mais político da empresa. Não separei quanto veio de estoque comprado mais barato, um efeito comum em refino.

### Os eventos exclusivos do 3T26

A diferença de R$ 8,1 bilhões entre lucro reportado e ajustado inclui R$ 4,2 bilhões de contingências judiciais, R$ 3,6 bilhões da revisão tarifária ligada à venda da TAG e R$ 4,5 bilhões de imposto de exportação ({{ b.fonte('Economic News Brasil, 11/11', u.en) }}). Os itens são brutos e não somam exatamente a diferença, que é líquida de impostos e de ganhos. Um cuidado de analista: imposto de exportação não é “exclusivo” enquanto estiver em vigor. Quem o retira do lucro recorrente melhora a foto.

## 6. Balanço: muito ativo, dívida menor, liquidez apertada por escolha

{{ b.balanco() }}

{{ b.indices({'liq_corrente':'abaixo de 1, comum em petroleiras de caixa previsível','endiv_geral':'cai com o lucro retido','dl_ebitda':'menor desde 2023','margem_ebitda':'volta ao nível de 2023','margem_liquida':'2024 teve perda cambial','roe':'alto, com petróleo caro','roic':'cinco pontos acima de 2024','giro_ativo':'negócio intensivo em capital','ciclo_financeiro':'mais estoque a preço maior','lpa':'quase quatro vezes 2024','vpa':'lucro retido engorda o patrimônio'}) }}

O balanço cresceu pelos lados bons: mais imobilizado (plataformas), mais contas a receber e estoques, que acompanham o preço, e mais patrimônio. A liquidez corrente de {{ num(ind('ltm','LTM 3T26','liq_corrente'),2) }}x deixa a Petrobras em 16º lugar de 19 na carteira, mas é preciso ler com cuidado: uma empresa que gera R$ 60 bilhões de caixa por trimestre não precisa deixar dinheiro parado. **Aqui o índice baixo é escolha, não aperto.** A KPMG revisou os trimestres sem ressalva.

## 7. Caixa e dívida

{{ b.caixa() }}

{{ b.divida('A Petrobras tem compromissos relevantes de arrendamento de plataformas, que ficam fora desta conta e dentro da dívida bruta que ela divulga: dos US$ 70,0 bilhões, US$ 44,3 bilhões são arrendamentos.', 0) }}

De cada R$ 100 de caixa operacional em nove meses, R$ {{ num(v('9M26','capex')/v('9M26','fco')*100,0) }} foram para investimento e R$ {{ num(v('9M26','dividendos_pagos')/v('9M26','fco')*100,0) }} para dividendos pagos. A diferença ajudou a reduzir a dívida. A política distribui 45% do caixa livre quando a dívida bruta está abaixo do teto, de US$ 75 bilhões. Em setembro ela era de US$ 70,0 bilhões: há US$ 5 bilhões de folga, pouco para um plano que prevê investir mais. Foi o que gerou os R$ 15,3 bilhões do 3T26 (R$ 1,19 por ação, em fevereiro e março de 2027).

O TCU lembrou, porém, que em 2024 a empresa investiu 39% menos do que planejou e pagou 88% mais dividendos do que previa, e recomendou margens de tolerância e plano de contingência ({{ b.fonte('TCU, 25/05', u.tcu) }}). Para o acionista, a leitura é ambígua: dividendo que nasce de atraso em obra é antecipação, não eficiência.

## 8. Preço: barata sobre qual lucro?

{{ b.multiplos() }}

O P/L de {{ num(hoje('p_l'),1) }}x parece muito baixo. O problema é o denominador: 12 meses de petróleo de guerra. A tabela troca o lucro e mantém o preço.

{% set vmb = vm()/1000 %}
{{ b.tabela('Exercício: P/L ao preço de hoje, com lucros de anos diferentes', ['Lucro usado','R$ bilhões','P/L'], [
['12 meses até o 3T26', num(v(L,'lucro_controladores')/1000,1), num(vmb/(v(L,'lucro_controladores')/1000),1) ~ 'x'],
['2025', num(v('anual:2025','lucro_controladores')/1000,1), num(vmb/(v('anual:2025','lucro_controladores')/1000),1) ~ 'x'],
['Média de 2024 e 2025', num((v('anual:2025','lucro_controladores')+v('anual:2024','lucro_controladores'))/2000,1), num(vmb/((v('anual:2025','lucro_controladores')+v('anual:2024','lucro_controladores'))/2000),1) ~ 'x'],
['2024 (com perda cambial)', num(v('anual:2024','lucro_controladores')/1000,1), num(vmb/(v('anual:2024','lucro_controladores')/1000),1) ~ 'x']],
'Cálculo próprio. Valor de mercado de 23/12: R$ ' ~ num(vmb,0) ~ ' bilhões, cada classe pelo próprio preço.') }}

**Dividendo implícito no plano.** Os US$ 55 a 60 bilhões de ordinários em cinco anos equivalem a cerca de US$ 11 a 12 bilhões por ano. Ao câmbio de R$ 5,18 (30/09), são {{ num(11*5.18/vmb*100,0) }}% a {{ num(12*5.18/vmb*100,0) }}% do valor de mercado por ano. É conta própria e depende do Brent do plano. O consenso reunido pelo Clube Acionista em 24/12 tem preço médio de R$ 59,87, com intervalo de R$ 22,88 a R$ 89,00 ({{ b.fonte('Acionista', u.ac1) }}). Um intervalo tão largo diz mais do que a média: ninguém sabe qual petróleo usar.

## 9. Controvérsias

- **Política de preços.** Auditoria do TCU noticiada em 23/11 citou “risco do uso político”, questionou o sigilo do método e deu 120 dias para revisar a norma interna. A reportagem registra que a Petrobras se opôs às propostas e que o tribunal **não apontou interferência comprovada** ({{ b.fonte('Correio da Manhã', u.cm) }}). O processo havia sido adiado em setembro ({{ b.fonte('Times Brasil', u.tb) }}).
- **Leilão de gás.** A saída do gerente responsável e do diretor Schlosser depois da crítica presidencial é o caso mais concreto de pressão no ano.
- **Foz do Amazonas.** O poço Morpho custa cerca de US$ 1 milhão por dia e já consumiu US$ 300 milhões ({{ b.fonte('Money Times', u.mt) }}). A licença do Ibama só saiu depois de ser reconsiderada, num processo que passou pelo Conselho Nacional de Política Energética (NovaCana). Não localizei sanção.
- **Braskem.** A Petrobras tem 47% dos votos, elevou o crédito comercial à petroquímica para R$ 2,35 bilhões e pode aportar mais. O valor é pequeno para o seu tamanho, mas é capital fora do negócio principal. O caso está no relatório da Braskem.

## 10. Diagnóstico e o que falta para fechar 2026

{{ b.regua({'cresc_receita':'Preço e volume','margem_ebitda':'Pré-sal tem custo baixo','roic':'Alto para um negócio tão pesado','dl_ebitda':'EBITDA maior e dívida menor','liq_corrente':'Escolha de gestão do caixa','retorno':'Devolveu parte da alta desde outubro'}, 'Regular', 'Contas sem ressalva, mas pressão recorrente do controlador') }}

{{ b.lados(['Produção recorde, com novas plataformas já contratadas.','Refino a 99%, que reduz importação.','Dívida líquida de cerca de uma vez o EBITDA.','Dividendo extraordinário pago e ordinário previsto.'],
['Lucro dependente de um barril que já caiu.','Plano 12% maior, quando o preço suposto é menor.','Preço do combustível decidido sob pressão política.','Imposto de exportação que pode continuar.']) }}

### Três cenários para 2027

- **Brent perto de US$ 74, como no plano.** O lucro cai em relação a 2026, a produção compensa parte e o dividendo ordinário se mantém. É o cenário da própria empresa.
- **Petróleo acima de US$ 90.** Volta a sobrar caixa para extraordinários, mas também volta a pressão sobre o preço na bomba.
- **Petróleo abaixo de US$ 60.** O plano de US$ 122 bilhões disputa dinheiro com o dividendo, e a dívida sobe. É aí que a disciplina será testada.

### Ficha para completar com o 4T26

{{ b.ficha([['Dívida líquida (US$ bi)','n.d.','57,8'],['Dívida bruta (US$ bi)','n.d.','70,0'],['EBITDA do refino (US$ bi)','n.d.','5,9 (3T26)'],['Produção total no trimestre (mi de boe/dia)','n.d.','3,51 (3T26)']]) }}

**Perguntas para o fechamento:**

1. A produção de 2026 ficou dentro de 3,3 a 3,4 milhões de boe por dia?
2. Houve baixa de ativos no 4T, com o Brent do plano mais baixo?
3. O capex fechou em US$ 24 a 25,5 bilhões, ou atrasou de novo?
4. O que mudou na norma de preços pedida pelo TCU?
5. A dívida bruta continua abaixo do teto de US$ 75 bilhões?

{{ b.indicacao('Entre as grandes da carteira, a Petrobras teve o melhor conjunto de crescimento, margem e retorno, com dívida baixa. O acompanhamento deve se concentrar em Brent, execução do capex e política de preços, e não no P/L de 12 meses, que está inflado. A leitura pioraria com reajuste represado junto com petróleo em alta ou com dívida bruta perto do teto; melhoraria com extraordinários recorrentes a um Brent de US$ 70.') }}

## 11. Fontes, critérios e divergências

{{ b.fontes('KPMG, sem ressalva', [
['Resultado do 3T26',[['Petrobras, relatório à SEC',u.sec],['Cenário Energia',u.ce],['Economic News Brasil',u.en],['Acionista',u.ac2],['InfoMoney','https://www.infomoney.com.br/mercados/petrobras-petr4-balanco-3t26/'],['Suno','https://www.suno.com.br/noticias/petrobras-registra-alta-no-lucro-liquido-de-215-no-3o-trimestre-2026-go/']]],
['Plano 2027–2031 e dividendos',[['Bloomberg Línea',u.bl],['Diário do Comércio',u.dc],['Acionista',u.ac3],['O Petróleo',u.op]]],
['Comando, preços e TCU',[['NovaCana',u.nc],['TCU',u.tcu],['Times Brasil',u.tb],['Correio da Manhã',u.cm]]],
['Ação e petróleo',[['Money Times, 24/12',u.mt],['Acionista, 24/12',u.ac1],['InfoMoney, 08/04',u.im8],['InfoMoney, 27/07',u.im27]]]],
['**Preço de US$ 104,52 e US$ 97.** O Money Times os descreve como preço de venda da Petrobras. O relatório da empresa confirma que são o Brent médio do trimestre.',
'**Produção total.** A prévia operacional trazia 3,10 milhões de boe por dia; o resultado, 3,51 milhões. Uso o segundo.',
'**EBITDA.** R$ 85,8 bilhões aparece como “ajustado” em parte da imprensa; R$ 94,5 bilhões é o valor sem eventos exclusivos. O contábil, pela CVM, foi de R$ ' ~ bi(v('trimestre:3T26','ebitda')) ~ ' bilhões.',
'**Plano anterior de exploração e produção:** US$ 69,2 bilhões ou US$ 78 bilhões, conforme a fonte. Não uso a comparação.',
'**Relatório da empresa:** lido em 25/12/2026, na versão em dólar entregue à SEC. Trouxe custo de extração, dívida bruta e resultado por segmento, que faltavam na primeira edição, e confirmou EBITDA, lucro e dívida líquida.']) }}
