from pathlib import Path

from src.simulador_logistica import gerar_relatorio_completo


def main() -> None:
    base_dir = Path(__file__).resolve().parent
    gerar_relatorio_completo(base_dir=base_dir)


if __name__ == "__main__":
    main()
