# Bandas de Bollinger, de John Bollinger

> **Legenda das fontes:** [caderno] · [slide] · [ficha] · [impresso] · [acréscimo] · [CONFERIR] (ver [índice](../atividades/Indice_pontos_a_conferir_e_gabarito.md)).

## Composição [slide 16, caderno p11]
- Banda central: **MMS(20)**.
- Banda superior: MMS(20) **+ 2 desvios-padrão**.
- Banda inferior: MMS(20) **− 2 desvios-padrão**.
- Desvio-padrão dos 20 fechamentos: σ = √[ Σ (Fech − MMS)² ÷ n ]. [acréscimo]

Base estatística: na distribuição normal, cerca de **95%** dos preços ficam dentro de ±2 desvios, e 5% fora. [slide 16]

Exemplo [acréscimo]: MMS(20) = 30,00 e σ = 1,50 → bandas em **27,00** e **33,00**.

## O que as bandas mostram [slide 16]
- **Direção:** a média.
- **Volatilidade:** o desvio-padrão. Bandas estreitando = volatilidade baixa (costuma anteceder movimento forte); alargando = volatilidade alta.
- Topos e fundos: perto da banda superior o ativo está "caro"; perto da inferior, "barato".
- Cruzamentos do preço com a média e com as bandas dão sinais de compra e venda.
- Funcionam melhor em ativos com liquidez.

## Parâmetros [slide 17]
| Uso | Períodos | Desvios |
|---|---|---|
| Recomendado | 50 / 20 / 10 | 2,5 / 2,0 / 1,5 |
| John Bollinger | 50 / 20 / 10 | 2,1 / 2,0 / 1,9 |
| Curto prazo | 8 | 1,8 |

## Regra usada na ficha 5 [ficha 5]
Compra quando o preço **fecha abaixo da banda inferior** e, no dia seguinte, **volta para dentro**; venda quando **toca a banda superior**.

Relacionado: [Atividade 5](../atividades/Atividade_05_IFR_OBV_Bollinger.md)
