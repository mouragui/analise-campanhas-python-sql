# Análise de campanhas com Python e SQL

Estudo de portfólio de Guilherme Moura, iniciado com apoio de IA, para praticar análise exploratória e comunicação de resultados. A base é pública e não pertence a um cliente. O projeto não representa experiência comercial de análise de dados.

## Pergunta de negócio

Como a taxa de adesão a depósito a prazo varia por canal e quantidade de contatos? Quais limites impedem transformar essa comparação em uma recomendação causal?

## O que está implementado

- Validação de colunas, rótulos e quantidade de contatos.
- Auditoria de campos vazios, categorias `unknown` e linhas idênticas.
- Agregações com SQLite e Python, sem dependências externas.
- Exportação de métricas JSON e tabelas CSV para visualização.
- Relatório com achados, interpretação e limites.
- Consultas SQL e testes de qualidade dos dados e métricas.

## Executar

Requer Python 3.10 ou mais recente. A partir desta pasta:

```sh
python src/download_data.py
python src/analyze.py
python -m unittest discover -s tests -v
```

O download é necessário apenas se `data/bank-full.csv` não estiver presente. A análise usa a base inteira `bank-full.csv`; não confundir com as variantes `bank-additional` ou a amostra `bank.csv`.

## Ler os resultados

[Relatório](reports/analise.md), [métricas](reports/metrics.json) e [consultas SQL](sql/analises.sql).

A taxa é `adesões / registros`; ela não mede lucro, ROI, clientes únicos ou desempenho atual. `unknown` é uma categoria mantida, não um campo vazio. A variável `duration` não é usada na segmentação porque só é conhecida depois da ligação. Nenhuma característica demográfica é usada para recomendar elegibilidade ou acesso a serviços.

## Próximos passos de aprendizado

- Explicar cada consulta e reproduzir as métricas manualmente em uma amostra.
- Criar um notebook com exploração visual e discussão dos vieses.
- Construir uma versão em Power BI como exercício adicional, sem afirmar que já existe.
- Avaliar um desenho de experimento para testar hipóteses levantadas pela análise.

## Fonte, licença e atribuição

Moro, S., Rita, P., & Cortez, P. (2014). **Bank Marketing** [Dataset]. UCI Machine Learning Repository. DOI: [10.24432/C5K306](https://doi.org/10.24432/C5K306).

[Fonte oficial](https://archive.ics.uci.edu/dataset/222/bank+marketing). Dados sob [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). O arquivo original é preservado; transformações e agregações estão no código deste projeto. Dados históricos de um banco português, sem extrapolação para o mercado brasileiro atual.
