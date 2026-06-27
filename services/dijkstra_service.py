import networkx as nx

#Definicion del costo
Costo_metro = 0.04

#funcion para calcular la ruta mas corta
def calcular_ruta_minima(G, origen, destino):
    try:
        origen = int(origen)
        destino = int(destino)

        #Ruta mas corta con dijkstra
        ruta = nx.shortest_path(
            G, 
            source = origen,
            target = destino,
            weight = "peso"
        )

        #Calculo para la distancia total
        distancia_total = nx.shortest_path_length(
            G,
            source = origen,
            target = destino,
            weight = "peso"
        )

        #Calculo para el costo total
        costo_total = distancia_total * Costo_metro

        #Lista para guardar las coordenadas
        coordenadas_ruta =[]

        for nodo in ruta:
            latitud = G.nodes[nodo]["y"]
            longitud = G.nodes[nodo]["x"]
            coordenadas_ruta.append([latitud, longitud])

        return {
            "estado": "Ruta óptima encontrada",
            "ruta": ruta,
            "coordenadas": coordenadas_ruta,
            "distancia_metros": distancia_total,
            "distancia_km": round(distancia_total / 1000, 2),
            "costo_total": round(costo_total, 2),
            "cantidad_nodos_ruta": len(ruta)
        }
    
     #Si no hay caminos
    except nx.NetworkXNoPath:
       
        return {
            "estado": "No existe una ruta entre los puntos seleccionados",
            "ruta": [],
            "coordenadas": [],
            "distancia_metros": 0,
            "distancia_km": 0,
            "costo_total": 0,
            "cantidad_nodos_ruta": 0
        }
    
    #Si no existe algun nodo de la busqueda
    except nx.NodeNotFound:
        return{
            "estado": "Uno de los nodos seleccionados no existe en el grafo",
            "ruta": [],
            "coordenadas": [],
            "distancia_metros": 0,
            "distancia_km": 0,
            "costo_total": 0,
            "cantidad_nodos_ruta": 0
        }