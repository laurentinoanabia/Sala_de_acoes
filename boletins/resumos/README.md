# Resumos dos Boletins Executivos — Setor Básico

Um arquivo por período (`3T26.md`, `4T26.md`, `2026.md`…) com a síntese dos boletins executivos das 20
empresas: a leitura do setor no período, escrita à mão, e uma tabela por subsetor com cotação de
referência, variação desde a entrada na carteira, P/L, P/VP, DY, status e destaque de cada empresa.

A tabela é gerada a partir dos YAMLs dos boletins, de `carteira/basico.csv` e de `carteira/painel.md`:

```bash
python ferramentas/resumo_boletins.py 3T26
```

O texto acima da linha `<!-- tabela gerada -->` é preservado; rode de novo sempre que um boletim mudar.

| Período | Resumo | Boletins |
|---|---|---|
| 3T26 | [`3T26.md`](3T26.md) | [`boletins/3T26/`](../3T26/) |
