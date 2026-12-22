
from pathlib import Path
from datetime import datetime

from src.database.connection import get_connection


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


def carregar_oracle(df):

    sql_merge = """
        MERGE INTO STG_DIEESE_CESTA_BASICA destino
        USING (
            SELECT
                :1 AS PERIODO,
                :2 AS CAPITAL,
                :3 AS CUSTO_TOTAL
            FROM DUAL
        ) origem
        ON (
            destino.PERIODO = origem.PERIODO
            AND destino.CAPITAL = origem.CAPITAL
        )
        WHEN MATCHED THEN
            UPDATE SET
                destino.CUSTO_TOTAL = origem.CUSTO_TOTAL,
                destino.DT_CARGA = SYSTIMESTAMP
        WHEN NOT MATCHED THEN
            INSERT (
                PERIODO,
                CAPITAL,
                CUSTO_TOTAL
            )
            VALUES (
                origem.PERIODO,
                origem.CAPITAL,
                origem.CUSTO_TOTAL
            )
    """

    registros = []

    for periodo, capital, custo_total in df[
        ["PERIODO", "CAPITAL", "CUSTO_TOTAL"]
    ].itertuples(index=False, name=None):

        data_periodo = datetime.strptime(
            f"{periodo}-01",
            "%Y-%m-%d"
        )

        registros.append(
            (data_periodo, capital, float(custo_total))
        )

    connection = get_connection()

    try:
        with connection.cursor() as cursor:

            cursor.executemany(sql_merge, registros)

        connection.commit()

        print(
            f"\nCarga Oracle concluída: {len(registros)} registros processados."
        )

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()
