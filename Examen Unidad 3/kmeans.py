import joblib
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

from configuracion import (
    DIRECTORIO_MODELOS,
    DIRECTORIO_RESULTADOS,
    SEMILLA,
    VARIABLES,
    crear_directorios,
)


def segmentar_envios(datos):
    crear_directorios()
    print("\n" + "=" * 65)
    print("ACTIVIDAD 3: K-MEANS")
    print("=" * 65)

    X_kmeans = datos[VARIABLES]
    escalador = StandardScaler()
    X_escalado = escalador.fit_transform(X_kmeans)

    modelo_kmeans = KMeans(
        n_clusters=3,
        random_state=SEMILLA,
        n_init=10,
    )
    datos["cluster"] = modelo_kmeans.fit_predict(X_escalado)

    print("\nCANTIDAD POR CLUSTER:")
    print(datos["cluster"].value_counts().sort_index())

    perfil = datos.groupby("cluster")[VARIABLES + ["retraso"]].mean()
    perfil["porcentaje_retrasos"] = (
        datos.groupby("cluster")["retraso"].mean() * 100
    )
    print("\nPERFILES DE CLUSTERS:")
    print(perfil)
    perfil.to_csv(DIRECTORIO_RESULTADOS / "perfil_clusters.csv")

    muestra = datos.sample(
        min(15000, len(datos)),
        random_state=SEMILLA,
    )
    plt.figure(figsize=(9, 6))
    plt.scatter(
        muestra["distancia_km"],
        muestra["peso_kg"],
        c=muestra["cluster"],
        alpha=0.5,
    )
    plt.xlabel("Distancia km")
    plt.ylabel("Peso kg")
    plt.title("Segmentacion de envios")
    plt.savefig(DIRECTORIO_RESULTADOS / "segmentacion_kmeans.png")
    plt.close()

    joblib.dump(modelo_kmeans, DIRECTORIO_MODELOS / "kmeans.joblib")
    joblib.dump(escalador, DIRECTORIO_MODELOS / "escalador.joblib")
    datos.to_csv(
        DIRECTORIO_RESULTADOS / "envios_segmentados.csv",
        index=False,
    )
    return datos, modelo_kmeans, escalador
