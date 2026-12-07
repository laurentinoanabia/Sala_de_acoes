# Rotina do líder do Setor Básico

20 empresas, 8 subsetores. A carteira oficial está em `carteira/basico.csv`; o andamento de cada
empresa, em `carteira/painel.md`.

## Semana
| Quando | O quê | Onde |
|---|---|---|
| Segunda | Distribuir notícias/eventos da semana; conferir agenda de resultados e AGEs | `carteira/painel.md` |
| Durante a semana | Registrar notícias relevantes no Monitor e na ficha da empresa | `empresas/<TICKER>/README.md` |
| Sexta (após o fechamento) | Monitor atualizado → exportar BASICO → rascunho do boletim semanal | `docs/boletim-semanal.md` |
| Fim de semana | Fechar o boletim semanal | `materiais/boletins-semanais/` |

## Temporada de resultados (trimestral)
Os ITRs saem até 45 dias após o fim do trimestre (1T: até 15/05; 2T: até 14/08; 3T: até 14/11);
a DFP do ano, até 31/03. Muitas empresas divulgam antes.

1. **Antes**: montar a agenda de divulgações das 20 empresas no `painel.md`; dividir as empresas entre os analistas.
2. **No dia**: baixar release, ITR e apresentação; anotar a reação da ação no pregão seguinte (vira a *cotação de referência*).
3. **Até 2 semanas depois**: boletim executivo de cada empresa (`docs/boletim-executivo.md`).
4. **Revisão do líder** — checklist do boletim executivo + coerência entre empresas do mesmo subsetor (mesmas métricas, mesma base de comparação).
5. **Envio ao coordenador** e atualização do painel.

**Checagem semanal automática.** Toda segunda, uma tarefa agendada no Claude procura resultados trimestrais
novos das 20 empresas (release de RI primeiro; imprensa e corretoras se ele não estiver acessível) e
avisa no projeto. Próxima temporada: 4T26/DFP 2026, entre fevereiro e março de 2027. Quando sair um
resultado, o boletim nasce com `novo`, e o PDF vai para `boletins/4T26/` (ou `boletins/2026/`, no anual).

## Divisão sugerida por subsetor (para distribuir aos analistas)
| Bloco | Empresas | Métricas comuns |
|---|---|---|
| Mineração | VALE3, BRAP4, CMIN3 | minério (US$/t), embarques, C1, China |
| Siderurgia | GGBR4, GOAU4, USIM5, CSNA3 | volume de aço, spread, importações |
| Petróleo & Gás | PETR3, PETR4, PRIO3, BRAV3, RECV3 | Brent, produção, lifting cost |
| Distribuição e holding | UGPA3, VBBR3, CSAN3 | EBITDA/m³, volume; desconto de holding |
| Química | BRKM5 | spreads, reestruturação, PL negativo |
| Papel & Celulose | SUZB3, KLBN11 | celulose (US$/t), custo caixa/t, câmbio |
| Saneamento | SBSP3, CSMG3 | tarifa, revisão tarifária, capex, universalização |

PETR3/PETR4 e GGBR4/GOAU4 podem ter um único boletim fundamentalista com nota sobre a classe de ação.

## Para se aprofundar
- `docs/indicadores.md` — fórmulas e armadilhas (LL/PL negativos, pay out > 100%).
- `materiais/apresentacoes/KLBN11_apresentacao_2025_3T26.pptx` — exemplo de análise completa de uma empresa.
- `materiais/estudos/` — Guia Consolidado, Guia de Estudos (Braskem) e apostila de Análise de Balanço.
