from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt


# Configuració de les rutes de sortida
BASE_DIR = Path(__file__).resolve().parent.parent.parent.parent
OUTPUT_DIR = BASE_DIR / "output"
DASHBOARD_PATH = OUTPUT_DIR / "dashboard.png"


# Funció per generar el dashboard del conjunt de dades
def generate_dashboard(
    df: pd.DataFrame,
    species_statistics: pd.DataFrame
) -> None:
    """Generate and export a statistical dashboard."""

    # Creació del directori de sortida
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    # Creació de la figura amb dos gràfics
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))

    # Títol general del dashboard
    fig.suptitle("Iris Dataset Analysis", fontsize=18)

    # Preparació dels noms de les mesures
    chart_statistics = species_statistics.rename(columns={
        "sepal_length_cm": "Sepal length",
        "sepal_width_cm": "Sepal width",
        "petal_length_cm": "Petal length",
        "petal_width_cm": "Petal width"
    })

    # Gràfic de comparació de les mesures mitjanes
    chart_statistics.plot(
        kind="bar",
        ax=axes[0],
        rot=0
    )

    axes[0].set_title("Average Measurements by Species")
    axes[0].set_xlabel("Species")
    axes[0].set_ylabel("Measurement (cm)")
    axes[0].legend(title="Measurements")
    axes[0].grid(axis="y", alpha=0.3)

    # Gràfic de dispersió de les mesures dels pètals
    for species, group in df.groupby("species"):

        axes[1].scatter(
            group["petal_length_cm"],
            group["petal_width_cm"],
            label=species,
            alpha=0.7
        )

    axes[1].set_title("Petal Length vs Petal Width")
    axes[1].set_xlabel("Petal length (cm)")
    axes[1].set_ylabel("Petal width (cm)")
    axes[1].legend(title="Species")
    axes[1].grid(alpha=0.3)

    # Ajustament de la distribució dels gràfics
    fig.tight_layout()

    # Exportació del dashboard
    fig.savefig(
        DASHBOARD_PATH,
        dpi=300,
        bbox_inches="tight"
    )

    print(f"\nDashboard saved to: {DASHBOARD_PATH}")

    # Visualització del dashboard
    plt.show()

    # Alliberament dels recursos
    plt.close(fig)