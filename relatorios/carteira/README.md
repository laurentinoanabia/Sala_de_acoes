# Relatório da carteira

As cinco escolhas da carteira comparadas com as 20 ações do Setor Básico.

- Texto: `2026/conteudo.md`. Os números entre `{{ }}` vêm do cálculo; os operacionais, dos relatórios anuais.
- Gerar: `pip install pandas markdown jinja2 pyyaml` e `python ferramentas/carteira_escolhas.py 2026`.
- Saída: `materiais/setor-basico/Carteira_Cinco_Escolhas_2026.pdf` (vai para o site) e `2026/resultados.json`.
- Página no portfólio: `portfolio/conteudo/atividades/carteira-cinco-escolhas-2026.yaml` (números digitados; atualizar junto).
- Hipóteses próprias: custo de capital de 17% e crescimento permanente (`K` e `CRESC` no script).

## Indicadores na época da escolha

`python3 ferramentas/escolha_indicadores.py` gera `2026/Indicadores_na_escolha_1T26.xlsx`: P/L, P/VP, ROI, ROIC e
endividamento com o 1T26 (preço de 15/05/2026) e o 4T25 (01/04/2026), os 49 indicadores da base e o teste de quais
acompanharam o retorno seguinte. A pontuação é reconstrução própria: o ranking original não foi localizado.
