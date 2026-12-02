import requests
import pandas as pd
import matplotlib.pyplot as plt

from pathlib import Path


# Configuració del client
BASE_URL = "http://127.0.0.1:8000"
TIMEOUT = 10
PAGE_SIZE = 25


# Funció per obtenir informació general de l'API
def get_api_info() -> dict:

    response = requests.get(
        BASE_URL,
        timeout=TIMEOUT
    )

    response.raise_for_status()

    return response.json()


# Funció per descarregar tots els registres de l'API
def get_all_elements() -> list[dict]:

    elements = []
    skip = 0

    while True:

        # Configuració dels paràmetres de paginació
        params = {
            "skip": skip,
            "limit": PAGE_SIZE
        }

        # Petició HTTP al servidor
        response = requests.get(
            f"{BASE_URL}/elements",
            params=params,
            timeout=TIMEOUT
        )

        # Comprovació d'errors HTTP
        response.raise_for_status()

        # Conversió de la resposta JSON
        page = response.json()

        # Finalització si no queden registres
        if not page:
            break

        # Incorporació dels registres a la llista general
        elements.extend(page)

        print(f"Downloaded {len(page)} records. Skip: {skip}")

        # Desplaçament a la pàgina següent
        skip += PAGE_SIZE

    return elements


# Execució principal del client
if __name__ == "__main__":

    try:

        # Obtenció de la informació de l'API
        info = get_api_info()

        print("API information:")
        print(info["message"])
        print(f"Total records: {info['total_records']}")

        # Descàrrega de tots els registres
        elements = get_all_elements()

        print(f"Total downloaded records: {len(elements)}")

        # Conversió dels registres a DataFrame
        df = pd.DataFrame(elements)

        print("First five records:")
        print(df.head())

        print("Dataset dimensions:")
        print(df.shape)

    except requests.RequestException as error:

        print(f"Request error: {error}")