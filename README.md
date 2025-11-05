# CONSULTAKM

# Classificação de Municípios por Distância - Google Maps API + IBGE

Este projeto consulta todas as cidades de um estado brasileiro (via API do IBGE), calcula a distância entre cada cidade e uma cidade base (origem) usando a **API do Google Maps** e classifica cada município em faixas de distância (RM, Interior 1, Interior 2, etc.).

Ao final, é gerada uma planilha Excel contendo todos os resultados.

---

## Tecnologias utilizadas

- Python 3+
- `googlemaps`
- `requests`
- `pandas`
- `openpyxl`
- API IBGE
- Google Maps Distance Matrix API

---

## Como funciona

1. O script acessa a API do IBGE e retorna todos os municípios do estado escolhido.
2. Para cada município, ele consulta a distância via Google Maps.
3. Com base na distância (em km), o script classifica o município em faixas:

| Faixa           | Distância (km) |
|-----------------|----------------|
| RM              | 1 a 100 km     |
| Interior 1      | 101 a 200 km   |
| Interior 2      | 201 a 300 km   |
| Interior 3      | 301 a 500 km   |
| Verificar       | > 500 km        |

4. Todos os dados são salvos em um Excel dentro da pasta `/resultados`.

---

## Configuração

### 1 — Instale as dependências:

```bash
pip install googlemaps pandas requests openpyxl
2 — Insira sua chave da Google Maps API
Dentro do script:

gmaps = googlemaps.Client(key='SUA_KEY')
Importante: a chave precisa ter a Distance Matrix API habilitada.

Execução
Basta rodar o script:

python nome_do_arquivo.py
Ao final será gerado um arquivo Excel dentro da pasta resultados:

resultados/MESO.xlsx

Exemplo de saída

Origem	  Destino	        Distância (km)	Classificação
Socorro	  Campinas	      96.5	               RM
Socorro	  Ribeirão Preto	250.3	Interior        2
...	...	...	...

Observações
O tempo de consulta varia pois cada requisição possui um sleep(0.2) para evitar limite de rate da API.

Se um município não retorna distância válida, ele será marcado como "Erro".

