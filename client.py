import requests
import pandas as pd
import matplotlib.pyplot as plt

from pathlib import Path


# Configuració del client
BASE_URL = "http://127.0.0.1:8000"
TIMEOUT = 10
PAGE_SIZE = 25

# Configuració de les rutes de sortida
BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "output"
DASHBOARD_PATH = OUTPUT_DIR / "dashboard.png"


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


# Funció per netejar les dades rebudes de l'API
def clean_dataset(df: pd.DataFrame) -> pd.DataFrame:

    # Còpia del DataFrame original
    result = df.copy()

    # Nombre de registres abans de la neteja
    initial_records = len(result)

    # Eliminació dels registres amb valors nuls
    result = result.dropna()

    # Eliminació dels identificadors duplicats
    result = result.drop_duplicates(subset=["id"])

    # Reconstrucció dels índexs
    result = result.reset_index(drop=True)

    # Nombre de registres després de la neteja
    final_records = len(result)

    print(f"Initial records: {initial_records}")
    print(f"Cleaned records: {final_records}")
    print(f"Removed records: {initial_records - final_records}")

    return result


# Funció per obtenir les estadístiques generals
def calculate_statistics(df: pd.DataFrame) -> pd.DataFrame:

    # Selecció de les columnes numèriques d'interès
    measurement_columns = [
        "sepal_length_cm",
        "sepal_width_cm",
        "petal_length_cm",
        "petal_width_cm"
    ]

    # Càlcul de les estadístiques
    statistics = df[measurement_columns].describe()

    return statistics

# Funció per calcular les mesures mitjanes per espècie
def calculate_species_statistics(df: pd.DataFrame) -> pd.DataFrame:

    # Selecció de les columnes que volem analitzar
    measurement_columns = [
        "sepal_length_cm",
        "sepal_width_cm",
        "petal_length_cm",
        "petal_width_cm"
    ]

    # Agrupació per espècie i càlcul de les mitjanes
    statistics = df.groupby("species")[measurement_columns].mean()

    return statistics

# Funció per generar el dashboard del conjunt de dades
def generate_dashboard(
    df: pd.DataFrame,
    species_statistics: pd.DataFrame
) -> None:

    # Creació del directori de sortida
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    # Creació de la figura amb dos gràfics
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))

    # Títol general del dashboard
    fig.suptitle("Iris Dataset Analysis", fontsize=18)

    # GRÀFIC 1: Comparació de les mesures mitjanes
    species_statistics.plot(
        kind="bar",
        ax=axes[0],
        rot=0
    )

    axes[0].set_title("Average Measurements by Species")
    axes[0].set_xlabel("Species")
    axes[0].set_ylabel("Measurement (cm)")
    axes[0].legend(title="Measurements")
    axes[0].grid(axis="y", alpha=0.3)

    # GRÀFIC 2: Relació entre les mesures dels pètals
    for species, group in df.groupby("species"):

        axes[1].scatter(
            group["petal_length_cm"],
            group["petal_width_cm"],
            label=species,
            alpha=0.7
        )

    axes[1].set_title("Petal Length vs Petal Width")
    axes[1].set_xlabel("Petal length (cm)")
    axes[1].set_ylabel("Petal width (cm)")
    axes[1].legend(title="Species")
    axes[1].grid(alpha=0.3)

    # Ajustament de la distribució dels gràfics
    fig.tight_layout()

    # Exportació del dashboard
    fig.savefig(DASHBOARD_PATH, dpi=300)

    print(f"\nDashboard saved to: {DASHBOARD_PATH}")

    # Visualització del dashboard
    plt.show()

    # Alliberament dels recursos
    plt.close(fig)

# Execució principal del client
if __name__ == "__main__":

    try:

        # Obtenció de la informació de l'API
        info = get_api_info()

        print("\nAPI information:")
        print(info["message"])
        print(f"Total records: {info['total_records']}")

        # Descàrrega de tots els registres
        elements = get_all_elements()

        print(f"\nTotal downloaded records: {len(elements)}")

        # Conversió dels registres a DataFrame
        df = pd.DataFrame(elements)

        # Neteja del conjunt de dades
        print("\nDataset cleaning:")
        df = clean_dataset(df)

        # Visualització dels primers registres
        print("\nFirst five records:")
        print(df.head())

        # Dimensions del conjunt de dades
        print("\nDataset dimensions:")
        print(df.shape)

        # Càlcul de les estadístiques generals
        statistics = calculate_statistics(df)

        print("\nGeneral statistics:")
        print(statistics)

        # Càlcul de les estadístiques per espècie
        species_statistics = calculate_species_statistics(df)

        print("\nStatistics by species:")
        print(species_statistics)

        # Generació del dashboard
        generate_dashboard(df, species_statistics)

    except requests.RequestException as error:

        print(f"Request error: {error}")