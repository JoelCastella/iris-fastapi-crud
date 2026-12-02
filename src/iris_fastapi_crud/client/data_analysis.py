import pandas as pd


# Columnes que contenen les mesures de les flors
MEASUREMENT_COLUMNS = [
    "sepal_length_cm",
    "sepal_width_cm",
    "petal_length_cm",
    "petal_width_cm"
]


# Funció per netejar les dades rebudes de l'API
def clean_dataset(df: pd.DataFrame) -> pd.DataFrame:
    """Remove missing values and duplicated identifiers."""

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
    """Calculate descriptive statistics for flower measurements."""

    # Càlcul de les estadístiques
    statistics = df[MEASUREMENT_COLUMNS].describe()

    return statistics


# Funció per calcular les mesures mitjanes per espècie
def calculate_species_statistics(df: pd.DataFrame) -> pd.DataFrame:
    """Calculate average measurements grouped by species."""

    # Agrupació per espècie i càlcul de les mitjanes
    statistics = df.groupby("species")[MEASUREMENT_COLUMNS].mean()

    return statistics