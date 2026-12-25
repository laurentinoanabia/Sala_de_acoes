---
empresa: Ultrapar
titulo: Relatório Anual 2026
subsetor: Distribuição de combustíveis
data: 25 de dezembro de 2026. Dados até o 3T26; preços até 23/12/2026
precos_ate: 2026-12-23
---
{% set u = {'r2':'https://api.mziq.com/mzfilemanager/v2/d/4282e939-a6dc-401d-a873-e3c28b7e48df/32716fc3-c271-6e10-cbaa-d4bfd0398160?origin=2','mf':'https://www.fool.com/earnings/call-transcripts/2026/11/13/ultrapar-ugp-q3-2026-earnings-call-transcript/','eq':'https://equibles.com/stocks/ugp/calls/2026-q3','vis':'https://visnoinvest.com.br/news/16431','bp':'https://bpmoney.com.br/mercado/acoes/ultra-ugpa3-lucro-2-7-bi-3t-dividendos/','b247':'https://www.brasil247.com/negocios/ultrapar-amplia-receita-em-20-e-tem-lucro-de-r-27-bilhoes-no-terceiro-trimestre-de-2026/','ce':'https://cenarioenergia.com.br/2026/11/12/ultrapar-lucra-2-7-bilhoes-3t26-ipiranga-ultragaz/','mi':'https://melhorinvestimento.net/noticias/dividendos-ultrapar-ugpa3-3t26','bl':'https://www.bloomberglinea.com.br/negocios/de-vibra-a-ultrapar-distribuidoras-ganham-mercado-apos-operacoes-contra-o-crime/','gp':'https://www.gazetadopovo.com.br/economia/governo-autua-vibra-ipiranga-raizen-aumento-combustiveis/','rt':'https://www.riotimesonline.com/brazil-fuel-distributors-price-investigation-2026/','mc':'https://mercadoeconsumo.com.br/26/03/2026/economia/promotoria-aponta-que-posto-ipiranga-carrefour-e-casas-bahia-pagaram-por-fura-fila-do-icms/amp/','icl':'https://iclnoticias.com.br/economia/ministerio-publico-cita-farma-conde/'} %}
{% set P = preco('UGPA3') %}{% set L = 'ltm:3T26' %}{% set vmb = vm()/1000 %}
{% set outros = (467+142+303)*4/1000 %}{% set ev = vmb + 11.002 + v('saldo:2026-09-30','nao_controladores')/1000 %}

# Ultrapar em 2026: a melhor ação do setor, numa margem que não deve durar

<p class="lide">A Ipiranga ganhou mercado de concorrentes que sonegavam e vendeu combustível com uma margem que o setor não via. O resultado dobrou, e a ação foi a que mais subiu entre as 20 da carteira. A empresa é boa. A questão para 2027 é quanto do lucro de 2026 é da empresa e quanto é do ano.</p>

{{ b.kpis([[pct(P/entrada-1,1),'UGPA3 no ano, de R$ ' ~ num(entrada) ~ ' para R$ ' ~ num(P) ~ '. A melhor da carteira'],
['R$ 9,1 bi','EBITDA recorrente em nove meses, 105% acima de 2025'],
['~R$ 338','de EBITDA por metro cúbico na Ipiranga no 3T26, contra ~R$ 144 um ano antes'],
['1,0x','dívida líquida sobre EBITDA, contra 1,7x em setembro de 2025']]) }}

### O ano em seis conclusões

1. **Foi o ano da Ipiranga.** Ela gerou R$ 2,3 bilhões dos R$ 3,1 bilhões de EBITDA recorrente do 3T26.
2. **A margem subiu por dois motivos diferentes.** Um é estrutural, a saída de concorrentes ilegais. O outro é passageiro, a volatilidade do petróleo com a guerra.
3. **O lucro do 3T26 está inflado.** Dos R$ 2,7 bilhões, uma parte grande veio de R$ 1,55 bilhão em créditos fiscais.
4. **O caixa contou outra história no trimestre.** Entraram só R$ 140 milhões da operação, porque a empresa pagou adiantamentos de fornecedores e espera receber subsídio do governo.
5. **Os outros negócios andaram de lado.** Ultragaz +1%, Ultracargo +6% e Hidrovias −16% no 3T26.
6. **Há duas apurações a acompanhar:** preços abusivos de diesel e créditos de ICMS em São Paulo. Nenhuma tem condenação.

{{ b.leitura('A Ultrapar combina o melhor retorno do ano com qualidade de lucro que exige filtro. Tirando os créditos fiscais e supondo margem menor, ela continua valendo a atenção, mas deixa de parecer barata. O ganho de mercado contra a ilegalidade é o que pode sobreviver a 2026, e é por ele que a empresa deve ser julgada.') }}

## 1. A empresa

A Ultrapar é uma **holding operacional**: controla empresas diferentes e aloca capital entre elas. São quatro: **Ipiranga** (combustíveis), **Ultragaz** (gás de cozinha), **Ultracargo** (armazenagem de líquidos em portos) e **Hidrovias do Brasil** (transporte por rios), cujo controle assumiu em maio de 2025.

{{ b.tabela('EBITDA ajustado recorrente por negócio, em R$ milhões', ['Negócio','3T25','3T26','Variação','Peso no 3T26'], [
['Ipiranga','892','2.280','+156%','73%'],['Ultragaz','~462','467','+1%','15%'],['Hidrovias','~361','303','−16%','10%'],['Ultracargo','~134','142','+6%','5%'],['**Grupo**','~1.780','**3.103**','+74%','100%']],
'Fonte: Brasil 247, 12/11, sobre o release. "~": cálculo próprio pelas variações. Os pesos somam mais de 100% porque as despesas da holding são negativas.') }}

**Distribuidora ganha por volume, não por preço.** Ela compra da refinaria, mistura, transporta e revende ao posto. A margem é de centavos por litro sobre um produto que custa mais de R$ 6 na bomba. Por isso a margem EBITDA percentual ({{ pct(ind('ltm','LTM 3T26','margem_ebitda'),1,False) }}) parece ruim ao lado da de uma petroleira. A medida certa é **reais por metro cúbico** (mil litros).

## 2. Linha do tempo de 2026

{{ b.linha_tempo([
['Março','Guerra encarece o diesel; ANP, Senacon e Polícia Federal autuam distribuidoras, entre elas a Ipiranga','Apuração de aumento sem justa causa'],
['26/03','Operação em São Paulo cita a Ipiranga em caso de liberação acelerada de ICMS','Suspeita, sem denúncia contra a empresa nas fontes lidas'],
['Abril','Governo cria subsídio ao diesel importado; a Ipiranga adere','Gera crédito a receber da União'],
['17/06','Aprova recompra de até 18 milhões de ações','Devolve capital com a ação em alta'],
['12/08','2T26: lucro de R$ 1,68 bi e dividendo de R$ 1,00 por ação','Pico de margem na Ipiranga'],
['Julho e agosto','Ultracargo entrega ampliações em Itaqui e Suape','Capacidade 12% maior'],
['21/09','Senacon abre 12 processos sancionadores, um deles contra a Ipiranga','Prazo de defesa de 20 dias; sem multa até novembro'],
['21/10','Ação chega à máxima do ano, R$ 40,03','Antes do segundo turno'],
['26/10','Tombo geral da bolsa após o segundo turno','UGPA3 cai 8,6%, menos que o índice'],
['11/11','3T26: lucro de R$ 2,70 bi, com créditos fiscais; dividendo de R$ 1,00','Lucro acima e EBITDA abaixo do esperado'],
['03/12','Pagamento de cerca de R$ 1,1 bi em dividendos','Segundo pagamento do semestre'],
]) }}

## 3. A ação

{{ b.acao([('2026-01-21',1),('2026-03-23',2),('2026-08-07',3),('2026-08-13',4),('2026-09-25',5),('2026-10-26',6),('2026-11-12',7)]) }}

{{ b.movimentos([['2026-01-21','Alta geral da bolsa'],['2026-03-23','Alta geral da bolsa'],['2026-08-07','Dias antes do balanço; não localizei causa'],['2026-08-13','Resultado do 2T26 e dividendo'],['2026-09-25','Queda junto com a Vibra; não localizei causa'],['2026-10-26','Tombo geral da bolsa'],['2026-11-12','Resultado do 3T26']]) }}

A UGPA3 caiu menos que o índice em 26/10 e subiu nas duas divulgações de resultado. A alta do ano foi construída aos poucos, e isso costuma indicar revisão de lucro para cima, não aposta em notícia. Os dividendos pagos em 2026 somam cerca de R$ 2 por ação e não estão no retorno acima.

{{ b.setor() }}

## 4. Operação: o que mudou na Ipiranga

**Menos concorrência desleal.** Desde agosto de 2025, operações contra o crime organizado no setor, como a Carbono Oculto, tiraram do mercado distribuidoras que não pagavam imposto. Quem sonega vende abaixo do custo de quem paga. Segundo a administração, a fatia desses agentes caiu de 22,5% para 18,8% ({{ b.fonte('teleconferência do 3T26', u.eq) }}). O volume da Ipiranga subiu 9%, para 6,74 milhões de m³.

**Mais volatilidade.** Com o petróleo mudando de preço toda semana, quem tem estoque comprado antes da alta ganha na revenda. Em 2026 a Petrobras também vendeu diesel abaixo do preço de importação durante parte do ano. Esses efeitos passam.

{{ b.tabela('Exercício: quanto vale o grupo com margens diferentes na Ipiranga', ['EBITDA por m³ na Ipiranga','EBITDA anual da Ipiranga','EBITDA do grupo','Valor da firma/EBITDA'], [
['R$ 144 (3T25)', num(144*26.94/1000,1), num(144*26.94/1000+outros,1), num(ev/(144*26.94/1000+outros),1)~'x'],
['R$ 235 (faixa que o Morgan Stanley usa para a Vibra)', num(235*26.94/1000,1), num(235*26.94/1000+outros,1), num(ev/(235*26.94/1000+outros),1)~'x'],
['R$ 338 (3T26)', num(338*26.94/1000,1), num(338*26.94/1000+outros,1), num(ev/(338*26.94/1000+outros),1)~'x']],
'Cálculo próprio, em R$ bilhões. Volume do 3T26 anualizado (26,9 milhões de m³); os outros três negócios no ritmo do 3T26 (R$ ' ~ num(outros,1) ~ ' bi), sem despesas da holding. Valor da firma de R$ ' ~ num(ev,1) ~ ' bi: valor de mercado de 23/12, dívida líquida publicada e não controladores.') }}

A diferença entre a primeira e a última linha é toda a discussão sobre a ação. Escolher a linha é julgamento; a do meio me parece a base mais prudente para 2027.

## 5. Resultado

{{ b.trimestres(1) }}

{{ b.dre() }}

A receita subiu {{ num((v('9M26','receita_liquida')/v('9M25','receita_liquida')-1)*100,0) }}% e o lucro bruto dobrou. Em distribuição, isso é margem.

**Limpando o 3T26.** Os créditos fiscais de R$ 1,55 bilhão são valores que a Ipiranga reconheceu ter direito a recuperar. Não vieram de vender combustível em 2026. Retirando o valor cheio, o lucro de R$ 2,70 bilhões cairia para R$ 1,15 bilhão; retirando já líquido de 34% de imposto, para R$ 1,67 bilhão. O número verdadeiro fica nessa faixa, e o release do 3T26, que não localizei, deve informar. Nos dois casos, é mais que os R$ 0,77 bilhão do 3T25.

## 6. Balanço

{{ b.balanco() }}

{{ b.indices({'liq_corrente':'estável e confortável','endiv_geral':'caiu com o lucro','comp_endiv':'quase metade é de curto prazo','dl_ebitda':'metade da de 2025','margem_ebitda':'pequena por natureza, mas subiu 60%','margem_liquida':'inclui créditos fiscais','roe':'inflado pelos créditos','roic':'muito acima do histórico','giro_ativo':'alto: vende três vezes o ativo por ano','ciclo_financeiro':'pagou fornecedores mais cedo','lpa':'mais que dobrou','vpa':'cresce com lucro retido'}) }}

O salto do imobilizado entre 2024 e 2025 foi a consolidação da Hidrovias, tema que a Deloitte tratou como principal assunto de auditoria. Os relatórios de 2026 saíram sem ressalva.

## 7. Caixa e dívida: o trimestre do risco sacado

{{ b.caixa() }}

{{ b.divida() }}

**Risco sacado** é quando um banco antecipa o pagamento ao fornecedor, e a empresa paga o banco depois. Funciona como empréstimo, mas aparece como conta a pagar. No 3T26 a Ultrapar liquidou cerca de R$ 1,98 bilhão dessas operações. O caixa operacional caiu a R$ 140 milhões, e os empréstimos subiram R$ {{ bi((v('saldo:2026-09-30','emprestimos_cp')+v('saldo:2026-09-30','emprestimos_lp'))-(v('saldo:2026-06-30','emprestimos_cp')+v('saldo:2026-06-30','emprestimos_lp'))) }} bilhão. Também havia R$ 661 milhões de subsídio ao diesel a receber do governo. Sem os dois itens, o caixa operacional seria de R$ 2,78 bilhões.

**Como ler:** trocar risco sacado por dívida comum deixa o balanço mais transparente. O trimestre ficou feio, mas a empresa ficou mais fácil de entender.

**A dívida não saltou; mudou de nome.** Em junho, a empresa publicava R$ 8,86 bilhões de dívida líquida e informava, à parte, R$ 1,98 bilhão de risco sacado. Com essa parcela e mais R$ 39 milhões de outros financiamentos de fornecedores, eram R$ 10,89 bilhões, ou 1,1 vez o EBITDA ({{ b.fonte('release do 2T26', u.r2) }}). Em setembro, a dívida publicada foi de cerca de R$ 11 bilhões, 1,0 vez. Na mesma base, praticamente não houve aumento.

## 8. Preço

{{ b.multiplos('O lucro de 12 meses inclui os créditos fiscais do 3T26.') }}

O P/L de {{ num(hoje('p_l'),1) }}x usa o lucro com créditos. Sem R$ 1,0 bilhão deles, já líquidos de imposto, passaria a {{ num(vmb/((v(L,'lucro_controladores'))/1000-1.02),1) }}x. Não localizei preço-alvo de corretora em fonte aberta.

## 9. Controvérsias

- **Preço do diesel.** Em março, uma força-tarefa federal autuou Vibra, Ipiranga e Raízen por aumentos que teriam superado a alta de custo. A Ipiranga respondeu que a ANP olhou só uma parte da formação de preço ({{ b.fonte('Gazeta do Povo, 20/03', u.gp) }}). Em 21 de setembro a Senacon abriu processos sancionadores contra 12 empresas. Até 8 de novembro não havia multa nem conclusão ({{ b.fonte('Rio Times', u.rt) }}). O Cade avalia se houve cartel.
- **ICMS em São Paulo.** Promotores suspeitam que executivos da Ipiranga participaram de conversas com fiscais para antecipar a devolução de ICMS ({{ b.fonte('Mercado&Consumo, 26/03', u.mc) }}). Em setembro, a empresa disse que contratar escritórios para temas fiscais é atividade regular, que não foi notificada e que uma **apuração independente não encontrou indício de irregularidade** de seus funcionários ({{ b.fonte('ICL Notícias, 04/09', u.icl) }}). Não localizei denúncia ou decisão contra ela.
- **Por que os dois casos importam juntos:** os créditos tributários foram parte grande do lucro do 3T26. Não há, nas fontes, ligação entre esses créditos e a investigação. Mas a origem deles merece ser lida na nota explicativa.

## 10. Diagnóstico e o que falta para fechar 2026

{{ b.regua({'cresc_receita':'Volume e preço','margem_ebitda':'Baixa por natureza da distribuição','roic':'Terceiro maior da carteira','dl_ebitda':'Metade da de um ano antes','liq_corrente':'Confortável','retorno':'A melhor da carteira'}, 'Regular', 'Boa alocação de capital, com duas apurações em aberto') }}

{{ b.lados(['Ganho de mercado sobre distribuidoras ilegais.','Dívida de uma vez o EBITDA.','Dividendos semestrais e recompra.','Administração espera margem do 4T26 acima da do 3T26.'],
['Margem muito acima do histórico.','Três dos quatro negócios sem crescimento forte.','Apurações de preço e de ICMS abertas.','Subsídio a receber do governo.']) }}

### Três cenários para 2027

- **Margem normaliza para perto de R$ 235 por m³.** O lucro cai em relação a 2026, mas fica bem acima de 2025. É o cenário mais citado para o setor.
- **Fiscalização afrouxa.** Os ilegais voltam, e a margem retorna ao nível de 2025. Seria o pior caso para a tese.
- **Petróleo volátil de novo.** Mais ganho de estoque e mais pressão política sobre o preço.

### Ficha para completar com o 4T26

{{ b.ficha([['EBITDA ajustado recorrente (R$ mi)','n.d.','9.080'],['EBITDA da Ipiranga (R$/m³)','n.d.','~338 (3T26)'],['Dívida líquida publicada (R$ bi)','n.d.','11,0']]) }}

**Perguntas para o fechamento:**

1. A margem da Ipiranga se manteve, como indicou a administração?
2. Que créditos fiscais foram reconhecidos, e com que efeito de imposto?
3. O governo pagou os R$ 661 milhões?
4. Ainda resta risco sacado no balanço?
5. Houve multa da Senacon ou avanço no Cade?

{{ b.indicacao('A Ultrapar foi a melhor ação do setor e uma das melhores operações. O acompanhamento deve se concentrar na margem por metro cúbico, na fatia dos ilegais e no caixa sem efeitos extraordinários. A leitura pioraria com margem abaixo de R$ 200 por m³ por dois trimestres ou com avanço das apurações; melhoraria se o ganho de volume continuasse com margem normal.') }}

## 11. Fontes, critérios e divergências

{{ b.fontes('Deloitte, sem ressalva; controle da Hidrovias como principal assunto de auditoria de 2025', [
['Resultado do 3T26',[['Brasil 247',u.b247],['Cenário Energia',u.ce],['BPMoney',u.bp],['Visno Invest',u.vis],['Melhor Investimento',u.mi],['transcrição da teleconferência',u.eq],['Motley Fool, transcrição completa',u.mf],['release do 2T26',u.r2]]],
['Mercado ilegal',[['Bloomberg Línea, 04/12/2025',u.bl]]],
['Apurações',[['Gazeta do Povo, 20/03',u.gp],['Rio Times, 21/09',u.rt],['Mercado&Consumo, 26/03',u.mc],['ICL Notícias, 04/09',u.icl]]]],
['**EBITDA do 3T26:** R$ 4,63 bilhões ajustado, com créditos fiscais; R$ 3,10 bilhões recorrente; R$ ' ~ bi(v('trimestre:3T26','ebitda'),2) ~ ' bilhões contábil (CVM).',
'**ICMS.** O Rio Times lista a Ipiranga entre empresas que teriam se beneficiado; a ICL diz que o escritório contratado por ela não é acusado. Uso as duas como suspeita, não como fato.',
'**EBITDA por m³** é divisão própria do EBITDA recorrente da Ipiranga pelo volume.',
'**Teleconferência:** parte da transcrição foi lida em resumo automático; a previsão de margem do 4T26 vem dela. Uma segunda transcrição, lida em 25/12, confirma EBITDA recorrente, lucro, dívida e a previsão.',
'**Hidrovias:** queda de 16% no total ou de 8% só nas operações que continuam, segundo a teleconferência.',
'**Release do 3T26:** não localizado.']) }}
