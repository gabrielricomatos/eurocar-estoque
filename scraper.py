import json
from datetime import datetime

# Simulação de dados de veículos
carros = [
    {
        "modelo": "Fiat Argo 1.0",
        "ano": "2021",
        "km": "35.000",
        "cor": "Branco",
        "preco": "R$ 58.900",
        "link": "https://eurocarveiculos.com/veiculo/argo-2021"
    },
    {
        "modelo": "Chevrolet Onix LT",
        "ano": "2020",
        "km": "42.000",
        "cor": "Prata",
        "preco": "R$ 62.500",
        "link": "https://eurocarveiculos.com/veiculo/onix-2020"
    }
]

data = {
    "atualizado_em": datetime.utcnow().isoformat() + "Z",
    "quantidade": len(carros),
    "veiculos": carros,
}

# Salva o JSON no repositório
with open("estoque.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
