from __future__ import annotations

from collections import Counter, deque
from dataclasses import dataclass
from pathlib import Path
from typing import Deque

import matplotlib.pyplot as plt
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DADOS_DIR = BASE_DIR / "dados"
CSV_PAR = DADOS_DIR / "Check_point_1_dados_logistica_RA_final_par.csv"
CSV_IMPAR = DADOS_DIR / "Check_point_1_dados_logistica_RA_final_impar.csv"


@dataclass(frozen=True)
class PedidoCD:
    codigo: str
    cidade: str
    produto: str
    categoria: str
    quantidade: int
    valor_unitario: float
    urgencia: str
    nivel_urgencia: int
    tempo_estimado_horas: int
    modal: str
    status_pagamento: str
    atributos_operacionais: tuple[str, str]


@dataclass(frozen=True)
class CargaFrete:
    codigo: str
    origem: str
    destino: str
    tipo_carga: str
    peso_kg: float
    valor_frete: float
    prazo_dias: int
    prioridade_cliente: str
    situacao_rota: str
    transportadora: str
    rota: tuple[str, str]
    criticidade: int
    perecivel: bool


def contar_pereciveis_recursivo(cargas: list[CargaFrete], indice: int = 0) -> int:
    """Recursao simples para contar cargas pereciveis."""
    if indice >= len(cargas):
        return 0
    atual = 1 if cargas[indice].perecivel else 0
    return atual + contar_pereciveis_recursivo(cargas, indice + 1)


def calcular_complexidade_resumo() -> dict[str, str]:
    """Resumo didatico de complexidades usadas no projeto."""
    return {
        "fila_deque": "O(1) para insercao/remocao nas extremidades",
        "dicionario_busca": "O(1) medio para acesso por chave",
        "ordenacao": "O(n log n) com sorted",
        "dataframe_agregacao": "O(n) para consolidacoes simples",
        "recursao_pereciveis": "O(n) para percorrer a lista de cargas",
    }


def dataframe_para_tabela_markdown(df: pd.DataFrame) -> str:
    """Converte um DataFrame pequeno em tabela Markdown sem depender de bibliotecas extras."""
    colunas = list(df.columns)
    cabecalho = "| " + " | ".join(colunas) + " |"
    separador = "| " + " | ".join(["---"] * len(colunas)) + " |"
    linhas = [
        "| " + " | ".join(str(valor) for valor in linha) + " |"
        for linha in df.itertuples(index=False, name=None)
    ]
    return "\n".join([cabecalho, separador, *linhas])


def carregar_csv_seguro(caminho: Path) -> pd.DataFrame:
    """Le o CSV com configuracao simples e nomes de colunas preservados."""
    return pd.read_csv(caminho, encoding="utf-8-sig")


def dados_fallback_centro_distribuicao() -> pd.DataFrame:
    return pd.DataFrame(
        [
            {
                "pedido_id": 1,
                "cidade_destino": "SP",
                "produto": "Arroz",
                "categoria": "Alimento",
                "quantidade": 100,
                "valor_unitario": 5,
                "urgencia": "alta",
                "tempo_estimado_horas": 10,
                "modal": "rodoviario",
                "status_pagamento": "ok",
            },
            {
                "pedido_id": 2,
                "cidade_destino": "RJ",
                "produto": "Feijao",
                "categoria": "Alimento",
                "quantidade": 200,
                "valor_unitario": 6,
                "urgencia": "media",
                "tempo_estimado_horas": 20,
                "modal": "ferroviario",
                "status_pagamento": "ok",
            },
            {
                "pedido_id": 3,
                "cidade_destino": "MG",
                "produto": "Milho",
                "categoria": "Alimento",
                "quantidade": 150,
                "valor_unitario": 4,
                "urgencia": "baixa",
                "tempo_estimado_horas": 15,
                "modal": "rodoviario",
                "status_pagamento": "pendente",
            },
        ]
    )


def dados_fallback_fretes() -> pd.DataFrame:
    return pd.DataFrame(
        [
            {
                "entrega_id": 1,
                "origem": "SP",
                "destino": "BA",
                "tipo_carga": "Eletronico",
                "peso_kg": 100,
                "valor_frete": 1000,
                "prazo_dias": 3,
                "prioridade_cliente": "vip",
                "situacao_rota": "livre",
                "transportadora": "A",
            },
            {
                "entrega_id": 2,
                "origem": "RJ",
                "destino": "SP",
                "tipo_carga": "Alimento",
                "peso_kg": 200,
                "valor_frete": 1500,
                "prazo_dias": 5,
                "prioridade_cliente": "normal",
                "situacao_rota": "critica",
                "transportadora": "B",
            },
            {
                "entrega_id": 3,
                "origem": "MG",
                "destino": "RJ",
                "tipo_carga": "Roupas",
                "peso_kg": 150,
                "valor_frete": 1200,
                "prazo_dias": 4,
                "prioridade_cliente": "vip",
                "situacao_rota": "atencao",
                "transportadora": "A",
            },
        ]
    )


def carregar_dados_centro_distribuicao() -> list[PedidoCD]:
    urgencia_para_nivel = {"alta": 3, "media": 2, "baixa": 1}
    df = carregar_csv_seguro(CSV_PAR) if CSV_PAR.exists() else dados_fallback_centro_distribuicao()

    pedidos: list[PedidoCD] = []
    for registro in df.to_dict(orient="records"):
        urgencia = str(registro["urgencia"]).strip().lower()
        pedidos.append(
            PedidoCD(
                codigo=f"PED-{int(registro['pedido_id']):03d}",
                cidade=str(registro["cidade_destino"]).strip(),
                produto=str(registro["produto"]).strip(),
                categoria=str(registro["categoria"]).strip(),
                quantidade=int(registro["quantidade"]),
                valor_unitario=float(registro["valor_unitario"]),
                urgencia=urgencia,
                nivel_urgencia=urgencia_para_nivel.get(urgencia, 1),
                tempo_estimado_horas=int(registro["tempo_estimado_horas"]),
                modal=str(registro["modal"]).strip(),
                status_pagamento=str(registro["status_pagamento"]).strip().lower(),
                atributos_operacionais=(
                    str(registro["modal"]).strip(),
                    str(registro["status_pagamento"]).strip().lower(),
                ),
            )
        )
    return pedidos


def carregar_dados_fretes() -> list[CargaFrete]:
    pontuacao_rota = {"critica": 3, "atencao": 2, "livre": 1}
    prioridade_cliente = {"vip": 2, "normal": 1}
    df = carregar_csv_seguro(CSV_IMPAR) if CSV_IMPAR.exists() else dados_fallback_fretes()

    cargas: list[CargaFrete] = []
    for registro in df.to_dict(orient="records"):
        tipo_carga = str(registro["tipo_carga"]).strip().lower()
        situacao = str(registro["situacao_rota"]).strip().lower()
        prioridade = str(registro["prioridade_cliente"]).strip().lower()
        perecivel = tipo_carga == "alimento"
        criticidade = pontuacao_rota.get(situacao, 1) + prioridade_cliente.get(prioridade, 1)
        if perecivel:
            criticidade += 2

        cargas.append(
            CargaFrete(
                codigo=f"FRT-{int(registro['entrega_id']):03d}",
                origem=str(registro["origem"]).strip(),
                destino=str(registro["destino"]).strip(),
                tipo_carga=str(registro["tipo_carga"]).strip(),
                peso_kg=float(registro["peso_kg"]),
                valor_frete=float(registro["valor_frete"]),
                prazo_dias=int(registro["prazo_dias"]),
                prioridade_cliente=prioridade,
                situacao_rota=situacao,
                transportadora=str(registro["transportadora"]).strip(),
                rota=(str(registro["origem"]).strip(), str(registro["destino"]).strip()),
                criticidade=criticidade,
                perecivel=perecivel,
            )
        )
    return cargas


def simular_centro_distribuicao() -> tuple[pd.DataFrame, list[str], dict[str, float]]:
    pedidos = carregar_dados_centro_distribuicao()

    # Lista ordenada por urgencia, pagamento regular e menor tempo estimado.
    pedidos_priorizados = sorted(
        pedidos,
        key=lambda pedido: (-pedido.nivel_urgencia, pedido.status_pagamento != "ok", pedido.tempo_estimado_horas),
    )

    fila_operacional: Deque[PedidoCD] = deque(pedidos_priorizados)
    historico_saida: list[str] = []
    cidades_atendidas: dict[str, int] = {}

    while fila_operacional:
        pedido = fila_operacional.popleft()
        historico_saida.append(
            f"{pedido.codigo} -> {pedido.cidade} | urgencia={pedido.urgencia} | tempo={pedido.tempo_estimado_horas}h | modal={pedido.modal}"
        )
        cidades_atendidas[pedido.cidade] = cidades_atendidas.get(pedido.cidade, 0) + 1

    df = pd.DataFrame(
        [
            {
                "codigo": pedido.codigo,
                "cidade": pedido.cidade,
                "produto": pedido.produto,
                "categoria": pedido.categoria,
                "quantidade": pedido.quantidade,
                "valor_unitario": pedido.valor_unitario,
                "valor_total": pedido.quantidade * pedido.valor_unitario,
                "urgencia": pedido.urgencia,
                "nivel_urgencia": pedido.nivel_urgencia,
                "tempo_estimado_horas": pedido.tempo_estimado_horas,
                "modal": pedido.modal,
                "status_pagamento": pedido.status_pagamento,
                "atributo_1": pedido.atributos_operacionais[0],
                "atributo_2": pedido.atributos_operacionais[1],
            }
            for pedido in pedidos_priorizados
        ]
    )

    indicadores = {
        "total_pedidos": float(len(pedidos_priorizados)),
        "quantidade_total": float(df["quantidade"].sum()),
        "valor_total": float(df["valor_total"].sum()),
        "tempo_medio_horas": float(df["tempo_estimado_horas"].mean()),
        "urgencia_media": float(df["nivel_urgencia"].mean()),
    }

    return df, historico_saida, indicadores


def simular_fretes() -> tuple[pd.DataFrame, list[str], dict[str, float]]:
    cargas = carregar_dados_fretes()

    # Ordenacao por menor custo, menor prazo e maior criticidade.
    cargas_priorizadas = sorted(
        cargas,
        key=lambda carga: (carga.valor_frete, carga.prazo_dias, -carga.criticidade),
    )

    fila_embarque: Deque[CargaFrete] = deque(cargas_priorizadas)
    historico_embarque: list[str] = []

    while fila_embarque:
        carga = fila_embarque.popleft()
        historico_embarque.append(
            f"{carga.codigo} -> {carga.origem}/{carga.destino} | frete=R${carga.valor_frete:.2f} | prazo={carga.prazo_dias}d | criticidade={carga.criticidade}"
        )

    df = pd.DataFrame(
        [
            {
                "codigo": carga.codigo,
                "origem": carga.origem,
                "destino": carga.destino,
                "tipo_carga": carga.tipo_carga,
                "peso_kg": carga.peso_kg,
                "valor_frete": carga.valor_frete,
                "prazo_dias": carga.prazo_dias,
                "prioridade_cliente": carga.prioridade_cliente,
                "situacao_rota": carga.situacao_rota,
                "transportadora": carga.transportadora,
                "rota_origem": carga.rota[0],
                "rota_destino": carga.rota[1],
                "criticidade": carga.criticidade,
                "perecivel": carga.perecivel,
            }
            for carga in cargas_priorizadas
        ]
    )

    indicadores = {
        "total_cargas": float(len(cargas_priorizadas)),
        "peso_total_kg": float(df["peso_kg"].sum()),
        "custo_total": float(df["valor_frete"].sum()),
        "prazo_medio_dias": float(df["prazo_dias"].mean()),
        "cargas_pereciveis": float(contar_pereciveis_recursivo(cargas_priorizadas)),
    }

    return df, historico_embarque, indicadores


def gerar_grafico_centro_distribuicao(df: pd.DataFrame, caminho: Path) -> None:
    plt.figure(figsize=(10, 5))
    plt.bar(df["codigo"], df["nivel_urgencia"], color="#1f77b4")
    plt.title("Prioridade de pedidos no centro de distribuicao")
    plt.xlabel("Pedido")
    plt.ylabel("Nivel de urgencia")
    plt.tight_layout()
    plt.savefig(caminho, dpi=150)
    plt.close()


def gerar_grafico_fretes(df: pd.DataFrame, caminho: Path) -> None:
    fig, ax1 = plt.subplots(figsize=(10, 5))

    ax1.bar(df["codigo"], df["valor_frete"], color="#2ca02c", alpha=0.8)
    ax1.set_xlabel("Carga")
    ax1.set_ylabel("Valor do frete (R$)", color="#2ca02c")
    ax1.tick_params(axis="y", labelcolor="#2ca02c")

    ax2 = ax1.twinx()
    ax2.plot(df["codigo"], df["prazo_dias"], color="#d62728", marker="o", linewidth=2)
    ax2.set_ylabel("Prazo (dias)", color="#d62728")
    ax2.tick_params(axis="y", labelcolor="#d62728")

    plt.title("Ranking de fretes por custo e prazo")
    fig.tight_layout()
    plt.savefig(caminho, dpi=150)
    plt.close(fig)


def montar_relatorio_textual(
    df_cd: pd.DataFrame,
    historico_cd: list[str],
    indicadores_cd: dict[str, float],
    df_fretes: pd.DataFrame,
    historico_fretes: list[str],
    indicadores_fretes: dict[str, float],
) -> str:
    frequencia_urgencia = Counter(df_cd["urgencia"])
    ranking_cidades = df_cd.groupby("cidade")["valor_total"].sum().sort_values(ascending=False)
    ranking_destinos = (
        df_fretes.groupby("destino")["valor_frete"].mean().sort_values(ascending=True)
    )
    complexidade = calcular_complexidade_resumo()

    linhas = [
        "RELATORIO OPERACIONAL - LOGISTICA BRASIL",
        "=" * 60,
        "",
        "ENUNCIADO A - CENTRO DE DISTRIBUICAO",
        f"Fonte de dados: {CSV_PAR if CSV_PAR.exists() else 'fallback interno'}",
        f"Total de pedidos: {int(indicadores_cd['total_pedidos'])}",
        f"Quantidade total expedida: {indicadores_cd['quantidade_total']:.0f} itens",
        f"Valor total expedido: R${indicadores_cd['valor_total']:.2f}",
        f"Tempo medio estimado: {indicadores_cd['tempo_medio_horas']:.1f} h",
        f"Urgencia media: {indicadores_cd['urgencia_media']:.2f}",
        "Ordem de saida:",
        *historico_cd,
        "",
        "Distribuicao de urgencia:",
        *[f"Urgencia {urgencia}: {quantidade} pedido(s)" for urgencia, quantidade in sorted(frequencia_urgencia.items())],
        "",
        "Ranking de cidades por valor expedido:",
        *[f"{cidade}: R${valor:.2f}" for cidade, valor in ranking_cidades.items()],
        "",
        "ENUNCIADO B - FRETES E ENTREGAS",
        f"Fonte de dados: {CSV_IMPAR if CSV_IMPAR.exists() else 'fallback interno'}",
        f"Total de cargas: {int(indicadores_fretes['total_cargas'])}",
        f"Peso total transportado: {indicadores_fretes['peso_total_kg']:.1f} kg",
        f"Custo total estimado: R${indicadores_fretes['custo_total']:.2f}",
        f"Prazo medio: {indicadores_fretes['prazo_medio_dias']:.2f} dias",
        f"Cargas pereciveis (recursao): {int(indicadores_fretes['cargas_pereciveis'])}",
        "Fila de embarque:",
        *historico_fretes,
        "",
        "Destinos mais vantajosos por custo medio:",
        *[f"{destino}: R${custo:.2f}" for destino, custo in ranking_destinos.items()],
        "",
        "RESUMO DE EFICIENCIA (BIG O)",
        *[f"{etapa}: {descricao}" for etapa, descricao in complexidade.items()],
        "",
        "OBSERVACAO",
        "Deque foi usado para modelar filas operacionais com insercao/remocao eficiente.",
        "DataFrames foram usados para consolidar indicadores, rankings e apoiar os graficos.",
    ]
    return "\n".join(linhas)


def atualizar_relatorio_markdown(
    base_dir: Path,
    df_cd: pd.DataFrame,
    indicadores_cd: dict[str, float],
    df_fretes: pd.DataFrame,
    indicadores_fretes: dict[str, float],
) -> None:
    complexidade = calcular_complexidade_resumo()
    top_cd = df_cd[["codigo", "cidade", "produto", "urgencia", "tempo_estimado_horas"]].head(3)
    top_frete = df_fretes[["codigo", "origem", "destino", "valor_frete", "prazo_dias"]].head(3)

    conteudo = f"""# Relatorio Explicativo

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

A logica le o arquivo `{CSV_PAR.name}` e prioriza pedidos por maior urgencia, pagamento regular e menor tempo estimado.

Indicadores:

- Total de pedidos: {int(indicadores_cd["total_pedidos"])}
- Quantidade total: {indicadores_cd["quantidade_total"]:.0f} itens
- Valor total: R${indicadores_cd["valor_total"]:.2f}
- Tempo medio: {indicadores_cd["tempo_medio_horas"]:.1f} h
- Urgencia media: {indicadores_cd["urgencia_media"]:.2f}

Top 3 pedidos priorizados:

{dataframe_para_tabela_markdown(top_cd)}

![Grafico centro de distribuicao]({(base_dir / "figuras" / "centro_distribuicao_prioridades.png").as_posix()})

## 4. Enunciado B - Fretes e entregas

As cargas foram lidas do arquivo `{CSV_IMPAR.name}` e ordenadas por menor custo, menor prazo e maior criticidade. A recursao foi aplicada para contar cargas pereciveis.

Indicadores:

- Total de cargas: {int(indicadores_fretes["total_cargas"])}
- Peso total: {indicadores_fretes["peso_total_kg"]:.1f} kg
- Custo total: R${indicadores_fretes["custo_total"]:.2f}
- Prazo medio: {indicadores_fretes["prazo_medio_dias"]:.2f} dias
- Cargas pereciveis: {int(indicadores_fretes["cargas_pereciveis"])}

Top 3 cargas priorizadas:

{dataframe_para_tabela_markdown(top_frete)}

![Grafico fretes]({(base_dir / "figuras" / "fretes_ranking_custo_prazo.png").as_posix()})

## 5. Analise de eficiencia

| Etapa | Complexidade |
|---|---|
| Fila com deque | {complexidade["fila_deque"]} |
| Busca em dicionario | {complexidade["dicionario_busca"]} |
| Ordenacao | {complexidade["ordenacao"]} |
| Agregacao em DataFrame | {complexidade["dataframe_agregacao"]} |
| Recursao de pereciveis | {complexidade["recursao_pereciveis"]} |

## 6. Conclusao

O projeto demonstra como estruturas de dados e ordenacao podem apoiar decisoes operacionais em logistica. A modelagem contempla cenarios comuns no Brasil, como expedicao urbana, cargas pereciveis e escolha de embarques com restricoes de custo e prazo.
"""

    (base_dir / "relatorio.md").write_text(conteudo, encoding="utf-8")


def gerar_relatorio_completo(base_dir: Path) -> None:
    figuras_dir = base_dir / "figuras"
    saida_dir = base_dir / "saida"
    figuras_dir.mkdir(exist_ok=True)
    saida_dir.mkdir(exist_ok=True)

    df_cd, historico_cd, indicadores_cd = simular_centro_distribuicao()
    df_fretes, historico_fretes, indicadores_fretes = simular_fretes()

    gerar_grafico_centro_distribuicao(df_cd, figuras_dir / "centro_distribuicao_prioridades.png")
    gerar_grafico_fretes(df_fretes, figuras_dir / "fretes_ranking_custo_prazo.png")

    relatorio_texto = montar_relatorio_textual(
        df_cd,
        historico_cd,
        indicadores_cd,
        df_fretes,
        historico_fretes,
        indicadores_fretes,
    )
    (saida_dir / "relatorio_operacional.txt").write_text(relatorio_texto, encoding="utf-8")

    atualizar_relatorio_markdown(
        base_dir=base_dir,
        df_cd=df_cd,
        indicadores_cd=indicadores_cd,
        df_fretes=df_fretes,
        indicadores_fretes=indicadores_fretes,
    )

    print("Arquivos gerados com sucesso:")
    print(f"- {(saida_dir / 'relatorio_operacional.txt').resolve()}")
    print(f"- {(figuras_dir / 'centro_distribuicao_prioridades.png').resolve()}")
    print(f"- {(figuras_dir / 'fretes_ranking_custo_prazo.png').resolve()}")
    print(f"- {(base_dir / 'relatorio.md').resolve()}")
