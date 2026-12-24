# Relatórios anuais

Um relatório por empresa (PDF, 10 a 14 páginas): empresa e controle, linha do tempo do ano, ação, operação,
resultado, balanço, caixa e dívida, controvérsias, diagnóstico e ficha para completar com o 4T. Depois, um relatório
comparativo com as melhores e as piores.

- Texto: `2026/conteudo/<TICKER>.md` (Markdown com `{{ ... }}` para números da base CVM e gráficos).
- Gerar: `pip install markdown jinja2 pyyaml` e `python ferramentas/relatorio_anual.py BRKM5 2026`.
- Resultado: `2026/<TICKER>_Relatorio_Anual_2026.pdf`. O HTML intermediário fica em `2026/saida/` (não versionado).
- Números contábeis vêm de `v(...)` e `ind(...)`; indicadores ajustados vêm do release, com a fonte na nota.
- Régua de comparação: terço de cima da carteira = Forte; do meio = Regular; de baixo = Fraco. Igual para as 20.
- Comparativo: `python ferramentas/relatorio_anual.py COMPARATIVO 2026`, depois dos individuais → `2026/Melhores_e_Piores_2026.pdf`. As notas numéricas saem da base; a de governança é lida de cada texto.
- Blocos comuns (tabelas, gráficos, régua): `ferramentas/templates/relatorio_blocos.md`.
- Estado: modelo (BRKM5) e régua aprovados pela líder em 24/12/2026; os outros 18 relatórios e o comparativo estão em revisão.
- Fechamento de 2026: processar a base com o 4T26, completar a ficha da seção 10, trocar os períodos `3T26`/`9M26` e reler governança.
