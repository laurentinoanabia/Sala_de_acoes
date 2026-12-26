---
empresa: Metalúrgica Gerdau
titulo: Relatório Anual 2026
subsetor: Siderurgia (holding)
data: 25 de dezembro de 2026. Dados até o 3T26; preços até 23/12/2026
precos_ate: 2026-12-23
---
{% set u = {'rel':'https://financialfilings.com/filings/metalurgica-gerdau-sa/earnings-release/2026/74765913/','itr':'https://investidor10.com.br/acoes/link_comunicado/GOAU3/46700/','vi':'https://visnoinvest.com.br/news/15908/metalurgica-gerdau-goau4-registra-lucro-ajustado-de-r-15-bi-no-3t26','bp':'https://bpmoney.com.br/mercado/acoes/gerdau-ggbr4-goau4-dividendos-valor-data-dezembro-2026/','mt':'https://moneytimes.com.br/retorno-em-dose-dupla-gerdau-e-metalurgica-rnda/','fb':'https://forbes.com.br/forbes-money/2026/08/gerdau-cancela-milhoes-acoes/','q2':'https://quartr.com/events/metalurgica-gerdau-s-a-goau4-q2-2026_FVgHfsiK','mm':'https://monitormercantil.com.br/ianalise-gerdau-ggbr4/','op':'https://opetroleo.com.br/gerdau-ggbr4-tem-lucro-de-r-152-bilhao-no-3o-trimestre-de-2026-mas-brasil-preocupa/','pl':'https://plotos.com.br/gerdau-ggbr4-resultados-3t26/','br2':'https://brapi.dev/news/gerdau-reduz-capex-de-2026-para-r-4-4-bilhoes-e-preve-2cc668d3'} %}
{% set P = preco('GOAU4') %}{% set P3 = preco('GOAU3') %}{% set PG = preco('GGBR3') %}{% set PG4 = preco('GGBR4') %}{% set L = 'ltm:3T26' %}
{% set nq = 716.8*0.98 %}{% set cxh = 7686-7617 %}{% set anav = nq*PG+cxh %}{% set desc = 1-vm()/anav %}

# Metalúrgica Gerdau em 2026: a Gerdau por outra porta

<p class="lide">A Metalúrgica Gerdau existe para controlar a Gerdau. O balanço é praticamente o mesmo, linha por linha. A diferença está no que sobra para cada acionista e no preço que se paga por isso. Em 2026, quem entrou por esta porta ganhou um pouco mais.</p>

{{ b.kpis([[pct(P/entrada-1,1),'GOAU4 no ano, de R$ ' ~ num(entrada) ~ ' para R$ ' ~ num(P)],
[pct(PG4/20.51-1,1),'GGBR4 no mesmo período'],
['36%','do lucro da Gerdau pertence aos acionistas da Metalúrgica'],
[num(desc*100,0) ~ '%','de desconto sobre o valor das ações da Gerdau (estimativa própria)']]) }}

### O ano em seis conclusões

1. **É o mesmo negócio.** Receita, EBITDA e dívida são os da Gerdau, consolidados.
2. **O lucro não é o mesmo.** Dos R$ {{ num(v('trimestre:3T26','lucro_liquido'),0) }} milhões do 3T26, só R$ {{ num(v('trimestre:3T26','lucro_controladores'),0) }} milhões ficaram com os acionistas da Metalúrgica.
3. **A holding não tem empréstimos próprios.** O balanço individual de junho não traz nenhum, e mostra R$ 30,7 milhões em caixa.
4. **O retorno superou o da controlada.** Foram {{ num((P/entrada-PG4/20.51)*100,1) }} pontos a mais que GGBR4.
5. **Os dividendos cresceram.** De R$ 0,05 em março para R$ 0,16 em dezembro, por ação.
6. **Os riscos são herdados.** Tarifa americana e mercado brasileiro decidem o resultado aqui também.

{{ b.leitura('Analisar a Metalúrgica Gerdau é analisar a Gerdau e depois fazer uma conta de participação. A holding é limpa: sem dívida relevante, sem outro negócio, sem processo de destaque nas fontes lidas. Por isso o desconto dela é bem menor que o da Bradespar. A comparação entre as duas holdings da carteira ensina que desconto não é presente. Costuma ser o preço de um problema, e aqui o problema é pequeno.') }}

## 1. A empresa: controle com pouco capital

A Metalúrgica Gerdau tem **98,0% das ações ordinárias** da Gerdau, que dão direito a voto, e **35,4% do capital total** ({{ b.fonte('Monitor Mercantil', u.mm) }}, com base no Formulário de Referência). A família controladora manda na Metalúrgica, que manda na Gerdau. Essa estrutura em degraus se chama **pirâmide de controle** e permite dirigir uma empresa grande com uma parcela pequena do capital dela.

{{ b.tabela('Os dois níveis no 3T26, em R$ milhões', ['','Gerdau','Metalúrgica Gerdau'], [
['Receita líquida','18.691','18.691'],['EBITDA contábil','3.654','3.651'],['Lucro líquido consolidado','1.563','1.562'],['**Lucro dos acionistas da empresa**','**1.554**','**556**'],['Patrimônio dos acionistas da empresa',num(54848-193,0),num(54924-35264,0)]],
'Fonte: ITR do 3T26 das duas empresas (CVM), via base fundamentalista.') }}

**Cuidado com manchetes.** Notícias dizem que a Metalúrgica “lucrou R$ 1,5 bilhão” no trimestre. É o consolidado. O dono de GOAU4 participa de R$ 556 milhões.

## 2. Linha do tempo de 2026

{{ b.linha_tempo([
['23/02','Dividendo de R$ 0,05 por ação, pago em 19/03','Primeiro do ano, sobre um 4T25 fraco'],
['20/03','GOAU4 fecha a R$ 7,82, mínima do ano','O mercado ainda olhava a baixa de ativos'],
['04/08','Cancela 2,2 milhões de preferenciais','Recompra também na holding'],
['05/08','Dividendo de R$ 0,11','Acompanha a melhora da Gerdau'],
['08/10','BlackRock atinge 5% das ações','Maior presença de investidor institucional'],
['26/10','3T26 e dividendo de R$ 0,16, total de R$ 211,6 mi','O maior do ano'],
['30/11','GOAU4 fecha a R$ 11,97, máxima do ano','No dia, a Gerdau corta investimento'],
['16/12','Paga o dividendo do 3T26','Repasse do que recebeu da Gerdau'],
], 'Fontes por evento na seção 11. Os eventos operacionais estão no relatório da Gerdau.') }}

## 3. A ação: junto com a Gerdau, com ganho um pouco maior

<div class="fig" markdown="1">
GOAU4, GGBR4 e Ibovespa, com a entrada da carteira = 100

{{ linhas_tempo([('GOAU4', indice('GOAU4', 8.91), LARANJA), ('GGBR4', indice('GGBR4', 20.51), AZUL), ('Ibovespa', indice('IBOV', 160539), CINZA)], [('2026-03-03',1),('2026-04-28',2),('2026-06-18',3),('2026-09-02',4),('2026-10-27',5),('2026-10-29',6),('2026-12-02',7)], h=195) }}
<p class="nota">Base: preços de entrada do Monitor, fechamentos de 02/01/2026. Sem proventos. Fonte: Yahoo Finance, até 23/12/2026.</p>
</div>

{{ b.movimentos([['2026-03-03','GGBR4 variou '~dia('GGBR4','2026-03-03')],['2026-04-28','GGBR4 variou '~dia('GGBR4','2026-04-28')],['2026-06-18','GGBR4 variou '~dia('GGBR4','2026-06-18')],['2026-09-02','GGBR4 variou '~dia('GGBR4','2026-09-02')],['2026-10-27','Pregão seguinte ao 3T26; GGBR4 variou '~dia('GGBR4','2026-10-27')],['2026-10-29','GGBR4 variou '~dia('GGBR4','2026-10-29')],['2026-12-02','GGBR4 variou '~dia('GGBR4','2026-12-02')]]) }}

As duas ações andam quase sempre juntas. De onde veio, então, o ganho extra de GOAU4? Não foi do desconto da holding, que começou e terminou o ano perto de 5% (seção 4). Foi da diferença entre as duas classes da própria Metalúrgica: a preferencial subiu {{ num((P/entrada-1)*100,0) }}%, e a ordinária, GOAU3, {{ num((P3/8.69-1)*100,0) }}%. A preferencial é bem mais negociada, e o mercado passou a pagar mais por isso. **É um ganho de preferência entre classes, não de resultado,** e pode se desfazer.

{{ b.setor() }}

## 4. O desconto: quanto custa entrar por aqui

{{ b.tabela('Exercício: valor das ações da Gerdau contra preço da holding', ['Passo','Conta','R$ milhões'], [
['Ações ordinárias da Gerdau','98% de 716,8 milhões × R$ '~num(PG),num(nq*PG,0)],
['Caixa líquido próprio da holding','7.686 − 7.617, diferença entre as dívidas líquidas',num(cxh,0)],
['**Valor líquido dos ativos**','',num(anav,0)],
['Valor de mercado da Metalúrgica','ON a R$ '~num(P3)~' e PN a R$ '~num(P),num(vm(),0)],
['**Desconto**','',num(desc*100,1)~'%']],
'Cálculo próprio em 23/12/2026, com ações em circulação. As ações que a holding tem são ordinárias, por isso uso GGBR3, e não GGBR4. Caixa de setembro.') }}

{% set anav4 = nq*PG4+cxh %}
**A escolha do preço muda a resposta.** Se eu usasse GGBR4, a R$ {{ num(PG4) }}, o desconto seria de {{ num((1-vm()/anav4)*100,0) }}%. Muitas análises fazem isso sem avisar. A holding tem ordinárias, que são negociadas mais barato, mas carregam o controle da Gerdau. Numa venda de controle, valeriam mais. Os dois números são defensáveis; o importante é dizer qual foi usado. Em ambos, a mesma conta feita com os preços de 2 de janeiro dá praticamente o mesmo resultado: 5% e 19%. O desconto não diminuiu no ano.

{{ b.tabela('As duas holdings da carteira', ['','Metalúrgica Gerdau','Bradespar'], [
['Ativo','Gerdau, com controle','Vale, 3,84%, sem controle'],['Dívida própria','sem empréstimos','zero'],['Processos relevantes nas fontes lidas','não localizei','Litel e Carf, na casa de bilhões'],['Desconto em 23/12',num(desc*100,0)~'%','38%'],['Retorno no ano',pct(P/entrada-1,1),'−25,5%']],
'Cálculos próprios. Detalhes no relatório da Bradespar.') }}

## 5. Resultado

{{ b.trimestres(1) }}

{{ b.dre('Consolidado: inclui 100% da Gerdau. A linha "Atribuído aos acionistas" é a que pertence à Metalúrgica.') }}

A história operacional é a da controlada: América do Norte com margem de 27,7%, protegida por tarifas, e Brasil com 10,7%, pressionado por importações ({{ b.fonte('Plotos', u.pl) }}). O lucro dos acionistas da Metalúrgica subiu {{ num((v('9M26','lucro_controladores')/v('9M25','lucro_controladores')-1)*100,0) }}% em nove meses, para R$ {{ num(v('9M26','lucro_controladores'),0) }} milhões.

**Confira a conta você mesma.** O lucro da Gerdau atribuído aos acionistas foi de R$ 1.554 milhões no 3T26. A parte da Metalúrgica foi de R$ 556 milhões, ou {{ num(556/1554*100,1) }}%. É um pouco mais que os 35,4% do Formulário de Referência, porque a Gerdau cancelou ações e as que sobraram ficaram com fatia maior.

As despesas próprias da holding são mínimas. O EBITDA consolidado dela é só R$ {{ num(v('ltm:3T26','ebitda')*0+9788-9776,0) }} milhões menor que o da Gerdau em 12 meses.

## 6. Balanço

{{ b.balanco('Consolidado. O patrimônio inclui R$ ' ~ bi(v('saldo:2026-09-30','nao_controladores')) ~ ' bilhões dos outros acionistas da Gerdau.') }}

{{ b.indices({'liq_corrente':'igual à da Gerdau','endiv_geral':'mais capital próprio que de terceiros','dl_ebitda':'baixa','margem_ebitda':'reduzida pela baixa de ativos do 4T25','roe':'idem','roic':'idem','ciclo_financeiro':'giro pesado, típico de aço','lpa':'só a parte da Metalúrgica','vpa':'acima do preço da ação'}) }}

Quase dois terços do patrimônio consolidado pertencem a outros. Ao calcular P/VP ou ROE, o certo é usar só os R$ {{ num((54924-35264)/1000,1) }} bilhões da Metalúrgica. Esquecer isso faz a ação parecer três vezes mais barata.

**Auditor.** A PwC revisou o 3T26 sem ressalva.

## 7. Caixa e dívida

{{ b.caixa('Consolidado. Os dividendos incluem os pagos pela Gerdau aos outros acionistas dela.') }}

{{ b.divida('A dívida é da Gerdau.') }}

O caixa que interessa ao acionista da holding é outro: quanto a Gerdau paga e quanto é repassado. No 3T26, a Gerdau distribuiu R$ 0,34 por ação. Sobre {{ num(nq,0) }} milhões de ações, a Metalúrgica recebe cerca de R$ {{ num(nq*0.34,0) }} milhões e aprovou distribuir R$ 211,6 milhões. **Repassou {{ num(211.6/(nq*0.34)*100,0) }}%.** O restante cobre despesas, recompra e caixa.

{{ b.tabela('Dividendos por ação', ['Resultado','Gerdau','Metalúrgica'], [['4T25','R$ 0,10','R$ 0,05'],['1T26','R$ 0,18','n.d.'],['2T26','R$ 0,23','R$ 0,11'],['3T26','R$ 0,34','R$ 0,16']], 'Fontes: Money Times; Monitor Mercantil; Quartr; BPMoney; Visno Invest.') }}

O balanço individual confirma que a holding não deve a bancos. Em 30 de junho, não havia linha de empréstimos ({{ b.fonte('ITR do 2T26', u.itr) }}). A recompra de 2026 somou R$ 21,4 milhões, 22% do programa ({{ b.fonte('release do 3T26', u.rel) }}).

## 8. Preço

{{ b.multiplos('O dividend yield da base inclui dividendos pagos pela Gerdau a terceiros e superestima o rendimento de quem tem GOAU4.') }}

{% set an = v('9M26','lucro_controladores')*4/3 %}
**Um alerta sobre o rendimento.** A tabela mostra dividend yield de dois dígitos porque a demonstração consolidada soma tudo o que o grupo pagou. Para o acionista de GOAU4, a conta certa é a dos proventos declarados pela própria holding: R$ {{ num(v(L,'proventos_declarados'),0) }} milhões em 12 meses, ou {{ pct(v(L,'proventos_declarados')/vm(),1,False) }} do valor de mercado.

No ritmo de nove meses, o P/L é de {{ num(vm()/an,1) }}x. O da Gerdau, na mesma conta, é de 8,6x. A diferença é o desconto da holding aparecendo por outro caminho. Não localizei preço-alvo específico para GOAU4.

## 9. Controvérsias

- **Direitos do minoritário.** Na pirâmide, quem tem GOAU4 está dois degraus longe da decisão. Metalúrgica e Gerdau estão no Nível 1 da B3, não no Novo Mercado.
- **Sobreposição.** Não há negócio próprio que justifique duas empresas listadas, além da estrutura de controle. Uma simplificação eliminaria o desconto. Não localizei plano nesse sentido.
- **Riscos herdados.** Fim da produção de aço em Divinópolis, tarifa americana e importações no Brasil. Não localizei investigação ou escândalo em 2026.

## 10. Diagnóstico e o que falta para fechar 2026

{{ b.regua({'cresc_receita':'Igual à Gerdau','margem_ebitda':'Baixa do 4T25 ainda na conta','roic':'Idem','dl_ebitda':'Dívida só na controlada','liq_corrente':'Folga ampla','retorno':'Gerdau em alta e PN mais procurada'}, 'Regular', 'Sem escândalo localizado, mas controle em pirâmide') }}

{{ b.lados(['Exposição à Gerdau com desconto.','Holding sem dívida relevante.','Dividendos em alta no ano.','Recompra também na holding.'],
['Todos os riscos da Gerdau.','Menos voz para o minoritário.','Diferença a favor da preferencial pode se desfazer.','Ação menos negociada que GGBR4.']) }}

### Três cenários para 2027

- **Gerdau bem e desconto menor.** GOAU4 rende mais que GGBR4.
- **Gerdau bem e desconto estável.** As duas rendem parecido.
- **Gerdau mal.** GOAU4 cai junto, e o desconto costuma aumentar em momento ruim.

### Ficha para completar com o 4T26

{{ b.ficha([['Dividendos por ação declarados (R$)','0,05','0,16 só no 3T26'],['Desconto sobre GGBR3','n.d.',num(desc*100,0)~'% (23/12)']], 'Receita, EBITDA e caixa são consolidados.') }}

**Perguntas para o fechamento:**

1. Qual foi o lucro atribuído aos acionistas da Metalúrgica no ano?
2. Qual é o caixa líquido da controladora no balanço individual?
3. O percentual na Gerdau subiu com o cancelamento de ações?
4. O repasse de dividendos se manteve perto de 90%?
5. A holding continuou recomprando ações?

{{ b.indicacao('A Metalúrgica Gerdau acompanha a Gerdau com desconto moderado e sem dívida própria relevante. O acompanhamento deve se concentrar no desconto, no repasse de dividendos e nos mesmos pontos operacionais da controlada. A leitura melhoraria com simplificação societária; pioraria com queda da margem americana.') }}

## 11. Fontes, critérios e divergências

{{ b.fontes('PwC, sem ressalva', [
['Holding',[['Release do 3T26',u.rel],['ITR do 2T26, balanço individual',u.itr],['Visno Invest, 3T26',u.vi],['Quartr, 2T26',u.q2],['BPMoney, dividendos',u.bp],['Money Times',u.mt],['Forbes, cancelamento',u.fb]]],
['Gerdau',[['Monitor Mercantil',u.mm],['O Petróleo',u.op],['Plotos',u.pl],['Brapi, capex',u.br2]]]],
['**Lucro do 3T26:** imprensa cita R$ 1,5 bilhão, consolidado e ajustado. O atribuído aos acionistas, R$ 556 milhões, vem do ITR.',
'**Dividend yield:** o da base usa pagamentos consolidados; o texto traz o cálculo com proventos da holding.',
'**Caixa próprio da holding:** R$ 69 milhões em setembro, estimado pela diferença entre as dívidas líquidas consolidadas. O balanço individual de junho traz R$ 30,7 milhões em caixa e nenhum empréstimo. O de setembro não foi lido.',
'**Pagamento do dividendo do 3T26:** 16 de dezembro, segundo o release. O da Gerdau foi pago em 15/12.',
'**Dividendo do 1T26:** não localizei o valor da holding.']) }}
