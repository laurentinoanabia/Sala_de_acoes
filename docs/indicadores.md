# Indicadores — consulta rápida

Síntese do *Guia Consolidado de Indicadores* (`materiais/estudos/Guia_Consolidado_Indicadores.pdf`),
do *Guia de Estudos — Índices de Mercado* e da apostila *Análise de Balanço*. Todos são calculados por
`ferramentas/indicadores.py` (validado com o exemplo da Braskem do guia).

## As 4 etapas (Matarazzo)
1. Escolher os indicadores → 2. Comparar com padrões (anos anteriores, concorrentes, setor) →
3. Diagnosticar (ler o conjunto, nunca um índice isolado) → 4. Decidir.

Índice sem padrão de comparação não é "bom" nem "ruim". Por isso cada ficha de empresa tem o
subsetor: compare com os pares (ex.: Klabin x Suzano; Sabesp x Copasa; Gerdau x Usiminas x CSN).

## Índices de balanço

| Grupo | Índice | Fórmula | Leitura |
|---|---|---|---|
| Liquidez | Liquidez Geral | (AC + Realizável LP) / (PC + Exigível LP) | maior, melhor |
| | Liquidez Corrente | AC / PC | maior, melhor |
| | Liquidez Seca | (AC − Estoques) / PC | maior, melhor |
| | Liquidez Imediata | Disponibilidades / PC | maior, melhor |
| Estrutura | Grau de Endividamento | (PC + Exigível LP) / Ativo Total × 100 | menor, melhor |
| | Composição do Endividamento | PC / (PC + Exigível LP) × 100 | menor, melhor |
| | Imobilização do PL | Ativo Permanente / PL × 100 | menor, melhor |
| Rentabilidade | Rentabilidade do Ativo (ROA) | LL / Ativo Total × 100 | maior, melhor |
| | Margem Líquida | LL / Vendas Líquidas × 100 | maior, melhor |
| | Giro do Ativo | Vendas Líquidas / Ativo Total | maior, melhor |
| | Rentabilidade do PL (ROE) | LL / PL × 100 | maior, melhor |

Complementares (apostila): **CGL = AC − PC**; **EBIT** = resultado operacional; **EBITDA** = EBIT +
depreciação e amortização (geração de caixa operacional); margens bruta, operacional e líquida.

## Índices de mercado (bolsa)

| Índice | Fórmula | Leitura |
|---|---|---|
| VPA | PL / Nº de ações | maior, melhor |
| LPA | LL / Nº de ações | maior, melhor |
| P/L | Preço / LPA | menor, melhor |
| RDA | LPA / Preço × 100 | maior, melhor |
| DPA | (Dividendos + JCP) / Nº de ações | maior, melhor |
| Dividend Yield | DPA / Preço × 100 | maior, melhor |
| P/VPA | Preço / VPA | menor, melhor (comprador) |
| PSR | Preço / (Vendas Líquidas / Nº de ações) | ver nota |
| Pay Out | (Dividendos + JCP) / LL × 100 | maior, melhor |

**Cuidados**
- Mesma unidade: demonstrações em R$ mil → ações em mil.
- ON + PN: somar as quantidades. Units (ex.: KLBN11) — usar o total de ações, não de units.
- **LL ou PL negativos**: calcule, mas não leia pela regra "maior/menor, melhor". O script marca com ‡.
  O PSR (receita sempre positiva) é o índice que sobrevive — caso Braskem.
- Pay Out acima de 100% = dividendos acima do lucro (Klabin 2025: 132%). Investigue de onde veio o caixa.
- PSR: o guia lista "quanto maior, melhor"; para quem compra, um PSR menor significa pagar menos por
  real vendido. Deixe explícito qual leitura usou.

## Indicadores que os boletins executivos usam além do guia
| Indicador | Fórmula | Para quê |
|---|---|---|
| Dívida líquida | Dívida bruta − caixa e aplicações | tamanho da dívida |
| Alavancagem | Dívida líquida / EBITDA (12 meses) | capacidade de pagar; covenants |
| Margem EBITDA | EBITDA / Receita líquida | eficiência operacional |
| Cobertura de juros | EBITDA / Despesa financeira | folga para pagar juros |
| Capex / meta | Capex realizado / capex prometido | execução do plano |
| Lucro ajustado | Lucro reportado ± não recorrentes | comparar períodos |
