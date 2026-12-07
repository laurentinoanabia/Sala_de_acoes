# Boletim Executivo — padrão da Sala de Ações

O Boletim Executivo (no cabeçalho: *Boletim de Orientação Acadêmico*) é **uma página A4** por empresa,
com a leitura fundamentalista do período. Há duas versões:

| Versão | Quando | Cobre | Exemplo |
|---|---|---|---|
| **Trimestral** | após cada ITR/release (1T, 2T, 3T) | o trimestre, comparado ao mesmo trimestre do ano anterior e ao trimestre anterior | `materiais/modelos/Boletim_Trimestral_SBSP3_2T26_modelo.pdf` |
| **Anual** | após o 4T/DFP, ou o acumulado do ano até o último trimestre | o ano (ou 1S/9M), tese, ciclo de investimentos, dívida, proventos | `materiais/modelos/Boletim_Anual_SBSP3_2026_modelo.pdf` |

O exemplo trimestral já está reproduzido em `boletins/executivo/dados/SBSP3_2T26.yaml`.

## Fluxo de trabalho

```bash
python ferramentas/boletim_executivo.py novo KLBN11 3T26        # 1. cria o YAML com o roteiro
#   2. preencha boletins/executivo/dados/KLBN11_3T26.yaml (os TODO)
python ferramentas/boletim_executivo.py revisar boletins/executivo/dados/KLBN11_3T26.yaml   # 3. checklist
python ferramentas/boletim_executivo.py gerar   boletins/executivo/dados/KLBN11_3T26.yaml --pdf   # 4. HTML + PDF
```

O PDF final sai em `boletins/<PERÍODO>/<TICKER>_<PERÍODO>.pdf` (ex.: `boletins/3T26/VALE3_3T26.pdf`);
o HTML intermediário fica em `boletins/executivo/saida/`.

**Boletim em revisão.** Quando o release de RI não estiver acessível e os números vierem de imprensa ou
relatórios de corretoras, ponha `revisao: true` no YAML: o PDF ganha o selo *EM REVISÃO* e o `revisar`
cobra a seção `## Fontes do boletim <PERÍODO>` na ficha da empresa, com as fontes e os pontos em aberto.
Tire o selo depois de conferir os números no release/ITR. P/L, P/VP e DY são sempre estimativas próprias.

**Preço do pregão seguinte.** O Monitor só guarda preços semanais/mensais, e a coluna "mês anterior"
foi preenchida com o fechamento do primeiro pregão do mês (ex.: 03/11/2026, não 30/10). Para o pregão
seguinte ao resultado, use a cotação diária (B3, Yahoo Finance/Investing) e cite a fonte na nota.

O `gerar` avisa se alguma coluna passou do fim da página. Nesse caso, corte texto ou mova um
parágrafo de uma coluna para a outra (`texto.esquerda` / `texto.direita`).

## Estrutura da página

**Cabeçalho**
- `EMPRESA (TICKER)` à esquerda; setor à direita (ex.: *Utilidade Pública / Água e Saneamento*).
- *Cotação de referência*: fechamento do **pregão seguinte à divulgação** (é o preço que já reflete o resultado).
- Data de publicação por extenso (ex.: *26 de outubro de 2026*).

**Coluna esquerda**
1. **Visão Geral** — título: *Visão Geral — o 3º trimestre de 2026* (trimestral) ou *Visão Geral — 2026 até o 3º trimestre* (anual).
2. Parágrafo de contexto + receita: data de divulgação, situação da empresa (controle, concessão, ciclo), receita e o que a explicou (preço x volume x mix).
3. Custos, EBITDA e margem: o que subiu, quanto, por quê; separar efeitos não recorrentes.
4. Abaixo do EBITDA: depreciação, resultado financeiro, lucro **ajustado e reportado** (e o que o ajuste exclui), LPA, **reação da ação** no dia.
5. Tabela **Dados Financeiros (R$ bilhões)**: trimestres lado a lado (anual: + coluna 1S/9M com *); nota de fontes e **divergências entre fontes**.

**Coluna direita**
6. Capex, dívida líquida, alavancagem (DL/EBITDA), caixa, cobertura de juros.
7. Tema operacional/regulatório próprio do setor (ex.: Fator-U no saneamento; produção no petróleo; custo caixa/t em celulose).
8. **Orientação.** (em negrito): existe guidance formal? Se não, dizer desde quando. Alvos da gestão (e se são *alvo* ou *compromisso*), estimativas de analistas **identificadas como tal**, eventos após o período, próximos marcos com data.
9. Gráfico (opcional, recomendado): uma série que conte a história do período (dívida x alavancagem, capex x meta, margem). Nota com a fonte de **cada ponto**.
10. Tabela **Dados da Ação**: Preço, P/L, P/VP, Dividend Yield, LPA — *ano anterior* x *Atual*. Nota: data do preço, base do cálculo (lucro 12 meses, PL, nº de ações), fonte do DY, ajustes por desdobramento/grupamento.
11. **Indicação**: 3 a 5 frases — o que o período mostrou, se a tese mudou, o que acompanhar. Termina **sempre** com *Exercício acadêmico, sem recomendação de investimento.*

**Rodapé**: Analistas Acadêmicos e Coordenador.

### Diferenças da versão anual
- Abre com a tese de longo prazo e os fatos estruturais do ano (controle acionário, AGEs, desdobramentos).
- Mostra o ano em "fases" (ex.: 1T forte, 2T fraco) e soma os trimestres (marcar *aproximado* quando somar itens ajustados).
- Traz o histórico do ciclo (capex 2024–2026, dívida, captações, prazo médio) e a política de proventos.
- Gráfico típico: histórico x meta (capex) ou evolução da alavancagem.

## Regras de redação

- **Todo número tem comparação**: a/a (mesmo período do ano anterior) e, quando útil, contra o trimestre anterior. Ex.: *R$ 6,01 bilhões (+6,7%)*.
- No texto: *R$ 3,50 bilhões*, *R$ 848 milhões*; em parênteses e tabelas: *R$ 3,6 bi*.
- Vírgula decimal, ponto de milhar, sinal de menos tipográfico (−), *p.p.* para diferença de percentuais, *x* para múltiplos (2,5x), datas dd/mm/aaaa.
- **Ajustado x reportado**: sempre mostrar os dois e dizer o que o ajuste exclui.
- **Fonte para tudo** que não está no ITR/DFP: teleconferência, relatório de análise (nomear a casa), imprensa. Quando fontes divergirem, registrar na nota (ex.: *alavancagem do 2T26: 2,5x Monte Bravo; 2,1x Genial; o ITR não informa*).
- Estimativa própria é marcada como tal (*estimativa própria de ~2,5x*).
- Sem linguagem de recomendação (*compre, venda, recomendamos*). Use *segue como ativo para acompanhamento*, *atenção a…*, *a tese não se alterou*.
- Frases curtas, sem adjetivo sem número. "O ponto fraco foram os custos" + o número que prova.

## Checklist antes de enviar ao coordenador
- [ ] Cabe em 1 página (o `gerar` avisa).
- [ ] `revisar` sem erros.
- [ ] Cotação de referência = pregão seguinte à divulgação.
- [ ] Números do texto batem com as tabelas.
- [ ] P/L, P/VP, LPA recalculados com `ferramentas/indicadores.py` (ou conferidos), com a base explicada na nota.
- [ ] Ajustes por desdobramento/grupamento aplicados à coluna do ano anterior.
- [ ] Divergências entre fontes registradas.
- [ ] Indicação termina com o aviso acadêmico.
- [ ] Nomes dos analistas e do coordenador corretos.
- [ ] Atualizar a ficha da empresa (`empresas/<TICKER>/README.md`) e o `carteira/painel.md`.

## Fontes, em ordem de preferência
1. ITR/DFP e Fatos Relevantes — CVM (RAD) ou site de RI.
2. Release de resultados e apresentação/teleconferência da empresa.
3. Relatórios de análise (identificar a casa: Genial, Monte Bravo, Safra…).
4. Dados de mercado: Monitor 2026, B3, Status Invest, Investidor10.
5. Imprensa (para contexto e reação do mercado).
