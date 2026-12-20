
import pandas as pd


def transformar_dados(df):
    # Renomeia a coluna do período
    df = df.rename(columns={"Unnamed: 0": "PERIODO"})

    # Converte o formato de matriz para formato longo
    df = df.melt(
        id_vars=["PERIODO"],
        var_name="CAPITAL",
        value_name="CUSTO_TOTAL"
    )

    # Remove espaços dos nomes das capitais
    df["CAPITAL"] = df["CAPITAL"].str.strip()

    # Remove Macaé, que não é capital
    df = df[df["CAPITAL"] != "Macaé"].copy()

    # Padroniza o período: MM-AAAA para AAAA-MM
    df["PERIODO"] = pd.to_datetime(
        df["PERIODO"],
        format="%m-%Y"
    ).dt.strftime("%Y-%m")

    # Trata valores ausentes e traços
    df["CUSTO_TOTAL"] = pd.to_numeric(
        df["CUSTO_TOTAL"].replace("-", pd.NA),
        errors="coerce"
    )

    return df
