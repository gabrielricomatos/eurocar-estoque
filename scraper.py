import requests
from bs4 import BeautifulSoup
import json
from datetime import datetime

URL = "https://eurocarveiculos.com/"

def scrape_estoque():
    resp = requests.get(URL, timeout=30)
    resp.raise_for_status()
    soup = BeautifulSoup(resp.text, "html.parser")

    carros = []

    for card in soup.select(".vehicle-card"):
        modelo = card.select_one(".vehicle-title")
        ano_km = card.select_one(".vehicle-subtitle")
        preco = card.select_one(".vehicle-price")
        link_tag = card.select_one("a")

        modelo = modelo.get_text(strip=True) if modelo else None
        preco = preco.get_text(strip=True) if preco else None
        ano_km = ano_km.get_text(strip=True) if ano_km else ""
        ano, km = ano_km.split("|") if "|" in ano_km else (None, None)
        link = link_tag["href"] if link_tag and link_tag.has_attr("href") else None
        if link and link.startswith("/"):
            link = URL.rstrip("/") + link

        carros.append({
            "modelo": modelo,
            "ano": ano.strip() if ano else None,
            "km": km.strip() if km else None,
            "preco": preco,
            "link": link,
        })

    data = {
        "atualizado_em": datetime.utcnow().isoformat() + "Z",
        "quantidade": len(carros),
        "veiculos": carros,
    }

    with open("estoque.json", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

if __name__ == "__main__":
    scrape_estoque()
