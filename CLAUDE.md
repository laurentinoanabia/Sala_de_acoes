# Instruções para o Claude neste repositório

Repositório da líder do **Setor Básico** da Sala de Ações (UFPB): análise fundamentalista de 20
empresas da B3. Tudo em **português do Brasil**.

## Prioridade: Boletim Executivo
O produto principal é o Boletim Executivo (Boletim de Orientação Acadêmico), 1 página A4 por empresa.
- Padrão completo: `docs/boletim-executivo.md`. Exemplo: `boletins/executivo/dados/SBSP3_2T26.yaml`.
- Para criar: `python ferramentas/boletim_executivo.py novo <TICKER> <PERÍODO>`, preencher o YAML,
  `revisar`, `gerar --pdf`. Confira a imagem do PDF (pdftoppm) antes de entregar; se o script avisar
  que uma coluna estourou, corte texto ou rebalanceie `texto.esquerda`/`texto.direita`.
- O PDF final vai para `boletins/<PERÍODO>/<TICKER>_<PERÍODO>.pdf`. Sem release de RI (só imprensa/corretoras),
  use `revisao: true` no YAML e liste os pontos em aberto em "Fontes do boletim <PERÍODO>" na ficha.
- Nunca invente números. Cada número vem de ITR/DFP, release, teleconferência, relatório de análise
  (nomeado) ou do Monitor, e a fonte vai na nota da tabela. Estimativas próprias são marcadas como tal.
- Mostre ajustado **e** reportado; registre divergências entre fontes.
- A Indicação termina com "Exercício acadêmico, sem recomendação de investimento." Nada de "compre/venda".

## Formatação
Vírgula decimal, ponto de milhar, "−" tipográfico, "p.p.", "2,5x", datas dd/mm/aaaa,
"R$ 3,50 bilhões" no texto e "R$ 3,5 bi" em parênteses/tabelas. Use `ferramentas/formatos.py`.

## Dados
- Monitor 2026 (Google Sheets `1TB09tK1Tl1yKL0y2kKQcPU8KvQONqRYliGytX1-mpXQ`, aba BASICO): preços,
  retornos (semana/mês/ano desde 31/12/2025), volume em **quantidade de ações**, notícias.
  Colunas: D ticker, E entrada, F mês ant., G semana ant., H atual, I–K retornos, L–N volume.
- Carteira e subsetores: `carteira/basico.csv` (fonte única; P&G = 5 produtoras; UGPA3/VBBR3 = Distribuição;
  CSAN3 = Holding; BRKM5 = Química).
- Índices: `ferramentas/indicadores.py`, que segue o Guia Consolidado (LL/PL negativos marcados com ‡).

## Portfólio digital (site)
Gerado por `ferramentas/site.py` a partir do repositório (manual: `docs/portfolio/manutencao.md`).
A área Análise Fundamentalista é montada por `ferramentas/pesquisa.py` + `portfolio/conteudo/pesquisa.yaml`.
Atividade nova = YAML em `portfolio/conteudo/atividades/`; não edite HTML. Rode
`python ferramentas/site.py --checar` antes do PR. Material de terceiros: `publicar: false` em
`portfolio/conteudo/documentos.yaml`.

## Ao terminar uma tarefa
Atualize a ficha da empresa (`empresas/<TICKER>/README.md`) e `carteira/painel.md`. Se a entrega for
uma atividade nova (apresentação, estudo), cadastre-a no portfólio.
