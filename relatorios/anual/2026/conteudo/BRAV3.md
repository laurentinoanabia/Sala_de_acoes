---
empresa: Brava Energia
titulo: Relatório Anual 2026
subsetor: Petróleo, gás e biocombustíveis
data: 24 de dezembro de 2026. Dados até o 3T26; preços até 23/12/2026
precos_ate: 2026-12-23
---
{% set u = {'gen':'https://analisa.genialinvestimentos.com.br/acoes/BRAV3/Brava-Energia-BRAV3--Resultado-3T26-Estoy-Aqui-Ecopetrol-assume-controle-da-Brava/','inv':'https://investirecocaresocomecar.com.br/brav3-queda-hedge-prejuizo-3t26/','ope':'https://opetroleo.com.br/brava-energia-brav3-tem-prejuizo-de-r-156-milhoes-mesmo-com-petroleo-valorizado-entenda-o-motivo/','aci':'https://acionista.com.br/brava-energia-brav3-convoca-age-para-recompor-conselho/','bpm':'https://bpmoney.com.br/negocios/empresas-na-bolsa/brava-energia-brav3-cai-teleconferencia-ecopetrol/','vis':'https://visnoinvest.com.br/news/16985/brava-energia-brav3-convoca-age-para-trocar-todo-o-conselho-apos-ecopetrol','s1':'https://seudinheiro.com/2026/empresas/danca-das-cadeiras-na-brava-energia-brav3-conselheiro-renuncia-em-meio-as-mudancas-promovidas-pela-ecopetrol-bdap/','s2':'https://seudinheiro.com/2026/empresas/ceo-da-brava-energia-brav3-renuncia-e-petrolifera-faz-mudancas-no-alto-escalao-veja-quem-assume-kaes/','s3':'https://seudinheiro.com/2026/empresas/brava-energia-brav3-venda-de-participacao-na-unitizacao-de-jubarte-para-petrobras-petr4-e-positiva-por-dois-fatores-confira-lvgb/','xp':'https://conteudos.xpi.com.br/acoes/relatorios/brava-energia-brav3-resultados-do-3t26-resultados-acima-da-xpe-fcf-fica-negativo/'} %}
{% set P = preco('BRAV3') %}{% set L = 'ltm:3T26' %}{% set vmb = vm()/1000 %}

# Brava em 2026: a operação melhorou, e o acionista minoritário ficou menor

<p class="lide">A Brava produziu com custo menor, reduziu a dívida e atraiu um comprador disposto a pagar R$ 23 por ação. Quatro meses depois da oferta, o papel vale menos da metade disso. Entre uma coisa e outra ficaram uma trava de preço cara, um conselho que se desfez e a dúvida sobre como a nova controladora tratará quem ficou.</p>

{{ b.kpis([[pct(P/entrada-1,1),'BRAV3 no ano, de R$ ' ~ num(entrada) ~ ' para R$ ' ~ num(P)],
[pct(P/23-1,0),'em relação aos R$ 23 pagos na oferta da Ecopetrol, em agosto'],
['R$ ' ~ bi(v('9M26','ebitda')) ~ ' bi','EBITDA contábil em nove meses, ' ~ pct(v('9M26','ebitda')/v('9M25','ebitda')-1,0) ~ ' sobre 2025'],
['−R$ 2,9 bi','resultado financeiro em nove meses, puxado pelas travas de petróleo']]) }}

### O ano em seis conclusões

1. **A empresa mudou de dono.** A Ecopetrol, estatal da Colômbia, comprou 26% em abril e 25% em agosto e ficou com cerca de 51%.
2. **A operação foi melhor que o lucro.** O EBIT de nove meses subiu {{ num((v('9M26','ebit')/v('9M25','ebit')-1)*100,0) }}%; o lucro caiu de R$ {{ bi(v('9M25','lucro_liquido')) }} bilhões para R$ {{ bi(v('9M26','lucro_liquido')) }} bilhão.
3. **A trava de petróleo, a cerca de US$ 64, custou caro com o barril perto de US$ 100.** No 3T26, a marcação a mercado tirou R$ 1,2 bilhão e a liquidação, R$ 403 milhões do caixa.
4. **As demonstrações de 2024 e 2025 têm ressalva de auditoria.** É o único caso na carteira.
5. **O conselho virou porta giratória.** Presidente trocado em janeiro, três renúncias em 19 de agosto, mais uma em 28, e assembleia para refazer tudo em 8 de janeiro de 2027.
6. **A produção voltou a falhar no fim do ano.** Novembro teve 61,3 mil barris por dia, 24% menos que outubro.

{{ b.leitura('A Brava é o caso em que o balanço melhora e o risco também aumenta. A queda da ação não se explica só pelo petróleo, porque PRIO e Petrobras subiram no ano. Explica-se por três perguntas sem resposta: quanto Atlanta e Papa-Terra produzem de forma regular, quanto a trava ainda vai custar e o que a controladora pretende fazer com os 49% restantes. Enquanto isso não ficar claro, o desconto tem motivo.') }}

## 1. A empresa e quem manda nela

A Brava nasceu da união de 3R Petroleum e Enauta. Tem campos em terra, sobretudo no Potiguar, e no mar, com destaque para **Atlanta** e **Papa-Terra**. É mais variada que a PRIO e mais complexa: muitos ativos médios, cada um com seu problema.

{{ b.tabela('Produção no 3T26', ['Ativo','Mil barris equivalentes/dia','Custo de extração (US$/boe)'], [['Terra','29,7','18,2'],['Mar','52,7','10,8'],['**Total**','**82,4**','**13,4**']], 'Fonte: Genial, 10/11, sobre o release. Atlanta (31,9 mil) e Papa-Terra (15,7 mil) são informados pela Genial em base de 100% dos campos, por isso não somam com a tabela. Custo sem o aluguel dos navios; com ele, US$ 16,1.') }}

**A troca de controle em três atos.** Em 23 de abril a Ecopetrol comprou 26% por R$ 24 a ação. Em 5 de agosto abriu oferta por mais 25%, a R$ 23, liquidada em 17 de agosto. No total, gastou cerca de US$ 1,2 bilhão ({{ b.fonte('BPMoney, 26/08', u.bpm) }}). Note o detalhe: a oferta era **parcial**. Quem quis vender tudo não conseguiu, e continuou sócio de uma empresa com controlador novo.

O comando executivo também mudou. Décio Oddone renunciou em janeiro, e Richard Kovacs passou de presidente do conselho a diretor-presidente em 1º de fevereiro ({{ b.fonte('Seu Dinheiro, 12/01', u.s2) }}).

## 2. Linha do tempo de 2026

{{ b.linha_tempo([
['12/01','Renúncia do diretor-presidente Décio Oddone; Richard Kovacs assume em fevereiro','Início de um ano de trocas'],
['11/03','Balanço de 2025 sai com ressalva da EY','Efeito da classificação da dívida em 2024'],
['23/04','Ecopetrol compra 26% a R$ 24 por ação','Muda a tese da empresa'],
['24 e 27/04','Morgan Stanley e JPMorgan rebaixam para neutro','Citam as travas de preço'],
['28/04','Vende à Petrobras sua fatia na área unificada de Argonauta e Jubarte','XP estima US$ 67 mi para a Brava'],
['17/08','Liquidação da oferta: Ecopetrol chega a cerca de 51%','Minoritários ficam com 49%'],
['19/08','Três conselheiros renunciam; três indicados entram','Transição rápida'],
['26/08','Fitch eleva a nota para BB; no mesmo dia, a ação cai até 3,6%','Credor gosta do novo dono; acionista fica em dúvida'],
['28/08','Conselheiro eleito dias antes renuncia','Sinal ruim de estabilidade'],
['26/10','Tombo geral da bolsa','BRAV3 cai 12,0%'],
['Outubro','Falha de bomba para dois poços em Atlanta','Pesa no 4T26'],
['09/11','3T26: prejuízo de R$ 156 mi, com EBITDA 22% maior','A trava engole a operação'],
['Novembro','Conclui a compra de 65% do Polo Pescada; produção do mês cai 24%','Mais ativo, menos barris'],
['08/12','Conselho convoca assembleia para 08/01/2027 e propõe trocar todos os membros','Oito indicados, três independentes'],
]) }}

## 3. A ação: abaixo da oferta, mesmo com oferta

{{ b.acao([('2026-03-12',1),('2026-04-24',2),('2026-07-14',3),('2026-10-26',4),('2026-11-04',5),('2026-11-10',6),('2026-12-10',7)]) }}

{{ b.movimentos([['2026-03-12','Dia em que o imposto de exportação entrou em vigor; não localizei notícia própria'],['2026-04-24','Rebaixamento pelo Morgan Stanley, um dia depois da compra pela Ecopetrol'],['2026-07-14','Não localizei causa'],['2026-10-26','Tombo geral da bolsa'],['2026-11-04','Petróleo recua; dúvidas antes do balanço'],['2026-11-10','Prejuízo do 3T26, com trava de R$ 1,2 bilhão'],['2026-12-10','Dois dias depois da convocação para trocar o conselho']]) }}

O papel ficou perto de R$ 20 enquanto havia a oferta. Depois dela, o preço perdeu a âncora. De 9 a 17 de novembro caiu 8,3%, enquanto a PRIO3 subiu 7,7% ({{ b.fonte('Investir é Colocar e Só Começar, 17/11', u.inv) }}). A diferença entre as duas é da empresa, não do setor.

{{ b.setor() }}

## 4. Operação e a trava de petróleo

{{ b.tabela('Indicadores do release', ['Indicador','3T25','2T26','3T26'], [['Produção (mil boe/dia)','~91,6','~81,6','82,4'],['Custo de extração, sem aluguel (US$/boe)','~13,3','~16,3','13,4'],['EBITDA ajustado (R$ bi)','~1,30','~1,78','1,58'],['Margem EBITDA ajustada','~42,8%','~49%','46,8%'],['Capex (R$ mi)','~615','~763','664']], 'Fontes: Genial e XP, sobre o release do 3T26. "~": cálculo próprio pelas variações informadas. No fluxo de caixa da CVM, o capex do 3T26 é de R$ 695 milhões.') }}

**O que é a trava e por que ela doeu.** A empresa combina hoje o preço de um óleo que entregará meses depois. Se o mercado sobe, vende mais caro o barril físico, mas paga a diferença no contrato. Em setembro havia 8,8 milhões de barris protegidos até o 2T27, dos quais 5,7 milhões a US$ 64,2 ({{ b.fonte('Genial, 10/11', u.gen) }}).

{% set nd = 5.7 %}
{{ b.tabela('Exercício: resultado dos 5,7 milhões de barris travados a US$ 64,2', ['Brent médio até o 2T27','Ganho ou perda, em US$ milhões'], [
['US$ 60', num(nd*(64.2-60),0,True)],['US$ 75', num(nd*(64.2-75),0,True)],['US$ 90', num(nd*(64.2-90),0,True)],['US$ 100', num(nd*(64.2-100),0,True)]],
'Cálculo próprio, só com os contratos a termo; não inclui os 3,1 milhões de barris em estruturas de opções, cujos preços não localizei. Boa parte da perda já está no resultado pela marcação a mercado.') }}

A perda contábil assusta mais do que a econômica, porque o barril físico foi vendido a preço alto. O custo verdadeiro é outro: **a Brava pagou o risco da guerra sem ficar com o prêmio dela.** É comum credores pedirem travas a quem está muito endividado, e a Brava chegou a 2025 nessa condição.

## 5. Resultado

{{ b.trimestres(1) }}

{{ b.dre() }}

O lucro bruto subiu {{ num((v('9M26','lucro_bruto')/v('9M25','lucro_bruto')-1)*100,0) }}% e o EBIT, {{ num((v('9M26','ebit')/v('9M25','ebit')-1)*100,0) }}%. Em 2025, o resultado financeiro havia sido quase neutro, com ajuda do câmbio sobre a dívida em dólar. Em 2026, juros, câmbio e travas somaram R$ {{ num(-v('9M26','resultado_financeiro')/1000,1) }} bilhões negativos, {{ num(-v('9M26','resultado_financeiro')/v('9M26','ebit')*100,0) }}% do EBIT. Foi a linha que decidiu o ano.

## 6. Balanço, e a ressalva que pouca gente leu

{{ b.balanco() }}

{{ b.indices({'liq_corrente':'justa, depois de folga em 2024','endiv_geral':'três quartos do ativo são de terceiros','dl_ebitda':'caiu à metade desde 2023','margem_ebitda':'melhora contínua','margem_liquida':'a trava apaga o ganho','roe':'negativo em 12 meses','roic':'estável e baixo','lpa':'prejuízo em 12 meses','vpa':'mais que o dobro da cotação','ciclo_financeiro':'usa menos prazo de fornecedor'}) }}

**Opinião com ressalva** quer dizer que o auditor aceita o conjunto das contas, menos um ponto. Em 31 de dezembro de 2024, a Brava descumpriu o limite de dívida líquida sobre EBITDA de seus contratos. A dispensa dos credores só veio em 11 e 14 de março de 2025. Pela norma, quem descumpre o contrato na data do balanço deve mostrar a dívida como de curto prazo. Seriam **R$ 7,6 bilhões**. A empresa não reclassificou, por discordar. A KPMG ressalvou 2024, e a EY repetiu a ressalva em 2025 por causa da comparação entre os anos.

Não é fraude nem dívida escondida: o valor estava no balanço, na linha errada segundo os auditores. As revisões do 2T26 e do 3T26 saíram sem ressalva. Mas mostra o quanto a empresa esteve perto do limite, e uma administração que preferiu a ressalva a mudar a apresentação.

## 7. Caixa e dívida

{{ b.caixa('"Outros" inclui a venda da fatia de Argonauta e Jubarte e resgates de aplicações.') }}

{{ b.divida() }}

A alavancagem publicada ficou em 2,0x, com dívida líquida de R$ 8,49 bilhões, incluindo R$ 911 milhões a pagar por aquisições. O custo médio é de 8,07% ao ano. A geração do 3T26 depois de investimentos e pagamentos por aquisições foi de cerca de −R$ 127 milhões, já descontados R$ 403 milhões de trava. **Sem a trava, o trimestre teria sobrado.** É o melhor argumento a favor da empresa para 2027, quando os contratos acabam.

## 8. Preço

{{ b.multiplos() }}

{{ b.tabela('Referências de preço por ação', ['Referência','R$','Cotação de 23/12 sobre a referência'], [
['Compra de 26% pela Ecopetrol, abril','24,00', pct(P/24-1,0)],['Oferta de agosto','23,00', pct(P/23-1,0)],
['Valor patrimonial, setembro', num(ind('ltm','LTM 3T26','vpa'),2), pct(P/ind('ltm','LTM 3T26','vpa')-1,0)],
['Preço-alvo mais alto encontrado (Genial, novembro)','29,00', pct(P/29-1,0)],['Preço-alvo mais baixo encontrado (BofA, agosto)','22,50', pct(P/22.5-1,0)]],
'Fontes: BPMoney e Genial. Todos os alvos são anteriores à queda de novembro e dezembro; não localizei revisão posterior. O preço pago por controle costuma incluir prêmio.') }}

Uma ação tão abaixo do que o controlador pagou pode ser oportunidade ou aviso. O argumento de oportunidade é que alguém que conhece petróleo pagou o dobro há quatro meses. O argumento de aviso é que esse alguém **já tem o controle e não precisa comprar mais nada.** A Ecopetrol disse que não planeja fechar o capital.

## 9. Controvérsias

- **Tratamento dos minoritários.** Analistas de BTG, BofA e XP pediram clareza sobre governança e uso do capital depois da primeira conversa da Ecopetrol com o mercado. A companhia diz que pretende preservar os interesses dos 49% ({{ b.fonte('Seu Dinheiro, 29/08', u.s1) }}). Não localizei ação judicial de minoritários.
- **Controlador estatal.** A Ecopetrol é controlada pelo governo da Colômbia. O investidor que comprou uma petroleira privada passou a ser sócio de uma estatal estrangeira.
- **Troca integral do conselho.** A chapa tem oito nomes, três independentes ({{ b.fonte('Acionista, 09/12', u.aci) }}).
- **Ressalva de auditoria.** Descrita na seção 6.
- **Paradas exigidas pela ANP** em instalações do Potiguar, sem data nas fontes lidas.

## 10. Diagnóstico e o que falta para fechar 2026

{{ b.regua({'cresc_receita':'Preço maior compensou volume menor','margem_ebitda':'Custo de extração menor','roic':'Baixo para o risco','dl_ebitda':'Caiu à metade em dois anos','liq_corrente':'Pouca folga','retorno':'Perdeu a âncora da oferta'}, 'Fraco', 'Ressalva de auditoria, renúncias e controle novo sem plano claro') }}

{{ b.lados(['EBITDA e margem em alta.','Travas terminam no 2T27.','Controlador com capital, que melhora a nota de crédito.','Dois poços novos em Atlanta no primeiro semestre de 2027.'],
['Produção irregular: queda de 24% em novembro.','Conselho inteiro em troca.','Fim da oferta, sem novo comprador obrigatório.','Dívida ainda de R$ 8,5 bilhões.']) }}

### Três cenários para 2027

- **Atlanta volta e a trava acaba.** O caixa livre aparece no segundo semestre, e o desconto fica difícil de sustentar.
- **Produção continua irregular.** A dívida para de cair, e a controladora ganha poder de barganha diante dos minoritários.
- **Brava vira veículo de aquisições no Brasil.** A Ecopetrol disse que avalia. Pode criar valor ou pedir capital; hoje não dá para saber.

### Ficha para completar com o 4T26

{{ b.ficha([['Produção (mil boe/dia)','n.d.','82,4 (3T26)'],['Dívida líquida com aquisições (R$ bi)','n.d.','8,49'],['Barris travados (milhões)','n.d.','8,8']]) }}

**Perguntas para o fechamento:**

1. A EY retirou a ressalva em 2026, agora que 2024 sai da comparação?
2. Qual foi a produção de dezembro? Os poços de Atlanta voltaram?
3. Quanto ainda resta de perda nas travas?
4. Houve baixa de ativos depois do teste anual da nova controladora?
5. Quem foi eleito em 8 de janeiro e que política de capital anunciou?

{{ b.indicacao('A Brava melhorou a operação, mas ainda não a governança. O acompanhamento deve olhar a produção mensal, a eleição do conselho e o parecer de 2026. A leitura melhoraria com três meses seguidos acima de 80 mil barris, parecer limpo e política escrita para os minoritários; pioraria com nova parada em Atlanta ou aquisição paga com emissão de ações.') }}

## 11. Fontes, critérios e divergências

{{ b.fontes('KPMG em 2024 e EY em 2025, com ressalva; EY no 2T26 e 3T26, sem ressalva', [
['Resultado do 3T26',[['Genial',u.gen],['XP',u.xp],['O Petróleo',u.ope],['Investir é Colocar e Só Começar',u.inv]]],
['Ecopetrol, conselho e nota de crédito',[['BPMoney, 26/08',u.bpm],['Seu Dinheiro, 29/08',u.s1],['Acionista, 09/12',u.aci],['Visno Invest, 08/12',u.vis]]],
['Diretoria e venda à Petrobras',[['Seu Dinheiro, 12/01',u.s2],['Seu Dinheiro, 28/04',u.s3]]]],
['**Dívida líquida:** R$ 7,58 bilhões (financeira) ou R$ 8,49 bilhões (com aquisições) no release; R$ ' ~ bi(v('saldo:2026-09-30','divida_liquida')) ~ ' bilhões na base da CVM, que não desconta parte das aplicações e derivativos.',
'**Produção de novembro, compra do Polo Pescada e início de poço novo:** só li as manchetes no Visno Invest.',
'**Não localizados:** edital da oferta (a página da B3 deu erro), plano de produção e capex da nova controladora e preços das opções de petróleo.']) }}
