---
empresa: Vibra Energia
titulo: Relatório Anual 2026
subsetor: Distribuição de combustíveis
data: 25 de dezembro de 2026. Dados até o 3T26; preços até 23/12/2026
precos_ate: 2026-12-23
---
{% set u = {'dv':'https://melhorinvestimento.net/noticias/dividendos-da-vibra-vbbr3-2027','dv2':'https://investidor10.com.br/noticias/vibra-vbbr3-vai-pagar-r-1-05-bilhao-em-dividendos-veja-datas-124249/','jcp':'https://www.analisedeacoes.com/noticias/vibra-vbbr3-aprova-557-milhoes-em-jcp-e-pagamento-sera-em-2027/','sa':'https://oespecialista.safra.com.br/analise/vibra-energia-amplia-lucro-e-reduz-divida/','ac':'https://acionista.com.br/vibra-cresce-no-trimestre-hora-de-entrar-em-vbbr3/','ce':'https://cenarioenergia.com.br/2026/11/05/vibra-ebitda-3t26-alavancagem-postos-petrobras-divida-liquida/','inv':'https://investirecocaresocomecar.com.br/vibra-vbbr3-lucro-3t26-margem/','bp':'https://bpmoney.com.br/mercado/vibra-vbbr3-lucra-r-24-bilhoes-e-supera-projecoes-no-3t26/','xp':'https://conteudos.xpi.com.br/acoes/relatorios/vibra-energia-vbbr3-resultados-do-3t26-pequena-surpresa-positiva-c-7-de-fcfe-yield-recorrente/','jb':'https://jornaldebrasilia.com.br/noticias/economia/fiscalizacao-aponta-que-vibra-elevou-preco-do-diesel-35-vezes-acima-do-custo/','gp':'https://www.gazetadopovo.com.br/economia/governo-autua-vibra-ipiranga-raizen-aumento-combustiveis/','rt':'https://www.riotimesonline.com/brazil-fuel-distributors-price-investigation-2026/','em':'https://www.em.com.br/economia/2026/03/7370973-briga-entre-vibra-e-rede-sol-chega-a-petrobras.html','bl':'https://www.bloomberglinea.com.br/negocios/de-vibra-a-ultrapar-distribuidoras-ganham-mercado-apos-operacoes-contra-o-crime/'} %}
{% set P = preco('VBBR3') %}{% set L = 'ltm:3T26' %}{% set vmb = vm()/1000 %}{% set vol = 9.612*4 %}{% set com = 0.184*4 %}{% set ev = vmb + 14.4 %}

# Vibra em 2026: lucro triplicado, dívida menor e uma margem sob suspeita

<p class="lide">A maior distribuidora do país lucrou em nove meses mais que o triplo do que havia lucrado em todo o ano de 2025 e usou o dinheiro para o que devia: pagar a dívida da compra da Comerc. O mesmo salto de margem que explica o lucro levou a empresa à mira da ANP e da Senacon.</p>

{{ b.kpis([[pct(P/entrada-1,1),'VBBR3 no ano, de R$ ' ~ num(entrada) ~ ' para R$ ' ~ num(P)],
['R$ ' ~ bi(v('9M26','lucro_liquido')) ~ ' bi','lucro em nove meses, contra R$ ' ~ bi(v('9M25','lucro_liquido')) ~ ' bi em 2025'],
['R$ 381','de EBITDA por metro cúbico no 3T26. Eram R$ 159 um ano antes'],
['1,0x','dívida líquida sobre EBITDA. Com a compra da Comerc, passou de 3x na base da CVM']]) }}

### O ano em seis conclusões

1. **A margem explica quase tudo.** O volume cresceu 4% no 3T26; o EBITDA por metro cúbico mais que dobrou.
2. **A empresa usou bem a sorte.** A dívida líquida caiu R$ 4,8 bilhões em nove meses.
3. **O pico foi o 2T26.** A margem caiu de R$ 456 para R$ 381 por m³ no 3T26. A volta ao normal já começou.
4. **O capital voltou a render.** O ROIC de {{ pct(ind('ltm','LTM 3T26','roic'),1,False) }} é o segundo maior da carteira.
5. **O ganho de mercado parece real.** A rede cresceu 595 postos em nove meses, contra 404 em todo o ano de 2025.
6. **Há processo por preço abusivo em aberto.** Sem multa até novembro, mas com risco reputacional para quem vende a marca Petrobras.

{{ b.leitura('A Vibra terminou setembro mais sólida do que começou o ano, e isso não se perde quando a margem cair. O erro a evitar é projetar o lucro de 2026 para sempre. Um lucro perto de R$ 5 bilhões, como o que o Morgan Stanley projeta para 2027, já seria mais do que o dobro de 2025, e é sobre ele que faz sentido olhar o preço.') }}

## 1. A empresa

A Vibra é a antiga BR Distribuidora. Não pertence mais à Petrobras, mas usa a marca nos postos por contrato. Vende para postos (varejo), para empresas, frotas e aviação (B2B) e, desde janeiro de 2025, controla a **Comerc**, de energia elétrica. A compra levou o endividamento para cima e a rentabilidade para baixo em 2025, e boa parte de 2026 foi dedicada a corrigir isso.

{{ b.tabela('Indicadores operacionais', ['Indicador','3T25','2T26','3T26'], [['Volume (milhões de m³)','9,26','9,05','9,61'],['EBITDA da distribuição (R$/m³)','159','456','381'],['EBITDA ajustado (R$ mi)','1.806','4.499','4.288'],['Caixa operacional ajustado (R$ mi)','3.785','3.771','2.701'],['Lucro líquido (R$ mi)','407','2.352','2.460']], 'Fonte: release do 3T26, conforme Investir é Colocar e Só Começar, 05/11. No 2T26, varejo rendeu R$ 436 por m³ e empresas, R$ 523 (Safra, 17/08); no 3T26, empresas caíram para R$ 369 (Acionista, 18/11).') }}

## 2. Linha do tempo de 2026

{{ b.linha_tempo([
['Janeiro a março','Guerra encarece o diesel a partir do fim de fevereiro','Origem da margem extraordinária'],
['09/03','Disputa com a Rede Sol por gasolina de aviação chega ao Cade e à Petrobras','Tema de concorrência'],
['19 e 20/03','ANP, Senacon e Polícia Federal autuam a Vibra por preço do diesel','Alta de R$ 1,06 por litro contra custo R$ 0,03 maior, segundo a fiscalização'],
['Abril','Governo lança subsídio ao diesel','Reduz a pressão sobre a bomba'],
['Agosto','2T26: lucro de R$ 2,35 bi e margem de R$ 456 por m³','Melhor trimestre da série'],
['21/09','Senacon abre processos sancionadores contra 12 empresas, entre elas a Vibra','Defesa em 20 dias'],
['08/10','Morgan Stanley prevê margem de R$ 230 a 240 por m³ nos próximos anos','Recomendação passa a neutra'],
['26/10','Tombo da bolsa','VBBR3 −10,1%'],
['04/11','3T26: lucro de R$ 2,46 bi, acima dos R$ 1,8 bi esperados','Ação cai 2,2% no dia seguinte: a margem já recuava'],
['Novembro','BB Investimentos eleva recomendação; ação sobe 8,4% em 26/11','Mercado volta a olhar a dívida menor'],
['01 e 02/12','Aprova R$ 557 mi em juros sobre capital próprio e R$ 1,05 bi em dividendos','Recebe quem tiver a ação em 30/12'],
]) }}

## 3. A ação

{{ b.acao([('2026-02-23',1),('2026-03-12',2),('2026-05-08',3),('2026-09-02',4),('2026-10-26',5),('2026-11-26',6),('2026-12-09',7)]) }}

{{ b.movimentos([['2026-02-23','Não localizei causa'],['2026-03-12','Dia do imposto de exportação e de pressão sobre o preço dos combustíveis'],['2026-05-08','Não localizei causa'],['2026-09-02','Alta geral da bolsa'],['2026-10-26','Tombo geral da bolsa'],['2026-11-26','Alta geral da bolsa'],['2026-12-09','Não localizei causa']]) }}

A VBBR3 chegou a R$ 39,97 em 23 de setembro e recuou cerca de 20%. A queda começou antes da eleição, quando analistas passaram a tratar a margem como passageira. Ela subiu menos que a UGPA3 no ano: a Vibra partiu de mais dívida e é mais dependente de um negócio só.

{{ b.setor() }}

## 4. Operação: de onde veio a margem

**Três causas, com prazos diferentes.**

1. **Estoque e preço defasado (curta).** A Petrobras vendeu abaixo da paridade de importação em parte do ano. Quem compra dela e revende num mercado em que o importado custa mais ganha a diferença. A própria administração falou em ganhos conjunturais.
2. **Combate à sonegação (longa, se durar).** Entre agosto e o fim de 2025, a Vibra ganhou 1,3 ponto percentual de participação em gasolina ({{ b.fonte('Bloomberg Línea, 04/12/2025', u.bl) }}).
3. **Rede maior (longa).** São 7.686 postos, com 210 novos só no 3T26.

{{ b.tabela('Exercício: o valor da Vibra com margens diferentes', ['EBITDA por m³','EBITDA anual do grupo (R$ bi)','Valor da firma/EBITDA'], [
['R$ 159 (3T25)', num(159*vol/1000+com,1), num(ev/(159*vol/1000+com),1)~'x'],
['R$ 235 (meio da faixa do Morgan Stanley)', num(235*vol/1000+com,1), num(ev/(235*vol/1000+com),1)~'x'],
['R$ 381 (3T26)', num(381*vol/1000+com,1), num(ev/(381*vol/1000+com),1)~'x']],
'Cálculo próprio. Volume do 3T26 anualizado (' ~ num(vol,1) ~ ' milhões de m³) e Comerc em R$ 184 milhões por trimestre (XP). Valor da firma: valor de mercado de 23/12 mais dívida líquida publicada de R$ 14,4 bilhões.') }}

Cada R$ 10 por metro cúbico valem cerca de R$ {{ num(10*vol,0) }} milhões de EBITDA por ano. É a sensibilidade mais útil para acompanhar a empresa.

## 5. Resultado

{{ b.trimestres(1) }}

{{ b.dre() }}

A receita cresceu {{ num((v('9M26','receita_liquida')/v('9M25','receita_liquida')-1)*100,0) }}%, e o lucro bruto quase dobrou. As despesas ficaram estáveis no acumulado, mas com ajuda do começo do ano. No 1T26, a linha de despesas foi de só R$ {{ num(-v('trimestre:1T26','despesas_operacionais'),0) }} milhões, contra mais de R$ 1,2 bilhão nos trimestres seguintes. Isso sugere uma **receita extraordinária** no período, que não consegui identificar nas fontes. Vale procurar na nota explicativa antes de comparar o ano.

## 6. Balanço

{{ b.balanco() }}

{{ b.indices({'liq_corrente':'boa, mesmo pagando dívida','endiv_geral':'voltando ao nível de 2024','dl_ebitda':'de 3,3x para 1,2x em nove meses','margem_ebitda':'a menor da carteira, por natureza','roe':'puxado pela margem do ano','roic':'dobrou em relação a 2025','giro_ativo':'menor desde a compra da Comerc','lpa':'recupera e supera 2024','vpa':'cresce com lucro retido','ciclo_financeiro':'mais eficiente'}) }}

A KPMG revisou os trimestres sem ressalva. Em 2025, tratou como principais assuntos a compra da Comerc e os **contratos de energia marcados a mercado**. O segundo exige atenção: comercializadora de energia pode registrar lucro hoje com base em preços futuros estimados. É a parte menos transparente do balanço.

## 7. Caixa e dívida: o melhor uso do ano

{{ b.caixa() }}

{{ b.divida() }}

De cada R$ 100 de caixa operacional, menos de R$ {{ num(v('9M26','capex')/v('9M26','fco')*100+1,0) }} foram para capex. Distribuição pede pouco investimento, e isso permite reduzir dívida depressa. O custo médio caiu de CDI + 0,66 para CDI + 0,22 ponto percentual, e o prazo subiu para 5,1 anos ({{ b.fonte('Safra, 17/08', u.sa) }}). A Comerc, sozinha, ainda deve 3,4 vezes o próprio EBITDA.

Os juros sobre capital próprio de 2026 somam cerca de R$ 1,5 bilhão, R$ 1,21 por ação, com pagamento previsto para 2027.

Em 2 de dezembro, a empresa aprovou também R$ 1,05 bilhão em dividendos, cerca de R$ 0,88 por ação ou {{ pct(0.8775/P,1,False) }} do preço de 23/12. São duas parcelas iguais, em 15 de março e 15 de junho de 2027. Um dia antes, havia aprovado R$ 557 milhões em juros sobre capital próprio, R$ 0,47 bruto por ação, que só serão pagos em 15 de dezembro de 2027 e sem correção ({{ b.fonte('Melhor Investimento', u.dv) }}; {{ b.fonte('Análise de Ações', u.jcp) }}). **Dinheiro que chega um ano depois vale menos:** a 13,75% ao ano, R$ 0,47 em dezembro de 2027 equivalem hoje a cerca de R$ {{ num(0.4655/1.1375,2) }}, antes do imposto.

## 8. Preço

{{ b.multiplos() }}

{{ b.tabela('P/L ao preço de hoje, com lucros diferentes', ['Lucro usado','R$ bilhões','P/L'], [
['12 meses até o 3T26', num(v(L,'lucro_controladores')/1000,1), num(vmb/(v(L,'lucro_controladores')/1000),1)~'x'],
['Projeção do Morgan Stanley para 2026','8,1', num(vmb/8.08,1)~'x'],['Projeção do Morgan Stanley para 2027','5,0', num(vmb/5.01,1)~'x'],
['2025', num(v('anual:2025','lucro_controladores')/1000,1), num(vmb/(v('anual:2025','lucro_controladores')/1000),1)~'x']],
'Cálculo próprio com valor de mercado de R$ ' ~ num(vmb,1) ~ ' bilhões. Projeções do banco de 08/10, conforme Investir é Colocar e Só Começar.') }}

O múltiplo de 2027 é cerca de 60% maior que o de 2026. Quem diz que a Vibra está barata e quem diz que está no preço certo usam, na prática, linhas diferentes dessa tabela.

## 9. Controvérsias

- **Autuação de março.** Segundo a fiscalização, entre 27 de fevereiro e 19 de março a base de Heliópolis, em São Paulo, elevou o diesel de cerca de R$ 5,38 para R$ 6,45 por litro, enquanto o custo passou de R$ 4,81 para R$ 4,84. A alta de preço teria sido cerca de 35 vezes a de custo ({{ b.fonte('Jornal de Brasília, 24/03', u.jb) }}). A Vibra afirma que colaborou e segue à disposição.
- **Processo sancionador.** Aberto pela Senacon em 21 de setembro, por possível elevação sem justa causa. Sem multa ou conclusão até 8 de novembro ({{ b.fonte('Rio Times', u.rt) }}). O Cade avalia possível cartel ({{ b.fonte('Gazeta do Povo, 20/03', u.gp) }}).
- **O argumento dos dois lados.** O custo de reposição sobe antes do custo contábil: quem vai recomprar mais caro reajusta antes. Esse é o ponto de defesa do setor. O ponto da acusação é que o preço subiu sobre estoque barato. **Os dois podem ser verdade ao mesmo tempo**, e é por isso que o caso importa para a margem de 2026.
- **Rede Sol.** Disputa comercial sobre logística de gasolina de aviação, levada ao Cade ({{ b.fonte('Estado de Minas, 09/03', u.em) }}).

## 10. Diagnóstico e o que falta para fechar 2026

{{ b.regua({'cresc_receita':'Preço e volume','margem_ebitda':'A menor da carteira, por ser distribuição','roic':'Segundo maior da carteira','dl_ebitda':'Queda rápida no ano','liq_corrente':'Boa posição de caixa e recebíveis','retorno':'Subiu, mas longe da máxima'}, 'Regular', 'Gestão disciplinada, com processo por preço em aberto') }}

{{ b.lados(['Dívida caiu R$ 4,8 bilhões em nove meses.','Rede de postos em expansão acelerada.','Pouco capex, muito caixa.','Espaço para mais proventos com a alavancagem em 1,0x.'],
['Margem em normalização desde o 2T26.','Processo da Senacon e análise do Cade.','Comerc ainda endividada.','Dependência da política de preços da Petrobras.']) }}

### Três cenários para 2027

- **Margem entre R$ 230 e R$ 240 por m³.** Lucro perto de R$ 5 bilhões e proventos maiores, já com pouca dívida.
- **Margem sustentada acima de R$ 300.** Exigiria combate firme à sonegação e petróleo volátil. É possível, mas não é base prudente.
- **Volta ao nível de 2025.** Concorrência ilegal e refinaria repassando preço cheio. O lucro cairia a menos da metade.

### Ficha para completar com o 4T26

{{ b.ficha([['EBITDA da distribuição (R$/m³)','n.d.','381 (3T26)'],['Dívida líquida publicada (R$ bi)','19,2 (aprox.)','14,4'],['Postos na rede','n.d.','7.686']], 'A dívida publicada de dezembro de 2025 é conta própria: 14,4 mais a redução de 4,8 informada.') }}

**Perguntas para o fechamento:**

1. Em quanto fechou a margem do 4T26? Abaixo de R$ 300 confirma a normalização.
2. O que foi a receita extraordinária do 1T26?
3. Houve ajuste de valor na Comerc?
4. Que proventos virão além dos já aprovados em dezembro?
5. Saiu decisão da Senacon?

{{ b.indicacao('A Vibra aproveitou um ano excepcional para arrumar o balanço, e esse ganho permanece. O acompanhamento deve se concentrar na margem por metro cúbico, no crescimento da rede e na Comerc. A leitura melhoraria com margem estável acima de R$ 250 e dívida abaixo de uma vez o EBITDA; pioraria com perda de participação ou multa relevante.') }}

## 11. Fontes, critérios e divergências

{{ b.fontes('KPMG, sem ressalva; compra da Comerc e derivativos de energia como principais assuntos de 2025', [
['Resultados',[['Safra, 2T26',u.sa],['Investir é Colocar e Só Começar, 3T26',u.inv],['BPMoney',u.bp],['Cenário Energia',u.ce],['Acionista',u.ac],['XP',u.xp]]],
['Proventos',[['Melhor Investimento',u.dv],['Investidor10',u.dv2],['Análise de Ações',u.jcp]]],
['Preços e concorrência',[['Jornal de Brasília',u.jb],['Gazeta do Povo',u.gp],['Rio Times',u.rt],['Estado de Minas',u.em],['Bloomberg Línea',u.bl]]]],
['**Margem do 3T26:** R$ 381 por m³ (XP e tabela do release) ou R$ 427 (Cenário Energia). Uso a primeira.',
'**EBITDA:** R$ 4,29 bilhões ajustado, R$ 3,84 bilhões recorrente (XP) e R$ ' ~ bi(v('trimestre:3T26','ebitda'),2) ~ ' bilhões contábil.',
'**Dívida líquida:** R$ 14,4 bilhões com arrendamentos (empresa); R$ ' ~ bi(v('saldo:2026-09-30','divida_liquida')) ~ ' bilhões na base da CVM, só empréstimos.',
'**Proventos.** Os R$ 1,05 bilhão de dividendos não entram no total de cerca de R$ 1,5 bilhão de juros sobre capital próprio citado na seção 7. Li três veículos, não o fato relevante.',
'**Release do 3T26:** não localizado; os números vêm de quem o reproduziu.',
'O Rio Times informa que seu texto é produzido por sistema automatizado. Usei só o que tem número de despacho oficial.']) }}
