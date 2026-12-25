---
empresa: As melhores e as piores
titulo: Relatório Comparativo 2026
subsetor: 20 ações, 19 empresas
data: 25 de dezembro de 2026. Dados até o 3T26; preços até 23/12/2026
precos_ate: 2026-12-23
---
{% set Q = dict() %}{% for x in quadro %}{% set _ = Q.update({x.tk: x}) %}{% endfor %}
{% set cor = {'Forte':'gForte','Regular':'gRegular','Fraco':'gFraco'} %}
{% macro nt(x) %}{% if x %}<span class="g {{ cor[x] }}">{{ x }}</span>{% else %}n.a.{% endif %}{% endmacro %}
{% set R = dict(retornos()) %}
{% set media = (R.values()|sum)/20 %}
{% set ibov = indice('IBOV', 160539)[-1][1] - 100 %}

# As melhores e as piores do Setor Básico em 2026

<p class="lide">A mesma régua para todas: crescimento, margem, retorno, dívida, liquidez, ação e governança. Petrobras e PRIO ficaram no topo. CSN, Braskem e Cosan ficaram no fim, pela mesma razão: dívida cara demais para o que o negócio gera. O ano ainda não fechou, e a ordem pode mudar com o 4T26.</p>

{{ b.kpis([['PRIO e Petrobras','empatadas em primeiro, com 79% dos pontos possíveis'],
['CSN','última: nota fraca nos sete critérios'],
[pct(media/100,1),'retorno médio das 20 ações no ano; o Ibovespa subiu ' ~ num(ibov,1) ~ '%'],
['9 de 20','ações terminaram 23/12 acima do preço de entrada']]) }}

### O que o ano ensinou, em seis conclusões

1. **Dívida separou os grupos.** As três piores têm dívida entre 4,8 e 7,6 vezes o EBITDA. Nenhuma das seis melhores passa de 1,2.
2. **Preço de commodity ajuda, mas não basta.** Com o mesmo petróleo, PRIO subiu 35% e Brava caiu 36%.
3. **Lucro alto pode enganar.** Braskem lucrou R$ 3,7 bilhões em nove meses e está em recuperação extrajudicial.
4. **Boa empresa e boa ação nem sempre andam juntas.** PetroReconcavo está entre as melhores pela régua e caiu 10%.
5. **O dono importa.** Brava, CSN Mineração e Petrobras tiveram a leitura limitada pelo que o controlador pode fazer.
6. **Um único dia mudou a carteira.** Em 26 de outubro, quem devia em reais e tinha receita distante perdeu mais. Parte de quem recebe em dólar, como Vale, Gerdau e Suzano, subiu.

{{ b.leitura('Se eu tivesse que resumir em uma frase: em 2026 foi melhor quem não dependia de credor. Mas não transforme esta lista em previsão. As duas primeiras estão no topo em parte porque o petróleo subiu, e a régua mede o que já aconteceu. A pergunta útil para o fechamento é outra: qual dessas notas continuaria igual se o preço da commodity caísse 20%? Gerdau e Vibra precisam responder a isso tanto quanto a Petrobras.') }}

## 1. A classificação

<div class="fig" markdown="1">
Pontos obtidos, em % do máximo possível

{% set bn = namespace(l=[]) %}{% for x in quadro %}{% set bn.l = bn.l + [(x.nome, x.total)] %}{% endfor %}
{{ barras_h(bn.l, '', 0, '%', 520, 12, False) }}
<p class="nota">Forte vale 2 pontos; regular, 1; fraco, 0. São sete critérios de mesmo peso, com máximo de 14 pontos. A Bradespar tem cinco critérios, porque não tem receita própria. Petrobras entra uma vez, com PETR4.</p>
</div>

<div class="tab densa" markdown="1">
As notas, critério por critério

| Empresa | Receita | Margem | ROIC | Dívida | Liquidez | Ação | Governança |
|---|---|---|---|---|---|---|---|
{% for x in quadro %}
| {{ x.nome }} | {{ nt(x.notas.get('cresc_receita')) }} | {{ nt(x.notas.get('margem_ebitda')) }} | {{ nt(x.notas.roic) }} | {{ nt(x.notas.dl_ebitda) }} | {{ nt(x.notas.liq_corrente) }} | {{ nt(x.notas.retorno) }} | {{ nt(x.notas.gov) }} |
{% endfor %}

<p class="nota">Em cada critério numérico, o terço de cima da carteira recebe forte; o do meio, regular; o de baixo, fraco. Governança é julgamento qualitativo, explicado em cada relatório individual.</p>
</div>

<div class="tab n densa" markdown="1">
Os números por trás das notas, 12 meses até o 3T26

| Empresa | Receita | Margem EBITDA | ROIC | Dívida líq./EBITDA | Liquidez | Ação no ano |
|---|---|---|---|---|---|---|
{% for x in quadro %}
| {{ x.nome }} | {{ x.crit.cresc_receita.valor if x.crit.get('cresc_receita') else 'n.a.' }} | {{ x.crit.margem_ebitda.valor if x.crit.get('margem_ebitda') else 'n.a.' }} | {{ x.crit.roic.valor }} | {{ x.crit.dl_ebitda.valor }} | {{ x.crit.liq_corrente.valor }} | {{ x.crit.retorno.valor }} |
{% endfor %}

<p class="nota">Fonte: base fundamentalista (CVM) e Yahoo Finance. Dívida negativa indica caixa líquido. A dívida segue o critério da CVM, sem arrendamentos, e difere do que algumas empresas publicam.</p>
</div>

## 2. A lista resiste se a régua mudar?

Toda classificação depende de escolhas. Para testar, refiz a conta retirando critérios. **Se a posição muda muito, ela diz mais sobre a régua do que sobre a empresa.**

<div class="tab n densa" markdown="1">
Pontuação em % do máximo, com critérios retirados

| Empresa | Régua completa | Sem o preço da ação | Sem governança | Sem os dois | Sem margem |
|---|---|---|---|---|---|
{% for x in quadro %}
| {{ x.nome }} | {{ num(x.total,0) }} | {{ num(x.pontos(('retorno',)),0) }} | {{ num(x.pontos(('gov',)),0) }} | {{ num(x.pontos(('retorno','gov')),0) }} | {{ num(x.pontos(('margem_ebitda',)),0) }} |
{% endfor %}

<p class="nota">Cálculo próprio.</p>
</div>

**O que é firme.** Petrobras e PRIO dividem o primeiro lugar nas cinco versões, às vezes com outras empresas. CSN, Braskem e Cosan são as três últimas em todas. A Klabin fica entre as cinco piores em todas.

**O que é frágil.** A Copasa cai para o fim da tabela sem o preço da ação: em 2026 ela foi melhor papel do que resultado. A Sabesp entra no grupo da frente sem governança: o que a segura é a qualidade do serviço, não o balanço. A Ultrapar perde posição sem a ação e ganha sem a margem, porque distribuidora trabalha com margem baixa por natureza.

**E com a dívida que cada empresa publica?** Troquei a dívida da base da CVM pela dos releases em 17 empresas; Cosan e Bradespar ficaram com a da base, porque não publicam medida consolidada comparável. Só duas notas mudam. A Petrobras passa de forte para regular nesse critério e cai de 79% para 71%, porque a medida dela inclui o aluguel das plataformas. **A PRIO ficaria sozinha em primeiro.** A Vale sobe de 36% para 43%, porque a empresa parte de um EBITDA ajustado, sem as baixas contábeis. As três últimas não mudam: o 4,23x que a CSN publica é bem melhor que os 7,6x da base, mas ainda é uma das piores dívidas do grupo. Mantive a base da CVM na classificação, porque ela mede todas do mesmo jeito.

**Três limites da régua.** Ela compara negócios diferentes, então margem favorece petróleo e saneamento. É relativa: "forte" quer dizer melhor que as outras. E olha para trás: a CSN Mineração ainda recebe nota forte em retorno e dívida, embora o 3T26 tenha sido de prejuízo.

## 3. As melhores

{{ b.tabela_txt('Por que lideram, e o que pode não durar', ['Empresa','O que fez bem','O que pode não durar'], [
['Petrobras','Produção recorde e dívida menor com mais lucro','Petróleo de guerra; política de preços e plano de investimento maior'],
['PRIO','Dobrou a produção e cortou o custo por barril em mais da metade','Crescimento perto do platô até 2028; o primeiro dividendo relevante foi aprovado, mas falta uma política'],
['Gerdau e Metalúrgica','Lucro 49% maior sem vender mais aço; caixa e dividendos em alta','Margem americana de 27,7% protegida por tarifa'],
['Ultrapar','EBITDA recorrente dobrou; a ação foi a melhor do setor','Margem muito acima do histórico e R$ 1,55 bi em créditos fiscais'],
['PetroReconcavo','Caixa livre positivo, pouca dívida e governança sem ruído','Produção 10% menor e investimento cortado']],
'Síntese dos relatórios individuais.') }}

### Petrobras e PRIO: empate com motivos opostos

A **PRIO** foi a melhor em execução. O crescimento veio de poços e de campo comprado, coisas que dependem dela. A **Petrobras** foi a melhor em escala e geração de caixa: R$ {{ num((Q.PETR4.c.v('9M26','fco')-Q.PETR4.c.v('9M26','capex'))/1000,0) }} bilhões depois dos investimentos em nove meses. Ela tem nota fraca em liquidez, o que pesa pouco para quem gera tanto caixa.

Se eu tivesse de desempatar pela **qualidade do ano**, ficaria com a PRIO, porque uma parte maior do resultado foi mérito próprio. Se o critério fosse **margem de segurança no preço**, a Petrobras negocia a {{ num(Q.PETR4.c.hoje('p_l'),1) }}x o lucro, contra {{ num(Q.PRIO3.c.hoje('p_l'),1) }}x. O desconto tem nome: risco político.

### Gerdau: a melhor fora do petróleo

Gerdau e Metalúrgica Gerdau aparecem juntas porque são o mesmo negócio. A diferença está no retorno da ação e na governança. Contar as duas como duas boas escolhas seria contar uma vez a mais: **quem tem as duas tem concentração, não diversificação.**

### A melhor ação não foi a melhor empresa

A Ultrapar subiu {{ num(R.UGPA3,0) }}% e ficou empatada em quinto. A Vibra subiu {{ num(R.VBBR3,0) }}% com lucro muito maior que o de 2025. As duas viveram a mesma margem excepcional. Têm processos abertos sobre o preço do diesel, sem conclusão nas fontes lidas.

## 4. As piores

{{ b.tabela_txt('O que deu errado, e o que mudaria a leitura', ['Empresa','O que deu errado','O que mudaria a leitura'], [
['CSN','Juros maiores que o resultado; dívida perto do limite do contrato','Dinheiro da venda dos cimentos em caixa'],
['Braskem','Deixou de pagar juros e negocia entregar ações aos credores','Plano homologado com diluição conhecida'],
['Cosan','Dividendos recebidos em 12 meses pagaram 30% dos juros da holding','Cobertura de juros acima de uma vez, sem vender mais'],
['Klabin','Custo 12% maior, acidente grave e meta revista','Dois trimestres de custo em queda e fábrica religada'],
['Vale','Minério 10% mais barato e custo total 21% maior','Custo no piso da meta de 2027 e cobre crescendo']],
'Síntese dos relatórios individuais.') }}

### CSN, Braskem e Cosan: três estágios da mesma doença

{{ b.tabela('Dívida, juros e ação', ['','Cosan','CSN','Braskem'], [
['Dívida líquida/EBITDA',Q.CSAN3.crit.dl_ebitda.valor,Q.CSNA3.crit.dl_ebitda.valor,Q.BRKM5.crit.dl_ebitda.valor],
['Resultado financeiro em nove meses (R$ bi)',num(Q.CSAN3.c.v('9M26','resultado_financeiro')/1000,1),num(Q.CSNA3.c.v('9M26','resultado_financeiro')/1000,1),num(Q.BRKM5.c.v('9M26','resultado_financeiro')/1000,1)],
['EBIT em nove meses (R$ bi)',num(Q.CSAN3.c.v('9M26','ebit')/1000,1),num(Q.CSNA3.c.v('9M26','ebit')/1000,1),num(Q.BRKM5.c.v('9M26','ebit')/1000,1)],
['Patrimônio líquido (R$ bi)',num(Q.CSAN3.c.v('saldo:2026-09-30','patrimonio_liquido')/1000,1),num(Q.CSNA3.c.v('saldo:2026-09-30','patrimonio_liquido')/1000,1),num(Q.BRKM5.c.v('saldo:2026-09-30','patrimonio_liquido')/1000,1)],
['Estágio','Vende ativos e reduz dívida','Vende ativos, dívida ainda sobe','Credores negociam virar sócios'],
['Ação no ano',Q.CSAN3.crit.retorno.valor,Q.CSNA3.crit.retorno.valor,Q.BRKM5.crit.retorno.valor]],
'Fonte: base da CVM, consolidado. Na Cosan, a dívida consolidada inclui as controladas; a da holding era de R$ 9,5 bilhões. Na Braskem, a dívida da base não inclui a da Braskem Idesa, e o resultado financeiro tem ganho cambial.') }}

A sequência é parecida. Primeiro a empresa compra ou constrói com dívida. Depois o juro sobe ou o preço cai. Então vende o que tem de melhor. Se o dinheiro não chega a tempo, os credores assumem. **A Cosan está mais adiantada na solução; a Braskem, na consequência.** A CSN é a que mais depende do calendário: tinha limite de 4,5 vezes para 31 de dezembro e estava em 4,23 em setembro, no critério dela.

### Klabin e Vale: ruim no ano, não na estrutura

Nenhuma das duas corre risco de crédito parecido. A Klabin tem prazo médio de quase sete anos na dívida. A Vale gerou R$ {{ num(Q.VALE3.c.v('9M26','fco')/1000,1) }} bilhões de caixa operacional em nove meses. A nota baixa reflete margem e ação. **É importante não tratar "pior da lista" como sinônimo de empresa quebrada.**

## 5. Empresa e ação: quem o mercado premiou

{% set aj = {'Petrobras':(7,8,'start'),'PRIO':(7,-3,'start'),'Metalúrgica Gerdau':(0,-8,'middle'),'Gerdau':(7,8,'start'),'Usiminas':(7,-4,'start'),'Vale':(7,8,'start'),'Klabin':(-7,3,'end'),'Vibra Energia':(-7,3,'end')} %}
{% set ns = namespace(p=[]) %}
{% for x in quadro %}{% set ns.p = ns.p + [(x.nome, x.pontos(('retorno',)), R[x.tk], LARANJA if x.tk in ('CSNA3','BRKM5','CSAN3','KLBN11','VALE3') else AZUL if x.tk in ('PETR4','PRIO3','GGBR4','GOAU4','UGPA3','RECV3') else CINZA)] %}{% endfor %}
<div class="fig" markdown="1">
Retorno da ação e pontuação sem o critério "ação"

{{ dispersao(ns.p, 'Pontuação sem a ação, em % do máximo', 'Ação no ano, em %', 520, 330, aj) }}
<p class="nota">Azul: as seis melhores da régua. Laranja: as cinco piores. Cinza: demais. Cálculo próprio.</p>
</div>

{% set cr = namespace(n=0,sx=0,sy=0,sxy=0,sxx=0,syy=0) %}{% for _,x,y,_c in ns.p %}{% set cr.n=cr.n+1 %}{% set cr.sx=cr.sx+x %}{% set cr.sy=cr.sy+y %}{% set cr.sxy=cr.sxy+x*y %}{% set cr.sxx=cr.sxx+x*x %}{% set cr.syy=cr.syy+y*y %}{% endfor %}
{% set corr = (cr.n*cr.sxy-cr.sx*cr.sy)/((cr.n*cr.sxx-cr.sx**2)*(cr.n*cr.syy-cr.sy**2))**0.5 %}
A correlação entre as duas medidas é de {{ num(corr,2) }}, em uma escala de −1 a 1. **Pontuação e preço andaram juntos, com exceções importantes.** São só 19 empresas e um ano, então leia como descrição, não como regra.

- **Acima do esperado:** Copasa, com alta por privatização, e Ultrapar, por margem excepcional.
- **Abaixo do esperado:** Brava, pela governança e pela trava de petróleo, e Bradespar, que acompanha a Vale.
- **Coerentes:** Petrobras, PRIO, CSN e Braskem.

## 6. Preço: o que já está na conta

<div class="tab n densa" markdown="1">
Múltiplos em 23/12/2026

| Empresa | P/L | P/VP | EV/EBITDA | Dividend yield |
|---|---|---|---|---|
{% for x in quadro if x.tk != 'BRKM5' %}
| {{ x.nome }} | {{ num(x.c.hoje('p_l'),1) ~ 'x' if x.c.hoje('p_l') else 'n.d.' }} | {{ num(x.c.hoje('p_vp'),1) ~ 'x' if x.c.hoje('p_vp') else 'n.d.' }} | {{ num(x.c.hoje('ev_ebitda'),1) ~ 'x' if x.c.hoje('ev_ebitda') else 'n.d.' }} | {{ pct(x.c.hoje('dy'),1,False) if x.c.hoje('dy') is not none and x.c.hoje('dy') >= 0 else 'n.d.' }} |
{% endfor %}

<p class="nota">Cálculo próprio com resultado contábil de 12 meses até o 3T26. n.d.: lucro negativo ou dado sem sentido econômico. A Braskem fica fora, com patrimônio negativo e ações novas a emitir.</p>
</div>

**Como não errar com esta tabela.** P/L baixo em ano de lucro excepcional pode ser armadilha. Vale conferir isso em Petrobras, Ultrapar e Vibra. P/L alto depois de uma baixa contábil também engana: é o caso da Vale, com {{ num(Q.VALE3.c.hoje('p_l'),0) }}x. A Usiminas a {{ num(Q.USIM5.c.hoje('p_vp'),2) }}x o patrimônio parece barata, mas rende 4% sobre o capital.

## 7. As controvérsias do ano, por gravidade

{{ b.tabela_txt('O que apareceu nas fontes lidas', ['Empresa','Caso','Situação'], [
['Braskem','Afundamento de bairros em Maceió: ação criminal e processo da CVM','Processos em curso; não há condenação'],
['Sabesp','Mortes em obras, multas e queixas de clientes','Multas com recurso; a empresa diz cumprir o contrato'],
['Klabin','Explosão de caldeira em Otacílio Costa, com 11 feridos','Causa em apuração'],
['Vale','Transbordamentos em Minas Gerais em janeiro','Interdição e disputa judicial'],
['Brava','Ressalva de auditoria e renúncias no conselho','Assembleia em 08/01/2027'],
['CSN Mineração','Compra de ferrovia da controladora e provisão pouco explicada','Valor não divulgado pela empresa'],
['Cosan e Ultrapar','Apurações sobre ICMS em São Paulo','Sem acusação formal nas fontes lidas'],
['Vibra e Ultrapar','Preço do diesel durante a guerra','Processos abertos, sem conclusão até novembro'],
['Petrobras','Política de preços e saída de diretor','Auditoria do TCU sem interferência comprovada'],
['Bradespar','Processos bilionários sem provisão','STJ mandou rejulgar um deles']],
'Ordem por julgamento próprio: primeiro dano a pessoas, depois risco às contas. Investigação não é condenação. Fontes em cada relatório individual.') }}

## 8. Por subsetor

{% set grupos = [('Petróleo',['PETR4','PRIO3','RECV3','BRAV3']),('Distribuição',['UGPA3','VBBR3']),('Siderurgia',['GGBR4','GOAU4','USIM5','CSNA3']),('Saneamento',['SBSP3','CSMG3']),('Mineração',['BRAP4','CMIN3','VALE3']),('Papel e celulose',['SUZB3','KLBN11']),('Holding',['CSAN3']),('Química',['BRKM5'])] %}
<div class="tab n densa" markdown="1">
Média simples das empresas de cada grupo

| Subsetor | Pontuação | Ação no ano | Melhor | Pior |
|---|---|---|---|---|
{% for g, ts in grupos %}
{% set s = namespace(p=0,r=0) %}{% for t in ts %}{% set s.p = s.p+Q[t].total %}{% set s.r = s.r+R[t] %}{% endfor %}
{% set o = quadro|selectattr('tk','in',ts)|list %}
| {{ g }} | {{ num(s.p/ts|length,0) }} | {{ num(s.r/ts|length,1,True) }}% | {{ o[0].nome if ts|length>1 else '–' }} | {{ o[-1].nome if ts|length>1 else '–' }} |
{% endfor %}

<p class="nota">Cálculo próprio. Petrobras representada por PETR4. Gerdau e Metalúrgica Gerdau empatam em pontos, e as duas contam na média da siderurgia.</p>
</div>

A diferença **dentro** dos grupos foi enorme. Na siderurgia, a Gerdau tem 71% dos pontos e a CSN, zero. No petróleo, PRIO subiu 35% e Brava caiu 36%. Acertar o setor não bastava.

## 9. As cinco escolhidas no boletim semanal

{% set cinco = ['CSMG3','PRIO3','SBSP3','RECV3','KLBN11'] %}
{% set m = namespace(r=0) %}{% for t in cinco %}{% set m.r = m.r + R[t]/5 %}{% endfor %}
{{ b.tabela('Copasa, PRIO, Sabesp, PetroReconcavo e Klabin diante da régua', ['Empresa','Pontuação','Ação no ano'], [
['PRIO',num(Q.PRIO3.total,0)~'%',Q.PRIO3.crit.retorno.valor],['PetroReconcavo',num(Q.RECV3.total,0)~'%',Q.RECV3.crit.retorno.valor],['Sabesp',num(Q.SBSP3.total,0)~'%',Q.SBSP3.crit.retorno.valor],['Copasa',num(Q.CSMG3.total,0)~'%',Q.CSMG3.crit.retorno.valor],['Klabin',num(Q.KLBN11.total,0)~'%',Q.KLBN11.crit.retorno.valor],
['**Média, com pesos iguais**','**'~num((Q.PRIO3.total+Q.RECV3.total+Q.SBSP3.total+Q.CSMG3.total+Q.KLBN11.total)/5,0)~'%**','**'~num(m.r,1,True)~'%**']],
'Retorno de preço desde a entrada, sem proventos, até 23/12/2026.') }}

As cinco renderam {{ num(m.r,1) }}%, acima do Ibovespa ({{ num(ibov,1) }}%) e da média do setor ({{ num(media,1) }}%). Ficaram abaixo do CDI, que já somava 13,3% até 11 de dezembro. **Duas ações, PRIO e Copasa, fizeram todo o ganho.** Para a apresentação final, a Klabin é a escolha que mais precisa de defesa.

## 10. O que pode mudar com o 4T26

{{ b.tabela_txt('Eventos que podem mexer na classificação', ['Empresa','O que conferir','Efeito possível'], [
['CSN','Dívida em 31/12 diante do limite de 4,5x','Confirma a última posição ou abre negociação com credores'],
['Braskem','Plano definitivo, previsto para janeiro','Define a diluição do acionista'],
['Petrobras e PRIO','Resultado com petróleo mais barato','Testa se a liderança é da empresa ou do preço'],
['Ultrapar e Vibra','Margem por metro cúbico','Mostra o que sobra depois da guerra'],
['Klabin','Custo do ano e volta de Otacílio Costa','Decide se ela sai do grupo de baixo'],
['Sabesp','Investimento reconhecido na tarifa','Pode subir em retorno'],
['Brava','Conselho novo e parecer do auditor','Pode tirar a nota fraca de governança'],
['Vale','Comparação com um 4T25 de baixa contábil','ROIC e margem sobem sem melhora operacional']],
'O último item é um efeito de base: o trimestre ruim sai da conta de 12 meses.') }}

**Como atualizar.** Depois dos balanços de fevereiro e março, basta processar a base com o 4T26. As notas numéricas mudam sozinhas. A governança precisa ser relida, empresa por empresa.

{{ b.indicacao('Pela régua de 2026, o grupo mais sólido reúne Petrobras, PRIO, Gerdau, Ultrapar e PetroReconcavo, e o mais frágil reúne CSN, Braskem e Cosan. A classificação descreve o ano e não prevê o próximo. Ela serve para escolher onde aprofundar a análise, começando por entender quanto do resultado de cada líder veio de preço.') }}

## 11. Critérios e limites

<div class="fontes" markdown="1">

- **Dados:** DFP 2023 a 2025 e ITR de 2026 da CVM, via base fundamentalista da Sala de Ações; preços do Yahoo Finance até 23/12/2026; preço de entrada do Monitor 2026, que é o fechamento de 02/01/2026. Os retornos não incluem proventos.
- **Notícias, controvérsias e alvos:** as fontes estão na seção 11 de cada relatório individual.
- **CDI:** Banco Central, série 12, acumulado de 13,29% em 2026 até 11/12, conforme o registro do boletim semanal.
- **Notas por terços:** empates no valor publicado recebem a mesma nota. Gerdau e Metalúrgica Gerdau consolidam o mesmo negócio e ocupam duas posições em cada critério.
- **Margem:** usa a receita total. Na Sabesp e na Copasa, inclui a de construção e fica abaixo da margem ajustada publicada.
- **Dívida:** só empréstimos e debêntures. Não inclui arrendamento, risco sacado nem sócios minoritários com características de credor.
- **CSN:** o ITR do 1T26 registra entrada de caixa com o rótulo de dividendos; por isso o dividend yield aparece como n.d.
- **Brava:** as demonstrações de 2024 e 2025 têm ressalva do auditor, o que reduz a confiança nas comparações.
- **Governança:** avaliação qualitativa com base nas fontes públicas lidas. Não encontrar uma controvérsia não prova que ela não exista.

</div>
