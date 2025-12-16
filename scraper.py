import requests

URL = "https://eurocarveiculos.com/"

try:
    resp = requests.get(URL, timeout=30)
    resp.raise_for_status()
    print("Site acessado com sucesso!")
except Exception as e:
    print("Erro ao acessar o site:", e)
    exit(1)
