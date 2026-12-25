---
empresa: CSN
titulo: Relatório Anual 2026
subsetor: Siderurgia
data: 25 de dezembro de 2026. Dados até o 3T26; preços até 23/12/2026
precos_ate: 2026-12-23
---
{% set u = {'rel':'https://filemanager-cdn.mziq.com/published/29633c00-23f7-4765-9594-926012179477/9e99abb2-4d21-4963-97dc-763f40224e34','im':'https://infomoney.com.br/mercados/csn-csna3-por-que-as-acoes-da-csn-nao-param-de-cair','ie':'https://istoedinheiro.com.br/csn-csna3-rebaixamento-notas-credito-sp-fitch','sf':'https://oespecialista.safra.com.br/csn-cimentos-csna3-analise/','sd':'https://www.seudinheiro.com/2026/empresas/csn-csna3-recebe-ofertas-firmes-pela-csn-cimentos-venda-pode-ser-o-primeiro-passo-para-colocar-a-divida-nos-trilhos-miql/','eb':'https://www.ebc.com/pt/forex/csna3-cai-70-em-2026-o-que-o-waiver-muda-para-a-csn','vi':'https://visnoinvest.com.br/news/17044/csn-csna3-nega-negociacao-com-credores-para-reestruturar-dividas','tb':'https://timesbrasil.com.br/empresas-e-negocios/minerio-e-siderurgia/csn-csna3-acoes-queda-divida-venda-cimentos/','mg':'https://www.maisgoias.com.br/brasil/economia/csn-prepara-plano-b-para-negociar-com-credores-empresa-nega-reestruturacao/','fb':'https://forbes.com.br/forbes-money/2026/08/csn-csna3-conclui-troca-de-divida-no-exterior-com-adesao-de-77-e-juros-de-11/','in':'https://investnews.com.br/negocios/csn-liquidez-2026-steinbruch-csna3/','av':'https://www.ativovirtual.com.br/avnews/artigos/csna3-vendas-de-ativos-nao-impedem-rebaixamento','bb':'https://investalk.bb.com.br/noticias/mercado/CSNA3-bb-analisa-o-resultado-do-3T26','ge':'https://analisa.genialinvestimentos.com.br/acoes/CSNA3/CSN-CSNA3--Resultado-3T26-EBITDA-em-Linha-Prejuizo-e-Alavancagem-Pioram/','im3':'https://www.infomoney.com.br/mercados/csn-e-csn-mineracao-caem-forte-apos-resultados-do-3t26-ficarem-abaixo-do-esperado/','cade':'https://timesbrasil.com.br/empresas-e-negocios/cade-multa-csn-usiminas-desinvestimento/'} %}
{% set P = preco('CSNA3') %}{% set L = 'ltm:3T26' %}{% set vmb = vm()/1000 %}
{% set S26 = 'saldo:2026-09-30' %}

# CSN em 2026: uma corrida entre vender ativos e pagar juros

<p class="lide">A CSN passou o ano vendendo pedaços de si mesma. Fechou a venda dos cimentos, acertou a saída da Alemanha e trocou o presidente. Ainda assim, a dívida subiu, porque os juros correm todo dia e o dinheiro das vendas só chega em 2027. No fim de dezembro, duas agências rebaixaram a nota de crédito.</p>

{{ b.kpis([[pct(P/entrada-1,1),'CSNA3 no ano, de R$ ' ~ num(entrada) ~ ' para R$ ' ~ num(P)],
['4,23x','dívida líquida sobre EBITDA ajustado em setembro. O limite contratual é de 4,5x'],
['R$ 44,9 bi','de dívida líquida, ' ~ num(44.9/vmb,0) ~ ' vezes o valor da empresa na bolsa'],
['−R$ 2,6 bi','de resultado líquido em nove meses']]) }}

### O ano em seis conclusões

1. **A conta de juros não cabe no resultado.** Em nove meses, o EBIT foi de R$ {{ num(v('9M26','ebit')/1000,1) }} bilhão, e a despesa financeira líquida, de R$ {{ num(-v('9M26','resultado_financeiro')/1000,1) }} bilhões.
2. **O caixa caiu R$ {{ num((v('saldo:2025-12-31','caixa_aplicacoes')-v(S26,'caixa_aplicacoes'))/1000,1) }} bilhões desde dezembro.** A operação consumiu dinheiro em vez de gerar.
3. **A venda dos cimentos é real, mas ainda não é caixa.** O acordo de R$ 12,7 bilhões depende de aprovações e deve ser concluído no início de 2027.
4. **O teste está marcado para 31 de dezembro.** É a data em que os contratos dos títulos medem a dívida contra o limite de 4,5x.
5. **O mercado já precifica o pior.** O título de 2031 era negociado a 43% do valor de face no início de dezembro.
6. **O novo presidente prefere vender por partes.** Fabio Schvartsman assumiu em setembro, e Benjamin Steinbruch continua à frente do conselho.

{{ b.leitura('A CSN não é uma empresa sem ativos. É uma empresa com bons ativos e tempo curto. Tem mina, ferrovia, porto, energia e aço. O que falta é caixa agora. O risco para o acionista não é a companhia desaparecer. É que os credores cheguem primeiro ao valor que existe, por meio de juros maiores, garantias ou conversão. O relatório de 2026 da Braskem, nesta mesma série, mostra como isso termina quando o tempo acaba.') }}

## 1. A empresa: cinco negócios e uma dívida

{{ b.tabela('EBITDA ajustado por negócio no 3T26', ['Negócio','R$ milhões','Margem','O que está acontecendo'], [
['Siderurgia','576','10,0%','Aço importado segura preço e volume'],['Logística','534','44%','Ferrovia e porto, o ativo mais estável'],['Cimentos','386','26,6%','Vendido à Huaxin; sai em 2027'],['Mineração (CMIN3)','381','16,0%','Frete e preço derrubaram a margem'],['**Consolidado**','**1.880**','**17,9%**','44% menor que no 3T25']],
'Fonte: release do 3T26. O total inclui energia (R$ 45 milhões) e ajustes. O EBITDA do aço não desconta R$ 211 milhões de custos fixos da linha de decapagem, que volta a operar depois de um acidente em 2024; com eles, seria de R$ 365 milhões. A empresa publica margem consolidada de 17,0%, sobre uma receita gerencial maior; 17,9% usa a receita líquida contábil.') }}

A CSN controla a CSN Mineração, listada como CMIN3, que tem relatório próprio nesta série. Os negócios se completam: a mina abastece a usina de Volta Redonda, e a ferrovia e o porto levam o minério. É também um conjunto caro de manter, e boa parte foi comprada com dívida.

## 2. Linha do tempo de 2026

{{ b.linha_tempo([
['15/01','Anuncia plano para levantar de R$ 15 a 18 bi com venda de ativos','Reconhece que a dívida não cai sozinha'],
['20/02','Moody’s rebaixa a nota de Ba3 para B2','Crédito fica mais caro'],
['12/03','Resultado de 2025: dívida de 3,47x o EBITDA, acima da meta. A ação cai 14,4%','A promessa de cerca de 3x não foi cumprida'],
['Julho e agosto','Empréstimo-ponte de até R$ 7,43 bi, garantido pelos cimentos; ofertas firmes pela unidade','Compra tempo até a venda'],
['11/08','Troca 77,5% dos títulos de 2028 por novos, para 2030, a 11% ao ano','Alonga o prazo, com juro maior: era 6,75%'],
['Setembro','Fabio Schvartsman assume a presidência executiva','Primeira troca de comando relevante em muitos anos'],
['Outubro','Acordo para vender a alemã SWT por € 550 mi','Cerca de R$ 3,1 bi'],
['26/10','CSNA3 cai 17,5% após o segundo turno','Dólar e juro altos atingem quem deve'],
['07/11','Assina a venda da CSN Cimentos à chinesa Huaxin, por R$ 12,7 bi','Maior passo do plano'],
['12/11','3T26: prejuízo de R$ 1,25 bi e dívida de 4,23x','Aproxima-se do limite dos contratos'],
['07/12','Cade aprova a venda dos cimentos sem restrições','Ainda faltam a Aneel e autoridades chinesas'],
['10/12','Imprensa fala em consulta a credores; a CSN nega negociar reestruturação','A confiança piora'],
['23/12','S&P corta a nota para CCC+ e Fitch, para CCC','Faixa que indica risco relevante de calote'],
]) }}

## 3. A ação: quem deve muito cai duas vezes

{{ b.acao([('2026-03-12',1),('2026-06-05',2),('2026-10-23',3),('2026-10-26',4),('2026-11-06',5),('2026-11-13',6),('2026-12-21',7)]) }}

{{ b.movimentos([['2026-03-12','Resultado de 2025 e dívida acima da meta'],['2026-06-05','Não localizei causa'],['2026-10-23','Último pregão antes do segundo turno; aposta em juro menor'],['2026-10-26','Segundo turno: dólar e juros disparam'],['2026-11-06','Véspera da assinatura da venda dos cimentos'],['2026-11-13','Pregão seguinte ao 3T26'],['2026-12-21','Não localizei causa']]) }}

**Por que a ação se move tanto.** Quando a dívida é muito maior que o valor de mercado, a ação funciona como uma aposta no que sobra depois dos credores. Uma pequena mudança no valor dos ativos muda muito essa sobra. O beta de {{ num(ind('ltm','LTM 3T26','beta'),2) }} diz a mesma coisa em número: em média, CSNA3 oscilou {{ num((ind('ltm','LTM 3T26','beta')-1)*100,0) }}% a mais que a bolsa.

{{ b.setor() }}

## 4. O plano: a venda resolve?

{% set eb = 44.92/4.23 %}
{{ b.tabela('Exercício 1: o limite de 4,5x no fim do ano', ['EBITDA de 12 meses','Dívida líquida máxima','Folga ou falta sobre R$ 44,9 bi'], [
['R$ '~num(eb,1)~' bi, igual ao de setembro','R$ '~num(eb*4.5,1)~' bi',num(eb*4.5-44.92,1,True)~' bi'],
['R$ 10,0 bi','R$ '~num(45.0,1)~' bi',num(45.0-44.92,1,True)~' bi'],
['R$ 9,5 bi','R$ '~num(9.5*4.5,1)~' bi',num(9.5*4.5-44.92,1,True)~' bi'],
['R$ 9,0 bi','R$ '~num(9.0*4.5,1)~' bi',num(9.0*4.5-44.92,1,True)~' bi']],
'Cálculo próprio. O EBITDA de setembro vem da divisão de R$ 44,92 bilhões por 4,23. O limite de 4,5x e o teste em 31/12 são da EBC, que estima necessidade de pelo menos R$ 3,2 bilhões. Os contratos podem usar definições próprias de dívida e de EBITDA.') }}

Basta o EBITDA de 12 meses cair cerca de 6% para a folga acabar. Como o 3T26 foi 44% pior que o 3T25, uma repetição no 4T26 leva a conta para perto ou além do limite. Romper o limite não significa falência imediata. Dá ao credor o direito de cobrar antes, e geralmente termina em negociação: uma dispensa temporária em troca de taxa ou juro maior.

{% set dp = 44.92-12.7-3.1 %}
{{ b.tabela('Exercício 2: a dívida depois das vendas já assinadas', ['Passo','R$ bilhões'], [
['Dívida líquida de setembro','44,9'],['Venda da CSN Cimentos, dinheiro mais dívida transferida','−12,7'],['Venda da SWT','−3,1'],['**Dívida depois das vendas**','**'~num(dp,1)~'**'],
['Sobre o EBITDA de 12 meses, sem cimentos (R$ 1,5 bi)',num(dp/(eb-1.5),1)~'x'],
['Sobre o EBITDA do 3T26 anualizado, sem cimentos',num(dp/(1.88*4-0.386*4),1)~'x']],
'Cálculo próprio, sem impostos, custos da venda nem o caixa consumido até lá. EBITDA dos cimentos: estimativa do Safra de fevereiro na primeira conta; valor do 3T26 na segunda. A EBC chega a 3,2x a 3,4x; a Genial, a 3,7x só com os cimentos.') }}

**As duas últimas linhas são o relatório inteiro.** Olhando para trás, a venda traz a dívida para um nível administrável. Olhando para o ritmo atual, ela apenas devolve a empresa ao ponto em que está hoje, com menos ativos. Vender resolve o estoque da dívida. Só melhorar o aço e o minério resolve a origem dela.

O próximo passo esperado é a venda de participação na infraestrutura, que ainda não tem estrutura definida ({{ b.fonte('InfoMoney', u.im) }}).

## 5. Resultado

{{ b.trimestres(1) }}

{{ b.dre('O EBITDA contábil inclui a provisão de arbitragem da CSN Mineração e outras despesas que o ajustado exclui.') }}

O lucro bruto caiu {{ num((1-v('9M26','lucro_bruto')/v('9M25','lucro_bruto'))*100,0) }}%, mas o EBIT caiu {{ num((1-v('9M26','ebit')/v('9M25','ebit'))*100,0) }}%. A diferença está nas despesas e outras receitas, que pioraram R$ {{ num((v('9M25','despesas_operacionais')-v('9M26','despesas_operacionais'))/1000,1) }} bilhões. Parte é a provisão da CSN Mineração, estimada pela XP em R$ 777 milhões.

**O prejuízo seria maior sem o imposto.** Antes de impostos, a perda foi de R$ {{ num(-v('9M26','lair')/1000,1) }} bilhões. A empresa registrou R$ {{ num(v('9M26','ir_cs')/1000,1) }} bilhão de imposto positivo, o chamado **crédito fiscal diferido**. Ele supõe que haverá lucro no futuro para compensar. No balanço de 2025, o auditor tratou esse tema como principal assunto de auditoria: havia R$ 6,5 bilhões em créditos desse tipo. Se os lucros não vierem, esse ativo precisa ser baixado, como a Vale fez no 4T25.

**Quanto o trimestre consumiu.** O caixa livre do 3T26 foi negativo em cerca de R$ 3,5 bilhões, com R$ 1,38 bilhão de investimento, e a despesa financeira líquida foi de R$ 1,36 bilhão ({{ b.fonte('release do 3T26', u.rel) }}). É mais de um quarto da venda dos cimentos gasto em três meses.

## 6. Balanço

{{ b.balanco('') }}

{{ b.indices({'liq_corrente':'falta ativo para cobrir um ano de contas','liq_seca':'sem estoques, a falta é maior','endiv_geral':'86% financiado por terceiros','dl_ebitda':'a mais alta da carteira','margem_ebitda':'EBITDA contábil, com provisões','roe':'quase um terço do patrimônio perdido em um ano','roic':'o menor da carteira','lpa':'prejuízo em todos os anos da tabela','vpa':'bem abaixo dos R$ 13,20 de 2023'}) }}

{% set pl = v(S26,'patrimonio_liquido') %}
**O patrimônio está encolhendo.** Era de R$ {{ bi(v('saldo:2023-12-31','patrimonio_liquido')) }} bilhões em 2023 e caiu para R$ {{ bi(pl) }} bilhões. Desses, os créditos fiscais equivalem a quase metade, pelo valor de dezembro. Uma baixa completa, hipótese extrema, reduziria o patrimônio para perto de R$ {{ num(pl/1000-6.5,0) }} bilhões.

**Auditor.** A Forvis Mazars revisou o 3T26 sem ressalva. Vale ler com atenção o parecer anual, em março. Se o limite dos títulos for rompido, a dívida de longo prazo pode ser reclassificada para o curto prazo, e isso mudaria o balanço de uma vez.

## 7. Caixa e dívida

{{ b.caixa('A barra positiva em "Dividendos e JCP" é uma entrada de R$ 773 milhões que o ITR chama de antecipação de dividendos; não é pagamento.') }}

**Um detalhe para investigar.** No 1T26, entraram R$ 773 milhões no caixa sob o nome “antecipação de dividendos”. Em 2025, houve entrada parecida, de R$ 983 milhões. Entrada não é distribuição ao acionista: pode ser venda antecipada de dividendos a receber, o que se parece com um empréstimo. As fontes lidas não explicam. É boa pergunta para a teleconferência.

{{ b.divida('A empresa publica 4,23x, com EBITDA ajustado e critério próprio de dívida.') }}

{{ b.tabela('O que a CSN paga por dinheiro', ['Título','Taxa ou preço'], [['Dívida antiga, com vencimento em 2028','6,75% ao ano, em dólar'],['Dívida nova, com vencimento em 2030','11% ao ano, em dólar'],['Título de 2031 no mercado, em 02/12','43% do valor de face, rendimento de 27% ao ano']], 'Fontes: Forbes Brasil; EBC.') }}

A progressão conta a história. Quem comprasse o título de 2031 em dezembro exigia 27% ao ano em dólar. É o preço de quem vê chance real de não receber tudo.

## 8. Preço

{{ b.multiplos('A base traz valores negativos de dividendos por causa da antecipação descrita na seção 7; por isso o rendimento aparece como não disponível.') }}

O P/VP de {{ num(hoje('p_vp'),2) }}x não quer dizer que a empresa está barata. Quer dizer que o mercado duvida de que o patrimônio contábil chegue ao acionista. **Note a proporção:** o EV é de cerca de R$ {{ num(vmb+v(S26,'divida_liquida')/1000+v(S26,'nao_controladores')/1000,0) }} bilhões, e o acionista tem só R$ {{ num(vmb,1) }} bilhões. Se os ativos valerem 10% menos, em tese a perda equivale a todo o valor de mercado.

De 11 analistas acompanhados pela LSEG, oito mantinham posição neutra e três recomendavam venda, segundo a {{ b.fonte('InfoMoney, 15/12', u.im) }}.

## 9. Controvérsias

- **Reestruturação negada.** Em 10 de dezembro, o Valor noticiou a contratação de assessores para um eventual pedido de dispensa aos credores. No mesmo dia, a CSN negou à CVM qualquer negociação para reestruturar dívida ({{ b.fonte('Visno Invest', u.vi) }}). As duas versões seguem públicas. **Trate a notícia como não confirmada.**
- **Metas de dívida não cumpridas.** A empresa prometeu cerca de 3x para 2025 e terminou em 3,47x. Mantinha a mesma meta para 2026 e chegou a setembro com 4,23x.
- **Negócios com a controlada.** Em dezembro de 2025, a CSN Mineração pagou R$ 3,35 bilhões à CSN por ações da MRS. Ajudou o caixa da controladora e reduziu o da controlada.
- **Multa ligada à Usiminas.** Em outubro de 2025, o Cade multou a CSN em R$ 128,1 milhões por suposto descumprimento do acordo que a obrigava a vender ações da Usiminas. A área técnica e a presidência do órgão discordaram da multa, e a CSN disse que recorreria ({{ b.fonte('Times Brasil', u.cade) }}). Não localizei a situação atual.

## 10. Diagnóstico e o que falta para fechar 2026

{{ b.regua({'cresc_receita':'Aço e minério mais fracos','margem_ebitda':'Provisões e margem menor','roic':'Praticamente não remunera o capital','dl_ebitda':'A pior da carteira','liq_corrente':'Caixa consumido','retorno':'Segunda maior queda'}, 'Fraco', 'Metas descumpridas, negócio com controlada e rebaixamentos') }}

{{ b.lados(['Ativos valiosos e vendáveis.','Venda dos cimentos aprovada pelo Cade.','Parte da dívida de 2028 já alongada.','Antidumping pode ajudar o aço em 2027.'],
['Juros maiores que o resultado operacional.','Limite de dívida testado em 31/12.','Dinheiro das vendas só em 2027.','Cada venda reduz o EBITDA que sustenta o resto.']) }}

### Três cenários para 2027

- **Cimentos concluídos no primeiro trimestre e nova venda em infraestrutura.** A dívida cai para perto de 3x, e a pressão diminui.
- **Atraso nas aprovações e pedido de dispensa aos credores.** A empresa ganha tempo e paga mais por ele.
- **Aprovação negada ou margem ainda menor.** Aumenta a chance de reestruturação, em que o acionista costuma ser diluído.

### Ficha para completar com o 4T26

{{ b.ficha([['Dívida líquida, critério da empresa (R$ bi)','41,2','44,9'],['Dívida líquida/EBITDA ajustado','3,47x','4,23x']], 'Dívida pelo critério da empresa: InvestNews e BB Investimentos.') }}

**Perguntas para o fechamento:**

1. O limite de 4,5x foi respeitado em 31 de dezembro? Houve dispensa dos credores?
2. A venda dos cimentos foi concluída e quanto dinheiro entrou?
3. O auditor citou incerteza sobre continuidade operacional?
4. Houve baixa dos créditos fiscais?
5. O que é a “antecipação de dividendos” do 1T26?

{{ b.indicacao('A CSN encerra 2026 na situação financeira mais apertada entre as siderúrgicas da carteira. O acompanhamento deve se concentrar no limite de dívida, na conclusão da venda dos cimentos e na geração de caixa do aço. A leitura melhoraria com o dinheiro da venda em caixa; pioraria com rompimento do limite ou novo rebaixamento.') }}

## 11. Fontes, critérios e divergências

{{ b.fontes('Forvis Mazars, sem ressalva; créditos fiscais como principal assunto de auditoria na DFP 2025', [
['Resultados',[['Release do 3T26',u.rel],['BB Investimentos',u.bb],['Genial',u.ge],['InfoMoney, 3T26',u.im3],['InvestNews, 2025',u['in']]]],
['Dívida e notas de crédito',[['IstoÉ Dinheiro, 23/12',u.ie],['Ativo Virtual, 23/12',u.av],['EBC, limite de dívida',u.eb],['Forbes, troca de títulos',u.fb],['Mais Goiás',u.mg],['Visno Invest, negativa da CSN',u.vi]]],
['Vendas de ativos',[['Safra',u.sf],['Seu Dinheiro, 10/08',u.sd]]],
['Ação e controvérsias',[['InfoMoney, 15/12',u.im],['Times Brasil, 15/12',u.tb],['Times Brasil, Cade',u.cade]]]],
['**EBITDA do 3T26:** R$ 1,88 bilhão ajustado; R$ 1,67 bilhão se descontados R$ 211 milhões da linha de decapagem. O texto do release é confuso nesse ponto, mas a conta (576 − 211 = 365) mostra que o valor publicado não desconta o custo; R$ 0,51 bilhão no critério contábil.',
'**Dívida líquida:** R$ 44,9 bilhões (empresa) e R$ 41,7 bilhões (base da CVM, só empréstimos e debêntures).',
'**Venda da SWT:** R$ 3,1 ou R$ 3,4 bilhões, conforme a fonte e o câmbio.',
'**Data da aprovação do Cade:** 7, 8 ou 10 de dezembro, conforme a fonte.',
'**Nota da Moody’s:** B2 em fevereiro; a EBC cita Caa1 em dezembro, sem data. Não confirmei.',
'**Limite de 4,5x:** lido na EBC; não consultei a escritura dos títulos, e o release não menciona o limite.',
'**Release:** lido em 25/12/2026. Não explica a entrada de R$ 773 milhões do 1T26.']) }}
