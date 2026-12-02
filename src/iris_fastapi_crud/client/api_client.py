import requests


# Configuració de la connexió amb l'API
BASE_URL = "http://127.0.0.1:8000"
TIMEOUT = 10
PAGE_SIZE = 25


# Funció per obtenir informació general de l'API
def get_api_info() -> dict:
    """Retrieve general information about the API."""

    response = requests.get(
        BASE_URL,
        timeout=TIMEOUT
    )

    response.raise_for_status()

    return response.json()


# Funció per descarregar tots els registres de l'API
def get_all_elements() -> list[dict]:
    """Retrieve all records using automatic pagination."""

    elements = []
    skip = 0

    while True:

        # Configuració dels paràmetres de paginació
        params = {
            "skip": skip,
            "limit": PAGE_SIZE
        }

        # Petició HTTP al servidor
        response = requests.get(
            f"{BASE_URL}/elements",
            params=params,
            timeout=TIMEOUT
        )

        # Comprovació d'errors HTTP
        response.raise_for_status()

        # Conversió de la resposta JSON
        page = response.json()

        # Finalització si no queden registres
        if not page:
            break

        # Incorporació dels registres a la llista general
        elements.extend(page)

        print(f"Downloaded {len(page)} records. Skip: {skip}")

        # Desplaçament a la pàgina següent
        skip += len(page)

    return elements


# Funció per crear una nova flor
def create_flower(flower: dict) -> dict:
    """Create a new flower through the API."""

    response = requests.post(
        f"{BASE_URL}/elements",
        json=flower,
        timeout=TIMEOUT
    )

    response.raise_for_status()

    # Comprovació del codi de resposta
    if response.status_code != 201:
        raise ValueError("Expected HTTP status code 201.")

    return response.json()


# Funció per eliminar una flor
def delete_flower(flower_id: int) -> dict:
    """Delete a flower by its identifier."""

    response = requests.delete(
        f"{BASE_URL}/elements/{flower_id}",
        timeout=TIMEOUT
    )

    response.raise_for_status()

    # Comprovació del codi de resposta
    if response.status_code != 200:
        raise ValueError("Expected HTTP status code 200.")

    return response.json()


# Funció per comprovar les operacions POST i DELETE
def test_crud_operations() -> None:
    """Test flower creation and deletion through the API."""

    print("\nCRUD operations test:")

    # Nombre de registres abans de les proves
    initial_records = get_api_info()["total_records"]

    # Registre temporal de prova
    test_flower = {
        "sepal_length_cm": 5.5,
        "sepal_width_cm": 3.2,
        "petal_length_cm": 1.5,
        "petal_width_cm": 0.3,
        "species": "Iris-setosa"
    }

    # Creació del registre temporal
    created_flower = create_flower(test_flower)
    flower_id = created_flower["id"]

    try:

        print("\nCreated flower:")
        print(created_flower)

        # Comprovació del nombre de registres
        current_records = get_api_info()["total_records"]

        if current_records != initial_records + 1:
            raise ValueError("Unexpected record count after creation.")

        print("POST test passed.")

    finally:

        # Eliminació del registre temporal
        deleted_flower = delete_flower(flower_id)

        print("\nDeleted flower:")
        print(deleted_flower)

    # Comprovació del nombre final de registres
    final_records = get_api_info()["total_records"]

    if final_records != initial_records:
        raise ValueError("Unexpected record count after deletion.")

    print("DELETE test passed.")
    print(f"Initial records: {initial_records}")
    print(f"Final records: {final_records}")
    print("CRUD operations completed successfully.")