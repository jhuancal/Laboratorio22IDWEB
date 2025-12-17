import requests

def main():
    url = "https://pokeapi.co/api/v2/pokemon"
    params = {"limit": 10}
    r = requests.get(url, params=params)

    if r.status_code != 200:
        print("Error:", r.status_code)
        return

    data = r.json()
    resultados = data.get("results", [])
    print("Primeros 10 Pokemones:")
    for p in resultados:
        print("-", p["name"])

if __name__ == "__main__":
    main()
