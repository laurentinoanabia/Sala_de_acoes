# Relatórios anuais

Um relatório por empresa (PDF, 10 a 14 páginas): empresa e controle, linha do tempo do ano, ação, operação,
resultado, balanço, caixa e dívida, controvérsias, diagnóstico e ficha para completar com o 4T. Depois, um relatório
comparativo com as melhores e as piores.

- Texto: `2026/conteudo/<TICKER>.md` (Markdown com `{{ ... }}` para números da base CVM e gráficos).
- Gerar: `pip install markdown jinja2 pyyaml` e `python ferramentas/relatorio_anual.py BRKM5 2026`.
- Resultado: `2026/<TICKER>_Relatorio_Anual_2026.pdf`. O HTML intermediário fica em `2026/saida/` (não versionado).
- Números contábeis vêm de `v(...)` e `ind(...)`; indicadores ajustados vêm do release, com a fonte na nota.
- Régua de comparação: terço de cima da carteira = Forte; do meio = Regular; de baixo = Fraco. Igual para as 20.
- Estado: BRKM5 é o modelo, aguardando aprovação da líder (24/12/2026).
