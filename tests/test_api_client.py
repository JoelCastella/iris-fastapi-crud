from unittest.mock import Mock, patch

import pytest
import requests

from iris_fastapi_crud.client import api_client


# Dades vàlides per a les proves
VALID_FLOWER = {
    "sepal_length_cm": 5.5,
    "sepal_width_cm": 3.2,
    "petal_length_cm": 1.5,
    "petal_width_cm": 0.3,
    "species": "Iris-setosa"
}


# Funció auxiliar per simular respostes HTTP
def create_mock_response(data, status_code=200):

    response = Mock()

    response.status_code = status_code
    response.json.return_value = data

    return response


# Comprovació de l'obtenció de la informació de l'API
def test_get_api_info():

    expected_data = {
        "message": "Welcome to the Iris Dataset API",
        "total_records": 150,
        "documentation": "/docs"
    }

    with patch.object(api_client.requests, "get") as mock_get:

        mock_get.return_value = create_mock_response(expected_data)

        result = api_client.get_api_info()

        assert result == expected_data

        mock_get.assert_called_once_with(
            api_client.BASE_URL,
            timeout=api_client.TIMEOUT
        )

        mock_get.return_value.raise_for_status.assert_called_once()


# Comprovació de la descàrrega completa mitjançant paginació
def test_get_all_elements():

    elements = [
        {"id": i, **VALID_FLOWER}
        for i in range(1, 151)
    ]

    pages = [
        create_mock_response(elements[i:i + 25])
        for i in range(0, 150, 25)
    ]

    pages.append(create_mock_response([]))

    with patch.object(api_client.requests, "get") as mock_get:

        mock_get.side_effect = pages

        result = api_client.get_all_elements()

        assert result == elements
        assert len(result) == 150
        assert mock_get.call_count == 7


# Comprovació dels paràmetres de paginació
def test_pagination_parameters():

    with patch.object(api_client.requests, "get") as mock_get:

        mock_get.side_effect = [
            create_mock_response([{"id": 1}, {"id": 2}]),
            create_mock_response([{"id": 3}]),
            create_mock_response([])
        ]

        result = api_client.get_all_elements()

        assert len(result) == 3

        calls = mock_get.call_args_list

        assert calls[0].kwargs["params"] == {
            "skip": 0,
            "limit": api_client.PAGE_SIZE
        }

        assert calls[1].kwargs["params"] == {
            "skip": 2,
            "limit": api_client.PAGE_SIZE
        }

        assert calls[2].kwargs["params"] == {
            "skip": 3,
            "limit": api_client.PAGE_SIZE
        }


# Comprovació d'una API sense registres
def test_get_empty_dataset():

    with patch.object(api_client.requests, "get") as mock_get:

        mock_get.return_value = create_mock_response([])

        result = api_client.get_all_elements()

        assert result == []
        assert mock_get.call_count == 1


# Comprovació d'una última pàgina incompleta
def test_get_partial_last_page():

    elements = [
        {"id": i, **VALID_FLOWER}
        for i in range(1, 31)
    ]

    with patch.object(api_client.requests, "get") as mock_get:

        mock_get.side_effect = [
            create_mock_response(elements[:25]),
            create_mock_response(elements[25:]),
            create_mock_response([])
        ]

        result = api_client.get_all_elements()

        assert result == elements
        assert len(result) == 30
        assert mock_get.call_count == 3


# Comprovació de la creació d'una flor
def test_create_flower():

    expected_data = {"id": 151, **VALID_FLOWER}

    with patch.object(api_client.requests, "post") as mock_post:

        mock_post.return_value = create_mock_response(
            expected_data,
            status_code=201
        )

        result = api_client.create_flower(VALID_FLOWER)

        assert result == expected_data

        mock_post.assert_called_once_with(
            f"{api_client.BASE_URL}/elements",
            json=VALID_FLOWER,
            timeout=api_client.TIMEOUT
        )


# Comprovació d'un codi de resposta incorrecte durant la creació
def test_create_unexpected_status():

    with patch.object(api_client.requests, "post") as mock_post:

        mock_post.return_value = create_mock_response(
            {},
            status_code=200
        )

        with pytest.raises(
            ValueError,
            match="Expected HTTP status code 201"
        ):
            api_client.create_flower(VALID_FLOWER)


# Comprovació de l'eliminació d'una flor
def test_delete_flower():

    expected_data = {
        "message": "Flower deleted successfully",
        "id": 151
    }

    with patch.object(api_client.requests, "delete") as mock_delete:

        mock_delete.return_value = create_mock_response(
            expected_data
        )

        result = api_client.delete_flower(151)

        assert result == expected_data

        mock_delete.assert_called_once_with(
            f"{api_client.BASE_URL}/elements/151",
            timeout=api_client.TIMEOUT
        )


# Comprovació d'un codi de resposta incorrecte durant l'eliminació
def test_delete_unexpected_status():

    with patch.object(api_client.requests, "delete") as mock_delete:

        mock_delete.return_value = create_mock_response(
            {},
            status_code=204
        )

        with pytest.raises(
            ValueError,
            match="Expected HTTP status code 200"
        ):
            api_client.delete_flower(151)


# Comprovació d'un error de connexió amb el servidor
def test_connection_error():

    with patch.object(api_client.requests, "get") as mock_get:

        mock_get.side_effect = requests.ConnectionError(
            "Server unavailable"
        )

        with pytest.raises(requests.ConnectionError):
            api_client.get_api_info()


# Comprovació d'un temps d'espera excedit
def test_request_timeout():

    with patch.object(api_client.requests, "get") as mock_get:

        mock_get.side_effect = requests.Timeout(
            "Request timed out"
        )

        with pytest.raises(requests.Timeout):
            api_client.get_all_elements()


# Comprovació d'un error HTTP durant una consulta
def test_get_http_error():

    with patch.object(api_client.requests, "get") as mock_get:

        response = create_mock_response({}, status_code=500)

        response.raise_for_status.side_effect = requests.HTTPError(
            "Internal server error"
        )

        mock_get.return_value = response

        with pytest.raises(requests.HTTPError):
            api_client.get_api_info()


# Comprovació d'un error HTTP durant la paginació
def test_pagination_http_error():

    with patch.object(api_client.requests, "get") as mock_get:

        response = create_mock_response({}, status_code=500)

        response.raise_for_status.side_effect = requests.HTTPError(
            "Internal server error"
        )

        mock_get.side_effect = [
            create_mock_response([{"id": 1}]),
            response
        ]

        with pytest.raises(requests.HTTPError):
            api_client.get_all_elements()


# Comprovació d'un error HTTP durant la creació
def test_create_http_error():

    with patch.object(api_client.requests, "post") as mock_post:

        response = create_mock_response({}, status_code=422)

        response.raise_for_status.side_effect = requests.HTTPError(
            "Invalid flower data"
        )

        mock_post.return_value = response

        with pytest.raises(requests.HTTPError):
            api_client.create_flower(VALID_FLOWER)


# Comprovació d'un error HTTP durant l'eliminació
def test_delete_http_error():

    with patch.object(api_client.requests, "delete") as mock_delete:

        response = create_mock_response({}, status_code=404)

        response.raise_for_status.side_effect = requests.HTTPError(
            "Flower not found"
        )

        mock_delete.return_value = response

        with pytest.raises(requests.HTTPError):
            api_client.delete_flower(999)


# Comprovació del funcionament correcte de les operacions CRUD
def test_successful_crud_operations():

    with (
        patch.object(api_client, "get_api_info") as mock_info,
        patch.object(api_client, "create_flower") as mock_create,
        patch.object(api_client, "delete_flower") as mock_delete
    ):

        mock_info.side_effect = [
            {"total_records": 150},
            {"total_records": 151},
            {"total_records": 150}
        ]

        mock_create.return_value = {
            "id": 151,
            **VALID_FLOWER
        }

        mock_delete.return_value = {
            "message": "Flower deleted successfully",
            "id": 151
        }

        api_client.test_crud_operations()

        mock_create.assert_called_once()
        mock_delete.assert_called_once_with(151)

        assert mock_info.call_count == 3


# Comprovació de la neteja del registre temporal en cas d'error
def test_crud_cleanup_on_error():

    with (
        patch.object(api_client, "get_api_info") as mock_info,
        patch.object(api_client, "create_flower") as mock_create,
        patch.object(api_client, "delete_flower") as mock_delete
    ):

        mock_info.side_effect = [
            {"total_records": 150},
            {"total_records": 150}
        ]

        mock_create.return_value = {
            "id": 151,
            **VALID_FLOWER
        }

        mock_delete.return_value = {
            "message": "Flower deleted successfully",
            "id": 151
        }

        with pytest.raises(
            ValueError,
            match="Unexpected record count after creation"
        ):
            api_client.test_crud_operations()

        mock_delete.assert_called_once_with(151)


# Comprovació del nombre final incorrecte de registres
def test_crud_invalid_final_count():

    with (
        patch.object(api_client, "get_api_info") as mock_info,
        patch.object(api_client, "create_flower") as mock_create,
        patch.object(api_client, "delete_flower") as mock_delete
    ):

        mock_info.side_effect = [
            {"total_records": 150},
            {"total_records": 151},
            {"total_records": 151}
        ]

        mock_create.return_value = {
            "id": 151,
            **VALID_FLOWER
        }

        mock_delete.return_value = {
            "message": "Flower deleted successfully",
            "id": 151
        }

        with pytest.raises(
            ValueError,
            match="Unexpected record count after deletion"
        ):
            api_client.test_crud_operations()

        mock_delete.assert_called_once_with(151)