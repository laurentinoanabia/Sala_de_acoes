# Boletim Setorial — Básico (semanal)

Edição fundamentalista, publicada após o fechamento de sexta (ou do último pregão da semana).
Exemplos: `materiais/boletins-semanais/` (semanas 47 e 48 de 2026).

## Passo a passo

1. **Monitor**: confira se a aba BASICO foi atualizada (célula "Atualização Semanal") e se o
   cabeçalho do período está correto (na semana 48 ainda dizia "SEM 44 – 26.10.2026 a 01.10.2026").
2. **Exporte** a aba BASICO: *Arquivo > Fazer download > Valores separados por vírgula (.csv)*.
   Salve como `boletins/semanal/dados/AAAA-MM-DD_BASICO.csv` (data do fechamento).
3. **Rode o rascunho**:
   ```bash
   # exemplo real (semana 48, já salvo no repositório):
   python ferramentas/boletim_semanal.py boletins/semanal/dados/2026-11-26_BASICO.csv --semana 48 \
       --pregoes 3 --cdi-semana 0.0015 --cdi-mes 0.0082 --cdi-ano 0.1266
   ```
   CDI em fração (0.0015 = 0,15%); `--pregoes` só se houve feriado. Se a planilha estiver
   compartilhada por link, `--planilha` baixa a aba direto, sem exportar. O script:
   - recalcula os retornos pelos preços e aponta divergências do Monitor;
   - calcula média do setor, subsetores, altas/quedas, setor sem o pior papel;
   - ordena por retorno no ano e por variação de volume, com a leitura preço x volume;
   - escolhe os destaques de notícias (2 maiores altas, 2 maiores quedas, maior aumento de volume).
4. **Complete os TODO** no rascunho (`boletins/semanal/saida/`):
   - posição do Básico entre os 6 setores (média simples das abas ENERGIA, FINANCEIRO, TRANSPTEL, IMOBILIARIO, CONSUMO);
   - notícias dos destaques (últimos 7 dias, com fonte e data) — aproveite as registradas no Monitor;
   - trajetória da carteira (marcos dos boletins anteriores);
   - **Resumo Executivo**.
5. **CDI**: use o oficial do Banco Central; se for estimado, escreva "estimado" e a taxa usada.
6. Diagrame no modelo do boletim e salve o PDF em `materiais/boletins-semanais/AAAA-SNN_Boletim_Setorial_Basico.pdf`.

## Regras do Resumo Executivo (5–7 frases)
1. Setor na semana x Ibovespa (diferença em p.p.) x CDI.
2. Amplitude: quantas altas/quedas; quem destoou e o efeito na média.
3. Subsetores líder e lanterna.
4. Mês e ano x Ibovespa.
5. Posição entre os 6 setores e como mudou desde o último boletim.
6. **Atenção:** ressalvas de dados (feriado, base diferente, CDI estimado).

## Cuidados que já apareceram
- Semana com feriado: a coluna "Semana" do Monitor pode cobrir menos pregões. Registrar.
- Mês: se o último dia do mês anterior não foi pregão, o Monitor usa outra base — o retorno do Ibovespa no mês pode diferir da imprensa.
- Volume do Monitor é em **quantidade de ações**, não em R$ (o boletim da semana 47 tratou como R$; a 48 corrigiu).
- Tickers mudam: KLBN3 x KLBN11, RRRP3 → BRAV3. A carteira oficial está em `carteira/basico.csv`.
- Erros na planilha (`#REF!`, `#DIV/0!`) nas colunas técnicas: o script ignora, mas avise quem mantém o Monitor.
