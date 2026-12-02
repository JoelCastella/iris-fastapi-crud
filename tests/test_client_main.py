from unittest.mock import patch

import pytest
import requests

from iris_fastapi_crud.client import main as client_main
from iris_fastapi_crud.server.data_manager import prepare_dataset


# Comprovació de l'execució completa del client
def test_main_success():

    df = prepare_dataset()

    with (
        patch.object(client_main, "get_api_info") as mock_info,
        patch.object(client_main, "get_all_elements") as mock_elements,
        patch.object(client_main, "test_crud_operations") as mock_crud,
        patch.object(client_main, "generate_dashboard") as mock_dashboard
    ):

        mock_info.return_value = {
            "message": "Welcome to the Iris Dataset API",
            "total_records": 150,
            "documentation": "/docs"
        }

        mock_elements.return_value = df.to_dict(orient="records")

        client_main.main()

        mock_info.assert_called_once()
        mock_elements.assert_called_once()
        mock_crud.assert_called_once()
        mock_dashboard.assert_called_once()

        dashboard_data, statistics = mock_dashboard.call_args.args

        assert dashboard_data.shape == (150, 6)
        assert statistics.shape == (3, 4)


# Comprovació del funcionament amb una API sense registres
def test_main_empty_dataset(capsys):

    with (
        patch.object(client_main, "get_api_info") as mock_info,
        patch.object(client_main, "get_all_elements") as mock_elements,
        patch.object(client_main, "test_crud_operations") as mock_crud,
        patch.object(client_main, "generate_dashboard") as mock_dashboard
    ):

        mock_info.return_value = {
            "message": "Welcome to the Iris Dataset API",
            "total_records": 0
        }

        mock_elements.return_value = []

        client_main.main()

        output = capsys.readouterr().out

        assert "No records available for analysis." in output

        mock_crud.assert_not_called()
        mock_dashboard.assert_not_called()


# Comprovació del funcionament sense registres vàlids
def test_main_no_valid_records(capsys):

    df = prepare_dataset()

    df["sepal_length_cm"] = None

    with (
        patch.object(client_main, "get_api_info") as mock_info,
        patch.object(client_main, "get_all_elements") as mock_elements,
        patch.object(client_main, "test_crud_operations") as mock_crud,
        patch.object(client_main, "generate_dashboard") as mock_dashboard
    ):

        mock_info.return_value = {
            "message": "Welcome to the Iris Dataset API",
            "total_records": 150
        }

        mock_elements.return_value = df.to_dict(orient="records")

        client_main.main()

        output = capsys.readouterr().out

        assert "No valid records available for analysis." in output

        mock_crud.assert_not_called()
        mock_dashboard.assert_not_called()


# Comprovació de l'execució correcta del punt d'entrada
def test_cli_success():

    with patch.object(client_main, "main") as mock_main:

        client_main.cli()

        mock_main.assert_called_once()


# Comprovació de la gestió dels errors de connexió
def test_cli_connection_error(capsys):

    with patch.object(client_main, "main") as mock_main:

        mock_main.side_effect = requests.ConnectionError(
            "Server unavailable"
        )

        with pytest.raises(SystemExit) as error:

            client_main.cli()

        assert error.value.code == 1

        output = capsys.readouterr().out

        assert "Request error:" in output
        assert "Server unavailable" in output


# Comprovació de la gestió dels errors HTTP
def test_cli_http_error(capsys):

    with patch.object(client_main, "main") as mock_main:

        mock_main.side_effect = requests.HTTPError(
            "Internal server error"
        )

        with pytest.raises(SystemExit) as error:

            client_main.cli()

        assert error.value.code == 1

        output = capsys.readouterr().out

        assert "Request error:" in output


# Comprovació de la gestió dels temps d'espera excedits
def test_cli_timeout(capsys):

    with patch.object(client_main, "main") as mock_main:

        mock_main.side_effect = requests.Timeout(
            "Request timed out"
        )

        with pytest.raises(SystemExit) as error:

            client_main.cli()

        assert error.value.code == 1

        output = capsys.readouterr().out

        assert "Request error:" in output


# Comprovació de la gestió dels errors de dades
def test_cli_data_error(capsys):

    with patch.object(client_main, "main") as mock_main:

        mock_main.side_effect = ValueError(
            "Invalid dataset"
        )

        with pytest.raises(SystemExit) as error:

            client_main.cli()

        assert error.value.code == 1

        output = capsys.readouterr().out

        assert "Data error:" in output
        assert "Invalid dataset" in output