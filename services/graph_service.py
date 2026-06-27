import os
import pandas as pd
import networkx as nx

# Carpeta raíz del proyecto (un nivel arriba de services/)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def cargar_grafo():
    #Leer archivos csv
    nodes = pd.read_csv(os.path.join(BASE_DIR, "data", "nodes_sjl_final.csv"))
    edges = pd.read_csv(os.path.join(BASE_DIR, "data", "edges_sjl_final.csv"))

     #IDs de los nodos a enteros
    nodes["osmid"] = nodes["osmid"].astype(int)

    #nodos origen y destino de las aristas a enteros
    edges["u"] = edges["u"].astype(int)
    edges["v"] = edges["v"].astype(int)

    #peso y la capacidad a enteros
    edges["peso"] = edges["peso"].astype(int)
    edges["capacidad"] = edges["capacidad"].astype(int)

    #Creacion del grafo
    G = nx.Graph()

    #Recorrido de filas del archivo de nodos

    for _, row in nodes.iterrows():
        #Agregar nodos a grafos
        #osmmid = identificador unico
        # y = la latitud
        # x = la longitud
        G.add_node(
           int(row["osmid"]),
            y=row["y"],
            x=row["x"]
        )

    #Recorremos cada fila del archivo de edges
    for _, row in edges.iterrows():
        #Agregar conexion entre nodos
        G.add_edge(
            int(row["u"]),
            int(row["v"]),
            peso=int(row["peso"]),
            length=int(row["length"]),
            name=row["name"],
            capacidad=int(row["capacidad"])
        )

    return G, nodes, edges
