
import requests
import pandas as pd

from bs4 import BeautifulSoup
from io import StringIO
from pathlib import Path


URL_FORM = "https://www.dieese.org.br/cesta/"
URL_RESULTADO = "https://www.dieese.org.br/cesta/produto"

PROJECT_ROOT = Path(__file__).resolve().parents[1]

RAW_DIR = PROJECT_ROOT / "data" / "raw" / "dieese"


def consultar_dieese(data_inicial, data_final):

    session = requests.Session()

    # Acessa o formulário para iniciar a sessão
    pagina = session.get(URL_FORM, timeout=30)
    pagina.raise_for_status()

    # Consulta o custo total da cesta em todas as capitais
    payload = [
        ("farinha", "true"),
        ("produtos", "1"),
        ("tipoDado", "5"),
        ("cidades", "0"),
        ("dataInicial", data_inicial),
        ("dataFinal", data_final),
    ]

    # Envia os filtros para o DIEESE
    resposta = session.post(
        URL_RESULTADO,
        data=payload,
        timeout=30
    )
    resposta.raise_for_status()

    print("Status HTTP:", resposta.status_code)
    print("Content-Type:", resposta.headers.get("Content-Type"))

    # Salva a resposta original (RAW)
    RAW_DIR.mkdir(parents=True, exist_ok=True)

    arquivo_raw = RAW_DIR / "dieese_resposta.html"

    arquivo_raw.write_text(
        resposta.text,
        encoding="utf-8"
    )

    print("Arquivo Raw salvo em:", arquivo_raw)

    # Analisa o HTML recebido
    soup = BeautifulSoup(resposta.text, "html.parser")

    tabela = soup.find("table", id="dados")

    if tabela is None:
        raise ValueError("Tabela de resultados não encontrada.")

    # Converte a tabela HTML em DataFrame
    df = pd.read_html(
        StringIO(str(tabela)),
        decimal=",",
        thousands="."
    )[0]

    return df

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

    # Remove registros sem custo
    df = df.dropna(subset=["CUSTO_TOTAL"])

    return df

def salvar_dados(df):
    PROCESSED_DIR = (
        Path(__file__).resolve().parents[1]
        / "data"
        / "processed"
        / "dieese"
    )

    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

    arquivo = PROCESSED_DIR / "cesta_basica_capitais.csv"

    df.to_csv(
        arquivo,
        index=False,
        encoding="utf-8-sig",
        sep=";"
    )

    print(f"\nArquivo processado salvo em: {arquivo}")

# 2. Transform: converte os dados do formato wide para long

def validar_dados(df):
    assert not df.empty, "A base está vazia."

    # Verifica se existem 27 capitais em cada período
    capitais_por_periodo = df.groupby("PERIODO")["CAPITAL"].nunique()

    assert (capitais_por_periodo == 27).all(), (
        "Algum período não possui exatamente 27 capitais."
    )

    # Verifica duplicidade de capital dentro do mesmo período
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


if __name__ == "__main__":
    # 1. Extract: consulta os dados no DIEESE
    dados = consultar_dieese(
        data_inicial="082026",
        data_final="102026"
    )

    print("\nDados originais:")
    print(dados.head())

    # 2. Transform: organiza e trata os dados
    dados_tratados = transformar_dados(dados)

    print("\nDados transformados:")
    print(dados_tratados.head(10))

    # 3. Validação: verifica a qualidade dos dados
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

    print(dados.head())
    print(dados.shape)
    print(dados.columns.tolist())

