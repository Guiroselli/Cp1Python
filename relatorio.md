# Relatorio Explicativo

## 1. Objetivo

Desenvolver uma solucao em Python para problemas reais de logistica no Brasil, contemplando o uso dos CSVs fornecidos no checkpoint:

- fila de pedidos em centro de distribuicao;
- priorizacao de fretes e entregas;
- uso de listas, tuplas, dicionarios, deque e DataFrame;
- ordenacao, recursao simples, graficos e comentarios no codigo.

## 2. Estruturas de dados utilizadas

- **Listas**: armazenam pedidos, cargas e historicos operacionais.
- **Tuplas**: representam atributos operacionais e rotas, como `(modal, status)` e `(origem, destino)`.
- **Dicionarios**: guardam indicadores e contagens por cidade.
- **Deque**: implementa a fila de processamento com operacoes eficientes nas extremidades.
- **DataFrame**: organiza os dados tabulares para analise e visualizacao.

## 3. Enunciado A - Centro de distribuicao

A logica le o arquivo `Check_point_1_dados_logistica_RA_final_par.csv` e prioriza pedidos por maior urgencia, pagamento regular e menor tempo estimado.

Indicadores:

- Total de pedidos: 5
- Quantidade total: 1000 itens
- Valor total: R$6900.00
- Tempo medio: 15.0 h
- Urgencia media: 2.20

Top 3 pedidos priorizados:

| codigo | cidade | produto | urgencia | tempo_estimado_horas |
| --- | --- | --- | --- | --- |
| PED-001 | SP | Arroz | alta | 10 |
| PED-004 | BA | Soja | alta | 12 |
| PED-005 | PR | Cafe | media | 18 |

![Grafico centro de distribuicao](C:/Users/guilh_bhuqvtz/OneDrive/Documentos/New project/figuras/centro_distribuicao_prioridades.png)

## 4. Enunciado B - Fretes e entregas

As cargas foram lidas do arquivo `Check_point_1_dados_logistica_RA_final_impar.csv` e ordenadas por menor custo, menor prazo e maior criticidade. A recursao foi aplicada para contar cargas pereciveis.

Indicadores:

- Total de cargas: 5
- Peso total: 1000.0 kg
- Custo total: R$7100.00
- Prazo medio: 4.60 dias
- Cargas pereciveis: 2

Top 3 cargas priorizadas:

| codigo | origem | destino | valor_frete | prazo_dias |
| --- | --- | --- | --- | --- |
| FRT-001 | SP | BA | 1000.0 | 3 |
| FRT-003 | MG | RJ | 1200.0 | 4 |
| FRT-002 | RJ | SP | 1500.0 | 5 |

![Grafico fretes](C:/Users/guilh_bhuqvtz/OneDrive/Documentos/New project/figuras/fretes_ranking_custo_prazo.png)

## 5. Analise de eficiencia

| Etapa | Complexidade |
|---|---|
| Fila com deque | O(1) para insercao/remocao nas extremidades |
| Busca em dicionario | O(1) medio para acesso por chave |
| Ordenacao | O(n log n) com sorted |
| Agregacao em DataFrame | O(n) para consolidacoes simples |
| Recursao de pereciveis | O(n) para percorrer a lista de cargas |

## 6. Conclusao

O projeto demonstra como estruturas de dados e ordenacao podem apoiar decisoes operacionais em logistica. A modelagem contempla cenarios comuns no Brasil, como expedicao urbana, cargas pereciveis e escolha de embarques com restricoes de custo e prazo.
