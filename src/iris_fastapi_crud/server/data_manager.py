from pathlib import Path
from typing import get_args

import numpy as np
import pandas as pd

from .schemas import IrisSpecies


# Rutes del projecte
BASE_DIR = Path(__file__).resolve().parent.parent.parent.parent
DATASET_PATH = BASE_DIR / "dataset" / "Iris.csv"


# Columnes que contenen les mesures de les flors
MEASUREMENT_COLUMNS = [
    "sepal_length_cm",
    "sepal_width_cm",
    "petal_length_cm",
    "petal_width_cm"
]


# Columnes obligatòries del conjunt de dades
REQUIRED_COLUMNS = [
    "id",
    *MEASUREMENT_COLUMNS,
    "species"
]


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

    # Comprovació que el conjunt de dades no estigui buit
    if df.empty:
        raise ValueError("The dataset is empty.")

    # Comprovació de les columnes obligatòries
    missing_columns = set(REQUIRED_COLUMNS) - set(df.columns)

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {sorted(missing_columns)}"
        )

    # Comprovació dels valors nuls
    if df.isnull().any().any():
        raise ValueError("Missing values detected.")

    # Comprovació del tipus dels identificadors
    if not pd.api.types.is_integer_dtype(df["id"]):
        raise ValueError("IDs must be integers.")

    # Comprovació dels identificadors únics
    if not df["id"].is_unique:
        raise ValueError("Duplicated IDs detected.")

    # Comprovació dels identificadors positius
    if not (df["id"] > 0).all():
        raise ValueError("IDs must be positive.")

    # Comprovació del tipus de les mesures
    for column in MEASUREMENT_COLUMNS:

        if not pd.api.types.is_numeric_dtype(df[column]):
            raise ValueError(
                f"Column '{column}' must contain numeric values."
            )

    # Comprovació que totes les mesures són finites
    if not np.isfinite(df[MEASUREMENT_COLUMNS].to_numpy()).all():
        raise ValueError("Non-finite measurements detected.")

    # Comprovació que totes les mesures són positives
    if not (df[MEASUREMENT_COLUMNS] > 0).all().all():
        raise ValueError("Measurements must be positive.")

    # Obtenció de les espècies permeses
    allowed_species = get_args(IrisSpecies)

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