import requests
from bs4 import BeautifulSoup

url = "https://www.dieese.org.br/cesta/"

resposta = requests.get(url, timeout=30)
resposta.raise_for_status()

soup = BeautifulSoup(resposta.text, "html.parser")

for select in soup.find_all("select"):

    print("\nCAMPO:", select.get("name"))
    print("ID:", select.get("id"))

    for option in select.find_all("option"):
        valor = option.get("value")
        texto = option.get_text(strip=True)

        print(f"Valor: {valor} | Opção: {texto}")

    for campo in soup.find_all(["input", "select"]):
        nome = campo.get("name")

    if nome == "tipoDado":
        print("\nCAMPO tipoDado encontrado:")
        print(campo)
    print("\nBUSCA POR tipoDado NO HTML:")

    if "tipoDado" in resposta.text:
        print("O texto tipoDado existe no HTML.")
    else:
        print("O texto tipoDado não existe no HTML.")

print("\nLOCALIZANDO tipoDado NO HTML:")

texto_html = resposta.text
posicao = 0

while True:
    posicao = texto_html.find("tipoDado", posicao)

    if posicao == -1:
        break

    inicio = max(0, posicao - 150)
    fim = min(len(texto_html), posicao + 250)

    print("\nTrecho encontrado:")
    print(texto_html[inicio:fim])

    posicao += len("tipoDado")
print("\nCAMPO farinha:")

for campo in soup.find_all("input", {"name": "farinha"}):
    print(campo)

    print("\nReferências ao campo farinha:")

for elemento in soup.find_all(attrs={"name": "farinha"}):
    print(elemento.parent)