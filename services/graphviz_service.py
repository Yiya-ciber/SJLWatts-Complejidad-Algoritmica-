
import graphviz as gv

import pandas as pd


class Graph:

    def __init__(self):
        self.Vertices = []

        self.label2v = dict()

        self.G = []

    # Método para agregar un nodo
    def node(self, label):
        label = str(label)

        self.label2v[label] = len(self.Vertices)

        self.Vertices.append(label)

        self.G.append([])

    # Método para agregar varios nodos
    def nodes(self, labels):
        for label in labels:
            self.node(label)

    # Método para agregar una arista
    def edge(self, u, v, peso=None):
        u = str(u)
        v = str(v)

        u_index = self.label2v[u]

        v_index = self.label2v[v]

        self.G[u_index].append((v_index, peso))

    # Método para dibujar el grafo con Graphviz
    def Dot(self):
        graph = gv.Digraph("X", format="svg")

        graph.attr(rankdir="LR")

        graph.attr(nodesep="0.5", ranksep="0.7")

        graph.attr(
            "node",
            shape="circle",
            style="filled",
            color="#2563eb",
            fillcolor="#dbeafe",
            fontname="Arial"
        )

        graph.attr(
            "edge",
            color="#1d4ed8",
            fontname="Arial"
        )

        n = len(self.G)

        # Agregamos los nodos al dibujo
        for u in range(n):
            graph.node(str(u), str(self.Vertices[u]))

        for u in range(n):
            for v, peso in self.G[u]:

                if peso is not None:
                    graph.edge(str(u), str(v), label=str(peso) + " m")
                else:
                    graph.edge(str(u), str(v))

        return graph


# Esta función limpia los nombres de calles
def limpiar_nombre_calle(nombre):
    if pd.isna(nombre):
        return ""

    nombre = str(nombre)

    nombre = nombre.strip()

    if nombre.lower() == "nan":
        return ""

    return nombre


# Esta función crea un grafo Graphviz usando la ruta encontrada por Dijkstra
def generar_grafo_ruta(G, ruta, calle_origen, calle_destino):

    grafo = Graph()

    etiquetas = [str(nodo) for nodo in ruta]

    grafo.nodes(etiquetas)

    recorrido_calles = []

    calle_origen = limpiar_nombre_calle(calle_origen)

    calle_destino = limpiar_nombre_calle(calle_destino)

    if calle_origen != "":
        recorrido_calles.append(calle_origen)

    for i in range(len(ruta) - 1):

        u = ruta[i]

        v = ruta[i + 1]

        datos_arista = G[u][v]

        peso = datos_arista.get("peso", "")

        nombre_calle = limpiar_nombre_calle(datos_arista.get("name", ""))

        grafo.edge(str(u), str(v), peso)

        if nombre_calle != "" and nombre_calle not in recorrido_calles:
            recorrido_calles.append(nombre_calle)

    if calle_destino != "" and calle_destino not in recorrido_calles:
        recorrido_calles.append(calle_destino)

    if len(recorrido_calles) == 0:
        recorrido_calles = [str(nodo) for nodo in ruta]

    svg = grafo.Dot().pipe(format="svg").decode("utf-8")

    recorrido_texto = " -> ".join([str(calle) for calle in recorrido_calles])

    return svg, recorrido_texto