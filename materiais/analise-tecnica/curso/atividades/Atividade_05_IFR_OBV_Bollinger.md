# Atividade 5 (Trade005): IFR, OBV e Bandas de Bollinger

**Ativo:** ALOS3 · **1 ação por operação**
**Teoria:** [IFR](../temas/Tema_IFR.md) · [Volume e OBV](../temas/Tema_Volume_e_OBV.md) · [Bollinger](../temas/Tema_Bollinger.md)


## Regras [ficha e folha de apoio]
- **IFR:** zonas 80–100 sobrecomprado ("caro") e 0–20 sobrevendido ("barato"). [CONFERIR] Regra exata de entrada e saída.
- **OBV:** compra quando o preço faz fundo mais baixo e o OBV fundo mais alto (divergência altista); venda na divergência baixista.
- **Bollinger (MMS 20 ± 2 DP):** compra quando o preço fecha abaixo da banda inferior e no dia seguinte volta para dentro; venda ao tocar a banda superior.

## Ficha como foi preenchida [ficha]
**IFR**
| Compra | Preço | Venda | Preço | Lucro R$ | % |
|---|---|---|---|---|---|
| 21/11 | 26,96 | 04/12 | 29,70 | 2,74 | 10,16% |
| 13/12 | 30,67 | 26/12 | 32,88 | 2,21 | 7,21% |
| 29/04 | 30,12 | 06/05 | 31,21 | 1,09 | 3,62% |
| 05/06 | 26,95 | 25/06 | 27,69 | 0,74 | 2,75% |
| 07/07 | 27,17 | 10/07 | 28,70 | 1,53 | 5,63% |
| **Pay off** | | | | **8,31** | **5,86%** |

**OBV**
| Compra | Preço | Venda | Preço | Lucro R$ | % |
|---|---|---|---|---|---|
| 12/11 | 29,43 | 29/11 | 30,78 | 1,35 | 4,59% |
| 13/12 | 30,67 | 26/12 | 32,88 | 1,21 | 3,82% |
| 13/03 | 28,92 | 10/04 | 32,91 | 3,99 | 13,80% |
| 24/07 | 26,19 | 31/07 | 27,09 | 0,90 | 3,44% |
| 08/10 | 35,13 | 15/10 | 34,04 | −1,09 | −3,10% |
| **Pay off** | | | | **6,36** | **4,20%** |

**Bollinger**
| Compra | Preço | Venda | Preço | Lucro R$ | % |
|---|---|---|---|---|---|
| 14/10/2025 | 23,79 | 14/11/2025 | 28,81 | 5,02 | 21,10% |
| 22/12/2025 | 27,38 | 28/01/2026 | 31,07 | 3,69 | 13,48% |
| 13/03/2026 | 28,92 | 08/04/2026 | 31,73 | 2,81 | 9,72% |
| 08/06/2026 | 26,86 | 03/07/2026 | 28,20 | 1,34 | 4,99% |
| 18/08/2026 | 25,37 | 03/09/2026 | 29,02 | 3,65 | 14,39% |
| **Pay off** | | | | **16,51** | **12,48%** |

## Correções
| Item | Na ficha | Correto | Conta |
|---|---|---|---|
| Teórica % | 49,52% | **46,62%** | 11,53 ÷ 24,73 |
| IFR op. 2, datas | 13/12 → 26/12 | **13/02/2026 → 26/02/2026** [CONFERIR] | 13/12/2025 foi sábado. 30,67 e 32,88 são os fechamentos de 13/02 e 26/02/2026. O lucro não muda. |
| OBV op. 1, datas | 12/11 → 29/11 | **12/01/2026 → 29/01/2026** [CONFERIR] | 29/11/2025 foi sábado. 29,43 e 30,78 são os fechamentos de 12/01 e 29/01/2026. O lucro não muda. |
| OBV op. 2, datas | 13/12 → 26/12 | **13/02/2026 → 26/02/2026** [CONFERIR] | Mesma operação da IFR op. 2. |
| OBV op. 2, lucro | 1,21 (3,82%) | **2,21 (7,21%)** | 32,88 − 30,67 = 2,21; 2,21 ÷ 30,67 = 0,0721 |
| OBV pay off | 6,36 (4,20%) | **7,36 (4,90%)** | 7,36 ÷ (29,43 + 30,67 + 28,92 + 26,19 + 35,13) = 7,36 ÷ 150,34 |
| OBV op. 5, preço de venda | 34,04 | [CONFERIR] | Em 15/10/2026 a ação fechou a 34,64. Se for 34,64: lucro −0,49 (−1,39%) e pay off 7,96 ÷ 150,34 = 5,29%. |
| Bollinger op. 2, preço de venda | 31,07 | [CONFERIR] | Em 28/01/2026 a ação fechou a 31,17. Se for 31,17: lucro 3,79 (13,84%) e pay off 16,61 ÷ 132,32 = 12,55%. |
| Bollinger op. 1, compra em 14/10/2025 | | [CONFERIR] | Fica antes de 30/10/2025; só vale se a janela for a de 01/10/2025. |

Os demais preços batem com os fechamentos; os pay offs do IFR (8,31 ÷ 141,87 = 5,86%) e de Bollinger (16,51 ÷ 132,32 = 12,48%) estão certos com os números da ficha.

> Como os meses saíram trocados (11 e 12 no lugar de 01 e 02), as operações do IFR e do OBV ficam em ordem de data: jan, fev, mar/abr, jul e out de 2026.

## Resultado (corrigido, sem os pontos [CONFERIR])
Bollinger **+12,48%** · IFR **+5,86%** · OBV **+4,90%** · Buy and Hold −4,97%.

## Perguntas de treino
1. Média das altas 0,60 e média das baixas 0,20 em 14 períodos. Quanto vale o IFR e em que zona ele está?
2. OBV em 1.000. Dia 1: fecha em alta com volume 300. Dia 2: fecha em queda com volume 200. Dia 3: fecha igual com volume 500. Qual o OBV em cada dia?
3. MMS(20) = 30,00 e desvio-padrão = 1,50. Onde ficam as bandas de Bollinger?
4. Na divergência baixista, o que fazem o preço e o OBV?

Respostas no [gabarito](Indice_pontos_a_conferir_e_gabarito.md#gabarito).
