# Sala de Ações — UFPB · Setor Básico

Organização da análise fundamentalista das **20 empresas do Setor Básico** acompanhadas no
[Monitor 2026](https://docs.google.com/spreadsheets/d/1TB09tK1Tl1yKL0y2kKQcPU8KvQONqRYliGytX1-mpXQ/edit)
(aba BASICO). Projeto de extensão Sala de Ações — UFPB · Coordenação: Prof. Dr. Sinézio Fernandes Maia.

> Material didático. Não constitui recomendação de investimento.

## Por onde começar

| Quero… | Vá para |
|---|---|
| **Fazer um Boletim Executivo** (1 página por empresa, trimestral ou anual) | [`docs/boletim-executivo.md`](docs/boletim-executivo.md) |
| Fazer o Boletim Setorial semanal | [`docs/boletim-semanal.md`](docs/boletim-semanal.md) |
| Ler o resumo dos boletins de um trimestre | [`boletins/resumos/`](boletins/resumos/) |
| Ver o andamento das 20 empresas | [`carteira/painel.md`](carteira/painel.md) |
| Consultar fórmulas e armadilhas dos índices | [`docs/indicadores.md`](docs/indicadores.md) |
| Organizar a semana e a temporada de resultados | [`docs/rotina-do-lider.md`](docs/rotina-do-lider.md) |
| Ver a ficha de uma empresa | `empresas/<TICKER>/README.md` |
| **Atualizar o portfólio digital** (site) | [`docs/portfolio/manutencao.md`](docs/portfolio/manutencao.md) |

## Boletim Executivo em 4 comandos

```bash
pip install -r requirements.txt

python ferramentas/boletim_executivo.py novo KLBN11 3T26          # cria o roteiro em YAML
# ... preencha boletins/executivo/dados/KLBN11_3T26.yaml ...
python ferramentas/boletim_executivo.py revisar boletins/executivo/dados/KLBN11_3T26.yaml
python ferramentas/boletim_executivo.py gerar   boletins/executivo/dados/KLBN11_3T26.yaml --pdf
```

Sai uma página A4 no padrão do modelo (cabeçalho, Visão Geral, Dados Financeiros, gráfico, Dados da
Ação e Indicação). O `revisar` aponta campos faltando, ponto decimal, falta de fontes e de aviso
acadêmico; o `gerar` avisa se o texto passou do fim da página. Sem Playwright, abra o HTML no navegador
e imprima em PDF (A4, sem margens, com gráficos de fundo).

Exemplo completo: [`boletins/executivo/dados/SBSP3_2T26.yaml`](boletins/executivo/dados/SBSP3_2T26.yaml)
→ [`boletins/2T26/SBSP3_2T26.pdf`](boletins/2T26/SBSP3_2T26.pdf).

## Outras ferramentas

```bash
# Índices de balanço e de bolsa (Guia Consolidado), com alerta para LL/PL negativos
python ferramentas/indicadores.py empresas/BRKM5/indicadores.yaml
python ferramentas/indicadores.py empresas/KLBN11/indicadores.yaml empresas/SUZB3/indicadores.yaml   # comparativo (crie os YAMLs a partir de empresas/_modelo/)

# Rascunho do boletim semanal a partir do CSV da aba BASICO do Monitor
python ferramentas/boletim_semanal.py boletins/semanal/dados/2026-11-26_BASICO.csv --semana 48 --pregoes 3
```

## Portfólio digital

O site do portfólio é gerado a partir deste repositório: `python ferramentas/site.py --servir` mostra no
computador, e o GitHub Actions publica no GitHub Pages a cada push no `main`. Cadastros em `portfolio/`;
manual em [`docs/portfolio/manutencao.md`](docs/portfolio/manutencao.md); auditoria e plano em
[`docs/portfolio/`](docs/portfolio/).

## Estrutura

```
carteira/
  basico.csv            20 empresas: ticker, subsetor, preço de entrada (31/12/2025), site de RI
  painel.md             analista, próximo resultado e status do boletim de cada empresa
empresas/<TICKER>/
  README.md             ficha: tese, modelo de negócio, KPIs do subsetor, riscos, notícias, boletins
  indicadores.yaml      dados da DFP/ITR para ferramentas/indicadores.py (modelo em empresas/_modelo/)
boletins/
  executivo/dados/      um YAML por boletim (_modelo.yaml é o roteiro)  → saida/ HTML
  <PERÍODO>/            PDFs finais, um por empresa: 3T26/VALE3_3T26.pdf
  resumos/              síntese dos boletins de cada período (3T26.md), tabela via ferramentas/resumo_boletins.py
  semanal/dados/        CSVs exportados do Monitor                       → saida/ rascunhos .md
ferramentas/            scripts Python (boletim executivo, semanal, indicadores, site.py do portfólio)
portfolio/              cadastros, modelos e estilo do portfólio digital (site)
docs/                   padrões de redação, rotina do líder, guia de indicadores
materiais/
  modelos/              boletins executivos de referência (SBSP3 2T26 e anual 2026)
  estudos/              Guia Consolidado, Guia de Estudos (Braskem), Análise de Balanço
  apresentacoes/        apresentações completas (Klabin 2025/3T26)
  boletins-semanais/    boletins setoriais publicados (semanas 47 e 48)
  analise-tecnica/      dados das atividades de análise técnica (séries e leituras)
  setor-basico/notas/   sínteses e repertórios de bolso do Setor Básico (nov/2026)
```

## Carteira do Setor Básico

| Subsetor | Empresas |
|---|---|
| Mineração & Siderurgia | VALE3, BRAP4, CMIN3, CSNA3, GGBR4, GOAU4, USIM5 |
| Petróleo & Gás | PETR3, PETR4, PRIO3, BRAV3, RECV3 |
| Distribuição de Combustíveis | UGPA3, VBBR3 |
| Holding | CSAN3 |
| Química | BRKM5 |
| Papel & Celulose | SUZB3, KLBN11 |
| Saneamento | SBSP3, CSMG3 |

Os subsetores reproduzem as médias usadas no boletim semanal da semana 48 (P&G com 5 produtoras).
