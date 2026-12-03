import numpy as np
import pandas as pd

from configuracion import DIRECTORIO_DATOS, crear_directorios


def generar_datos(total_envios):
    crear_directorios()
    print("\nGENERANDO DATOS DE ENVIOS...")

    distancia_km = np.random.uniform(1, 1500, total_envios)
    peso_kg = np.random.uniform(0.1, 40, total_envios)
    trafico = np.random.randint(1, 11, total_envios)
    preparacion_horas = np.random.uniform(0.1, 12, total_envios)
    paquetes = np.random.randint(1, 21, total_envios)

    puntuacion = (
        -3.8
        + 0.85 * (distancia_km / 100)
        + 0.32 * (trafico - 5)
        + 0.55 * (preparacion_horas - 2)
        + 0.08 * ((peso_kg - 20) / 5)
        + 0.18 * (paquetes - 2)
    )
    probabilidad = 1 / (1 + np.exp(-puntuacion))
    retraso = (np.random.random(total_envios) < probabilidad).astype(int)

    datos = pd.DataFrame({
        "distancia_km": distancia_km,
        "peso_kg": peso_kg,
        "trafico": trafico,
        "preparacion_horas": preparacion_horas,
        "paquetes": paquetes,
        "retraso": retraso,
    })

    print("\nPRIMEROS REGISTROS:")
    print(datos.head())
    print("\nINFORMACION:")
    print(datos.info())
    print("\nRESUMEN:")
    print(datos.describe())
    print("\nDISTRIBUCION DE RETRASOS:")
    print(datos["retraso"].value_counts())

    datos.to_csv(DIRECTORIO_DATOS / "envios_logistica.csv", index=False)
    print("\nDATOS GENERADOS:", len(datos))
    return datos
