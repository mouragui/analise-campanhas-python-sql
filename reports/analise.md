# Análise de campanhas bancárias

Estudo de portfólio iniciado com apoio de IA. Objetivo: praticar e explicar uma análise reproduzível, sem atribuir resultados a clientes reais.

## Pergunta

Como a adesão a depósito a prazo varia por canal de contato e quantidade de contatos registrados?

## Resultado geral

Foram analisados 45,211 registros e 5,289 adesões: taxa observada de 11.7%.

## Por canal

| Canal | Registros | Adesões | Taxa (%) |
|---|---:|---:|---:|
| cellular | 29285 | 4369 | 14.92 |
| telephone | 2906 | 390 | 13.42 |
| unknown | 13020 | 530 | 4.07 |

## Por quantidade de contatos

| Contatos na campanha | Registros | Adesões | Taxa (%) |
|---|---:|---:|---:|
| 1 | 17544 | 2561 | 14.6 |
| 2 | 12505 | 1401 | 11.2 |
| 3 | 5521 | 618 | 11.19 |
| 4-5 | 5286 | 456 | 8.63 |
| 6+ | 4355 | 253 | 5.81 |

## Interpretação

As taxas diferem entre grupos, mas a escolha do canal e o número de contatos podem refletir seleção, dificuldade de conversão e outras características da campanha. Não concluir que aumentar ou reduzir contatos causará a mesma diferença. Antes de recomendar mudanças, seriam necessários dados operacionais atuais e um teste controlado.

## Qualidade e limites

- Estudo descritivo observacional; não estima efeito causal.
- Dados históricos de um banco português; não representam campanhas atuais no Brasil.
- Canal unknown foi mantido como categoria explícita.
- As contagens representam registros da base, não clientes únicos verificados.
- A duração da ligação é conhecida após o contato e não deve ser usada como preditor pré-contato.
- Sem custos, receita ou teste controlado: não é possível calcular ROI ou recomendar um canal como vencedor.
- Intervalos de Wilson são referências descritivas sob suposição binomial; não corrigem dependência entre registros, seleção ou comparações múltiplas.

Linhas exatamente duplicadas: 0. Não foram removidas automaticamente: não há identificador para decidir se são duplicatas indevidas.

Valores unknown foram contabilizados por coluna em metrics.json, separados de campos vazios.

## Fonte e atribuição

Moro, S., Rita, P., & Cortez, P. (2014). Bank Marketing [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5K306. Licença CC BY 4.0. Análise e agregações produzidas neste projeto.
