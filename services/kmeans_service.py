import pandas as pd
from sklearn.cluster import KMeans

def segmentar_red_electrica(nodes_df, n_clusters=5):
    """
    Se aplica el algoritmo K-Means para segmentar las subestaciones (nodos)
    en grupos basados en su ubicacion geografica (latitud y longitud).
    Esto ayuda a la planificacion energetica por sectores.
    """
    try:
        # Extraemos las coordenadas (y = latitud, x = longitud)
        # Nos aseguramos de que no haya valores nulos
        coordenadas = nodes_df[['y', 'x']].dropna()

        if coordenadas.empty:
            return {
                "estado": "Error",
                "mensaje": "No hay datos de coordenadas suficientes para el clustering."
            }

        # Inicializamos y aplicamos K-Means
        kmeans = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
        clusters = kmeans.fit_predict(coordenadas)

        # Creamos una copia del DataFrame para no modificar el original
        resultado_df = nodes_df.copy()
        resultado_df['cluster'] = clusters

        # Resumen de la segmentacion
        conteo_por_sector = resultado_df['cluster'].value_counts().to_dict()

        return {
            "estado": "Segmentacion exitosa",
            "n_sectores": n_clusters,
            "distribucion": conteo_por_sector,
            "centroides": kmeans.cluster_centers_.tolist(),
            "mensaje": f"La red ha sido dividida en {n_clusters} sectores para optimizar la gestion."
        }

    except Exception as e:
        return {
            "estado": "Error en el proceso de clustering",
            "mensaje": str(e)
        }

def obtener_nodos_por_cluster(nodes_df_con_clusters, cluster_id):
    """
    Filtra los nodos que pertenecen a un sector especifico.
    """
    return nodes_df_con_clusters[nodes_df_con_clusters['cluster'] == cluster_id]
