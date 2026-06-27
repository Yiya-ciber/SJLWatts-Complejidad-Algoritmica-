from flask import Flask, render_template, request, jsonify

from services.graph_service import cargar_grafo

from services.dijkstra_service import calcular_ruta_minima

from services.graphviz_service import generar_grafo_ruta

import utils.transport
import utils.session
#Creacion de la aplicacion
app = Flask(__name__)

#Para que solo una vez carge el grafo
G, nodes, edges = cargar_grafo()

#Funcion para los nombres de las calles
def obtener_nodos_calles(nombre_calle):
    coincidir = edges[edges["name"] == nombre_calle]

    if coincidir.empty:
        return None
    
    primera_fila = coincidir.iloc[0]

    return int(primera_fila["u"])

#Enrutamiento
@app.route("/")
def index():
    
    #Para obtener los nombre
    calles = edges["name"].dropna().astype(str).str.strip()

    #lineas vaicas
    calles = calles[calles != ""]

    #Duplicados
    lista_calles = sorted(calles.unique().tolist())

    return render_template("index.html", calles=lista_calles)

    #lista_nodos = nodes["osmid"].tolist()
    #return render_template("index.html", nodos=lista_nodos)

# Ruta para abrir la vista expandida del grafo
@app.route("/grafo-expandido")
def grafo_expandido():
    calle_origen = request.args.get("origen")

    calle_destino = request.args.get("destino")

    if not calle_origen or not calle_destino:
        return render_template(
            "grafo_expandido.html",
            grafo_svg=None,
            recorrido="Selecciona un origen y destino desde la página principal.",
            distancia_km=0,
            costo_total=0,
            estado="Ruta pendiente"
        )

    origen = obtener_nodos_calles(calle_origen)

    destino = obtener_nodos_calles(calle_destino)

    if origen is None or destino is None:
        return render_template(
            "grafo_expandido.html",
            grafo_svg=None,
            recorrido="No se encontró una de las calles seleccionadas.",
            distancia_km=0,
            costo_total=0,
            estado="Error"
        )

    # Calculamos la ruta mínima con Dijkstra
    resultado = calcular_ruta_minima(G, origen, destino)

    # Si no hay ruta, mostramos mensaje
    if len(resultado["ruta"]) == 0:
        return render_template(
            "grafo_expandido.html",
            grafo_svg=None,
            recorrido="No existe una ruta entre los puntos seleccionados.",
            distancia_km=0,
            costo_total=0,
            estado=resultado["estado"]
        )

    grafo_svg, recorrido_texto = generar_grafo_ruta(
        G,
        resultado["ruta"],
        calle_origen,
        calle_destino
    )

    return render_template(
        "grafo_expandido.html",
        grafo_svg=grafo_svg,
        recorrido=recorrido_texto,
        distancia_km=resultado["distancia_km"],
        costo_total=resultado["costo_total"],
        estado=resultado["estado"]
    )
@app.route("/calcular-ruta", methods=["POST"])
def calcular_ruta():
    #Datos desde un archivo json
    data = request.get_json()
    #Obtencion de nombres de destino y origen
    calle_origen = data.get("origen")
    calle_destino = data.get("destino")

    print("Calle origen:", calle_origen)
    print("Calle destino:", calle_destino)

    #CConvertir calle en nodos
    origen = obtener_nodos_calles(calle_origen)
    destino = obtener_nodos_calles(calle_destino)

    #Si no hay calle
    if origen is None or destino is None:
        return jsonify({
            "estado": "No se encontró una de las calles seleccionadas",
            "ruta": [],
            "coordenadas": [],
            "distancia_metros": 0,
            "distancia_km": 0,
            "costo_total": 0,
            "cantidad_nodos_ruta": 0
        })
    
    #Calculo para la ruta minima
    resultado = calcular_ruta_minima(G, origen, destino)

    #Agregar los nombres
    resultado["calle_origen"] = calle_origen
    resultado["calle_destino"] = calle_destino

    return jsonify(resultado)


#Ejecion de app
if __name__ == "__main__":
    #Para ver errores y actualiarlos
    app.run(debug = True)

