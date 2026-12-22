
from src.extraction.dieese import consultar_dieese
from src.transformation.dieese import transformar_dados
from src.validation.dieese import validar_dados
from src.loading.dieese import salvar_dados, carregar_oracle


def main():

    # Parâmetros da consulta
    data_inicial = "082026"
    data_final = "102026"

    # 1. Extract: consulta os dados no DIEESE
    dados = consultar_dieese(
        data_inicial=data_inicial,
        data_final=data_final
    )

    print("\nDados originais:")
    print(dados.head())

    # 2. Transform: organiza e trata os dados
    dados_tratados = transformar_dados(dados)

    print("\nDados transformados:")
    print(dados_tratados.head(10))

    # 3. Validate: verifica a qualidade dos dados
    validar_dados(dados_tratados)

    print("\nTotal de registros:", len(dados_tratados))
    print("Capitais encontradas:", dados_tratados["CAPITAL"].nunique())

    # Conferência do valor de São Paulo
    sao_paulo = dados_tratados.loc[
        (dados_tratados["CAPITAL"] == "São Paulo") &
        (dados_tratados["PERIODO"] == "2026-10"),
        "CUSTO_TOTAL"
    ].iloc[0]

    print("\nCusto da cesta em São Paulo:", sao_paulo)

    # 4. Load: salva os dados processados
    salvar_dados(dados_tratados)
    carregar_oracle(dados_tratados)


if __name__ == "__main__":
    main()
