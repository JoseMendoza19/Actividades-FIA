"""Punto de entrada del sistema de análisis logístico.

La lógica está organizada en configuracion, generacion_datos, random_forest,
kmeans, cnn_mnist, verificacion e interfaz.
"""

import os
import sys

from configuracion import (
    EJECUTAR_CNN,
    SEMILLA,
    TOTAL_ENVIOS,
    crear_directorios,
)
from interfaz import iniciar_interfaz


def ejecutar_analisis():
    import numpy as np
    import torch

    from generacion_datos import generar_datos
    from kmeans import segmentar_envios
    from random_forest import entrenar_random_forest
    from verificacion import verificar_datos

    print("=" * 65)
    print("SISTEMA INTELIGENTE DE LOGISTICA")
    print("LOGISTICA MEXICANA S.A. DE C.V.")
    print("=" * 65)

    np.random.seed(SEMILLA)
    torch.manual_seed(SEMILLA)
    crear_directorios()

    datos = generar_datos(TOTAL_ENVIOS)
    entrenar_random_forest(datos)
    datos, _, _ = segmentar_envios(datos)

    if EJECUTAR_CNN:
        from cnn_mnist import entrenar_cnn

        entrenar_cnn()

    verificar_datos(datos, TOTAL_ENVIOS)


def main():
    if "--worker" in sys.argv[1:]:
        ejecutar_analisis()
    else:
        iniciar_interfaz(os.path.abspath(__file__))


if __name__ == "__main__":
    main()
