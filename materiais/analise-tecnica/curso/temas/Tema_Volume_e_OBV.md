# Volume e OBV

> **Legenda das fontes:** [caderno] · [slide] · [ficha] · [impresso] · [acréscimo] · [CONFERIR] (ver [índice](../atividades/Indice_pontos_a_conferir_e_gabarito.md)).

## Volume na Teoria de Dow
Ver [Teoria de Dow → Volume](Tema_Teoria_de_Dow.md#volume-slides-0708-caderno-p5).

## OBV, de Joseph Granville [caderno p10, slide 11]
Ideia: o **volume precede o preço**. O OBV acumula o volume dos dias de alta e desconta o dos dias de queda, para mostrar acumulação ou distribuição.

**Fórmula**
- Se fech(t) > fech(t−1): OBV(t) = OBV(t−1) + volume(t)
- Se fech(t) < fech(t−1): OBV(t) = OBV(t−1) − volume(t)
- Se fech(t) = fech(t−1): OBV(t) = OBV(t−1)

O valor absoluto do OBV não importa; o que importa é a **direção** e as **divergências**. [acréscimo]

## Exemplo do slide [slide 13]
O slide usa o volume financeiro (lotes × preço):

| Data | Lotes | Fech. | Volume financeiro | OBV |
|---|---|---|---|---|
| 23/03 | 10.000 | 10,00 | 100.000 | 100.000 |
| 24/03 | 20.000 | 11,00 | 220.000 | 320.000 (subiu: soma) |
| 25/03 | 20.000 | 10,50 | 210.000 | 110.000 (caiu: subtrai) |
| 26/03 | 2.000 | 10,00 | 20.000 | 90.000 (caiu: subtrai) |

No caderno a tabela ficou incompleta; use a do slide. [caderno p11]

## Leitura preço × volume [caderno p10]
- Preço ↑ e volume ↑: confirma a alta.
- Preço ↓ e volume ↑: confirma a queda.
- Preço ↑ e volume ↓: a alta perde força.
- [CONFERIR] O caderno anota "P↓ V↓ = ótima tendência". Pela regra do slide 07, volume caindo indica fim provável do movimento, então essa anotação parece trocada.

## Divergências [slides 14–15]
| Tipo | Preço | OBV | Sinal |
|---|---|---|---|
| Altista | fundos **mais baixos** | fundos **mais altos** | compra (a queda perde força) |
| Baixista | topos **mais altos** | topos **mais baixos** | venda (a alta está comprometida) |

- **Correção do caderno:** na divergência baixista o OBV faz topos **mais baixos** (o caderno escreveu "mais altos"). O slide 15 confirma.
- [CONFERIR] A folha de apoio da atividade 5 diz "venda se o preço faz **fundo** mais alto e o OBV fundo mais baixo". O slide fala em **topos**. Para o quiz, use a versão do slide.

Relacionado: [Atividade 5](../atividades/Atividade_05_IFR_OBV_Bollinger.md) · resumo do livro em [resumos/cap07-volume.md](../resumos/Cap07_Volume.md)
