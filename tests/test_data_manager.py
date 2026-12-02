import numpy as np
import pandas as pd
import pytest

from iris_fastapi_crud.server.data_manager import (
    load_dataset,
    normalize_columns,
    validate_dataset,
    prepare_dataset
)


# Comprovació de la càrrega del dataset original
def test_load_dataset():

    df = load_dataset()

    assert isinstance(df, pd.DataFrame)
    assert df.shape == (150, 6)
    assert not df.empty

# Comprovació de la normalització dels noms de les columnes
def test_normalize_columns():

    df = load_dataset()
    df = normalize_columns(df)

    expected_columns = [
        "id",
        "sepal_length_cm",
        "sepal_width_cm",
        "petal_length_cm",
        "petal_width_cm",
        "species"
    ]

    assert df.columns.tolist() == expected_columns
    assert df.shape == (150, 6)


# Comprovació de la preparació completa del conjunt de dades
def test_prepare_dataset():

    df = prepare_dataset()

    assert isinstance(df, pd.DataFrame)
    assert df.shape == (150, 6)
    assert not df.isnull().any().any()
    assert df["id"].is_unique
    assert (df["id"] > 0).all()
    assert df["species"].nunique() == 3


# Comprovació de la detecció d'un conjunt de dades buit
def test_empty_dataset():

    df = pd.DataFrame()

    with pytest.raises(ValueError, match="The dataset is empty."):
        validate_dataset(df)


# Comprovació de la detecció de columnes obligatòries inexistents
def test_missing_columns():

    df = prepare_dataset()

    df = df.drop(columns=["species"])

    with pytest.raises(ValueError, match="Missing required columns"):
        validate_dataset(df)


# Comprovació de la detecció de valors nuls
def test_missing_values():

    df = prepare_dataset()

    df.loc[0, "sepal_length_cm"] = np.nan

    with pytest.raises(ValueError, match="Missing values detected."):
        validate_dataset(df)


# Comprovació de la detecció d'identificadors no enters
def test_invalid_id_type():

    df = prepare_dataset()

    df["id"] = df["id"].astype(float)
    df.loc[0, "id"] = 1.5

    with pytest.raises(ValueError, match="IDs must be integers."):
        validate_dataset(df)

# Comprovació de la detecció d'identificadors duplicats
def test_duplicate_ids():

    df = prepare_dataset()

    df.loc[1, "id"] = df.loc[0, "id"]

    with pytest.raises(ValueError, match="Duplicated IDs detected."):
        validate_dataset(df)


# Comprovació de la detecció d'identificadors negatius
def test_negative_ids():

    df = prepare_dataset()

    df.loc[0, "id"] = -1

    with pytest.raises(ValueError, match="IDs must be positive."):
        validate_dataset(df)


# Comprovació de la detecció de mesures no numèriques
def test_non_numeric_measurements():

    df = prepare_dataset()

    df["sepal_length_cm"] = df["sepal_length_cm"].astype(str)
    df.loc[0, "sepal_length_cm"] = "invalid"

    with pytest.raises(ValueError, match="must contain numeric values"):
        validate_dataset(df)


# Comprovació de la detecció de mesures infinites
def test_non_finite_measurements():

    df = prepare_dataset()

    df.loc[0, "sepal_length_cm"] = np.inf

    with pytest.raises(ValueError, match="Non-finite measurements detected."):
        validate_dataset(df)


# Comprovació de la detecció de mesures negatives
def test_negative_measurements():

    df = prepare_dataset()

    df.loc[0, "petal_length_cm"] = -2.5

    with pytest.raises(ValueError, match="Measurements must be positive."):
        validate_dataset(df)


# Comprovació de la detecció d'espècies incorrectes
def test_invalid_species():

    df = prepare_dataset()

    df.loc[0, "species"] = "Iris-unknown"

    with pytest.raises(ValueError, match="Invalid species detected."):
        validate_dataset(df)