import pandas as pd
import numpy as np
import pytest

from iris_fastapi_crud.server.data_manager import prepare_dataset

from iris_fastapi_crud.client.data_analysis import (
    clean_dataset,
    calculate_statistics,
    calculate_species_statistics,
    MEASUREMENT_COLUMNS
)


# Preparació del conjunt de dades per a cada prova
@pytest.fixture
def dataset():

    return prepare_dataset()


# Comprovació de la neteja d'un conjunt de dades correcte
def test_clean_valid_dataset(dataset):

    result = clean_dataset(dataset)

    assert isinstance(result, pd.DataFrame)
    assert result.shape == (150, 6)
    assert not result.isnull().any().any()
    assert result["id"].is_unique


# Comprovació de l'eliminació de valors nuls
def test_clean_missing_values(dataset):

    dataset.loc[0, "sepal_length_cm"] = np.nan

    result = clean_dataset(dataset)

    assert len(result) == 149
    assert not result.isnull().any().any()
    assert 1 not in result["id"].values


# Comprovació de l'eliminació d'identificadors duplicats
def test_clean_duplicate_ids(dataset):

    dataset.loc[1, "id"] = dataset.loc[0, "id"]

    result = clean_dataset(dataset)

    assert len(result) == 149
    assert result["id"].is_unique


# Comprovació de la neteja de diferents errors simultanis
def test_clean_multiple_errors(dataset):

    dataset.loc[0, "sepal_length_cm"] = np.nan
    dataset.loc[2, "id"] = dataset.loc[1, "id"]

    result = clean_dataset(dataset)

    assert len(result) == 148
    assert not result.isnull().any().any()
    assert result["id"].is_unique


# Comprovació que la neteja no modifica el DataFrame original
def test_clean_preserves_original(dataset):

    dataset.loc[0, "sepal_length_cm"] = np.nan

    original = dataset.copy(deep=True)

    result = clean_dataset(dataset)

    pd.testing.assert_frame_equal(dataset, original)

    assert len(result) == 149


# Comprovació de la reconstrucció dels índexs
def test_clean_reset_index(dataset):

    dataset.loc[0, "sepal_length_cm"] = np.nan

    result = clean_dataset(dataset)

    assert result.index.tolist() == list(range(149))


# Comprovació de la neteja d'un conjunt de dades buit
def test_clean_empty_dataset(dataset):

    empty_dataset = dataset.iloc[0:0].copy()

    result = clean_dataset(empty_dataset)

    assert isinstance(result, pd.DataFrame)
    assert result.empty
    assert result.columns.tolist() == dataset.columns.tolist()


# Comprovació de la neteja quan tots els registres són incorrectes
def test_clean_all_invalid_records(dataset):

    dataset["sepal_length_cm"] = np.nan

    result = clean_dataset(dataset)

    assert result.empty


# Comprovació de l'estructura de les estadístiques generals
def test_calculate_statistics(dataset):

    result = calculate_statistics(dataset)

    assert isinstance(result, pd.DataFrame)
    assert result.shape == (8, 4)
    assert result.columns.tolist() == MEASUREMENT_COLUMNS

    assert result.index.tolist() == [
        "count",
        "mean",
        "std",
        "min",
        "25%",
        "50%",
        "75%",
        "max"
    ]


# Comprovació del nombre de registres analitzats
def test_statistics_count(dataset):

    result = calculate_statistics(dataset)

    assert (result.loc["count"] == 150).all()


# Comprovació de les mitjanes generals
def test_statistics_mean(dataset):

    result = calculate_statistics(dataset)

    assert result.loc["mean", "sepal_length_cm"] == pytest.approx(
        5.8433333333
    )

    assert result.loc["mean", "sepal_width_cm"] == pytest.approx(
        3.054
    )

    assert result.loc["mean", "petal_length_cm"] == pytest.approx(
        3.7586666667
    )

    assert result.loc["mean", "petal_width_cm"] == pytest.approx(
        1.1986666667
    )


# Comprovació dels valors mínims
def test_statistics_minimum(dataset):

    result = calculate_statistics(dataset)

    assert result.loc["min", "sepal_length_cm"] == 4.3
    assert result.loc["min", "sepal_width_cm"] == 2.0
    assert result.loc["min", "petal_length_cm"] == 1.0
    assert result.loc["min", "petal_width_cm"] == 0.1


# Comprovació dels valors màxims
def test_statistics_maximum(dataset):

    result = calculate_statistics(dataset)

    assert result.loc["max", "sepal_length_cm"] == 7.9
    assert result.loc["max", "sepal_width_cm"] == 4.4
    assert result.loc["max", "petal_length_cm"] == 6.9
    assert result.loc["max", "petal_width_cm"] == 2.5


# Comprovació de les estadístiques després de la neteja
def test_statistics_after_cleaning(dataset):

    dataset.loc[0, "sepal_length_cm"] = np.nan

    cleaned_dataset = clean_dataset(dataset)

    result = calculate_statistics(cleaned_dataset)

    assert (result.loc["count"] == 149).all()


# Comprovació de l'estructura de les estadístiques per espècie
def test_calculate_species_statistics(dataset):

    result = calculate_species_statistics(dataset)

    assert isinstance(result, pd.DataFrame)
    assert result.shape == (3, 4)
    assert result.columns.tolist() == MEASUREMENT_COLUMNS

    assert set(result.index) == {
        "Iris-setosa",
        "Iris-versicolor",
        "Iris-virginica"
    }


# Comprovació de les mitjanes de longitud dels sèpals
@pytest.mark.parametrize("species, expected_mean", [
    ("Iris-setosa", 5.006),
    ("Iris-versicolor", 5.936),
    ("Iris-virginica", 6.588)
])
def test_species_sepal_length(dataset, species, expected_mean):

    result = calculate_species_statistics(dataset)

    assert result.loc[
        species, "sepal_length_cm"
    ] == pytest.approx(expected_mean)


# Comprovació de les mitjanes d'amplada dels pètals
@pytest.mark.parametrize("species, expected_mean", [
    ("Iris-setosa", 0.244),
    ("Iris-versicolor", 1.326),
    ("Iris-virginica", 2.026)
])
def test_species_petal_width(dataset, species, expected_mean):

    result = calculate_species_statistics(dataset)

    assert result.loc[
        species, "petal_width_cm"
    ] == pytest.approx(expected_mean)


# Comprovació de les estadístiques amb una única espècie
def test_statistics_single_species(dataset):

    filtered_dataset = dataset[
        dataset["species"] == "Iris-setosa"
    ]

    result = calculate_species_statistics(filtered_dataset)

    assert result.shape == (1, 4)
    assert result.index.tolist() == ["Iris-setosa"]


# Comprovació que les estadístiques no modifiquen les dades originals
def test_statistics_preserve_original(dataset):

    original = dataset.copy(deep=True)

    calculate_statistics(dataset)
    calculate_species_statistics(dataset)

    pd.testing.assert_frame_equal(dataset, original)