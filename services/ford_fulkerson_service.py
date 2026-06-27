import networkx as nx

def calcular_flujo_maximo(G, origen, destino):
    """
    Calcula la capacidad de transmision entre subestaciones.
    Incluye un analisis de eficiencia energetica (Solar vs Tradicional).
    """
    try:
        origen, destino = int(origen), int(destino)
        G_dirigido = G.to_directed()

        # Algoritmo de Ford-Fulkerson (Edmonds-Karp)
        valor_flujo, diccionario_flujo = nx.maximum_flow(
            G_dirigido, _s=origen, _t=destino, capacity="capacidad"
        )

        # Enfoque Hibrido: Estimacion de optimizacion solar (30% de la capacidad)
        potencial_solar = round(valor_flujo * 0.30, 2)
        
        return {
            "estado": "Calculo de flujo completado",
            "flujo_maximo": valor_flujo,
            "potencial_solar_unidades": potencial_solar,
            "mensaje": f"Capacidad total: {valor_flujo} uds. Potencial de ahorro solar: {potencial_solar} uds.",
            "origen": origen,
            "destino": destino
        }
    except Exception as e:
        return {"estado": "Error", "mensaje": str(e), "flujo_maximo": 0}

