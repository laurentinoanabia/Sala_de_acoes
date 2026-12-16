# Médias móveis e MACD

> **Legenda das fontes:** [caderno] · [slide] · [ficha] · [impresso] · [acréscimo] · [CONFERIR] (ver [índice](../atividades/Indice_pontos_a_conferir_e_gabarito.md)).

## Indicadores: rastreadores × osciladores [caderno p6, p9]
- **Rastreadores** (médias móveis, MACD): funcionam em **tendência nítida**.
- **Osciladores** (IFR): funcionam em **mercado lateral**; mostram nervosismo, acumulação e distribuição.
- Indicadores sintetizam o preço, alertam reversões, projetam e confirmam outros indicadores.

## Médias móveis [caderno p6–p7, impresso cap. 11]
**MMS (simples):** MMS(n) = soma dos últimos n fechamentos ÷ n. A cada dia entra o novo fechamento e sai o mais antigo.

**MME (exponencial):** MME(t) = MME(t−1) + K × [Fech(t) − MME(t−1)], com **K = 2 ÷ (n + 1)**.
- Exemplo do caderno: n = 10 → K = 2/11 = 0,18.
- [impresso] Pring usa K = 2/n; os softwares usam 2/(n+1).

**MMP (ponderada)** [impresso]: pesos 1, 2, …, n, com o maior peso no dado mais recente.

**Prazos** [caderno p6]
| Prazo | Média | Tendência que acompanha |
|---|---|---|
| Curto | 3–5 ou 10–15 dias | terciária |
| Médio | 21–50 dias | secundária |
| Longo | 21–40 semanas | primária |

A média curta fica mais perto do preço; a longa é mais suave e mais atrasada.

**Usos** [caderno p7]: suporte e resistência dinâmicos, pontos de retorno, rastrear a tendência, stop loss.

**Sinais**
- **Preço × média (M&P):** compra quando o preço fecha acima da média; venda quando fecha abaixo. [ficha 3]
- **Cruzamento de médias (M&M), MMS 9 × 21:** compra quando a MM9 cruza para cima da MM21; venda quando cruza para baixo. [ficha 3, observações]
- Ponto fraco: em mercado lateral geram muitos sinais falsos (whipsaws). [ficha 3, impresso cap. 11]

## MACD, de Gerald Appel [caderno p8, impresso módulo 5]
| Linha | Fórmula |
|---|---|
| MACD | MME(12) − MME(26) |
| Linha de sinal | **MME(9) do próprio MACD** |
| Histograma | MACD − linha de sinal |

- **Correção do caderno:** o caderno anotou "Sinal = MME(9) − MACD". O correto é que a linha de sinal é a **MME de 9 períodos do MACD**; a subtração é o histograma (MACD − sinal). O impresso do módulo 5 confirma.
- Parâmetros de Appel citados no impresso: 8/17/9 e 12/25/9; o padrão dos softwares é 12/26/9.

**Leitura**
- MACD > 0: a MME curta está acima da longa (tendência de alta). MACD < 0: tendência de baixa.
- **MACD cruzando a linha zero** para cima = a MME(12) cruzou a MME(26) para cima. [acréscimo]
- **MACD cruzando a linha de sinal** para cima = compra; para baixo = venda (estratégia **MACDS** da ficha 4). [impresso]
- Histograma encolhendo = o movimento perde força; costuma avisar antes do cruzamento. [impresso]
- Divergência entre preço e MACD = alerta de reversão. [impresso]

[CONFERIR] A ficha 4 tem duas estratégias, "MACD" e "MACDS". Pela forma das operações (a primeira dura 133 dias), parece que "MACD" usou o cruzamento da **linha zero** e "MACDS" o cruzamento da **linha de sinal**. Vale confirmar qual foi a regra.

Relacionado: [Atividade 3](../atividades/Atividade_03_Medias_Moveis.md) · [Atividade 4](../atividades/Atividade_04_MACD.md) · resumo do livro em [Cap. 11](../resumos/Cap11_Medias_Moveis.md)
