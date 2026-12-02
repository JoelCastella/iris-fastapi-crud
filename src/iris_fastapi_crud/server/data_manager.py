from pathlib import Path

import pandas as pd


# Rutes del projecte
BASE_DIR = Path(__file__).resolve().parent.parent.parent.parent
DATASET_PATH = BASE_DIR / "dataset" / "Iris.csv"


# Càrrega del conjunt de dades
def load_dataset() -> pd.DataFrame:
    """Load the Iris dataset from a CSV file."""

    df = pd.read_csv(DATASET_PATH)

    return df


# Normalització dels noms de les columnes
def normalize_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Normalize Iris dataset column names."""

    df = df.rename(columns={
        "Id": "id",
        "SepalLengthCm": "sepal_length_cm",
        "SepalWidthCm": "sepal_width_cm",
        "PetalLengthCm": "petal_length_cm",
        "PetalWidthCm": "petal_width_cm",
        "Species": "species"
    })

    return df


# Validació de les dades
def validate_dataset(df: pd.DataFrame) -> None:
    """Validate Iris dataset integrity."""

    # Comprovació dels valors nuls
    if df.isnull().any().any():
        raise ValueError("Missing values detected.")

    # Comprovació dels identificadors únics
    if not df["id"].is_unique:
        raise ValueError("Duplicated IDs detected.")

    # Comprovació dels identificadors positius
    if not (df["id"] > 0).all():
        raise ValueError("IDs must be positive.")

    # Columnes que contenen les mesures de les flors
    measurement_columns = [
        "sepal_length_cm",
        "sepal_width_cm",
        "petal_length_cm",
        "petal_width_cm"
    ]

    # Comprovació que totes les mesures són positives
    if not (df[measurement_columns] > 0).all().all():
        raise ValueError("Measurements must be positive.")

    # Llista d'espècies permeses
    allowed_species = [
        "Iris-setosa",
        "Iris-versicolor",
        "Iris-virginica"
    ]

    # Comprovació que totes les espècies són vàlides
    if not df["species"].isin(allowed_species).all():
        raise ValueError("Invalid species detected.")


# Funció general de preparació de les dades
def prepare_dataset() -> pd.DataFrame:
    """Load, normalize and validate the Iris dataset."""

    df = load_dataset()
    df = normalize_columns(df)

    validate_dataset(df)

    return df


# Comprovació del funcionament del mòdul
if __name__ == "__main__":

    df = prepare_dataset()

    print("Dataset prepared successfully.")
    print(f"Total records: {len(df)}")
    print(df.head())