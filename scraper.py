import requests
import json
from datetime import datetime

def buscar_mercado_livre():
    try:
        url = "https://api.mercadolibre.com/sites/MLB/search"
        params = {
            "q": "iPhone 18 Pro Max 256GB",
            "sort": "price_asc",
            "limit": 5
        }
        headers = {"User-Agent": "Mozilla/5.0"}
        r = requests.get(url, params=params, headers=headers, timeout=15)
        dados = r.json()
        # Pega o mais barato
        item = dados["results"][0]
        return {
            "loja": "Mercado Livre",
            "preco": item["price"],
            "link": item["permalink"],
            "titulo": item["title"]
        }
    except Exception as e:
        print("Erro ML:", e)
        return None

def buscar_shopee_exemplo():
    # A Shopee bloqueia robô simples, então aqui a gente deixa
    # um exemplo de como seria. Na prática, usa a API oficial de afiliado.
    return None

def main():
    lista = []
    
    ml = buscar_mercado_livre()
    if ml:
        lista.append(ml)

    # Você pode copiar a função e criar para Amazon, Magalu, etc.
    # usando a API de afiliado de cada uma

    resultado = {
        "atualizado_em": datetime.now().strftime("%d/%m/%Y %H:%M"),
        "produto": "iPhone 18 Pro Max 256GB",
        "precos": lista
    }

    with open("precos.json", "w", encoding="utf-8") as f:
        json.dump(resultado, f, ensure_ascii=False, indent=2)
    
    print("Salvo com sucesso!", resultado)

if __name__ == "__main__":
    main()