# Como manter o portfólio digital

O site é gerado pelo `ferramentas/site.py` a partir dos arquivos do repositório e publicado no
GitHub Pages pelo workflow `.github/workflows/site.yml`. Você não edita HTML: edita YAML, Markdown,
CSV ou adiciona PDFs, e o site se refaz sozinho a cada push no `main`.

## O que se atualiza sozinho
| Você faz | O site mostra |
|---|---|
| Novo boletim em `boletins/executivo/dados/<TICKER>_<PERÍODO>.yaml` + PDF em `boletins/<PERÍODO>/` | Nova aba de período na página da empresa, PDF na biblioteca, contadores da página inicial, tabela de múltiplos |
| PDF, PPTX, DOCX, `.md` ou `.html` novo em `materiais/` | Entrada na biblioteca (tipo deduzido pela pasta) e página de visualização; páginas `.html` abrem numa janela isolada, sem alteração |
| Mudança em `carteira/basico.csv` | Composição do setor e subsetores |
| Texto em `empresas/<TICKER>/README.md` (Modelo de negócio, Tese, Riscos, Fontes do boletim) | Visão executiva, riscos e documentos da página da empresa |
| Relatório anual em `relatorios/anual/<ANO>/conteudo/<TICKER>.md` + PDF | Visão executiva, riscos e cenários da página da empresa; PDF em Boletins. Selo "em revisão" até o ticker entrar em `relatorios_aprovados` de `portfolio/conteudo/pesquisa.yaml` |
| Atualização da base CVM em `dados/base/` | Tabelas, gráficos, indicadores, comparativo, exemplos do glossário e números da página principal |
| Mudança em `docs/*.md` | Página correspondente em Metodologia |

## O que se cadastra (um arquivo por item)
| Para… | Crie/edite |
|---|---|
| Nova atividade ou projeto | `portfolio/conteudo/atividades/<id>.yaml` (copie `_modelo.yaml`). O nome do arquivo vira o endereço |
| Nova análise técnica | `portfolio/conteudo/analise-tecnica/<id>.yaml` + série em CSV (`ticker,data,fechamento,macd,sinal,histograma`) |
| Nova etapa da mentoria de análise técnica | Linha em `portfolio/conteudo/mentoria-analise-tecnica.yaml` (tabela "Todas as atividades da mentoria" no topo da página Análise técnica) |
| Novo setor | `portfolio/conteudo/setores/<id>.yaml` (modelo: `basico.yaml`) |
| Educação Financeira | `portfolio/conteudo/educacao-financeira.yaml` (pesquisa com o CORECON-PB: blocos, gráficos, achados) + arquivos em `materiais/educacao-financeira/`. Aulas e dinâmicas são atividades com `area: educacao-financeira` e aparecem no fim da página |
| Gráfico de barras numa atividade | Campo `graficos` no YAML: `titulo`, `itens: [[rótulo, valor], ...]`, `sufixo`, `casas`, `sinal: false` para contagens, `apos: <título da seção>` para posicionar |
| Título, autoria, data ou ocultar um documento | `portfolio/conteudo/documentos.yaml` (`publicar: false` deixa o arquivo só listado) |
| Perfil, linha do tempo, contatos | `portfolio/site.yaml` |

### Exemplo: cadastrar uma apresentação nova
1. Suba o arquivo em `materiais/apresentacoes/2027-03_Vale_4T26.pptx`.
2. Crie `portfolio/conteudo/atividades/apresentacao-vale-4t26.yaml`:
   ```yaml
   titulo: Vale — resultado do 4T26
   area: fundamentalista
   tipo: Apresentação
   data: 2027-03-10
   resumo: Apresentação de 10 minutos sobre o 4T26 da Vale.
   participacao: {modalidade: individual, papel: Elaboração e apresentação.}
   documentos: [materiais/apresentacoes/2027-03_Vale_4T26.pptx]
   ```
3. (Opcional) Acrescente um item em `linha_do_tempo` no `portfolio/site.yaml`.
4. Faça commit no `main` (ou abra um PR). Em 1–2 minutos o site está atualizado.

## Atualizar pelo próprio GitHub, sem instalar nada
1. No repositório, abra o arquivo (ou **Add file › Upload files** para PDFs).
2. Clique no lápis, edite e use **Commit changes**.
3. Acompanhe em **Actions › Portfólio (site)**. Verde = publicado. Vermelho = o log diz o link ou arquivo quebrado.

## Ver no computador antes de publicar
```bash
pip install -r requirements.txt
python ferramentas/site.py --servir     # http://localhost:8000
python ferramentas/site.py --checar     # verifica links e arquivos (o mesmo teste do GitHub)
```

## Publicação (GitHub Pages)
Configuração única, feita pela dona do repositório:
1. **Settings › General › Danger Zone › Change visibility › Public** (Pages gratuito exige repositório público).
2. **Settings › Pages › Build and deployment › Source: GitHub Actions**.
3. **Settings › Secrets and variables › Actions › Variables › New repository variable**: `PUBLICAR_SITE` = `true`.
4. **Actions › Portfólio (site) › Run workflow**. O endereço será `https://laurentinoanabia.github.io/Sala_de_acoes/`.

Se o repositório voltar a ser privado, mude `repositorio.publico` para `false` em `portfolio/site.yaml`
(os links "Ver no GitHub" passam a indicar acesso restrito).

## Regras de conteúdo (as mesmas dos boletins)
- Nada sem fonte. Campo vazio aparece como "em elaboração" ou "aguardando material".
- Trabalho em equipe: liste todos em `equipe` e descreva só a sua parte em `papel`.
- Análise técnica: separe `observacoes` (o que o gráfico mostra), `hipoteses` (leitura) e `conclusoes` (o que os números confirmaram).
- Material de terceiros (livros, apostilas) não é publicado: use `publicar: false`.

## Estrutura
```
portfolio/
  site.yaml               perfil, Sala de Ações, áreas, linha do tempo
  conteudo/               cadastros (atividades, análises técnicas, setores, educação financeira, documentos)
  modelos/                páginas (Jinja2)
  estatico/               site.css, site.js (busca, filtros, abas), marca.svg
ferramentas/site.py       gerador e verificador de links
.github/workflows/site.yml build em PRs; build + publicação no main
_site/                    saída gerada (não vai para o Git)
```

## Visual do site (dezembro de 2026)

- Cores e fontes ficam no começo de `portfolio/estatico/site.css`. Cada área tem uma cor própria (`--a-fundamentalista`, `--a-setorial`, `--a-analise-tecnica`, `--a-educacao-financeira`, `--a-atividades`, `--a-metodologia`), usada nos cartões, na biblioteca e na linha do tempo.
- Paleta vinho e rosé (`--vinho`, `--rose`, `--papel`). Nas páginas internas o cabeçalho ganha uma faixa na cor da área.
- Fontes: Instrument Serif (títulos e nome) e Hanken Grotesk (textos e interface), servidas do próprio site em `portfolio/estatico/fontes/` (licença SIL OFL, arquivos ao lado).
- O nome aparece uma vez, no topo, como texto. `marca.svg` é só o ícone da aba do navegador.
- A biblioteca agrupa os documentos por área e por projeto. Para mudar o grupo de um documento, preencha `projeto:` em `portfolio/conteudo/documentos.yaml`. Projetos com até 6 documentos abrem já expandidos.
- A faixa de cotações da capa usa o retorno desde 31/12/2025 (`var_entrada`) das 20 empresas, tirado dos boletins.

## Área "Análise Fundamentalista"

Tem moldura, navegação e cores próprias, separadas do resto do portfólio.

| Arquivo | Papel |
|---|---|
| `ferramentas/pesquisa.py` | junta relatório anual, boletins e base; calcula só o acumulado do ano e a dívida líquida/PL |
| `portfolio/conteudo/pesquisa.yaml` | categorias do glossário, regras de comparação, dimensões do comparativo, relatórios aprovados |
| `portfolio/modelos/pesquisa.html`, `_pesquisa.html` | moldura (cabeçalho, menu, rodapé) e componentes |
| `portfolio/modelos/{fundamentalista,empresa,boletins,comparativo,pesquisa_metodologia,base_*}.html` | páginas |
| `portfolio/estatico/pesquisa.css`, `pesquisa.js` | visual e interação (gráficos, comparativo, explorador, origem dos valores) |

- **Aprovar um relatório anual:** acrescente o ticker em `relatorios_aprovados`. O selo some.
- **Carteira prioritária:** `_carteira` em `ferramentas/fundamentos/config/empresas.yaml` (fonte única).
- **Indicador novo na base:** inclua o id em uma categoria e em uma regra de `comparacao` de `pesquisa.yaml`; a geração para com erro se faltar.
- **Oportunidades** aparece como "em elaboração" porque os relatórios não têm essa seção.
- Texto que não existe na fonte aparece como "em elaboração"; não preencha no modelo.
