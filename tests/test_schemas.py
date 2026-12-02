import pytest

from pydantic import ValidationError

from iris_fastapi_crud.server.schemas import (
    IrisBase,
    IrisCreate,
    IrisResponse
)


# Dades vàlides per a les proves
VALID_FLOWER = {
    "sepal_length_cm": 5.1,
    "sepal_width_cm": 3.5,
    "petal_length_cm": 1.4,
    "petal_width_cm": 0.2,
    "species": "Iris-setosa"
}


# Comprovació del model base
def test_valid_iris_base():

    flower = IrisBase(**VALID_FLOWER)

    assert flower.model_dump() == VALID_FLOWER


# Comprovació del model de creació
def test_valid_iris_create():

    flower = IrisCreate(**VALID_FLOWER)

    assert flower.model_dump() == VALID_FLOWER


# Comprovació del model de resposta
def test_valid_iris_response():

    flower = IrisResponse(id=1, **VALID_FLOWER)

    assert flower.id == 1
    assert flower.model_dump() == {"id": 1, **VALID_FLOWER}


# Comprovació de longituds negatives dels sèpals
def test_negative_sepal_length():

    data = VALID_FLOWER.copy()
    data["sepal_length_cm"] = -5.1

    with pytest.raises(ValidationError):
        IrisCreate(**data)


# Comprovació d'amplades negatives dels sèpals
def test_negative_sepal_width():

    data = VALID_FLOWER.copy()
    data["sepal_width_cm"] = -3.5

    with pytest.raises(ValidationError):
        IrisCreate(**data)


# Comprovació de longituds negatives dels pètals
def test_negative_petal_length():

    data = VALID_FLOWER.copy()
    data["petal_length_cm"] = -1.4

    with pytest.raises(ValidationError):
        IrisCreate(**data)


# Comprovació d'amplades negatives dels pètals
def test_negative_petal_width():

    data = VALID_FLOWER.copy()
    data["petal_width_cm"] = -0.2

    with pytest.raises(ValidationError):
        IrisCreate(**data)


# Comprovació de mesures amb valor zero
def test_zero_measurement():

    data = VALID_FLOWER.copy()
    data["sepal_length_cm"] = 0

    with pytest.raises(ValidationError):
        IrisCreate(**data)


# Comprovació de mesures no numèriques
def test_invalid_measurement_type():

    data = VALID_FLOWER.copy()
    data["sepal_length_cm"] = "invalid"

    with pytest.raises(ValidationError):
        IrisCreate(**data)


# Comprovació de mesures infinites
def test_infinite_measurement():

    data = VALID_FLOWER.copy()
    data["sepal_length_cm"] = float("inf")

    with pytest.raises(ValidationError):
        IrisCreate(**data)


# Comprovació de mesures NaN
def test_nan_measurement():

    data = VALID_FLOWER.copy()
    data["sepal_length_cm"] = float("nan")

    with pytest.raises(ValidationError):
        IrisCreate(**data)


# Comprovació d'espècies incorrectes
def test_invalid_species():

    data = VALID_FLOWER.copy()
    data["species"] = "Iris-unknown"

    with pytest.raises(ValidationError):
        IrisCreate(**data)


# Comprovació de les espècies permeses
@pytest.mark.parametrize("species", [
    "Iris-setosa",
    "Iris-versicolor",
    "Iris-virginica"
])
def test_valid_species(species):

    data = VALID_FLOWER.copy()
    data["species"] = species

    flower = IrisCreate(**data)

    assert flower.species == species


# Comprovació de camps obligatoris inexistents
def test_missing_required_field():

    data = VALID_FLOWER.copy()
    del data["sepal_length_cm"]

    with pytest.raises(ValidationError):
        IrisCreate(**data)


# Comprovació de valors nuls
def test_null_measurement():

    data = VALID_FLOWER.copy()
    data["sepal_length_cm"] = None

    with pytest.raises(ValidationError):
        IrisCreate(**data)


# Comprovació d'identificadors negatius
def test_negative_id():

    with pytest.raises(ValidationError):
        IrisResponse(id=-1, **VALID_FLOWER)


# Comprovació d'identificadors amb valor zero
def test_zero_id():

    with pytest.raises(ValidationError):
        IrisResponse(id=0, **VALID_FLOWER)


# Comprovació d'identificadors decimals
def test_invalid_id_type():

    with pytest.raises(ValidationError):
        IrisResponse(id=1.5, **VALID_FLOWER)


# Comprovació de l'absència de l'identificador
def test_missing_id():

    with pytest.raises(ValidationError):
        IrisResponse(**VALID_FLOWER)