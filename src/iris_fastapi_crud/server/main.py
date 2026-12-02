import pandas as pd
import uvicorn

from fastapi import FastAPI, HTTPException, Query

from .data_manager import prepare_dataset
from .schemas import IrisCreate, IrisResponse, IrisSpecies


# Inicialització de l'aplicació
app = FastAPI(
    title="Iris Dataset API",
    description="RESTful API for managing and analyzing the Iris dataset",
    version="0.1.0"
)


# Càrrega i preparació del conjunt de dades
df = prepare_dataset()

# Inicialització del següent identificador disponible
next_id = int(df["id"].max()) + 1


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
    species: IrisSpecies | None = Query(
        default=None
    ),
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
    result = result.iloc[skip:skip + limit]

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


# Endpoint per crear una nova flor
@app.post(
    "/elements",
    response_model=IrisResponse,
    status_code=201
)
def create_element(flower: IrisCreate):

    global df, next_id

    # Conversió de les dades rebudes a diccionari
    new_flower = flower.model_dump()

    # Assignació de l'identificador
    new_flower["id"] = next_id

    # Conversió del nou registre a DataFrame
    new_row = pd.DataFrame([new_flower])

    # Incorporació del nou registre al conjunt de dades
    df = pd.concat(
        [df, new_row],
        ignore_index=True
    )

    # Increment del següent identificador
    next_id += 1

    # Retorn de la flor creada
    return new_flower


# Endpoint per actualitzar una flor per identificador
@app.put(
    "/elements/{id}",
    response_model=IrisResponse,
    status_code=200
)
def update_element(id: int, flower: IrisCreate):

    # Cerca de la flor mitjançant l'identificador
    result = df[df["id"] == id]

    # Comprovació de l'existència de la flor
    if result.empty:

        raise HTTPException(
            status_code=404,
            detail="Flower not found"
        )

    # Conversió de les noves dades a diccionari
    updated_flower = flower.model_dump()

    # Actualització dels camps de la flor
    for column, value in updated_flower.items():

        df.loc[df["id"] == id, column] = value

    # Incorporació de l'identificador a la resposta
    updated_flower["id"] = id

    # Retorn de la flor actualitzada
    return updated_flower


# Endpoint per eliminar una flor per identificador
@app.delete("/elements/{id}", status_code=200)
def delete_element(id: int):

    global df

    # Cerca de la flor mitjançant l'identificador
    result = df[df["id"] == id]

    # Comprovació de l'existència de la flor
    if result.empty:

        raise HTTPException(
            status_code=404,
            detail="Flower not found"
        )

    # Eliminació del registre i reconstrucció dels índexs
    df = df[df["id"] != id].reset_index(drop=True)

    # Confirmació de l'eliminació
    return {
        "message": "Flower deleted successfully",
        "id": id
    }


# Funció principal per iniciar el servidor
def main() -> None:
    """Start the Iris Dataset API server."""

    uvicorn.run(
        app,
        host="127.0.0.1",
        port=8000
    )


# Punt d'entrada del programa
if __name__ == "__main__":

    main()