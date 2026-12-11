# Auditoria do repositório para o portfólio digital

Levantamento de 10/12/2026, feito sobre `main` (commit `f9d2e4f`, após o PR #3), sobre as branches
ainda não incorporadas e sobre a pasta de arquivos do projeto no Claude. Nada foi movido ou apagado:
o site **lê** os arquivos onde eles já estão.

## 1. Tecnologia existente

| Item | Situação | Consequência para o site |
|---|---|---|
| Linguagem | Python 3 (`ferramentas/*.py`) com PyYAML e Jinja2 (`requirements.txt`) | O gerador do site usa as mesmas duas bibliotecas: nenhuma dependência nova |
| Dados | YAML por boletim, CSV da carteira, Markdown nas fichas e nos docs | O site é gerado a partir desses arquivos, sem duplicar conteúdo |
| Formatação | `ferramentas/formatos.py` (vírgula decimal, "−", p.p.) | Reaproveitado no site |
| Gráficos | SVG gerado em Python (`grafico_svg` do boletim) | Mesma abordagem: SVG estático, sem biblioteca externa |
| Repositório | **Privado**, branch padrão `main`, sem GitHub Pages | Ver "Publicação" abaixo |
| CI | Nenhum workflow em `.github/` | O PR cria o primeiro (build e publicação) |

## 2. Inventário e destino no site

### Análise fundamentalista (repositório, `main`)
| Material | Quantidade | Autoria registrada | Destino |
|---|---|---|---|
| Boletins executivos 3T26 (`boletins/3T26/*.pdf` + `boletins/executivo/dados/*.yaml`) | 20 | Ana Beatriz (19); Gabriel Henrique e Ana Beatriz (SBSP3) | Uma página por empresa, com o conteúdo do YAML em HTML (texto, tabelas, gráfico, múltiplos), PDF incorporado e link para o YAML no GitHub. 18 têm selo **EM REVISÃO** (`revisao: true`), mostrado no site |
| Boletim executivo SBSP3 2T26 | 1 | Gabriel Henrique e Ana Beatriz | Mesma página da Sabesp, como período anterior (comparação 2T26 × 3T26) |
| Modelos de referência (`materiais/modelos/`) | 2 | Sala de Ações (modelo) | Biblioteca, tipo "modelo" |
| Fichas das empresas (`empresas/<TICKER>/README.md`) | 20 | Ana Beatriz (líder) | Fontes do boletim e pontos em aberto exibidos na página da empresa. Seções "Tese", "Modelo de negócio" e "Riscos" ainda têm TODO: o site mostra "em elaboração", não inventa |
| `empresas/BRKM5/indicadores.yaml` | 1 | — | Tabela de índices calculada por `ferramentas/indicadores.py` na página da Braskem |
| Resumo do 3T26 (`boletins/resumos/3T26.md`) | 1 | — | Página do estudo setorial, seção "Resultados do 3T26" |
| Apresentação Klabin 2025/3T26 (`materiais/apresentacoes/*.pptx`) | 1 | a confirmar | Anexo da página da Klabin (download; .pptx não abre no navegador) |

### Estudo setorial — Setor Básico
| Material | Destino |
|---|---|
| `carteira/basico.csv` (20 empresas, 7 subsetores, preço de entrada) | Composição do setor, tabela e gráfico por subsetor |
| `carteira/painel.md` | Status de cada boletim e observações |
| Boletins setoriais semanais S47 e S48 (`materiais/boletins-semanais/`) | Série "Boletim Setorial semanal", PDF incorporado |
| `boletins/semanal/dados/2026-11-26_BASICO.csv` | Gráfico de retornos (semana, mês, ano) da semana 48 |
| Sínteses e repertórios de bolso (pasta do projeto, `knowledge/claude/`, 5 arquivos .md) | Linha do tempo e atividades do setor (texto incorporado em `portfolio/conteudo/`) |

### Análise técnica
| Material | Onde está | Destino |
|---|---|---|
| Atividade MACD 12/26/9 em ALOS3 e TIMS3 (série diária e leituras de divergência) | Pasta do projeto: `macd/serie.csv`, `macd/leituras.csv` | Copiados para `materiais/analise-tecnica/dados/`; página com gráfico de preço + MACD, divergências e comparação de estratégias |
| Folha da mentoria MACD/MACDS (Prof. Sinézio): B&H, Teórica, MACD, MACDS com pay off | Artifact "Folha MACD: ALOS3 e TIMS3" | Transcrita em YAML (`portfolio/conteudo/analise-tecnica/`) e exibida como tabela comparativa |
| Resumos de estudo: Cap. 11 (médias móveis) e MACD | PR #4 (aberto) e pasta do projeto | Biblioteca, tipo "resumo de estudo" (aparecem no site quando o PR #4 entrar) |
| Resumo M05 Momentum (Pring caps. 13–15) | Pasta do projeto | **Não publicado**: o próprio arquivo diz "preparado para Gabriel Inácio Pereira" e reproduz figuras do livro. Fica listado como pendente de confirmação |
| Livro de Pring (PDF) e fotos da folha | Uploads | **Não publicados** (direitos autorais; as fotos só confirmam a folha) |

### Estudos e materiais de apoio
| Material | Destino |
|---|---|
| `Guia_Consolidado_Indicadores.pdf` (Sala de Ações / Prof. Sinézio) | Biblioteca, "material de estudo" |
| `Guia_de_Estudos_Indices_de_Mercado.docx` (exemplo Braskem) | Biblioteca (download; .docx não abre no navegador) |
| `Analise_de_balanco.pdf` | Biblioteca, "material de estudo" (autoria externa a confirmar) |
| `docs/indicadores.md`, `docs/boletim-executivo.md`, `docs/boletim-semanal.md`, `docs/rotina-do-lider.md` | Seção "Metodologia" (renderizados do Markdown) |
| `ferramentas/*.py` | Seção "Ferramentas" com descrição e link para o código |

### Projeto de Educação Financeira (CORECON-PB)
**Nenhum material no repositório nem na pasta do projeto.** A seção é criada com a estrutura pedida
(contexto, objetivos, problema, metodologia, questionário, dados, resultados, materiais, participação
individual) e mostra "aguardando material" em cada bloco. Lista do que falta está em `plano.md`.

### Fora de `main`
| Branch | Conteúdo | Tratamento |
|---|---|---|
| `claude/project-thread-hqn2p3` (PR #4, aberto) | 2 resumos de análise técnica | Entra no site automaticamente quando o PR for incorporado |
| `claude/determined-einstein-yuo31y` (sem PR) | Boletim setorial S49 do Básico e do **Consumo**, 2 apresentações de 5 min | Não incorporado. Precisa de PR; o Consumo deve ser marcado como coletivo/outro setor |
| `claude/gallant-cannon-1gerwy` | Já contido em `main` | Nada a fazer |

## 3. Indicadores verificáveis (para a página inicial)
Contados a partir dos arquivos, recalculados a cada build:
- 21 boletins executivos (20 do 3T26 + SBSP3 2T26), 20 empresas, 7 subsetores, 1 setor estudado.
- 2 boletins setoriais semanais publicados (S47, S48).
- 1 atividade de análise técnica (2 ativos, 4 estratégias comparadas).
- Apresentações: 1 arquivo no repositório (Klabin). Os repertórios de bolso (.pptx) não estão no repositório.

## 4. Riscos e cuidados
- **Selo de revisão**: 18 dos 21 boletins usam fontes secundárias. O site mostra o selo e os pontos em aberto da ficha.
- **Autoria**: o site lê o campo `analistas` de cada boletim e separa individual × coletivo. Atividades sem registro de autoria aparecem como "autoria a confirmar".
- **Material de terceiros** (livro, apostilas) não vai para o site público sem confirmação.
- **Repositório privado**: publicar o site torna públicos os PDFs incluídos nele, mesmo com o repositório fechado.
