import pandas as pd
from sklearn.cluster import KMeans

def segmentar_red_electrica(nodes_df, n_clusters=5):
    """
    Agrupa las subestaciones en sectores geograficos para mejorar la gestion.
    Utiliza coordenadas latitud (y) y longitud (x).
    """
    try:
        # Seleccion de coordenadas y limpieza de datos
        puntos = nodes_df[['y', 'x']].dropna()
        
        if len(puntos) < n_clusters:
            n_clusters = len(puntos)

        # Aplicacion de K-Means
        kmeans = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
        puntos['sector'] = kmeans.fit_predict(puntos)

        # Resumen de nodos por cada sector encontrado
        conteo = puntos['sector'].value_counts().sort_index().to_dict()
        
        return {
            "estado": "Segmentacion exitosa",
            "total_sectores": n_clusters,
            "nodos_por_sector": conteo,
            "centroides": kmeans.cluster_centers_.tolist(),
            "mensaje": "La red ha sido sectorizada para optimizar el mantenimiento."
        }
    except Exception as e:
        return {"estado": "Error en clustering", "mensaje": str(e)}


