import pandas as pd


CAPITAIS_BRASIL = {
    "Aracaju",
    "Belém",
    "Belo Horizonte",
    "Boa Vista",
    "Brasília",
    "Campo Grande",
    "Cuiabá",
    "Curitiba",
    "Florianópolis",
    "Fortaleza",
    "Goiânia",
    "João Pessoa",
    "Macapá",
    "Maceió",
    "Manaus",
    "Natal",
    "Palmas",
    "Porto Alegre",
    "Porto Velho",
    "Recife",
    "Rio Branco",
    "Rio de Janeiro",
    "Salvador",
    "São Luís",
    "São Paulo",
    "Teresina",
    "Vitória",
}


def validar_dados(df):

    assert not df.empty, "A base está vazia."

    # Verifica as colunas esperadas
    colunas_esperadas = {
        "PERIODO",
        "CAPITAL",
        "CUSTO_TOTAL"
    }

    assert colunas_esperadas.issubset(df.columns), (
        "A base não possui todas as colunas esperadas."
    )

    # Verifica o formato dos períodos
    periodos_validos = pd.to_datetime(
        df["PERIODO"],
        format="%Y-%m",
        errors="coerce"
    )

    assert periodos_validos.notna().all(), (
        "Existem períodos com formato inválido."
    )

    # Verifica os tipos de dados
    assert pd.api.types.is_string_dtype(df["CAPITAL"]), (
        "A coluna CAPITAL deveria conter textos."
    )

    assert pd.api.types.is_string_dtype(df["PERIODO"]), (
        "A coluna PERIODO deveria conter textos."
    )

    assert pd.api.types.is_numeric_dtype(df["CUSTO_TOTAL"]), (
        "A coluna CUSTO_TOTAL deveria ser numérica."
    )

    # Verifica continuidade dos períodos
    periodos = pd.PeriodIndex(
        df["PERIODO"].unique(),
        freq="M"
    ).sort_values()

    periodos_esperados = pd.period_range(
        start=periodos.min(),
        end=periodos.max(),
        freq="M"
    )

    assert periodos.equals(periodos_esperados), (
        "Existem meses faltando na série histórica."
    )

    # Verifica quantidade de capitais por período
    capitais_por_periodo = df.groupby("PERIODO")["CAPITAL"].nunique()

    assert (capitais_por_periodo == 27).all(), (
        "Algum período não possui exatamente 27 capitais."
    )

    # Verifica se são exatamente as capitais esperadas
    for periodo, grupo in df.groupby("PERIODO"):
        capitais_encontradas = set(grupo["CAPITAL"])

        assert capitais_encontradas == CAPITAIS_BRASIL, (
            f"Lista de capitais divergente no período {periodo}. "
            f"Faltando: {CAPITAIS_BRASIL - capitais_encontradas}. "
            f"Inesperadas: {capitais_encontradas - CAPITAIS_BRASIL}."
        )

    # Verifica duplicidades
    assert not df.duplicated(
        subset=["PERIODO", "CAPITAL"]
    ).any(), "Existem capitais duplicadas no mesmo período."

    # Verifica custos ausentes
    assert df["CUSTO_TOTAL"].notna().all(), (
        "Existem custos ausentes."
    )

    # Verifica custos positivos
    assert (df["CUSTO_TOTAL"] > 0).all(), (
        "Existem custos inválidos."
    )

    print("\nTodas as validações foram aprovadas!")