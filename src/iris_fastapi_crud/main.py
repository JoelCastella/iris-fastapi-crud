from fastapi import FastAPI, HTTPException, Query
from typing import Literal

from iris_fastapi_crud.data_manager import prepare_dataset
from iris_fastapi_crud.schemas import IrisCreate, IrisResponse


# Inicialització de l'aplicació
app = FastAPI(
    title="Iris Dataset API",
    description="RESTful API for managing and analyzing the Iris dataset",
    version="0.1.0"
)


# Càrrega i preparació del conjunt de dades
df = prepare_dataset()


# Endpoint principal de l'API
@app.get("/")
def root():

    return {
        "message": "Welcome to the Iris Dataset API",
        "total_records": len(df),
        "documentation": "/docs"
    }


# Endpoint per consultar les flors amb cerca, filtres i paginació
@app.get("/elements", response_model=list[IrisResponse])
def get_elements(

    search: str | None = Query(
        default=None,
        description="Search flowers by species name"
    ),

    species: Literal[
        "Iris-setosa",
        "Iris-versicolor",
        "Iris-virginica"
    ] | None = Query(default=None),

    min_sepal_length: float | None = Query(
        default=None,
        gt=0
    ),

    skip: int = Query(
        default=0,
        ge=0
    ),

    limit: int = Query(
        default=10,
        ge=1,
        le=100
    )
):

    # Còpia del conjunt de dades original
    result = df.copy()

    # Cerca parcial pel nom de l'espècie
    if search is not None:

        result = result[result["species"].str.contains(
            search,
            case=False,
            regex=False,
            na=False
        )]

    # Filtre exacte per espècie
    if species is not None:

        result = result[result["species"] == species]

    # Filtre per longitud mínima del sèpal
    if min_sepal_length is not None:

        result = result[
            result["sepal_length_cm"] >= min_sepal_length
        ]

    # Aplicació de la paginació
    result = result.iloc[skip:skip+limit]

    # Conversió dels resultats a una llista de diccionaris
    return result.to_dict(orient="records")


# Endpoint per consultar una flor per identificador
@app.get("/elements/{id}", response_model=IrisResponse)
def get_element(id: int):

    # Cerca de la flor mitjançant l'identificador
    result = df[df["id"] == id]

    # Comprovació de l'existència de la flor
    if result.empty:

        raise HTTPException(
            status_code=404,
            detail="Flower not found"
        )

    # Conversió del registre a diccionari
    return result.iloc[0].to_dict()