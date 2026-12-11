# Plano do portfólio digital — Sala de Ações

## Arquitetura: site estático gerado a partir do próprio repositório

**Escolha:** um gerador em Python (`ferramentas/site.py`), com PyYAML e Jinja2 — as mesmas bibliotecas
que o repositório já usa —, que lê os YAML, CSV, Markdown e PDFs existentes e escreve HTML estático em
`_site/`. Hospedagem no GitHub Pages, com build pelo GitHub Actions a cada push em `main`.

| Critério | Por que esta escolha |
|---|---|
| Manutenção | Uma linguagem só (Python), sem Node, sem framework. Quem já roda `boletim_executivo.py` roda `site.py` |
| Integração com GitHub | O conteúdo **é** o repositório. Um boletim novo em `boletins/executivo/dados/` aparece no site sem tocar no código |
| Custo | Zero: GitHub Pages + Actions |
| Desempenho | HTML e SVG estáticos, sem fontes ou bibliotecas externas; busca em JSON local |
| Segurança | Sem servidor, banco de dados ou login. Nada para invadir; só o que está no build vira público |
| Escala | Um setor, um projeto ou um documento novo é um arquivo YAML novo |
| Atualização | Editar pelo próprio site do GitHub (lápis → commit) já dispara a publicação |

Alternativas descartadas: WordPress/Wix (pago, fora do GitHub, conteúdo duplicado); React/Next.js
(cadeia de build pesada para um portfólio de documentos); Jekyll puro (não lê os YAML dos boletins sem
plugins que o Pages não permite).

## Arquitetura de informação

```
Início
├── Fundamentalista ─ índice das 20 empresas (filtro por subsetor, status)
│   └── <TICKER> ─ boletim em HTML, gráfico, dados, múltiplos, fontes, PDF incorporado, histórico de períodos
├── Setorial ─ índice de setores (hoje: Básico)
│   └── Setor Básico ─ composição, subsetores, retornos (S48), resultados do 3T26, boletins semanais, empresas
├── Análise Técnica ─ índice por ativo / período / indicador
│   └── MACD em ALOS3 e TIMS3 ─ gráfico preço + MACD, divergências, folha B&H × Teórica × MACD × MACDS
├── Educação Financeira ─ estrutura completa, aguardando material
├── Atividades ─ linha do tempo e cartões de todas as atividades (filtro por área, tipo, ano)
├── Biblioteca ─ todos os documentos (filtro por área, tipo, ano, projeto, formato) + busca
└── Metodologia ─ padrões de redação, guia de indicadores, rotina, ferramentas
```

Busca global no cabeçalho (tecla `/`), com índice gerado no build.

## Estrutura de dados (o "cadastro")

```
portfolio/
  site.yaml                 perfil, Sala de Ações, áreas, linha do tempo
  conteudo/
    atividades/*.yaml       uma atividade/projeto por arquivo (modelo: _modelo.yaml)
    documentos.yaml         metadados extras de documentos (autoria, descrição, publicar: false)
    setores/basico.yaml     texto e organização do estudo setorial
    analise-tecnica/*.yaml  análises técnicas (série em CSV + leituras + resultados)
    educacao-financeira.yaml
  modelos/                  templates Jinja2 das páginas
  estatico/                 CSS, JS (busca e filtros), ícones SVG
```

Gerado automaticamente, sem cadastro manual: uma página por boletim executivo (dos YAML), a
composição do setor (do CSV), os documentos da biblioteca (varredura de `boletins/`, `materiais/`) e os
indicadores da página inicial (contagem dos arquivos).

## Identidade visual
- **Tom:** relatório anual / casa de análise. Fundo papel (#F7F5F0), tinta azul-marinho (#0F1F33),
  acento azul-petróleo (#1F5F6B) e um dourado discreto (#9A7B3C) só em detalhes. Verde e vermelho
  dessaturados apenas para variação positiva/negativa.
- **Tipografia:** títulos em serifada (Charter / Iowan / Georgia), texto e números em sans
  (Inter / sistema) com algarismos tabulares. Sem fontes externas.
- **Gráficos:** SVG próprio, linhas finas, rótulos diretos, fonte da série sempre na nota.
- **Componentes:** cartões com borda fina, selos de status (EM REVISÃO, individual/coletivo), tabelas
  financeiras com alinhamento à direita.
- **Movimento:** só transições de 150 ms em foco/hover; respeita "reduzir movimento".

## Regras de conteúdo
- Nada é inventado: campos sem fonte aparecem como "em elaboração" ou "aguardando material".
- Observação técnica × hipótese × conclusão marcadas visualmente nas análises técnicas.
- Individual × coletivo lido do campo `analistas`/`equipe`; a contribuição da Ana é descrita só quando registrada.
- Todo boletim mantém o aviso "Exercício acadêmico, sem recomendação de investimento".

## Educação Financeira — o que falta para preencher
1. Documento do projeto ou demanda do CORECON-PB (contexto, justificativa, objetivos).
2. Questionário aplicado (PDF ou link do formulário) e período de aplicação.
3. Base de respostas (CSV/XLSX, anonimizada) para gerar os gráficos.
4. Relatório, apresentação ou slides do TPAE II.
5. Endereço do site desenvolvido, se houver.
6. Divisão de tarefas da equipe (Ana, Gabriel Pinheiro, Arthur Almeida) e o que foi seu.
