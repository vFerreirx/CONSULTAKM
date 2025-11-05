import googlemaps
import requests
import time
import pandas as pd
import os

gmaps = googlemaps.Client(key='SUA_KEY')

def obter_cidades_por_estado(sigla_estado):
    url = f"https://servicodados.ibge.gov.br/api/v1/localidades/estados/{sigla_estado}/municipios"
    response = requests.get(url)
    if response.status_code == 200:
        municipios = response.json()
        return [m["nome"] for m in municipios]
    else:
        print(f"Erro ao acessar a API do IBGE para o estado {sigla_estado}.")
        return []

def classificar_interior(distancia_km):
    if distancia_km is None:
        return "Erro"
    elif 1 <= distancia_km <= 100:
        return "RM"
    elif 101 <= distancia_km <= 200:
        return "Interior 1"
    elif 201 <= distancia_km <= 300:
        return "Interior 2"
    elif 301 <= distancia_km <= 500:
        return "Interior 3"
    elif distancia_km > 500:
        return "Verificar"
    else:
        return "Erro"

sigla_estado = "SP"
capital = "Socorro"

cidades = obter_cidades_por_estado(sigla_estado)

distancias = []

print(f"Iniciando consultas para o estado {sigla_estado} ({capital})...")

for cidade in cidades:
    try:
        resultado = gmaps.distance_matrix(
            origins=f"{capital}, {sigla_estado}",
            destinations=f"{cidade}, {sigla_estado}",
            mode="driving"
        )
        elemento = resultado['rows'][0]['elements'][0]
        if elemento['status'] == 'OK':
            distancia_texto = elemento['distance']['text']
            distancia_km = float(distancia_texto.replace(" km", "").replace(",", "."))
            classificacao = classificar_interior(distancia_km)
        else:
            distancia_texto = "N/A"
            distancia_km = None
            classificacao = "Erro"

        distancias.append({
            "Origem": capital,
            "Destino": cidade,
            "Distância (texto)": distancia_texto,
            "Distância (km)": distancia_km,
            "Classificação": classificacao
        })
        print(f"{capital} > {cidade}: {distancia_texto} ({classificacao})")

        time.sleep(0.2) 

    except Exception as e:
        print(f"Erro ao consultar {cidade}: {e}")
        distancias.append({
            "Origem": capital,
            "Destino": cidade,
            "Distância (texto)": "ERRO",
            "Distância (km)": None,
            "Classificação": "Erro"
        })

os.makedirs("resultados", exist_ok=True)

df = pd.DataFrame(distancias)
output_path = os.path.join("resultados", "MESO_SCR.xlsx")
df.to_excel(output_path, index=False)

print(f"\nConsulta finalizada! Planilha gerada em: {os.path.abspath(output_path)}")
