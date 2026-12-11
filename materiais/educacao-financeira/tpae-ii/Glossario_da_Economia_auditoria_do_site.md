# Glossário da Economia: auditoria e reformulação do site

Dec 8, 2026 · @Ana Beatriz  Laurentino

## Resumo

O site já estava estável: nenhum erro de console, nenhuma rolagem lateral em 375 px e os 10 simuladores calculam certo. Os problemas mais sérios estavam na apresentação da pesquisa e na data dos indicadores, não no código. A reformulação foi feita em duas etapas, sem trocar a arquitetura (HTML, CSS e JS estáticos lendo `data/*.json`, mais a versão de arquivo único).

- Etapa 1 ([PR 7](https://github.com/laurentinoanabia/TPAEII_equipe01/pull/7)): no ar desde 08/12.
- Etapa 2 ([PR 8](https://github.com/laurentinoanabia/TPAEII_equipe01/pull/8)): pronta, aguardando merge.

## Auditoria por prioridade

Foram auditadas 12 páginas no computador (1366 px) e no celular (375 px), nos modos claro e escuro, mais o código e os dados.

| Prioridade | Problema | Situação |
| --- | --- | --- |
| Crítica | A Selic do topo e o item "Próxima reunião do Copom: 8 e 9/12" ficam desatualizados a partir de 9/12, um dia antes da apresentação | Aviso automático no site a partir de 9/12; valores dependem da equipe |
| Crítica | Painel da pesquisa dizia que "66,7 p.p. separam quem sabe de quem tem reserva", como se fossem as mesmas pessoas em etapas | Corrigido: é a diferença entre duas proporções do total |
| Alta | Indicadores da pesquisa sem a base do percentual (todos ou subgrupo) | Corrigido: método em resumo no topo e base em cada indicador |
| Alta | Mudança do formulário durante a coleta descrita de forma vaga | Corrigido: datas (2 a 5/11) e perguntas afetadas; aviso também na tabela Economia × demais |
| Alta | Achado 3 dizia "com mais frequência" sem dizer comparado a quem | Corrigido: comparação explícita com quem não sabe se a família tem reserva |
| Alta | Início não destacava orçamento, dívidas, planejamento e reserva | Corrigido: bloco "Comece pelo essencial" e passos de uso |
| Alta | Quiz sem desempenho por assunto nem revisão dos erros | Corrigido na etapa 2 |
| Alta | Trilhas sem objetivo, tempo estimado e próxima etapa | Corrigido na etapa 2 |
| Média | Supressão complementar: dois grupos ocultos (<5) podem ser recalculados por subtração | Para a equipe decidir (ver pendências) |
| Média | Texto técnico na tela ("edite data/indicadores.json") e célula vazia no painel de indicadores | Corrigido |
| Média | Simuladores sem restaurar valores e sem valor em reais formatado | Corrigido na etapa 2 |
| Média | Busca do glossário não aceitava várias palavras fora de ordem | Corrigido na etapa 2 |
| Média | Gradientes no topo, no indicador principal e na barra de leitura; quatro cores competindo nos indicadores | Corrigido: superfícies lisas, cores ligadas a conhecimento × prática |
| Baixa | Página de conceito pulava de h1 para h3 | Corrigido |
| Baixa | 0 de 122 verbetes marcados como revisados; perfis da equipe vazios | Para a equipe (não marquei nada como revisado) |

Nenhum erro de cálculo foi encontrado nos simuladores. Os valores iniciais de dívida, reserva, juros compostos, juros reais, inflação, Selic, câmbio, oferta e demanda e indicadores de empresas foram refeitos por cálculo independente e batem até o centavo.

## Melhorias implementadas

| Área | O que mudou | Etapa |
| --- | --- | --- |
| Início | Bloco "Comece pelo essencial" com orçamento, dívidas, planejamento financeiro e reserva (cada um leva a conceito, simulador e trilha); quatro passos de uso; números com rótulo claro; topo sem gradientes | 1 |
| Indicadores | Aviso automático a partir de 9/12 até a equipe conferir os valores; data de revisão e texto do aviso editáveis em `data/indicadores.json`; sem célula vazia | 1 |
| Pesquisa | Método em resumo (instrumento, público, coleta, amostra, base dos percentuais); base em cada indicador; leitura correta dos 66,7 p.p.; mudança do formulário detalhada; achado 3 com comparação explícita; nota sobre p-valor em amostra pequena; aviso de que o n está no relatório | 1 |
| Identidade visual | Superfícies lisas, filetes editoriais, cores dos indicadores ligadas a conhecimento (azul-petróleo) e prática (laranja) | 1 e 2 |
| Quiz | Desempenho por assunto, revisão das erradas (sua resposta, a correta, explicação, link para o conceito), refazer só as erradas | 2 |
| Trilhas | Objetivo, nível, tempo estimado, número de etapas, próxima etapa recomendada, marcar etapa como estudada, trilha concluída; progresso no navegador | 2 |
| Simuladores | Restaurar valores iniciais; valor em reais formatado em cada campo; título "Como foi calculado" nas premissas. Fórmulas inalteradas | 2 |
| Glossário | Busca com várias palavras em qualquer ordem (sem acento e parcial já funcionavam) | 2 |
| Acessibilidade | Títulos da página de conceito sem pular nível | 2 |

## Arquivos modificados

- `index.html`: estilos e scripts do site.
- `data/indicadores.json`: nota sem texto técnico, data de revisão e aviso.
- `site_unico/glossario-da-economia.html`: regenerado por `scripts/montar_site_unico.py`.

Dados da pesquisa, glossário, quiz, trilhas e scripts não foram alterados.

## Funcionalidades preservadas

Enciclopédia em 7 níveis, glossário A–Z com filtros na URL e link por termo, 10 simuladores, 9 trilhas, 77 perguntas, painel da pesquisa só com percentuais e supressão de grupos com menos de 5, aba Seções e barra do celular (PR 6), busca global com atalho, tamanho de letra, modo escuro, tabela de dados em cada gráfico, aviso de autoria da equipe sem chancela do CORECON-PB.

## Testes executados

| Teste | Resultado |
| --- | --- |
| `notebooks/01_validar_glossario.py` | 122 verbetes, nenhum erro |
| Geração do site único e abertura sem servidor (file://) | OK, 533 KB, páginas abrem |
| Console em 12 páginas, computador e celular | Nenhum erro |
| Rolagem lateral em 375 px | Nenhuma |
| Simuladores: valores iniciais × cálculo independente | 10 de 10 batem |
| Quiz: rodada completa, desempenho por assunto, refazer erradas | OK |
| Trilhas: marcar etapa, progresso, próxima etapa | OK |
| Busca: "inflacao", "reserv", "cartao rotativo" | 22, 3 e 2 resultados |
| Aviso de indicadores com data simulada de 10/12 | Aparece no painel e na faixa |
| Modo escuro (pesquisa, início) | Legível |

## Pendências da equipe

1. **Atualizar os indicadores depois do Copom de 9/12** (Selic, próxima reunião e IPCA-15 de novembro) em `data/indicadores.json`, mudando `atualizado_em` e `revisar_a_partir_de`. Sem isso, o site mostra o aviso na apresentação.
2. **Número de participantes:** o pedido de mostrar o n conflita com a decisão de 25/11 de mostrar só percentuais. Mantive a decisão e o painel avisa que o n está no relatório. Se quiserem mudar, é uma linha.
3. **Supressão complementar:** "família não tem reserva" e "nunca conversam" estão ocultos, mas dá para recalcular por subtração (ambos com menos de 5). Opções: juntar esses grupos a outro ou retirar o recorte do painel.
4. **Revisão dos verbetes:** 0 de 122 marcados como revisados. Marquem `revisado` só nos que a equipe ler.
5. **Perfis da equipe** em `data/projeto.json` (área de interesse, apresentação, participação) e contato.

## Recomendações para a apresentação

- Mostrar o fluxo: início → "Dívidas" → calculadora → trilha → quiz com revisão dos erros.
- No painel da pesquisa, começar pelo método em resumo e dizer que os resultados são associações, de amostra por conveniência.
- Ter o arquivo único (`site_unico/`) num pendrive caso a internet falhe.
- Reforçar que o site é de autoria da equipe e não tem chancela do CORECON-PB.
