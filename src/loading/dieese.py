from pathlib import Path


# Caminho raiz do projeto
PROJECT_ROOT = Path(__file__).resolve().parents[2]

PROCESSED_DIR = PROJECT_ROOT / "data" / "processed" / "dieese"


def salvar_dados(df):

    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

    arquivo = PROCESSED_DIR / "cesta_basica_capitais.csv"

    df.to_csv(
        arquivo,
        index=False,
        encoding="utf-8-sig",
        sep=";"
    )

    print(f"\nArquivo processado salvo em: {arquivo}")