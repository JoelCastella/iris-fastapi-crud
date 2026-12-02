import pandas as pd
import requests

from .api_client import (
    get_api_info,
    get_all_elements,
    test_crud_operations
)

from .data_analysis import (
    clean_dataset,
    calculate_statistics,
    calculate_species_statistics
)

from .visualization import generate_dashboard


# Funció principal del client
def main() -> None:
    """Run the API client, data analysis and visualization."""

    # Obtenció de la informació de l'API
    info = get_api_info()

    print("\nAPI information:")
    print(info["message"])
    print(f"Total records: {info['total_records']}")

    # Descàrrega de tots els registres
    elements = get_all_elements()

    print(f"\nTotal downloaded records: {len(elements)}")

    # Comprovació de l'existència de registres
    if not elements:
        print("No records available for analysis.")
        return

    # Conversió dels registres a DataFrame
    df = pd.DataFrame(elements)

    # Neteja del conjunt de dades
    print("\nDataset cleaning:")
    df = clean_dataset(df)

    # Comprovació de l'existència de dades vàlides
    if df.empty:
        print("No valid records available for analysis.")
        return

    # Visualització dels primers registres
    print("\nFirst five records:")
    print(df.head())

    # Dimensions del conjunt de dades
    print("\nDataset dimensions:")
    print(df.shape)

    # Càlcul de les estadístiques generals
    statistics = calculate_statistics(df)

    print("\nGeneral statistics:")
    print(statistics.to_string())

    # Càlcul de les estadístiques per espècie
    species_statistics = calculate_species_statistics(df)

    print("\nStatistics by species:")
    print(species_statistics.to_string())

    # Comprovació de les operacions POST i DELETE
    test_crud_operations()

    # Generació del dashboard
    generate_dashboard(df, species_statistics)

    print("\nClient execution completed successfully.")


# Funció d'entrada amb gestió d'errors
def cli() -> None:
    """Run the client and handle execution errors."""

    try:

        main()

    except requests.RequestException as error:

        print(f"Request error: {error}")
        raise SystemExit(1)

    except ValueError as error:

        print(f"Data error: {error}")
        raise SystemExit(1)


# Punt d'entrada del programa
if __name__ == "__main__":

    cli()