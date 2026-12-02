from unittest.mock import patch

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pytest

from iris_fastapi_crud.server.data_manager import prepare_dataset

from iris_fastapi_crud.client.data_analysis import (
    calculate_species_statistics
)

from iris_fastapi_crud.client import visualization


# Preparació de les dades i del directori temporal
@pytest.fixture
def dashboard_environment(tmp_path, monkeypatch):

    df = prepare_dataset()
    statistics = calculate_species_statistics(df)

    output_dir = tmp_path / "output"
    dashboard_path = output_dir / "dashboard.png"

    monkeypatch.setattr(
        visualization, "OUTPUT_DIR", output_dir
    )

    monkeypatch.setattr(
        visualization, "DASHBOARD_PATH", dashboard_path
    )

    return df, statistics, output_dir, dashboard_path


# Comprovació de la creació del directori de sortida
def test_output_directory_creation(dashboard_environment):

    df, statistics, output_dir, dashboard_path = dashboard_environment

    assert not output_dir.exists()

    with patch.object(visualization.plt, "show"):

        visualization.generate_dashboard(df, statistics)

    assert output_dir.exists()
    assert output_dir.is_dir()


# Comprovació de la generació del fitxer PNG
def test_dashboard_creation(dashboard_environment):

    df, statistics, output_dir, dashboard_path = dashboard_environment

    with patch.object(visualization.plt, "show"):

        visualization.generate_dashboard(df, statistics)

    assert dashboard_path.exists()
    assert dashboard_path.is_file()
    assert dashboard_path.suffix == ".png"


# Comprovació que el fitxer generat no està buit
def test_dashboard_not_empty(dashboard_environment):

    df, statistics, output_dir, dashboard_path = dashboard_environment

    with patch.object(visualization.plt, "show"):

        visualization.generate_dashboard(df, statistics)

    assert dashboard_path.stat().st_size > 0


# Comprovació que el fitxer és una imatge PNG vàlida
def test_valid_png_file(dashboard_environment):

    df, statistics, output_dir, dashboard_path = dashboard_environment

    with patch.object(visualization.plt, "show"):

        visualization.generate_dashboard(df, statistics)

    with dashboard_path.open("rb") as file:

        signature = file.read(8)

    assert signature == b"\x89PNG\r\n\x1a\n"

    image = plt.imread(dashboard_path)

    assert image.size > 0


# Comprovació de les dimensions de la imatge
def test_dashboard_dimensions(dashboard_environment):

    df, statistics, output_dir, dashboard_path = dashboard_environment

    with patch.object(visualization.plt, "show"):

        visualization.generate_dashboard(df, statistics)

    image = plt.imread(dashboard_path)

    height, width = image.shape[:2]

    assert width > 0
    assert height > 0
    assert width > height


# Comprovació del nombre de gràfics
def test_dashboard_chart_count(dashboard_environment):

    df, statistics, output_dir, dashboard_path = dashboard_environment

    with patch.object(
        visualization.plt,
        "subplots",
        wraps=plt.subplots
    ) as mock_subplots:

        with patch.object(visualization.plt, "show"):

            visualization.generate_dashboard(df, statistics)

        mock_subplots.assert_called_once_with(
            1, 2, figsize=(14, 6)
        )


# Comprovació dels títols dels gràfics
def test_dashboard_titles(dashboard_environment):

    df, statistics, output_dir, dashboard_path = dashboard_environment

    fig, axes = plt.subplots(1, 2, figsize=(14, 6))

    with patch.object(
        visualization.plt,
        "subplots",
        return_value=(fig, axes)
    ):

        with patch.object(visualization.plt, "show"):

            visualization.generate_dashboard(df, statistics)

    assert axes[0].get_title() == "Average Measurements by Species"
    assert axes[1].get_title() == "Petal Length vs Petal Width"


# Comprovació de les etiquetes dels eixos
def test_dashboard_axis_labels(dashboard_environment):

    df, statistics, output_dir, dashboard_path = dashboard_environment

    fig, axes = plt.subplots(1, 2, figsize=(14, 6))

    with patch.object(
        visualization.plt,
        "subplots",
        return_value=(fig, axes)
    ):

        with patch.object(visualization.plt, "show"):

            visualization.generate_dashboard(df, statistics)

    assert axes[0].get_xlabel() == "Species"
    assert axes[0].get_ylabel() == "Measurement (cm)"

    assert axes[1].get_xlabel() == "Petal length (cm)"
    assert axes[1].get_ylabel() == "Petal width (cm)"


# Comprovació de les llegendes dels gràfics
def test_dashboard_legends(dashboard_environment):

    df, statistics, output_dir, dashboard_path = dashboard_environment

    fig, axes = plt.subplots(1, 2, figsize=(14, 6))

    with patch.object(
        visualization.plt,
        "subplots",
        return_value=(fig, axes)
    ):

        with patch.object(visualization.plt, "show"):

            visualization.generate_dashboard(df, statistics)

    assert axes[0].get_legend() is not None
    assert axes[1].get_legend() is not None

    labels = [
        text.get_text()
        for text in axes[1].get_legend().get_texts()
    ]

    assert set(labels) == {
        "Iris-setosa",
        "Iris-versicolor",
        "Iris-virginica"
    }


# Comprovació de l'alliberament dels recursos
def test_dashboard_closes_figure(dashboard_environment):

    df, statistics, output_dir, dashboard_path = dashboard_environment

    initial_figures = set(plt.get_fignums())

    with patch.object(visualization.plt, "show"):

        visualization.generate_dashboard(df, statistics)

    final_figures = set(plt.get_fignums())

    assert final_figures == initial_figures