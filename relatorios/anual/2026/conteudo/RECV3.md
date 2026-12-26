---
empresa: PetroReconcavo
titulo: Relatório Anual 2026
subsetor: Petróleo, gás e biocombustíveis
data: 25 de dezembro de 2026. Dados até o 3T26; preços até 23/12/2026
precos_ate: 2026-12-23
---
{% set u = {'rel':'https://investidor10.com.br/acoes/link_comunicado/RECV3/52103/','sa':'https://oespecialista.safra.com.br/analise/petroreconcavo-resultados-terceiro-trimestre-2026/','im':'https://www.infomoney.com.br/mercados/petroreconcavo-recv3-resultados-terceiro-trimestre-2026/','mi':'https://melhorinvestimento.net/noticias/lucro-da-petroreconcavo-recv3-3t26','gm':'https://gazetamercantil.com/petroreconcavo-recv3-lucro-236-milhoes-3t26','av':'https://www.ativovirtual.com.br/avnews/artigos/recv3-ebitda-de-r-11-bi-sustenta-yield-de-7','div':'https://www.infomoney.com.br/mercados/petroreconcavo-recv3-pagara-r-100-milhoes-em-dividendos-em-dezembro/','xp':'https://conteudos.xpi.com.br/acoes/relatorios/petroreconcavo-recv3-resultados-do-3t26-resultados-em-linha-fcf-solido/'} %}
{% set P = preco('RECV3') %}{% set L = 'ltm:3T26' %}{% set vmb = vm()/1000 %}
{% set fcl9 = (v('9M26','fco')-v('9M26','capex'))/1000 %}

# PetroReconcavo em 2026: o petróleo subiu e a receita não

<p class="lide">Num ano de barril acima de US$ 90, a PetroReconcavo faturou menos. Produziu menos, vendeu parte do óleo a preço travado e recebeu em um real mais forte. Compensou cortando investimento, e o caixa melhorou. É uma empresa bem administrada num ano que não era dela, com uma dúvida de fundo: os campos continuam a encolher.</p>

{{ b.kpis([[pct(P/entrada-1,1),'RECV3 no ano, de R$ ' ~ num(entrada) ~ ' para R$ ' ~ num(P) ~ ', sem contar proventos'],
['23,7 mil','barris equivalentes por dia no 3T26, 11% menos que um ano antes'],
['R$ 288 mi','de caixa livre em nove meses, contra −R$ 114 mi em 2025'],
['0,90x','dívida líquida sobre EBITDA, no critério da empresa']]) }}

### O ano em seis conclusões

1. **A alta do petróleo quase não chegou.** A receita caiu {{ num((1-v('9M26','receita_liquida')/v('9M25','receita_liquida'))*100,0) }}% em nove meses, enquanto o Brent do 3T26 foi 40% maior que o de 2025.
2. **A proteção de preço cobrou seu custo.** Só no 3T26, a liquidação das travas tirou R$ 107 milhões da receita.
3. **O volume é o problema estrutural.** Potiguar perdeu produção de gás em Sabiá e teve falhas em poços.
4. **O caixa melhorou porque se investiu menos.** O capex caiu {{ num((1-v('9M26','capex')/v('9M25','capex'))*100,0) }}% na base da CVM. É bom para o ano e exige cuidado para os próximos.
5. **O lucro do 3T26 tem ganho contábil.** Dos R$ 236 milhões, cerca de R$ 145 milhões são recorrentes.
6. **A estratégia ficou mais coerente.** Contratar capacidade de terceiros para tratar gás permitiu suspender US$ 60 milhões de obra própria.

{{ b.leitura('A PetroReconcavo de 2026 parece mais uma empresa de renda do que de crescimento. Gera caixa, deve pouco e paga proventos. O preço reflete isso: negocia abaixo do valor patrimonial. O desconto só se fecha se a empresa mostrar que consegue estabilizar a produção com um capex menor. Dois ou três trimestres de volume estável diriam mais do que qualquer lucro.') }}

## 1. A empresa

A PetroReconcavo opera campos **terrestres e maduros** na Bahia e na Bacia Potiguar, no Rio Grande do Norte, comprados em boa parte da Petrobras. Poços antigos produzem menos a cada ano. Isso se chama **declínio natural**, e o trabalho da empresa é retardá-lo com reparos, injeção de água e novas perfurações. Em cada trimestre ela corre para ficar parada.

Uma parte grande da produção é gás, vendido por contrato no mercado interno. Isso dá estabilidade, mas faz a empresa aproveitar menos um choque de petróleo do que a PRIO, que só produz óleo e exporta quase tudo.

{{ b.tabela('Produção, em mil barris equivalentes por dia', ['','3T25','2T26','3T26'], [['Potiguar (RN)','n.d.','~12,4','11,8'],['Bahia','n.d.','~11,8','11,9'],['**Total**','26,5','24,1','**23,7**']], 'Fontes: release do 3T26 (total); XP e Gazeta Mercantil (regiões, que o release não separa). "~": cálculo próprio pelas variações informadas.') }}

As reservas provadas e prováveis (2P) são de 182,2 milhões de barris equivalentes, cerca de 19 anos no ritmo de 2025 ({{ b.fonte('Ativo Virtual, 02/12', u.av) }}). Reserva, porém, não é produção: só vira barril com investimento.

## 2. Linha do tempo de 2026

{{ b.linha_tempo([
['18/12/2025','Aprova R$ 300 mi em dividendos, em três parcelas até 2028','R$ 1,02 por ação, com direito até 08/01/2026. Dá previsibilidade ao acionista'],
['Março','Guerra no Oriente Médio leva o Brent acima de US$ 100','RECV3 sobe menos que Petrobras e PRIO no mês: gás e travas limitam o ganho'],
['27/05','R$ 100 mi em juros sobre capital próprio','Primeiro pagamento do ano'],
['15/06','Acordo inicial entre Estados Unidos e Irã','RECV3 cai 6,5%'],
['Agosto','Contrato de venda de óleo com a Brava, de outubro de 2026 a dezembro de 2030','Garante destino para metade do óleo do Potiguar'],
['Agosto','Contrata tratamento de gás na UTG Catu, da Petrobras, de 2028 a 2037, e suspende Miranga','Evita US$ 60 mi de obra; baixa de R$ 15 mi'],
['27/08','Mais R$ 100 mi em juros sobre capital próprio','Mantém o ritmo de proventos'],
['Outubro','Ganha dois blocos exploratórios na oferta permanente da ANP','58 km² no Potiguar e no Recôncavo'],
['26/10','Começa parada de 25 dias do gás na Bahia, para manutenção','Perda de cerca de 60 mil barris no 4T26. No mesmo dia, a bolsa cai 13,9%'],
['05/11','3T26: lucro de R$ 236 mi (+94%), com ganho financeiro','Operação em linha; lucro acima do esperado'],
['24/11','Anuncia R$ 100 mi em proventos para dezembro','Coincide com a primeira parcela aprovada em 18/12/2025. Completa cerca de R$ 300 mi no ano'],
]) }}

## 3. A ação

{{ b.acao([('2026-01-09',1),('2026-03-20',2),('2026-05-19',3),('2026-06-15',4),('2026-10-26',5),('2026-11-26',6),('2026-12-21',7)]) }}

{{ b.movimentos([['2026-01-09','Data ex do dividendo de R$ 1,02 por ação (com direito até 08/01). Sem esse ajuste, a ação teria subido cerca de 2%'],['2026-03-20','Não localizei causa; petróleo volátil com a guerra'],['2026-05-19','Data ex do JCP de R$ 0,34 por ação, que explica cerca de metade da queda; o resto, sem causa localizada'],['2026-06-15','Acordo inicial entre Estados Unidos e Irã; Brent recua'],['2026-10-26','Tombo geral da bolsa, no dia em que começou a parada na Bahia'],['2026-11-26','Alta geral da bolsa'],['2026-12-21','Não localizei causa']]) }}

A ação chegou a R$ 14,30 em 10 de abril, no auge do petróleo, e a R$ 8,99 em 14 de dezembro. Em 26/10 caiu quase tanto quanto o índice, ao contrário de PRIO e Petrobras. É uma empresa menor, menos negociada e com parte grande da produção em gás vendido no país: **não serviu de proteção cambial quando o mercado precisou de uma.** 

**Com os proventos, o ano foi positivo.** Quem entrou em 02/01 ganhou direito a R$ 1,71 por ação: o dividendo de R$ 1,02, com direito até 08/01, e dois JCP de R$ 0,34. Somados ao preço, dão {{ pct((P+1.0240+0.3407+0.3407)/entrada-1,1) }} em vez de {{ pct(P/entrada-1,1) }}. Duas das três parcelas do dividendo, de R$ 0,34 cada, só serão pagas em dezembro de 2027 e de 2028. Sem elas, o retorno é de {{ pct((P+1.0240/3+0.3407+0.3407)/entrada-1,1) }}. É conta própria, bruta de imposto e sem reinvestimento.

{{ b.setor() }}

## 4. Operação: por que o petróleo caro não virou receita

{{ b.tabela('O que separou o preço do barril da receita', ['Fator','O que aconteceu','Efeito'], [
['Volume','Produção 11% menor em um ano','Tira receita direto'],
['Travas de preço','3,5 milhões de barris protegidos a US$ 63,20 em média, até o 1S28','R$ 107 mi a menos no 3T26'],
['Mix','Parte grande é gás, com preço contratual','Dilui a alta do óleo'],
['Câmbio','Real mais forte que em 2025','Cada barril rende menos reais'],
], 'Fontes: Safra, 09/11; Gazeta Mercantil, 06/11.', '') }}

**A trava foi um erro?** Não necessariamente. A empresa protegeu preço para garantir caixa e pagar dívida, e isso reduz o risco nos dois sentidos. Com o Brent de volta à casa dos US$ 70 ou US$ 80, a mesma trava a US$ 63 pesa menos. O que se pode criticar é o tamanho e o prazo, não a existência. E o peso diminui: a trava cobre 65% do óleo da reserva provada previsto para 2026, 37% para 2027 e 9% para 2028.

O custo de extração foi de US$ 16,5 por barril no 3T26, o dobro do da PRIO. Na Bahia custa US$ 12; no Potiguar, US$ 21 ({{ b.fonte('Safra, 09/11', u.sa) }}). Campo terrestre tem poço barato, mas produz pouco por poço, e o custo fixo se divide por menos barris.

**O custo por barril subiu 6% em dólar em um ano,** de US$ 15,52 para US$ 16,52. Em reais, o gasto total caiu, de R$ 206 milhões para R$ 185 milhões ({{ b.fonte('release do 3T26', u.rel) }}). Não há descontrole de despesa. Há menos barris para dividir a conta e um real mais forte.

## 5. Resultado

{{ b.trimestres(2) }}

{{ b.dre() }}

O EBIT caiu {{ num((1-v('9M26','ebit')/v('9M25','ebit'))*100,0) }}% e o lucro, só {{ num((1-v('9M26','lucro_liquido')/v('9M25','lucro_liquido'))*100,0) }}%, porque a alíquota efetiva de imposto passou de {{ pct(-v('9M25','ir_cs')/v('9M25','lair'),0,False) }} para {{ pct(-v('9M26','ir_cs')/v('9M26','lair'),0,False) }}.

**O detalhe do 3T26.** O resultado financeiro foi positivo em R$ 78 milhões, coisa rara para quem tem dívida. A origem foi a marcação a mercado dos *swaps* ligados à dívida, R$ 159 milhões de ganho. Marcação a mercado é a reavaliação do contrato pelo preço do dia. Sem esse efeito e o das travas de custo zero, a linha seria de cerca de −R$ 67 milhões ({{ b.fonte('Gazeta Mercantil, 06/11', u.gm) }}). O ganho pode se inverter no trimestre seguinte sem que nada mude na operação.

## 6. Balanço

{{ b.balanco() }}

{{ b.indices({'liq_corrente':'folgada','liq_geral':'normal para quem tem ativo fixo','endiv_geral':'subiu com debêntures novas','comp_endiv':'dívida longa','dl_ebitda':'sobe, mas segue baixa','margem_ebitda':'estável, sem aproveitar o preço','roe':'abaixo da Selic','roic':'cai três anos seguidos','giro_ativo':'menos receita sobre mais ativo','lpa':'estável','vpa':'acima da cotação'}) }}

O balanço é sólido no curto prazo: {{ num(ind('ltm','LTM 3T26','liq_corrente'),2) }}x de liquidez e R$ {{ bi(v('saldo:2026-09-30','caixa_aplicacoes')) }} bilhão em caixa. O ponto fraco é a rentabilidade. O ROIC caiu de {{ pct(ind('anual','2023','roic'),1,False) }} em 2023 para {{ pct(ind('ltm','LTM 3T26','roic'),1,False) }}, enquanto a Selic está em torno de 13,75%. A comparação não é perfeita, porque o ROIC é depois de impostos sobre o lucro e a Selic é bruta, mas o sinal é claro: **o capital novo ainda não rendeu o que custa.** A EY revisou os trimestres sem ressalva.

## 7. Caixa e dívida

{{ b.caixa() }}

{{ b.divida('A empresa informa dívida líquida de R$ 1,22 bilhão e 0,90x, porque desconta o valor dos *swaps*.', 1) }}

O caixa operacional caiu {{ num((1-v('9M26','fco')/v('9M25','fco'))*100,0) }}%, mas o capex caiu mais. O caixa livre melhorou por contenção, e não por geração. O capex informado no release, de R$ 537 milhões em nove meses, é 55% menor que o de 2025, quando houve compras de equipamento e de 50% da unidade de Guamaré.

**A conta que falta fechar:** se a produção cai 10% ao ano com capex cheio, o que acontece com capex pela metade? O efeito aparece com um ou dois anos de atraso.

## 8. Preço

{{ b.multiplos() }}

{{ b.tabela('Exercício: o que o preço atual supõe', ['Medida','Valor'], [
['Valor de mercado em 23/12 (R$ bi)', num(vmb,2)],
['Patrimônio líquido por ação (R$)', num(ind('ltm','LTM 3T26','vpa'),2)],
['Valor da firma por barril de reserva 2P (US$)', num((vmb+v('saldo:2026-09-30','divida_liquida')/1000)*1000/5.18/182.2,1)],
['Proventos de 2026, cerca de R$ 300 mi, sobre o valor de mercado', pct(0.3/vmb,1,False)],
['Caixa livre de nove meses, base CVM, anualizado, sobre o valor de mercado', pct(fcl9/3*4/vmb,1,False)]],
'Cálculo próprio, dólar a R$ 5,18. Valor da firma = valor de mercado mais dívida líquida (CVM). Os proventos somam os JCP de maio e agosto e o anúncio de dezembro.') }}

O mercado paga poucos dólares por barril de reserva e menos do que o valor contábil. Isso significa que duvida de uma parte dessas reservas virar caixa. Não localizei preço-alvo de corretora em fonte aberta; a XP estima 14 mil barris de óleo por dia em 2027, com 43% protegidos.

## 9. Controvérsias e pontos de cuidado

- **Governança.** Não localizei escândalo, multa relevante ou processo sancionador em 2026 nas fontes lidas.
- **Troca técnica importante.** Peter Schlicht substitui Troy Finney na vice-presidência de subsuperfície, a área que decide onde perfurar. Finney fica até o fim do ano para a transição.
- **Dependência de infraestrutura de terceiros.** O gás depende de unidades de outras empresas. O contrato na UTG Catu reduz obra, mas aumenta a dependência da Petrobras.
- **Qualidade do lucro.** O resultado financeiro foi positivo em 2025 e em 2026, o que não se deve projetar.

## 10. Diagnóstico e o que falta para fechar 2026

{{ b.regua({'cresc_receita':'Menos volume e travas de preço','margem_ebitda':'Alta por natureza do negócio','roic':'Em queda desde 2023','dl_ebitda':'Dívida baixa','liq_corrente':'Caixa folgado','retorno':'Só preço; positivo com os proventos'}, 'Forte', 'Sem controvérsia relevante localizada; proventos previsíveis') }}

{{ b.lados(['Dívida baixa e longa, com caixa folgado.','Proventos regulares, perto de 10% do valor de mercado no ano.','Travas perdem peso com petróleo mais baixo.','Menos obra própria com o contrato na UTG Catu.'],
['Produção em queda.','Custo de extração alto no Potiguar.','Capex menor pode acelerar o declínio.','Parada na Bahia pesa no 4T26.']) }}

### Três cenários para 2027

- **Produção estável perto de 24 mil barris.** O caixa livre se mantém e os proventos também. É o cenário que o preço atual não reconhece por inteiro.
- **Declínio continua em 10% ao ano.** A dívida baixa protege, mas o dividendo encolhe.
- **Consolidação do setor.** Com a Brava sob a Ecopetrol, compras e fusões em terra voltam ao debate. É hipótese minha, sem notícia de negociação.

### Ficha para completar com o 4T26

{{ b.ficha([['Produção (mil boe/dia)','n.d.','24,0'],['Capex do release (R$ mi)','n.d.','537'],['Custo de extração (US$/boe)','n.d.','16,52 (3T26)']], 'Release do 3T26 e, no capex, imprensa.') }}

**Perguntas para o fechamento:**

1. Quanto a parada da Bahia tirou do trimestre?
2. A certificação de reservas repôs o que foi produzido em 2026?
3. O resultado financeiro devolveu o ganho dos *swaps*?
4. Qual o capex previsto para 2027, e quanto dele é perfuração?
5. Houve baixa de ativos além de Miranga?

{{ b.indicacao('A PetroReconcavo terminou o ano com balanço bom e produção fraca. O acompanhamento deve se concentrar em volume trimestral, reservas e capex de 2027. A leitura melhoraria com dois trimestres de produção estável ou crescente sem aumento de dívida; pioraria se o declínio continuasse com proventos mantidos à custa de investimento.') }}

## 11. Fontes, critérios e divergências

{{ b.fontes('EY, sem ressalva', [
['Resultado do 3T26',[['Release do 3T26',u.rel],['Safra',u.sa],['InfoMoney',u.im],['Melhor Investimento',u.mi],['Gazeta Mercantil',u.gm],['XP',u.xp]]],
['Proventos e estratégia',[['Ativo Virtual',u.av],['InfoMoney, dezembro',u.div]]]],
['**Dívida líquida:** R$ 1,22 bilhão (empresa) e R$ ' ~ bi(v('saldo:2026-09-30','divida_liquida'),2) ~ ' bilhão (CVM, sem descontar *swaps*).',
'**Custo por região.** O boletim do 3T26 trazia Potiguar a US$ 12 e Bahia a US$ 21, invertido em relação ao Safra. Adotei o Safra. O release traz só o total, de US$ 16,52; por isso a dúvida entre XP e Safra continua.',
'**Travas:** 3,5 milhões de barris (Safra) ou 3,7 milhões (XP), em torno de US$ 63.',
'**Capex do 3T26:** R$ 149 milhões no release e R$ 172 milhões no fluxo de caixa da CVM. Em nove meses, os trimestres do release somam R$ 519 milhões; a imprensa publicou R$ 537 milhões.',
'**Parcelas do dividendo de dezembro de 2025:** três de R$ 100 milhões, em dezembro de 2026, 2027 e 2028, segundo o release. O anúncio de 24/11 é a primeira, paga em 10/12 a quem tinha a ação em 08/01/2026 ([Visno Invest, 18/12/2025](https://visnoinvest.com.br/news/11036/petroreconcavo-recv3-aprova-r-300-mi-em-dividendos-r-1023968-por-acao-com-pagamentos-em-dezembro-de-2026-2027-e-2028) e [aviso de novembro](https://visnoinvest.com.br/news/16687/petroreconcavo-recv3-paga-r-03413-por-acao-em-dividendos-em-10-12)). A edição anterior deixou a queda de 09/01 sem causa e subestimou os proventos; corrigido em 26/12/2026.',
'**EBITDA do 3T26:** R$ 379 milhões ajustado e R$ 360 milhões reportado, segundo o release, lido em 25/12/2026.']) }}
