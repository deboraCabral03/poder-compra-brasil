import requests
import pandas as pd

from bs4 import BeautifulSoup
from io import StringIO

URL_FORM = "https://www.dieese.org.br/cesta/"
URL_RESULTADO = "https://www.dieese.org.br/cesta/cidade"


def consultar_dieese():

    session = requests.Session()

    # Acessa o formulário para iniciar a sessão
    pagina = session.get(URL_FORM, timeout=30)
    pagina.raise_for_status()

    # Mantemos os produtos como pares separados,
    # pois a requisição original repete essa chave.
    payload = [
        ("farinha", "true"),
        ("cidades", "8"),
        ("tipoDado", "5"),
        ("produtos", "0"),
        ("produtos", "3"),
        ("produtos", "5"),
        ("produtos", "6"),
        ("dataInicial", "102026"),
        ("dataFinal", "102026"),
    ]

    resposta = session.post(URL_RESULTADO, data=payload, timeout=30)

    resposta.raise_for_status()

    print("Status HTTP:", resposta.status_code)
    print("Content-Type:", resposta.headers.get("Content-Type"))

    # Analisa o HTML recebido
    soup = BeautifulSoup(resposta.text, "html.parser")

    tabela = soup.find("table", id="dados")

    if tabela is None:
        raise ValueError("Tabela de resultados não encontrada.")

    # Converte a tabela HTML em DataFrame
    df = pd.read_html(StringIO(str(tabela)), decimal=",", thousands=".")[0]

        # Padronização dos nomes das colunas
    df = df.rename(columns={
        "Unnamed: 0": "PERIODO",
        "Total da Cesta": "CUSTO_TOTAL",
        "Feijão": "FEIJAO",
        "Pão": "PAO",
        "Café": "CAFE",
        "Açúcar": "ACUCAR",
        "Óleo": "OLEO"
    })

    # Inclusão de informações da consulta
    df["CAPITAL"] = "São Paulo"
    df["UF"] = "SP"
    df["FONTE"] = "DIEESE"

    return df


def validar_dados(df):

    erros = []

    # 1. Verifica custo total
    if df["CUSTO_TOTAL"].isna().any():
        erros.append("Existem custos totais ausentes.")

    if (df["CUSTO_TOTAL"] <= 0).any():
        erros.append("Existem custos totais menores ou iguais a zero.")

    # 2. Verifica identificação da capital
    if df["CAPITAL"].isna().any() or (df["CAPITAL"].str.strip() == "").any():
        erros.append("Existem capitais não identificadas.")

    # 3. Verifica período
    if df["PERIODO"].isna().any():
        erros.append("Existem períodos ausentes.")

    # 4. Verifica duplicidade
    if df.duplicated(subset=["CAPITAL", "PERIODO"]).any():
        erros.append("Existem registros duplicados para capital e período.")

    if erros:
        print("\nFalhas na validação:")
        for erro in erros:
            print("-", erro)

        return False

    print("\nValidação concluída: dados aprovados!")
    return True


if __name__ == "__main__":

    resultado = consultar_dieese()
    validar_dados(resultado)

    print("\nTipos de dados:")
    print(resultado.dtypes)

    print("\nValores extraídos:")
    print(resultado.to_string(index=False))
