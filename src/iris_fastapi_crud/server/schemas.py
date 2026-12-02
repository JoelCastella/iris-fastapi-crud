from typing import Literal

from pydantic import BaseModel, Field


# Definició de les espècies permeses
IrisSpecies = Literal[
    "Iris-setosa",
    "Iris-versicolor",
    "Iris-virginica"
]


# Model base amb els camps comuns de les flors
class IrisBase(BaseModel):

    sepal_length_cm: float = Field(
        gt=0,
        allow_inf_nan=False,
        description="Sepal length in centimeters"
    )

    sepal_width_cm: float = Field(
        gt=0,
        allow_inf_nan=False,
        description="Sepal width in centimeters"
    )

    petal_length_cm: float = Field(
        gt=0,
        allow_inf_nan=False,
        description="Petal length in centimeters"
    )

    petal_width_cm: float = Field(
        gt=0,
        allow_inf_nan=False,
        description="Petal width in centimeters"
    )

    species: IrisSpecies


# Model per a la creació de noves flors
class IrisCreate(IrisBase):
    pass


# Model de resposta amb l'identificador de la flor
class IrisResponse(IrisBase):

    id: int = Field(
        gt=0,
        description="Unique flower identifier"
    )