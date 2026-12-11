# Entrega 4 – Repositório e plano de dados

Oct 20, 2026 · @Ana Beatriz  Laurentino

Em 22/10/2026 o projeto mudou de foco: em vez de educação financeira em escolas, a equipe vai construir um site de glossário com termos da economia em linguagem simples para a população paraibana, em apoio ao programa “PB sem dívidas” do CORECON-PB. Esta entrega organiza o repositório e os dados para esse caso: poucas fontes, uma unidade de análise clara (o verbete) e um procedimento de aquisição que a equipe consegue cumprir até a entrega final de 15/12/2026. Os dados deste projeto são sobretudo definições e indicadores de fontes oficiais, e não microdados.

**Disciplina:** PSAE00320 – Técnicas de Pesquisa e Análise Econômica II · Turma 01 · 2026.2

**Integrantes:** Ana Beatriz Laurentino, Arthur Almeida e Gabriel Pinheiro · **Orientador:** Prof. Alessio

**Repositório:** [github.com/laurentinoanabia/TPAE-II-](https://github.com/laurentinoanabia/TPAE-II-) (o repositório anterior, TPAE-II, fica como histórico)

## 1. Estrutura do repositório

O repositório novo segue o modelo obrigatório da Entrega 4, adaptado ao site de glossário.

| Item | Conteúdo |
| --- | --- |
| README.md | Problema, equipe, fontes, estrutura e instruções de reprodução |
| .gitignore | Bloqueia dados pessoais, respostas brutas, credenciais e arquivos temporários |
| index.html | Site estático do glossário, publicado no GitHub Pages |
| data/glossario.json | Verbetes: termo, tema, definição, exemplo, por que importa e fonte |
| data/raw/ | Cópias de apoio permitidas e README com instruções de obtenção das fontes |
| data/processed/ | Tabelas tratadas e anonimizadas (por exemplo, respostas do teste de leitura) |
| notebooks/ | Scripts de conferência dos verbetes e de coleta de exemplos locais (a criar) |
| docs/ | Plano de pesquisa, inventário, dicionário, plano de aquisição, tarefas e instrumentos |
| outputs/ | Tabelas, gráficos e relatório final |

## 2. Inventário de fontes

São 7 fontes, das quais 2 são coleta própria. Nenhum texto foi copiado até esta entrega: todo verbete será reescrito em palavras próprias e citará a fonte. A data de acesso é preenchida na consulta; termos de uso marcados como “confirmar” devem ser verificados na página da fonte.

| ID | Fonte | Instituição / site | O que usaremos | Acesso | Uso e licença | Data de acesso |
| --- | --- | --- | --- | --- | --- | --- |
| F1 | Glossário e materiais de educação financeira | Banco Central do Brasil (bcb.gov.br) | Definições de juros, Selic, inflação, crédito e inadimplência | Páginas e publicações públicas | Citar a fonte e reescrever; confirmar termos de uso | Registrar na consulta |
| F2 | Glossário e notas metodológicas | IBGE (ibge.gov.br) | Definições de PIB, desemprego, inflação (IPCA) e renda | Páginas e publicações públicas | Dados abertos; citar IBGE (confirmar) | Registrar na consulta |
| F3 | Tabelas do SIDRA | IBGE (sidra.ibge.gov.br) | Um número da Paraíba por verbete, quando fizer sentido | API e downloads | Dados abertos; citar IBGE (confirmar) | Registrar no download |
| F4 | Pesquisa de endividamento (PEIC) e dados de crédito | CNC (cnc.org.br) e Banco Central | Exemplos de endividamento e inadimplência | Relatórios públicos | Citar; não versionar PDFs, só os valores usados | Registrar na consulta |
| F5 | Materiais e apoio do CORECON-PB | CORECON-PB e Cofecon (cofecon.org.br) | Termos priorizados pelo Conselho e identidade do “PB sem dívidas” | Contato direto e sites | Conforme combinado; não versionar documentos internos | Registrar no recebimento |
| F6 | Lista de termos prioritários | Coleta própria (equipe), com o CORECON-PB | Lista inicial de 20 a 30 verbetes | Reunião e planilha | Uso interno do projeto | Registrar na reunião |
| F7 | Teste de leitura com o público | Coleta própria (equipe) | Compreensão dos verbetes por adultos e termos sugeridos | Formulário online | Só versão anonimizada; adultos com aceite | Registrar na coleta |

## 3. Unidades das tabelas, chaves e junções

São quatro tabelas e três junções. A chave central é o identificador do verbete (id\_verbete), um código em texto gerado a partir do termo, sem acentos (por exemplo, inflacao). O campo ainda precisa ser acrescentado a data/glossario.json.

| Tabela | Unidade de análise | Chave | Periodicidade | Origem |
| --- | --- | --- | --- | --- |
| T1 verbetes | verbete (um termo da economia) | id\_verbete | Revisada a cada nova leva de termos | F1, F2, F5 |
| T2 dados\_locais | verbete × indicador × ano (valor da Paraíba) | id\_verbete + indicador + ano | Anual, conforme a fonte | F3, F4 |
| T3 resp\_teste\_leitura | resposta de uma pessoa a um verbete (anônima) | id\_resposta + id\_verbete | Única, 2026.2 | F7 |
| T4 termos\_prioritarios | termo sugerido ou priorizado | termo | Única, 2026.2 | F5, F6, F7 |

| Junção | Tabelas | Chave / método | Cardinalidade | Cuidados |
| --- | --- | --- | --- | --- |
| J1 | T4 com T1 | id\_verbete (termo normalizado) | 1:1 | Termo sem verbete fica como pendente; tratar sinônimos, como “Selic” e “taxa Selic” |
| J2 | T2 com T1 | id\_verbete | n:1 | Nem todo verbete terá dado local; o indicador deve ser o mesmo da definição |
| J3 | T3 com T1 | id\_verbete | n:1 | Poucas respostas por verbete: relatar em conjunto, nunca por pessoa |

Recorte comum: Paraíba, com foco em João Pessoa quando a fonte permitir. Período: ano mais recente disponível em cada fonte.

## 4. Dicionário preliminar das variáveis essenciais

São 23 variáveis (o id\_verbete, que também liga T2 e T3, está descrito em T1). Os nomes dos indicadores do IBGE e do Banco Central devem ser conferidos nas tabelas e nos metadados de cada fonte.

| Tabela | Variável | Descrição | Tipo | Unidade ou valores |
| --- | --- | --- | --- | --- |
| T1 | id\_verbete | Identificador do verbete, gerado do termo | Texto | Sem acentos, minúsculas |
| T1 | termo | Nome do termo como o público o conhece | Texto | Nome |
| T1 | tema | Grupo do verbete | Categórica | Preços e inflação; juros e crédito; trabalho e renda; dívidas e orçamento |
| T1 | definicao | O que o termo significa, em linguagem simples | Texto | Até cerca de 300 caracteres |
| T1 | exemplo | Exemplo do dia a dia | Texto | Frase curta |
| T1 | importa | Por que o termo importa para a vida da pessoa | Texto | Frase curta |
| T1 | fonte | Fonte da definição, com link | Texto | Citação e URL |
| T1 | data\_acesso | Data em que a fonte foi consultada | Data | AAAA-MM-DD |
| T1 | revisado\_corecon | O CORECON-PB revisou o verbete | Binária | Sim / não |
| T2 | indicador | Nome do indicador da Paraíba usado como exemplo | Texto | Nome |
| T2 | valor | Valor do indicador | Decimal | Conforme o indicador |
| T2 | unidade | Unidade do valor | Texto | %, R$, pontos |
| T2 | ano | Ano ou período de referência | Inteiro | Ano |
| T2 | fonte\_dado | Tabela ou relatório de origem | Texto | Citação e URL |
| T3 | id\_resposta | Código aleatório da resposta, sem nome | Texto | Código |
| T3 | entendeu | O quanto a pessoa entendeu o verbete | Categórica | Escala de 1 (não entendi) a 5 (entendi totalmente) |
| T3 | trecho\_confuso | Parte do verbete que ficou confusa | Texto | Resposta aberta |
| T3 | faixa\_etaria | Faixa etária da pessoa (só adultos) | Categórica | Faixas de 18 anos ou mais |
| T4 | termo | Termo sugerido ou priorizado | Texto | Nome |
| T4 | prioridade | Importância do termo para o Conselho ou público | Inteiro | 1 (alta) a 3 (baixa) |
| T4 | indicado\_por | Quem sugeriu o termo | Categórica | CORECON-PB; equipe; público |
| T4 | situacao | Se o verbete já foi escrito | Categórica | Pendente; em escrita; publicado |
| T4 | id\_verbete | Liga o termo ao verbete, quando existir | Texto | Vazio se pendente |

## 5. Plano de aquisição

Responsáveis e datas são uma proposta, para a equipe confirmar ou ajustar. Entrega final do projeto: 15/12/2026.

| Fonte | Método de obtenção | Arquivo / endereço | Frequência | Responsável | Data prevista | Atualização |
| --- | --- | --- | --- | --- | --- | --- |
| F5, F6 | Reunião com o CORECON-PB para fechar a lista de 20 a 30 termos | Planilha em docs/ | Única | Ana | 30/10/2026 | Revisar a lista se o Conselho pedir novos termos |
| F1 | Leitura das definições e reescrita em linguagem simples | bcb.gov.br (glossário e materiais de educação financeira) | Sob demanda | Gabriel | 13/11/2026 | Reconsultar a cada leva de verbetes |
| F2 | Leitura das definições e notas metodológicas | ibge.gov.br | Sob demanda | Arthur | 13/11/2026 | Reconsultar a cada leva de verbetes |
| F3 | Consulta pontual à API ou aos downloads do SIDRA, por verbete | sidra.ibge.gov.br | Anual | Arthur | 20/11/2026 | Atualizar o valor quando o IBGE divulgar nova edição |
| F4 | Leitura dos relatórios e transcrição dos valores citados | PEIC/CNC e dados de crédito do Banco Central | Mensal ou anual, conforme a fonte | Gabriel | 20/11/2026 | Atualizar o valor citado |
| F7 | Formulário online com a lista de verbetes testados | docs/instrumentos/teste\_leitura | Única | Ana e Arthur | Formulário em 06/11; coleta de 09/11 a 27/11/2026 | Sem atualização neste projeto |

## 6. Segurança e proteção de dados

- Nunca versionar senhas, tokens, chaves, dados pessoais, documentos internos ou bases restritas.
- Direitos autorais: não copiar textos das fontes. Cada verbete é reescrito em palavras próprias, cita a fonte e guarda, no máximo, trechos curtos. PDFs e páginas inteiras não vão para o Git.
- O teste de leitura (F7) é anônimo e só para adultos: sem nome, e-mail, matrícula ou telefone. Só a versão anonimizada entra em data/processed/.
- Resultados do teste são relatados em conjunto; com poucas respostas por verbete, não se divulga nada por pessoa.
- O site não pede cadastro nem coleta dados pessoais de quem o visita.
- Documentos recebidos do CORECON-PB ficam em pasta local ignorada (docs/internos/), nunca no repositório.

## 7. Tarefas com responsável, prazo e situação

Proposta da redação; ajustar conforme a divisão real do grupo. As tarefas podem virar Issues no GitHub.

| # | Tarefa | Responsável | Prazo | Situação |
| --- | --- | --- | --- | --- |
| 1 | Organizar o repositório novo (README, index.html, data/): a versão inicial está na branch novo-escopo-glossario, falta juntar na main | Ana | 22/10/2026 | Em andamento |
| 2 | Trocar a descrição do repositório no GitHub e ativar o GitHub Pages | Ana | 24/10/2026 | A fazer |
| 3 | Alinhar com o professor a mudança de escopo e o prazo de reenvio da Entrega 4 | Ana | 27/10/2026 | A fazer |
| 4 | Reunião com o CORECON-PB para fechar a lista de 20 a 30 termos e ver a identidade do “PB sem dívidas” | Ana | 30/10/2026 | A fazer |
| 5 | Acrescentar id\_verbete ao glossario.json e criar um script que confere campos obrigatórios e fonte | Gabriel | 06/11/2026 | A fazer |
| 6 | Escrever a primeira leva de 10 verbetes, com fonte citada e data de acesso | Todos | 13/11/2026 | A fazer |
| 7 | Levantar exemplos locais da Paraíba no SIDRA e na PEIC | Arthur | 20/11/2026 | A fazer |
| 8 | Montar o formulário do teste de leitura e aplicá-lo a adultos | Ana e Arthur | Formulário em 06/11; coleta até 27/11/2026 | A fazer |
| 9 | Enviar os verbetes para revisão do CORECON-PB | Ana | 04/12/2026 | A fazer |
| 10 | Registrar data de acesso e licença de cada fonte no inventário a cada consulta | Todos | Contínuo | A fazer |

## 8. Checklist antes de enviar

- [ ] O professor consegue acessar o repositório (público; conferir antes do prazo).
- [ ] O README explica o projeto e a estrutura de pastas (atualizado na branch novo-escopo-glossario; falta juntar na main).
- [ ] Fontes, links, cobertura e licença estão documentados; a data de acesso é preenchida na consulta.
- [ ] Unidades e chaves de junção foram identificadas (T1 a T4; J1 a J3).
- [ ] O dicionário contém as variáveis essenciais.
- [ ] O repositório não contém credenciais nem dados inadequados (.gitignore configurado).
- [ ] As tarefas têm responsável, prazo e situação.

**Pendências a confirmar**

- O prazo sugerido da Entrega 4 era 20/10/2026; confirmar com o professor o prazo para reenviar com o novo escopo. A Entrega 3 e o repositório TPAE-II ainda descrevem educação financeira em escolas.
- A lista final de termos depende da reunião com o CORECON-PB.
- Os termos de uso das fontes (Banco Central, IBGE, CNC) precisam ser confirmados, e os 3 verbetes de exemplo do site ainda estão com a fonte “a preencher”.
- A data de acesso de cada fonte só pode ser registrada quando ela for de fato consultada.
- O .gitignore e a pasta data/raw/ ainda não foram criados no repositório novo.
- Responsáveis e datas do plano de aquisição e das tarefas são propostas.
- Nomear o arquivo exportado como E04\_equipe01\_plano\_dados.pdf, com todos os nomes e o link do repositório.
