# Simulador de Logistica para Centros de Distribuicao e Fretes

Projeto em Python desenvolvido para a disciplina de Estruturas de Dados, com foco em problemas reais de logistica no Brasil.

O projeto atende aos dois enunciados da atividade:

- Enunciado A (RA final par): centro de distribuicao com fila de pedidos e priorizacao por urgencia.
- Enunciado B (RA final impar): sistema de fretes e entregas com priorizacao por custo, prazo e criticidade.

## Tecnologias

- Python 3.11+
- pandas
- matplotlib

## Estruturas obrigatorias utilizadas

- `list`: armazenamento de pedidos, cargas e historico.
- `tuple`: representacao de rota e atributos operacionais, como `(origem, destino)` e `(modal, status)`.
- `dict`: catalogo de cidades, configuracoes e indicadores agregados.
- `deque`: fila operacional de processamento.
- `DataFrame`: analise tabular, rankings e consolidacao de metricas.

## Dados utilizados

Os CSVs do checkpoint foram incorporados ao projeto na pasta `dados/`:

- `dados/Check_point_1_dados_logistica_RA_final_par.csv`
- `dados/Check_point_1_dados_logistica_RA_final_impar.csv`

O simulador tenta usar esses arquivos primeiro. Se eles nao estiverem presentes, entra em modo de fallback com dados internos.

## Como executar

1. Instale as dependencias:

```bash
pip install -r requirements.txt
```

2. Execute o simulador:

```bash
python main.py
```

## Saidas geradas

- `saida/relatorio_operacional.txt`: resumo textual da simulacao.
- `figuras/centro_distribuicao_prioridades.png`: grafico de urgencia por pedido.
- `figuras/fretes_ranking_custo_prazo.png`: grafico comparando custo e prazo dos fretes.

## Estrategias aplicadas

- Ordenacao com `sorted` e chaves compostas.
- Recursao simples para contabilizar itens criticos.
- Uso de `deque` para processar pedidos e cargas com eficiencia de insercao e remocao nas extremidades.
- Comentarios no codigo explicando a finalidade das principais etapas.

## Estrutura

- `main.py`: ponto de entrada da aplicacao.
- `src/simulador_logistica.py`: regras de negocio, simulacoes e geracao de graficos.
- `relatorio.md`: relatorio explicativo com analise dos resultados.
- `dados/`: arquivos CSV do checkpoint.

## Contexto brasileiro

Os dados do checkpoint representam operacoes logisticas no contexto brasileiro, com fluxos entre estados como SP, RJ, MG, BA e PR, tanto para pedidos de distribuicao quanto para fretes interestaduais.
