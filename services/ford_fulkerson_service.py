import networkx as nx

def calcular_flujo_maximo(G, origen, destino):
    """
    Calcula el flujo maximo (capacidad de transmisiOn) entre dos subestaciones
    utilizando el algoritmo de Ford-Fulkerson (vIa NetworkX).
    """
    try:
        # Aseguramos que los nodos sean enteros
        origen = int(origen)
        destino = int(destino)

        # Ford-Fulkerson requiere un grafo dirigido para definir capacidades de flujo.
        # Convertimos el grafo no dirigido a uno dirigido donde cada arista tiene 
        # capacidad en ambos sentidos.
        G_dirigido = G.to_directed()

        # Calculamos el valor del flujo maximo usando el atributo 'capacidad'
        valor_flujo, diccionario_flujo = nx.maximum_flow(
            G_dirigido, 
            _s=origen, 
            _t=destino, 
            capacity="capacidad"
        )

        return {
            "estado": "Calculo de flujo completado",
            "flujo_maximo": valor_flujo,
            "origen_id": origen,
            "destino_id": destino,
            "mensaje": f"La capacidad maxima de transmision entre los puntos es de {valor_flujo} unidades."
        }

    except nx.NetworkXNoPath:
        return {
            "estado": "Sin conexion",
            "flujo_maximo": 0,
            "mensaje": "No existe una conexion electrica entre las subestaciones seleccionadas."
        }
    except nx.NodeNotFound:
        return {
            "estado": "Error",
            "flujo_maximo": 0,
            "mensaje": "Una de las subestaciones no existe en el sistema."
        }
    except Exception as e:
        return {
            "estado": "Error inesperado",
            "flujo_maximo": 0,
            "mensaje": str(e)
        }
