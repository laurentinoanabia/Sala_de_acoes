---
empresa: Copasa
titulo: Relatório Anual 2026
subsetor: Saneamento
data: 25 de dezembro de 2026. Dados até o 3T26; preços até 23/12/2026
precos_ate: 2026-12-23
---
{% set u = {'nw':'https://news.copasa.com.br/com-r-23-bilhoes-investidos-em-nove-meses-copasa-registra-receita-trimestral-de-r-2-bi-e-consolida-robustez-operacional/','ge':'https://analisa.genialinvestimentos.com.br/acoes/CSMG3/Copasa-CSMG3--Resultado-3T26-O-inicio-de-uma-grande-historia/','xp':'https://conteudos.xpi.com.br/acoes/relatorios/copasa-csmg3-resultado-3t26-sem-grandes-surpresas/','im':'https://www.infomoney.com.br/mercados/copasa-csmg3-resultados-terceiro-trimestre-2026/','dc':'https://diariodocomercio.com.br/negocios/investimentos-copasa-superam-r-2-bi/','dc2':'https://diariodocomercio.com.br/economia/copasa-reajuste-tarifario-2026-arsae-mg-anuncia/','dc3':'https://diariodocomercio.com.br/economia/privatizacao-copasa-equatorial/','of':'https://ofator.com.br/informacao/equatorial-oferece-r-4903-por-acao-e-vence-disputa-pela-privatizacao-da-copasa/','of2':'https://ofator.com.br/informacao/antes-da-lei-de-privatizacao-ser-sancionada-copasa-anunciou-revisao-tarifaria-com-efeito-medio-de-65/','mb':'https://moonbh.com.br/capital-m/2026/06/04/copasa-dispara-proposta-equatorial-privatizacao/','mb2':'https://moonbh.com.br/capital-m/2026/12/23/conta-de-agua-copasa-sobe-7-74-em-2027-outorga-300-milhoes-pbh/','me':'https://www.mercgroup.com.br/insights/copasa-privatizacao-equatorial-follow-on-b3-governanca','sa':'https://oespecialista.safra.com.br/privatizacao-copasa-equatorial-nova-fase/','is':'https://istoedinheiro.com.br/privatizacao-da-copasa-precifica-acao-a-r-49-e-movimenta-r-84-bilhoes','pf':'https://acionista.com.br/copasa-csmg3-perfin-chega-a-1982/','ac':'https://acionista.com.br/copasa-csmg3-manter-posicao-ou-realizar-lucro/'} %}
{% set P = preco('CSMG3') %}{% set L = 'ltm:3T26' %}{% set vmb = vm()/1000 %}

# Copasa em 2026: privatizada antes de mudar

<p class="lide">A Copasa deixou de ser estatal em junho, quando a Equatorial comprou 30% da empresa. A ação subiu 33% no ano, e o lucro caiu. O investidor está pagando pelo que a companhia pode virar, com base no que aconteceu com a Sabesp. É uma aposta razoável, mas ainda é uma aposta.</p>

{{ b.kpis([[pct(P/entrada-1,1),'CSMG3 no ano, de R$ ' ~ num(entrada) ~ ' para R$ ' ~ num(P)],
['R$ 8,4 bi','levantados pelo Estado na oferta de privatização, a R$ 49,03 por ação'],
['+7,74%','de reajuste médio na tarifa a partir de 22/01/2027'],
['2,8x','dívida líquida sobre EBITDA, contra 2,1x um ano antes']]) }}

### O ano em seis conclusões

1. **Mudou o dono.** A Equatorial ficou com 30%, a Perfin tem perto de 20%, e o Estado guardou cerca de 5% e poder de veto.
2. **Preço subiu sem lucro.** O mercado paga {{ num(hoje('p_l'),0) }} vezes o lucro. No fim de 2024, pagava 6.
3. **A operação cresceu pela tarifa.** O reajuste de 6,56% em janeiro explica a maior parte do avanço da receita.
4. **O lucro caiu {{ num((1-v('9M26','lucro_liquido')/v('9M25','lucro_liquido'))*100,0) }}% em nove meses.** O lucro operacional ficou parado, e os juros aumentaram.
5. **A dívida cresceu com o contrato de Belo Horizonte e com as obras.** O caixa da operação não paga o investimento.
6. **A ação é muito sensível aos juros longos.** Caiu 23,7% em 26 de outubro, mais que a Sabesp.

{{ b.leitura('A Copasa de 2026 é a Sabesp de 2024, com uma diferença importante: agora todo mundo conhece o roteiro. O ganho de comprar antes da eficiência já foi capturado em boa parte. Daqui em diante, o retorno depende de execução: cortar perdas e custo sem repetir os problemas de atendimento vistos em São Paulo. Gosto da posição, desconfio do preço quando ele sobe só porque o modelo deu certo em outro estado.') }}

## 1. A empresa: saneamento em Minas Gerais

A Copasa fornece água e coleta esgoto em centenas de municípios mineiros. Belo Horizonte é o contrato mais importante, agora com prazo até 2073, segundo a imprensa local. Quem define a tarifa é a **Arsae-MG**, a agência reguladora do estado.

{{ b.tabela('Os números do negócio no 3T26', ['','3T25','3T26','Leitura'], [
['Volume de água medido','n.d.','174,5 milhões de m³','+1,1% em um ano'],['Volume de esgoto','n.d.','123,8 milhões de m³','+3,6% em um ano'],['Perdas de água','37,3%','34,9%','Melhorou; ainda perde um terço'],['Cobertura de esgoto','n.d.','80,5%','A meta legal é 90% até 2033'],['Inadimplência','n.d.','2,97%','Provisões subiram 58%']],
'Fontes: Genial; InfoMoney; boletim executivo do 3T26. Meta: Marco Legal do Saneamento (Lei 14.026/2020).') }}

**Perda de água** é a água tratada que não vira conta, por vazamento, fraude ou medidor ruim. Cada ponto a menos é receita ou economia sem obra nova. É por aí que um controlador privado costuma começar.

## 2. Linha do tempo de 2026

{{ b.linha_tempo([
['23/12/25','Governo de Minas sanciona a lei que autoriza a venda','Abre o caminho para a oferta'],
['22/01','Entra em vigor o reajuste médio de 6,56%','Terceira revisão tarifária, válida até 2029'],
['Abril','Paga R$ 300 mi à Prefeitura de Belo Horizonte','Parte do acordo do contrato da capital'],
['Maio','Oferta é adiada após propostas abaixo do mínimo e relançada a R$ 47,23','Risco de fracasso da venda'],
['03/06','Equatorial é a finalista, a R$ 49,03. A ação sobe 13,4%, para R$ 60,00','Aegea e Sabesp saíram da disputa'],
['16/06','Liquidação da oferta de R$ 8,4 bi','A Copasa deixa de ser controlada pelo Estado'],
['10/07','Fecha a R$ 67,45, máxima do ano','37% acima do preço da oferta'],
['05/10','Emite R$ 1,2 bi em debêntures a CDI + 0,34%','Crédito barato para dois anos'],
['09/11','3T26: EBITDA ajustado sobe 14% e lucro cai 7%','Resultado perto do esperado'],
['07/12','Fundos da Perfin informam 19,82% do capital','Segundo grande acionista'],
['18/12','Arsae-MG decide o reajuste e deixa fora os R$ 300 mi de Belo Horizonte','A ação cai 4,9% no mesmo dia'],
['23/12','Divulgado o reajuste médio de 7,74% para 2027','A ação cai 4,6%'],
]) }}

## 3. A ação: o ano da privatização

{{ b.acao([('2026-06-03',1),('2026-07-10',2),('2026-10-05',3),('2026-10-26',4),('2026-11-26',5),('2026-12-18',6),('2026-12-23',7)]) }}

{{ b.movimentos([['2026-06-03','Equatorial é a finalista da privatização'],['2026-07-10','Máxima do ano; não localizei causa específica'],['2026-10-05','Primeiro turno: queda dos juros longos'],['2026-10-26','Segundo turno: disparada dos juros longos'],['2026-11-26','Dia de forte alta da bolsa'],['2026-12-18','Mesmo dia da reunião da Arsae-MG; não confirmei a relação'],['2026-12-23','Mesmo dia da divulgação do reajuste; não confirmei a relação']]) }}

{% set o = 49.03 %}
**Quem ganhou com a oferta?** Quem comprou a R$ 49,03 em junho tem {{ num((P/o-1)*100,0) }}% de alta até 23 de dezembro. No dia do anúncio, a ação fechou a R$ 60,00, ou seja, o preço da oferta estava 18% abaixo do mercado. Esse desconto é comum em ofertas grandes, e abre a pergunta sobre se o Estado vendeu barato. No sentido contrário, dois pretendentes desistiram, e as primeiras propostas ficaram abaixo do mínimo.

{{ b.setor() }}

## 4. Operação: tarifa primeiro, eficiência depois

{{ b.tabela('Resultado ajustado da empresa', ['R$ milhões','3T25','3T26','Variação'], [
['Receita de água, esgoto e resíduos','~1.849','2.030','+9,8%'],['Custos sem depreciação','~1.077','1.110','+3,1%'],['Pessoal','~424','428','+0,9%'],['Serviços de terceiros','~235','267','+13,6%'],['Energia','~183','170','−7,1%'],['Perdas com clientes','~46','73','+58,1%'],['EBITDA ajustado','~727','828','+14,0%'],['Margem EBITDA ajustada','39,3%','40,8%','+1,5 p.p.']],
'Fontes: Genial; InfoMoney. "~": cálculo próprio pelas variações informadas.') }}

A receita cresceu 9,8%, com 6,56% de tarifa e pouco de volume. **É crescimento concedido pelo regulador, não conquistado.** O ganho próprio aparece no custo, que subiu menos que a inflação da tarifa.

{{ b.tabela('Exercício: quanto vale virar uma Sabesp', ['Passo','Conta','Resultado'], [
['Receita anualizada','R$ 2,03 bi × 4','R$ 8,1 bi'],['Margem atual da Copasa','','40,8%'],['Margem da Sabesp no 3T26','','61,2%'],['Fechar um quarto da diferença','5,1 pontos × R$ 8,1 bi','R$ 0,41 bi de EBITDA por ano'],['Fechar metade','10,2 pontos × R$ 8,1 bi','R$ 0,83 bi por ano'],['Reajuste de 7,74% em um ano cheio','7,74% × R$ 8,1 bi','R$ 0,63 bi de receita por ano']],
'Cálculo próprio, para dar noção de grandeza. São empresas de porte e densidade diferentes. A regulação também divide parte do ganho com o consumidor.') }}

A **escala** limita a comparação. A Grande São Paulo concentra gente por quilômetro de rede. Minas tem centenas de cidades pequenas. Mesmo assim, um quarto do caminho já somaria {{ num(0.414/(v(L,'ebitda')/1000)*100,0) }}% ao EBITDA dos últimos 12 meses.

**O reajuste de 2027.** Segundo o {{ b.fonte('Moon BH', u.mb2) }}, os 7,74% reúnem correção de 4,04% pela inflação e bônus por qualidade e por expansão do esgoto. Ficaram de fora os R$ 300 milhões pagos a Belo Horizonte. A agência alegou não ter regra para isso e pode criá-la depois.

## 5. Resultado

{{ b.trimestres(1) }}

{{ b.dre('A receita total inclui construção, sem margem relevante.') }}

{% set de = v('9M26','ebit')-v('9M25','ebit') %}{% set df = v('9M26','resultado_financeiro')-v('9M25','resultado_financeiro') %}
Em nove meses, o lucro operacional ficou praticamente igual, com R$ {{ num(v('9M26','ebit'),0) }} milhões. O 2T26 pesou: as despesas subiram e o lucro foi de R$ {{ num(v('trimestre:2T26','lucro_liquido'),0) }} milhões. A piora de R$ {{ num(-df,0) }} milhões no resultado financeiro explica a queda do lucro antes de impostos.

O imposto também subiu no 3T26, de 20,0% para 25,6% do lucro. O motivo é o **JCP**, forma de remunerar o acionista que reduz imposto. A empresa declarou menos, e o desconto diminuiu.

## 6. Balanço

{{ b.balanco('O intangível cresceu com o aditivo de Belo Horizonte, que somou R$ 1,5 bilhão sem ser investimento em obra.') }}

{{ b.indices({'liq_corrente':'apertada, mas positiva','endiv_geral':'mais dívida','dl_ebitda':'quase dobrou desde 2023','margem_ebitda':'com receita de construção','margem_liquida':'juros e imposto','roe':'em queda','roic':'recuou com o novo intangível','ciclo_financeiro':'curto'}) }}

**Auditor.** A Grant Thornton revisou o 3T26 sem ressalva. Nos relatórios do 1T26 e do 2T26, havia **ênfase** sobre uma ação civil pública que cobra a recomposição do asfalto em Belo Horizonte, com acordo de R$ 300 milhões em parcelas até 2028. Ênfase chama a atenção para um ponto; não é ressalva. No 3T26, ela não apareceu mais.

## 7. Caixa e dívida

{{ b.caixa('') }}

{% set falta = v('9M26','capex')+v('9M26','dividendos_pagos')-v('9M26','fco') %}
A operação gerou R$ {{ bi(v('9M26','fco')) }} bilhão, e o investimento e os dividendos somaram R$ {{ bi(v('9M26','capex')+v('9M26','dividendos_pagos')) }} bilhões. Faltou R$ {{ bi(falta) }} bilhão. **Os R$ {{ num(v('9M26','dividendos_pagos'),0) }} milhões distribuídos, portanto, foram financiados com dívida.** A política de 2026 prevê pagar 50% do lucro ajustado, já abaixo dos anos anteriores.

{{ b.divida('A empresa informa 2,8x e dívida líquida de R$ 8,45 bilhões, incluindo itens fora do critério da base.') }}

A Equatorial previa aumento de cerca de 0,3x na própria alavancagem com a compra ({{ b.fonte('Safra', u.sa) }}). Um sócio principal endividado tem interesse em receber dividendos. É bom lembrar disso ao ler as próximas decisões da Copasa.

## 8. Preço

{{ b.multiplos('') }}

O P/L passou de 6,0x para {{ num(hoje('p_l'),1) }}x em dois anos, com lucro quase igual. **Quase toda a alta veio de o mercado aceitar pagar mais por cada real de lucro.** Isso acontece uma vez. Para subir de novo, o lucro precisa crescer.

{{ b.tabela('Copasa e Sabesp no mesmo critério', ['23/12/2026','Copasa','Sabesp'], [
['P/L',num(hoje('p_l'),1)~'x','13,3x'],['EV/EBITDA',num(hoje('ev_ebitda'),1)~'x','8,2x'],['ROIC',pct(ind('ltm','LTM 3T26','roic'),1,False),'14,0%'],['Dívida líquida/EBITDA',num(ind('ltm','LTM 3T26','dl_ebitda'),1)~'x','2,3x']],
'Cálculo próprio, base da CVM.') }}

A Copasa está mais cara que a Sabesp em lucro e em EBITDA, com retorno menor. O mercado já embute parte da melhora.

{{ b.tabela('Preços-alvo encontrados', ['Casa','Data','Alvo','Visão da casa'], [['XP','novembro','R$ 88,30 para o fim de 2027','Positiva'],['Safra','15/06','R$ 80,00 no cenário otimista','Positiva'],['Média de 78 recomendações, segundo o Acionista','outubro','R$ 68,74','Faixa de R$ 32,30 a R$ 88,30']], 'Fontes: XP; Safra; Acionista. São opiniões das casas, não deste relatório.') }}

A distância entre R$ 32,30 e R$ 88,30 é a melhor medida da incerteza.

## 9. Controvérsias

- **Processo de venda.** A oferta foi adiada em maio. Em junho, a imprensa local dizia que o Tribunal de Contas do Estado condicionava o fechamento à sua decisão final. A liquidação ocorreu em 16/06. Não localizei a decisão do tribunal nas fontes lidas.
- **Belo Horizonte.** A empresa tentou incluir na tarifa os R$ 300 milhões pagos à prefeitura. A agência recusou por enquanto. O tema junta consumidor, prefeitura e acionista, e deve voltar.
- **Asfalto na capital.** O acordo da ação civil pública citada pelo auditor aguardava análise do Ministério Público.
- **Dois acionistas grandes.** A Perfin tem 19,82%, dos quais 5,30 pontos em ações emprestadas e ligadas a derivativos. Diz não buscar o controle, mas quer indicar conselheiros ({{ b.fonte('Acionista', u.pf) }}).
- Não localizei crise de atendimento como a de São Paulo. É cedo para concluir: a nova gestão tem seis meses.

## 10. Diagnóstico e o que falta para fechar 2026

{{ b.regua({'cresc_receita':'Tarifa e construção','margem_ebitda':'Abaixo da Sabesp','roic':'Aceitável para o setor','dl_ebitda':'Obras e Belo Horizonte','liq_corrente':'Justa','retorno':'Privatização'}, 'Regular', 'Venda disputada e pendências em Belo Horizonte; sem escândalo contábil') }}

{{ b.lados(['Espaço grande para cortar perdas e custos.','Reajuste de 7,74% já definido para 2027.','Sócio principal com experiência em concessões.','Crédito barato.'],
['Preço já reflete parte da melhora.','Lucro em queda em 2026.','Caixa não cobre obras e dividendos.','Muito sensível a juros longos.']) }}

### Três cenários para 2027

- **Eficiência aparece cedo.** Margem perto de 45%, lucro em alta e P/L menor sem a ação cair.
- **Só a tarifa cresce.** O reajuste cobre juros e obras. A ação fica parada.
- **Juro longo sobe de novo.** Repetição de 26 de outubro. A dívida em 3x incomoda.

### Ficha para completar com o 4T26

{{ b.ficha([['Dívida líquida informada pela empresa (R$ bi)','n.d.','8,45'],['Investimento informado pela empresa (R$ bi)','n.d.','2,33'],['Perdas de água','n.d.','34,9%']], 'Dívida, investimento e perdas: Genial e InfoMoney.') }}

**Perguntas para o fechamento:**

1. Qual é o plano de investimento da nova gestão até 2029?
2. As perdas de água seguiram caindo?
3. Houve plano de demissão, e quanto custou?
4. A dívida passou de 3x o EBITDA?
5. A agência criou regra para os pagamentos a Belo Horizonte?

{{ b.indicacao('A Copasa é a tese de transformação da carteira, com preço que já antecipa parte do resultado. O acompanhamento deve se concentrar em perdas de água, custo e dívida. A leitura melhoraria com margem crescendo sem piora do atendimento; pioraria se 2027 trouxer só reajuste de tarifa e mais juros.') }}

## 11. Fontes, critérios e divergências

{{ b.fontes('Grant Thornton, sem ressalva; ênfase no 1T26 e no 2T26', [
['Resultados',[['Copasa, notícia do 3T26',u.nw],['Genial, 3T26',u.ge],['XP',u.xp],['InfoMoney',u.im],['Diário do Comércio, 10/11',u.dc]]],
['Privatização',[['O Fator, 03/06',u.of],['Moon BH, 04/06',u.mb],['MERC, 05/06',u.me],['IstoÉ Dinheiro',u['is']],['Safra, 15/06',u.sa],['Diário do Comércio',u.dc3]]],
['Tarifa e acionistas',[['Diário do Comércio, 26/12/2025',u.dc2],['O Fator, 23/12/2025',u.of2],['Moon BH, 23/12/2026',u.mb2],['Acionista, Perfin',u.pf],['Acionista, outubro',u.ac]]]],
['**Reajuste de 2027:** o detalhamento vem de uma única fonte, e as parcelas citadas não fecham exatamente os 7,74%.',
'**R$ 300 milhões:** aparecem em dois contextos, o pagamento à prefeitura em abril e o acordo do asfalto em parcelas. Não confirmei se são a mesma obrigação.',
'**Precificação da oferta:** 10/06 (O Fator) ou 11/06 (MERC e Safra).',
'**Dívida líquida:** R$ 8,45 bilhões (empresa) e R$ 8,09 bilhões (base da CVM).',
'**Investimento em nove meses:** R$ 2,33 bilhões (empresa) e R$ 2,47 bilhões (base da CVM).',
'**Release do 3T26:** não localizado. A notícia oficial da empresa, lida em 25/12, confirma EBITDA de R$ 828 milhões, margem de 40,8%, lucro ajustado de R$ 339 milhões, investimento e perdas de água.']) }}
