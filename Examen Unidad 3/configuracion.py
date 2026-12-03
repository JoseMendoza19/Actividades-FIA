from pathlib import Path


SEMILLA = 42
TOTAL_ENVIOS = 1_000_000
EJECUTAR_CNN = True

VARIABLES = [
    "distancia_km",
    "peso_kg",
    "trafico",
    "preparacion_horas",
    "paquetes",
]

DIRECTORIO_DATOS = Path("datos")
DIRECTORIO_MODELOS = Path("modelos")
DIRECTORIO_RESULTADOS = Path(__file__).resolve().parent / "resultados"


def crear_directorios():
    DIRECTORIO_DATOS.mkdir(parents=True, exist_ok=True)
    DIRECTORIO_MODELOS.mkdir(parents=True, exist_ok=True)
    DIRECTORIO_RESULTADOS.mkdir(parents=True, exist_ok=True)
