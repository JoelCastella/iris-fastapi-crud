import pytest

from fastapi.testclient import TestClient

from iris_fastapi_crud.server import main as server
from iris_fastapi_crud.server.data_manager import prepare_dataset


# Dades vàlides per a les proves
VALID_FLOWER = {
    "sepal_length_cm": 5.5,
    "sepal_width_cm": 3.2,
    "petal_length_cm": 1.5,
    "petal_width_cm": 0.3,
    "species": "Iris-setosa"
}


# Preparació d'un client independent per a cada prova
@pytest.fixture
def client(monkeypatch):

    df = prepare_dataset()

    monkeypatch.setattr(server, "df", df)
    monkeypatch.setattr(server, "next_id", int(df["id"].max()) + 1)

    with TestClient(server.app) as test_client:
        yield test_client


# Comprovació de l'endpoint principal
def test_root(client):

    response = client.get("/")

    assert response.status_code == 200

    data = response.json()

    assert data["message"] == "Welcome to the Iris Dataset API"
    assert data["total_records"] == 150
    assert data["documentation"] == "/docs"


# Comprovació de la documentació Swagger
def test_documentation(client):

    response = client.get("/docs")

    assert response.status_code == 200


# Comprovació de l'especificació OpenAPI
def test_openapi(client):

    response = client.get("/openapi.json")

    assert response.status_code == 200
    assert response.json()["info"]["title"] == "Iris Dataset API"


# Comprovació de la consulta general de flors
def test_get_elements(client):

    response = client.get("/elements")

    assert response.status_code == 200

    data = response.json()

    assert isinstance(data, list)
    assert len(data) == 10
    assert data[0]["id"] == 1


# Comprovació de la consulta d'una flor existent
def test_get_element(client):

    response = client.get("/elements/1")

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == 1
    assert data["species"] == "Iris-setosa"
    assert data["sepal_length_cm"] == 5.1


# Comprovació de la consulta d'una flor inexistent
def test_get_nonexistent_element(client):

    response = client.get("/elements/999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Flower not found"


# Comprovació d'un identificador amb format incorrecte
def test_get_invalid_id(client):

    response = client.get("/elements/invalid")

    assert response.status_code == 422


# Comprovació del límit de registres
def test_pagination_limit(client):

    response = client.get("/elements", params={"limit": 5})

    assert response.status_code == 200
    assert len(response.json()) == 5


# Comprovació del desplaçament de la paginació
def test_pagination_skip(client):

    response = client.get("/elements", params={
        "skip": 10,
        "limit": 5
    })

    assert response.status_code == 200

    data = response.json()

    assert len(data) == 5
    assert data[0]["id"] == 11
    assert data[-1]["id"] == 15


# Comprovació de l'última pàgina
def test_pagination_last_page(client):

    response = client.get("/elements", params={
        "skip": 140,
        "limit": 20
    })

    assert response.status_code == 200

    data = response.json()

    assert len(data) == 10
    assert data[-1]["id"] == 150


# Comprovació d'una pàgina sense registres
def test_pagination_empty_page(client):

    response = client.get("/elements", params={
        "skip": 150,
        "limit": 10
    })

    assert response.status_code == 200
    assert response.json() == []


# Comprovació d'un desplaçament negatiu
def test_invalid_skip(client):

    response = client.get("/elements", params={"skip": -1})

    assert response.status_code == 422


# Comprovació de límits de paginació incorrectes
@pytest.mark.parametrize("limit", [0, -1, 101])
def test_invalid_limit(client, limit):

    response = client.get("/elements", params={"limit": limit})

    assert response.status_code == 422


# Comprovació de la descàrrega completa mitjançant paginació
def test_complete_pagination(client):

    elements = []
    skip = 0
    limit = 25

    while True:

        response = client.get("/elements", params={
            "skip": skip,
            "limit": limit
        })

        assert response.status_code == 200

        page = response.json()

        if not page:
            break

        elements.extend(page)
        skip += len(page)

    ids = [element["id"] for element in elements]

    assert len(elements) == 150
    assert len(set(ids)) == 150
    assert ids == list(range(1, 151))


# Comprovació de la cerca parcial per espècie
def test_search_species(client):

    response = client.get("/elements", params={
        "search": "setosa",
        "limit": 100
    })

    assert response.status_code == 200

    data = response.json()

    assert len(data) == 50
    assert all(
        flower["species"] == "Iris-setosa"
        for flower in data
    )


# Comprovació de la cerca sense distingir majúscules
def test_search_case_insensitive(client):

    response = client.get("/elements", params={
        "search": "SETOSA",
        "limit": 100
    })

    assert response.status_code == 200
    assert len(response.json()) == 50


# Comprovació d'una cerca sense coincidències
def test_search_no_results(client):

    response = client.get("/elements", params={
        "search": "unknown"
    })

    assert response.status_code == 200
    assert response.json() == []


# Comprovació que la cerca no interpreta expressions regulars
def test_search_literal(client):

    response = client.get("/elements", params={
        "search": ".*"
    })

    assert response.status_code == 200
    assert response.json() == []


# Comprovació del filtre per espècie
@pytest.mark.parametrize("species", [
    "Iris-setosa",
    "Iris-versicolor",
    "Iris-virginica"
])
def test_filter_species(client, species):

    response = client.get("/elements", params={
        "species": species,
        "limit": 100
    })

    assert response.status_code == 200

    data = response.json()

    assert len(data) == 50
    assert all(
        flower["species"] == species
        for flower in data
    )


# Comprovació d'un filtre amb una espècie incorrecta
def test_invalid_species_filter(client):

    response = client.get("/elements", params={
        "species": "Iris-unknown"
    })

    assert response.status_code == 422


# Comprovació del filtre per longitud mínima del sèpal
def test_filter_min_sepal_length(client):

    response = client.get("/elements", params={
        "min_sepal_length": 7.0,
        "limit": 100
    })

    assert response.status_code == 200

    data = response.json()

    assert len(data) > 0
    assert all(
        flower["sepal_length_cm"] >= 7.0
        for flower in data
    )


# Comprovació de longituds mínimes incorrectes
@pytest.mark.parametrize("length", [0, -1])
def test_invalid_min_sepal_length(client, length):

    response = client.get("/elements", params={
        "min_sepal_length": length
    })

    assert response.status_code == 422


# Comprovació de la combinació de filtres i paginació
def test_combined_filters(client):

    response = client.get("/elements", params={
        "search": "virginica",
        "species": "Iris-virginica",
        "min_sepal_length": 7.0,
        "skip": 0,
        "limit": 5
    })

    assert response.status_code == 200

    data = response.json()

    assert len(data) == 5

    assert all(
        flower["species"] == "Iris-virginica"
        and flower["sepal_length_cm"] >= 7.0
        for flower in data
    )


# Comprovació de la creació d'una flor
def test_create_element(client):

    response = client.post("/elements", json=VALID_FLOWER)

    assert response.status_code == 201

    data = response.json()

    assert data == {"id": 151, **VALID_FLOWER}

    response = client.get("/elements/151")

    assert response.status_code == 200
    assert response.json() == data

    response = client.get("/")

    assert response.json()["total_records"] == 151


# Comprovació de la creació amb mesures incorrectes
def test_create_invalid_measurement(client):

    data = VALID_FLOWER.copy()
    data["sepal_length_cm"] = -5.5

    response = client.post("/elements", json=data)

    assert response.status_code == 422
    assert client.get("/").json()["total_records"] == 150


# Comprovació de la creació amb una espècie incorrecta
def test_create_invalid_species(client):

    data = VALID_FLOWER.copy()
    data["species"] = "Iris-unknown"

    response = client.post("/elements", json=data)

    assert response.status_code == 422
    assert client.get("/").json()["total_records"] == 150


# Comprovació de la creació sense un camp obligatori
def test_create_missing_field(client):

    data = VALID_FLOWER.copy()
    del data["petal_width_cm"]

    response = client.post("/elements", json=data)

    assert response.status_code == 422
    assert client.get("/").json()["total_records"] == 150


# Comprovació de l'assignació consecutiva d'identificadors
def test_create_consecutive_ids(client):

    first_response = client.post("/elements", json=VALID_FLOWER)
    second_response = client.post("/elements", json=VALID_FLOWER)

    assert first_response.status_code == 201
    assert second_response.status_code == 201

    assert first_response.json()["id"] == 151
    assert second_response.json()["id"] == 152

    assert client.get("/").json()["total_records"] == 152


# Comprovació de l'actualització d'una flor
def test_update_element(client):

    data = VALID_FLOWER.copy()
    data["sepal_length_cm"] = 6.5

    response = client.put("/elements/1", json=data)

    assert response.status_code == 200
    assert response.json() == {"id": 1, **data}

    response = client.get("/elements/1")

    assert response.status_code == 200
    assert response.json() == {"id": 1, **data}

    assert client.get("/").json()["total_records"] == 150


# Comprovació de l'actualització d'una flor inexistent
def test_update_nonexistent_element(client):

    response = client.put("/elements/999", json=VALID_FLOWER)

    assert response.status_code == 404
    assert response.json()["detail"] == "Flower not found"


# Comprovació de l'actualització amb mesures incorrectes
def test_update_invalid_measurement(client):

    original = client.get("/elements/1").json()

    data = VALID_FLOWER.copy()
    data["petal_length_cm"] = -1.5

    response = client.put("/elements/1", json=data)

    assert response.status_code == 422
    assert client.get("/elements/1").json() == original


# Comprovació de l'actualització amb una espècie incorrecta
def test_update_invalid_species(client):

    original = client.get("/elements/1").json()

    data = VALID_FLOWER.copy()
    data["species"] = "Iris-unknown"

    response = client.put("/elements/1", json=data)

    assert response.status_code == 422
    assert client.get("/elements/1").json() == original


# Comprovació de l'actualització sense un camp obligatori
def test_update_missing_field(client):

    original = client.get("/elements/1").json()

    data = VALID_FLOWER.copy()
    del data["species"]

    response = client.put("/elements/1", json=data)

    assert response.status_code == 422
    assert client.get("/elements/1").json() == original


# Comprovació de l'eliminació d'una flor
def test_delete_element(client):

    response = client.delete("/elements/1")

    assert response.status_code == 200

    data = response.json()

    assert data["message"] == "Flower deleted successfully"
    assert data["id"] == 1

    assert client.get("/elements/1").status_code == 404
    assert client.get("/").json()["total_records"] == 149


# Comprovació de l'eliminació d'una flor inexistent
def test_delete_nonexistent_element(client):

    response = client.delete("/elements/999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Flower not found"

    assert client.get("/").json()["total_records"] == 150


# Comprovació de l'eliminació repetida d'una flor
def test_delete_element_twice(client):

    first_response = client.delete("/elements/1")
    second_response = client.delete("/elements/1")

    assert first_response.status_code == 200
    assert second_response.status_code == 404

    assert client.get("/").json()["total_records"] == 149


# Comprovació que els identificadors eliminats no es reutilitzen
def test_deleted_id_not_reused(client):

    first_response = client.post("/elements", json=VALID_FLOWER)

    assert first_response.status_code == 201

    first_id = first_response.json()["id"]

    delete_response = client.delete(f"/elements/{first_id}")

    assert delete_response.status_code == 200

    second_response = client.post("/elements", json=VALID_FLOWER)

    assert second_response.status_code == 201

    second_id = second_response.json()["id"]

    assert first_id == 151
    assert second_id == 152


# Comprovació del cicle complet d'operacions CRUD
def test_complete_crud_cycle(client):

    # Creació de la flor
    response = client.post("/elements", json=VALID_FLOWER)

    assert response.status_code == 201

    flower_id = response.json()["id"]

    # Consulta de la flor
    response = client.get(f"/elements/{flower_id}")

    assert response.status_code == 200
    assert response.json() == {"id": flower_id, **VALID_FLOWER}

    # Actualització de la flor
    updated_flower = VALID_FLOWER.copy()
    updated_flower["sepal_length_cm"] = 6.5

    response = client.put(
        f"/elements/{flower_id}",
        json=updated_flower
    )

    assert response.status_code == 200
    assert response.json() == {"id": flower_id, **updated_flower}

    # Comprovació de l'actualització
    response = client.get(f"/elements/{flower_id}")

    assert response.status_code == 200
    assert response.json() == {"id": flower_id, **updated_flower}

    # Eliminació de la flor
    response = client.delete(f"/elements/{flower_id}")

    assert response.status_code == 200

    # Comprovació de l'eliminació
    response = client.get(f"/elements/{flower_id}")

    assert response.status_code == 404

    # Comprovació del nombre final de registres
    assert client.get("/").json()["total_records"] == 150