# Base fundamentalista (CVM): arquitetura e metodologia

Base de dados padronizada, histórica e auditável das 20 ações do Setor Básico, construída a partir dos
dados abertos da CVM (DFP e ITR). Este documento descreve **de onde vem cada número, como ele é
calculado e o que ainda falta decidir**. A metodologia está em fase de **piloto com a Sabesp (SBSP3)**:
nenhuma outra empresa é processada antes da validação do piloto pela líder do setor.

> Regra de ouro: nenhum valor é inventado, estimado ou preenchido à mão. Se a CVM não traz o dado, a
> célula fica vazia e o motivo aparece na trilha.

## 1. Arquitetura

```
GitHub Actions (toda segunda, 06:17 de Brasília, ou manual)
   │
   ├─ coletar   dados.cvm.gov.br → dados/cvm/brutos/      cópia FIEL, só as linhas das empresas do setor
   │            cadastro + FCA   → dados/cvm/empresas.csv  ticker → CNPJ → código CVM
   │            manifesto.csv / historico_coletas.csv       URL, SHA-256, data no servidor e da extração
   ├─ mercado   Yahoo Finance    → dados/mercado/          cotações e eventos (FONTE COMPLEMENTAR)
   ├─ processar dados/base/<TICKER>/                       demonstrações padronizadas, indicadores,
   │                                                       alertas, reapresentações, documentos, ações
   └─ pull request "Atualização da base CVM" (nada entra no main sem revisão)

ferramentas/site.py → páginas da base no portfólio (painel, empresa, dicionário) + Excel por empresa
```

| Pasta / arquivo | Conteúdo |
|---|---|
| `ferramentas/base_fundamentalista.py` | comando único: `coletar`, `mercado`, `processar`, `tudo` |
| `ferramentas/fundamentos/coletar.py` | download e filtro dos arquivos da CVM, manifesto |
| `ferramentas/fundamentos/cvm.py` | leitura dos brutos: versão mais recente, escala, consolidado/individual |
| `ferramentas/fundamentos/padronizar.py` | catálogo de contas padronizadas e regras (conta, busca, derivada) |
| `ferramentas/fundamentos/calcular.py` | **única fonte** das fórmulas dos indicadores (o dicionário do site sai daqui) |
| `ferramentas/fundamentos/processar.py` | períodos (anual, trimestre, LTM), conferências, mercado, saídas |
| `ferramentas/fundamentos/exportar.py` / `site_base.py` | tabelas do site, leitura automática, Excel |
| `ferramentas/fundamentos/config/empresas.yaml` | o que NÃO vem da CVM: ticker de cada classe, notas do setor |
| `dados/cvm/brutos/{dfp,itr}/<ano>/` | arquivos da CVM filtrados (UTF-8, `;`), sem alterar nenhum valor |
| `dados/base/<TICKER>/demonstracoes.csv` | cada linha padronizada × período, com regra e **contas de origem** |
| `dados/base/<TICKER>/indicadores.csv` | cada indicador × período, com fórmula, insumos e observações |
| `dados/base/<TICKER>/alertas.csv`, `reapresentacoes.csv`, `documentos.csv`, `acoes.csv` | auditoria |
| `dados/base/dicionario_indicadores.csv`, `dicionario_contas.csv` | metodologia em formato de tabela |

Rodar localmente (precisa de internet para coletar): `pip install -r requirements.txt` e
`python ferramentas/base_fundamentalista.py tudo`. Depois, `python ferramentas/site.py --servir`.

## 2. As 20 ações e as companhias na CVM

Identificação automática: o código de negociação (ticker) é procurado no **Formulário Cadastral (FCA),
valores mobiliários**, dos três anos mais recentes, e o CNPJ encontrado é conferido no **cadastro de
companhias abertas** (`cad_cia_aberta.csv`), de onde vêm o código CVM, a situação e o setor.

| Ação | Companhia (cadastro CVM) | CNPJ | Cód. CVM | Setor (CVM) |
|---|---|---|---|---|
| VALE3 | VALE S.A. | 33.592.510/0001-54 | 4170 | Extração Mineral |
| BRAP4 | BRADESPAR S/A | 03.847.461/0001-92 | 18724 | Emp. Adm. Part. - Extração Mineral |
| CMIN3 | CSN MINERAÇÃO S.A. | 08.902.291/0001-15 | 25585 | Extração Mineral |
| CSNA3 | CIA SIDERURGICA NACIONAL | 33.042.730/0001-04 | 4030 | Metalurgia e Siderurgia |
| GGBR4 | GERDAU S.A. | 33.611.500/0001-19 | 3980 | Metalurgia e Siderurgia |
| GOAU4 | METALURGICA GERDAU SA | 92.690.783/0001-09 | 8656 | Emp. Adm. Part. - Metalurgia e Siderurgia |
| USIM5 | USINAS SID DE MINAS GERAIS S.A.-USIMINAS | 60.894.730/0001-05 | 14320 | Metalurgia e Siderurgia |
| PETR3 | PETRÓLEO BRASILEIRO S.A. - PETROBRAS | 33.000.167/0001-01 | 9512 | Petróleo e Gás |
| PETR4 | PETRÓLEO BRASILEIRO S.A. - PETROBRAS | 33.000.167/0001-01 | 9512 | Petróleo e Gás |
| PRIO3 ★ | PRIO S.A. | 10.629.105/0001-68 | 22187 | Petróleo e Gás |
| BRAV3 | BRAVA ENERGIA S.A. | 12.091.809/0001-55 | 25291 | Petróleo e Gás |
| RECV3 ★ | PETRORECÔNCAVO S.A. | 03.342.704/0001-30 | 25780 | Emp. Adm. Part. - Petróleo e Gás |
| UGPA3 | ULTRAPAR PARTICIPAÇÕES SA | 33.256.439/0001-39 | 18465 | Emp. Adm. Part. - Petróleo e Gás |
| VBBR3 | VIBRA ENERGIA S/A | 34.274.233/0001-02 | 24295 | Comércio (Atacado e Varejo) |
| CSAN3 | COSAN S.A. | 50.746.577/0001-15 | 19836 | Agricultura (Açúcar, Álcool e Cana) |
| BRKM5 | BRASKEM S.A. | 42.150.391/0001-70 | 4820 | Petroquímicos e Borracha |
| SUZB3 | SUZANO S.A. | 16.404.287/0001-55 | 13986 | Papel e Celulose |
| KLBN11 ★ | KLABIN S.A. | 89.637.490/0001-45 | 12653 | Papel e Celulose |
| SBSP3 ★ | CIA SANEAMENTO BÁSICO ESTADO SÃO PAULO | 43.776.517/0001-80 | 14443 | Saneamento, Serv. Água e Gás |
| CSMG3 ★ | COMPANHIA DE SANEAMENTO DE MINAS GERAIS | 17.281.106/0001-03 | 19445 | Saneamento, Serv. Água e Gás |

★ carteira do setor. São **20 ações de 19 companhias**: PETR3 e PETR4 têm o mesmo CNPJ (as
demonstrações são as mesmas; só os indicadores por ação e de mercado diferem).

**Achado na própria CVM:** no FCA, a CSN e a CSN Mineração preencheram o campo "código de negociação"
com o código CVM (4030 e 25585) em vez de CSNA3 e CMIN3. Para essas duas, o CNPJ está em
`config/empresas.yaml` e o robô só o aceita se existir no cadastro oficial; a origem fica registrada na
coluna `fonte` de `dados/cvm/empresas.csv`.

## 3. O que vem da CVM e o que vem de fonte complementar

| Dado | Fonte | Observação |
|---|---|---|
| Balanço (ativo e passivo), DRE, DFC, DVA, DMPL | **CVM** (DFP e ITR, dados abertos) | consolidado; individual para comparação |
| Número de ações e ações em tesouraria | **CVM** (composição do capital da DFP/ITR) | mesmo documento das demonstrações |
| Dividendos e JCP declarados | **CVM** (DMPL) | regime de competência |
| Dividendos e JCP pagos | **CVM** (DFC, atividades de financiamento) | regime de caixa |
| Versões, datas de entrega, link do documento | **CVM** (índice da DFP/ITR → RAD) | |
| Indicadores contábeis (liquidez, endividamento, rentabilidade, eficiência, crescimento, payout) | **calculados** só com CVM | fórmula no dicionário |
| Cotação, valor de mercado, EV, P/L, P/VP, EV/EBITDA, P/SR, DY, beta, valorização | **fonte complementar** (Yahoo Finance) + CVM | sempre rotulados como tal, com data do pregão |
| Desdobramentos e bonificações | fonte complementar, **conferidos** com a composição do capital da CVM | alerta se não baterem |
| Receita bruta, receita de construção, abertura da dívida por moeda/indexador, guidance | **não padronizados na CVM** | estão nas notas explicativas/release; não entram automaticamente |
| EBITDA "ajustado" do release | release de RI (fora da base) | a base usa o EBITDA da Resolução CVM 156/2022 |

## 4. Regras de padronização

**Plano de contas.** As DFP/ITR usam um plano padronizado: contas "fixas" (ex.: 3.01 Receita, 3.05
EBIT, 2.01.04 Empréstimos) têm o mesmo código em todas as empresas; abaixo delas as companhias criam
subcontas livres. A base usa contas fixas sempre que existem. Quando não existem (CAPEX, dividendos
pagos, depreciação na DFC), usa **busca por descrição** dentro da conta-mãe e registra quais subcontas
foram somadas em cada período (o código de uma subconta livre pode mudar de um documento para outro).
Lista completa no [dicionário](https://laurentinoanabia.github.io/Sala_de_acoes/fundamentalista/base/dicionario/#contas) e em `dados/base/dicionario_contas.csv`.

**Consolidado x individual.** Prioridade para o consolidado (análise econômica do grupo). Se o documento
não traz consolidado com valores (empresa sem controladas, ou que ainda não consolidava), usa o
individual e gera alerta. Um trimestre isolado calculado pela diferença entre um documento consolidado e
um individual recebe "⚠". A tabela `individual_x_consolidado.csv` mostra o peso das controladas a cada
exercício.

**Versões e reapresentações.** A CVM guarda todas as versões entregues; a base usa a **mais recente** e
lista as demais (com data de entrega) nos alertas. Além disso, compara o valor original de cada período
com a coluna comparativa dos documentos seguintes (receita, EBIT, lucro, ativo, PL, empréstimos, FCO):
diferenças acima de 0,1% vão para `reapresentacoes.csv`.

**Regra (decidida em 14/12/2026): a base usa o valor reapresentado.** Um exercício passa *inteiro* para
os valores reapresentados quando já saiu a DFP do ano seguinte e cada ITR do exercício tem o ITR
correspondente no ano seguinte, no mesmo escopo (consolidado ou individual). Os valores vêm das colunas
comparativas desses documentos: fluxos acumulados, DRE de cada trimestre e balanço de 31/12. A troca é em
bloco para que o 4º trimestre (DFP − ITR de 9 meses) nunca misture versões. Os balanços de 31/03, 30/06 e
30/09 não têm coluna comparativa e ficam como no original. Enquanto a DFP seguinte não sai (hoje, 2025 e
2026), fica o original, e as diferenças já conhecidas aparecem em `reapresentacoes.csv` com
`valor_na_base = original`. A trilha de auditoria aponta o documento que forneceu o número
("coluna comparativa: reapresentado").

**Períodos.**
- *Anual*: exercícios encerrados (DFP 2023, 2024, 2025). O saldo de 31/12/2022 e os fluxos de 2022
  vêm da coluna comparativa da DFP 2023 e servem só de base (médias e crescimento de 2023).
- *Trimestre isolado*: 1T a 3T vêm do ITR (DRE do trimestre; DFC, DVA e DMPL por diferença de
  acumulados, porque o ITR só traz o acumulado do ano). **4T = DFP do ano − ITR de 9 meses.**
- *LTM (12 meses)*: soma dos 4 trimestres isolados mais recentes, em cada fim de trimestre.
- 2026 **não é tratado como exercício encerrado**: aparece só como trimestres e LTM.
- Crescimento compara sempre períodos equivalentes: ano com ano, trimestre com o mesmo trimestre do ano
  anterior (sazonalidade), LTM com o LTM de 12 meses antes. Nunca trimestre com ano.

**Saldos médios.** ROE, ROA, ROIC, giro e prazos usam (saldo inicial + saldo final) / 2, com o saldo
inicial de 12 meses antes. Sem saldo inicial, usa o final e avisa.

**EBITDA.** Não é conta contábil. A base calcula pela Resolução CVM 156/2022:
`EBITDA = EBIT (3.05) + depreciação, amortização e exaustão (DVA 7.04.01)`, o que equivale a
lucro líquido + IR/CS + resultado financeiro + D&A. Não exclui itens não recorrentes (por isso difere do
EBITDA "ajustado" do release). A D&A também é procurada na DFC; se as duas divergirem mais de 2%, sai um
alerta informativo com os dois valores.

**Dívida.** Dívida bruta = empréstimos e financiamentos circulante (2.01.04) + não circulante (2.02.01),
que incluem debêntures e, quando a empresa assim classifica, arrendamentos. **Decisão:** a base fica nas
contas padronizadas da CVM e não soma obrigações de PPP, arrendamentos em outras contas nem outras
obrigações financeiras das notas explicativas, porque isso exigiria leitura manual, empresa a empresa, sem
trilha automática. Por isso a dívida pode ficar abaixo da divulgada no release quando a empresa inclui essas obrigações. Dívida líquida = dívida
bruta − caixa e equivalentes (1.01.01) − aplicações financeiras circulantes (1.01.02).

**CAPEX e FCL.** CAPEX = aquisições de imobilizado, intangível, ativos de contrato e, nas florestais, plantio e compra de madeira em pé, identificadas na DFC
(regime de caixa). FCL = FCO − CAPEX. O CAPEX do release costuma ser por competência e difere.

**Proventos (decidido em 14/12/2026).** O **DY padrão é pelo caixa**: dividendos + JCP **pagos** aos
acionistas na DFC (atividades de financiamento, 12 meses) ÷ valor de mercado, como o DY de sites e
corretoras. Linhas de dividendos pagos a não controladores das controladas ficam fora. Ao lado sai o
Ficam fora as linhas de não controladores, de imposto retido sobre proventos e, em empresa sem ações PN, as de "acionistas preferencialistas" (preferenciais de controladas, caso da Cosan). **DY por competência** (declarados na DMPL, coluna dos controladores). O payout usa os declarados ÷ lucro
dos controladores.

**Ações e eventos societários.** Ações em circulação = total − tesouraria, da composição do capital do
mesmo documento. Algumas companhias informam essa composição **em milhares de ações** e o arquivo da CVM
não traz a escala. A base confere com a própria CVM: ações implícitas = lucro dos controladores ÷ lucro
básico por ação (DRE 3.99, consolidada ou individual). Razão perto de 1.000 = quantidades multiplicadas por
1.000, com alerta informativo; razão fora de 0,5–2 = alerta de dúvida. **Capital já líquido da tesouraria (Vale, 2026):** quando as ações implícitas no LPA do ano batem com o campo de capital integralizado (até 1%) e não com total − tesouraria (diferença acima de 3%; recompras ao longo do ano afastam o LPA, que usa a média ponderada, em até cerca de 2,5%, como na Gerdau em 2024), só para classe única, o campo é tratado como ações em circulação e a tesouraria é somada para obter o total, com aviso; uma data sem LPA herda a correção da data vizinha do mesmo ano se o total variou menos de 1%. **Erros de escala pontuais:** comparada com a mediana das datas da empresa, uma data com capital cerca de 10 vezes (ou um décimo) maior é erro de digitação (CSN Mineração, DFP 2025) e só o capital é dividido por 10; uma data cerca de mil vezes menor veio em milhares (Suzano, 2T25 e 3T25) e capital e tesouraria são multiplicados por 1.000; sempre com aviso; havendo LPA, a circulação fica com o candidato (total ou total − tesouraria) mais próximo das ações implícitas. **Mais de uma classe:** valor de
mercado = ações ON × cotação ON + ações PN × cotação PN (classes em `config/empresas.yaml`). Quando há PNA
e PNB (Usiminas, Braskem), a CVM só informa o total de PN, cotado pelo ticker PN mais líquido. A cotação
exibida, o beta e o retorno usam o ticker da própria linha. **Units (Klabin, decidido em 14/12/2026):**
valor de mercado por KLBN3 e KLBN4; LPA e VPA por unit (5 ações), comparáveis à cotação da KLBN11. Valor de mercado = cotação como negociada na data × ações daquela data. A fonte de
cotação já ajusta a série inteira por desdobramentos; a base desfaz esse ajuste para obter o preço
negociado na data. LPA e VPA usam o número de ações na **base atual** (multiplicado pelos desdobramentos e
bonificações posteriores), para que séries antigas sejam comparáveis com a cotação de hoje. A cada
documento, a variação do total de ações na CVM é conferida contra os eventos informados.

**Prejuízo e PL negativo.** O índice é calculado e marcado com ‡: a leitura "maior/menor, melhor"
não vale (regra do Guia Consolidado).

## 5. Conferências automáticas e alertas

A cada processamento, para cada documento: ativo total = passivo + PL; AC + ANC = ativo; PC + PNC + PL =
passivo total; receita + custos = lucro bruto; FCO + FCI + FCF + variação cambial = variação do caixa;
existência das contas essenciais; e **a trilha de cada valor fecha** (Σ fator × valor da conta na CVM =
valor exibido). Tudo que falha vira linha em `alertas.csv` (níveis erro, aviso, info) e aparece na
página da empresa. O pull request semanal deve ser aprovado só depois de ler os alertas novos.

## 6. Atualização automática e histórico

O workflow `.github/workflows/dados-cvm.yml` roda toda segunda-feira e pode ser disparado à mão
(Actions → "Base fundamentalista (CVM)" → Run workflow). Ele baixa os arquivos, compara o SHA-256 com a
coleta anterior (mudança = documento novo ou reapresentação, registrada em `historico_coletas.csv`),
reprocessa e abre um pull request. **Nada é sobrescrito sem rastro**: a versão anterior de qualquer arquivo
continua no histórico do git, e o PR mostra exatamente o que mudou. A data da última atualização fica em
`dados/base/ultima_atualizacao.txt` e no painel do site.

Para incluir uma empresa: ela precisa estar em `carteira/basico.csv`; se a ação não for ON com o mesmo
ticker (ex.: PN, units), registre as classes em `config/empresas.yaml`; rode `processar` e leia os alertas.

## 7. Indicadores

São 49 indicadores em seis grupos (liquidez; endividamento e estrutura de capital; rentabilidade;
eficiência operacional; crescimento; mercado), cada um com nome, fórmula, insumos, resultado, período,
interpretação e observações. O [dicionário](https://laurentinoanabia.github.io/Sala_de_acoes/fundamentalista/base/dicionario/) é gerado a partir do
mesmo código que calcula os números. Clicar num indicador na página da empresa mostra os insumos usados.

Não aplicáveis ou não calculáveis ficam vazios com o motivo: giro de estoques quando os estoques são
irrelevantes (< 0,5% do ativo); crescimento sem período comparável; indicadores de 12 meses em trimestre
isolado; múltiplos sem cotação.

## 8. Piloto: Sabesp (SBSP3)

Resultado: 3 exercícios (2023–2025), 15 trimestres (1T23–3T26) e 12 períodos LTM, com 47 linhas
padronizadas e até 48 indicadores por período (conforme o tipo de período); **nenhuma falha de consistência** e trilha fechando em 100%
dos valores.

**Conferência com o boletim executivo do 2T26** (feito a partir do ITR e do release):

| Item (2T26) | Base CVM | Boletim 2T26 | Situação |
|---|---|---|---|
| Receita líquida reportada | R$ 10,21 bi | R$ 10,2 bi | confere |
| EBITDA reportado | R$ 3,91 bi | R$ 3,91 bi | confere |
| Lucro líquido reportado | R$ 1,46 bi | R$ 1,46 bi | confere |
| Dívida bruta | R$ 51,66 bi | R$ 51,7 bi | confere |
| Caixa e aplicações | R$ 17,44 bi | R$ 17,4 bi | confere |
| Dívida líquida | R$ 34,22 bi | R$ 34,2 bi | confere |
| Capex | R$ 3,48 bi (DFC, caixa) | R$ 3,73 bi (release) | diferença de critério: caixa x competência |
| EBITDA / receita **ajustados** | não calculados | R$ 3,50 bi / R$ 6,01 bi | fora da CVM (excluem construção e não recorrentes) |

**O que o piloto revelou** (todos listados nos alertas da página):
- A Sabesp entregou ITRs só **individuais** no 1T23 e no 2T23 e passou a consolidar no 3T23; o 3T23
  isolado de DFC/DVA mistura os dois escopos (marcado ⚠). As controladas pesam ~0,1% da receita.
- A DFP 2024 tem 3 versões entregues em 3 dias; a DFP 2025, 2 versões (a base usa a última).
- Bonificação de 2,96% (dez/2025), de 0,16% (mar/2026) e desdobramento 1:5 (abr/2026): os três
  confirmados pela composição do capital na CVM. O valor de mercado de 31/12/2025 usa R$ 133,39 por
  ação (preço negociado antes do desdobramento) × 700,2 milhões de ações.
- A Sabesp não preenche a conta 3.11.01 (lucro atribuído aos controladores) porque não tem não
  controladores; a base usa 3.11 e registra a regra.
- Receita e custo de construção (ICPC 01) entram na DRE: margens sobre a receita total são menores que
  as do release. A receita de construção está nas notas, não em conta padronizada.

## 9. Decisões da líder do setor (14/12/2026)

1. **Reapresentações:** valor reapresentado, trocado por exercício inteiro quando sai a DFP seguinte (seção 6).
2. **Dívida:** só as contas padronizadas da CVM (2.01.04 + 2.02.01); PPP e outras obrigações das notas ficam fora.
3. **Proventos:** DY pelo caixa (pagos, DFC) como padrão; DY por competência ao lado.
4. **Klabin (units):** valor de mercado por KLBN3 e KLBN4; indicadores por ação calculados por unit.
5. **Holdings** (BRAP4, GOAU4, CSAN3, UGPA3): consolidado como padrão; a página mostra também a
   controladora (individual), com dívida, caixa e dívida líquida da própria holding.
6. **Ritmo da escala:** a carteira primeiro, uma empresa por dia: SBSP3 (14/12), KLBN11, CSMG3, PRIO3,
   RECV3 e depois as outras 15 na ordem de `carteira/basico.csv`. Cada empresa entra por um PR próprio,
   depois de revisados os alertas.

## 10. Próximos passos

Uma empresa por dia (seção 9): acrescentar o ticker em `_processar` de `config/empresas.yaml`,
revisar os alertas e ajustar as regras de busca onde o CAPEX ou os dividendos não forem
identificados. O comparativo das cinco empresas da carteira está em `fundamentalista/base/carteira/`
(gerado por `ferramentas/fundamentos/site_base.py` quando as cinco estão na base).

*Exercício acadêmico, sem recomendação de investimento.*
