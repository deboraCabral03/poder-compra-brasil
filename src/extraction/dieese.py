import requests
import pandas as pd

from bs4 import BeautifulSoup
from io import StringIO
from pathlib import Path


# URLs da fonte de dados
URL_FORM = "https://www.dieese.org.br/cesta/"
URL_RESULTADO = "https://www.dieese.org.br/cesta/produto"


# Caminho raiz do projeto
PROJECT_ROOT = Path(__file__).resolve().parents[2]

RAW_DIR = PROJECT_ROOT / "data" / "raw" / "dieese"


def consultar_dieese(data_inicial, data_final):

    session = requests.Session()

    # Acessa o formulário para iniciar a sessão
    pagina = session.get(URL_FORM, timeout=30)
    pagina.raise_for_status()

    # Informa que queremos consultar o custo total da cesta em todas as capitais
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