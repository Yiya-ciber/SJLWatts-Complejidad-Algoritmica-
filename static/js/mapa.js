
console.log("mapa.js conectado correctamente");

let map = L.map("map").setView([-12.0036, -77.0061], 13);

L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png", {
  attribution: "© OpenStreetMap contributors"
}).addTo(map);

let rutaLayer = null;
let marcadorInicio = null;
let marcadorDestino = null;

function calcularRuta() {
  console.log("Botón calcular ruta presionado");

  const origen = document.getElementById("inicio").value;

  const destino = document.getElementById("destino").value;

  console.log("Origen:", origen);
  console.log("Destino:", destino);

  fetch("/calcular-ruta", {
    method: "POST",
    headers: {
      "Content-Type": "application/json"
    },
    body: JSON.stringify({
      origen: origen,
      destino: destino
    })
  })
  .then(response => {
    console.log("Respuesta del servidor:", response);

    return response.json();
  })
  .then(data => {
    console.log("Datos recibidos:", data);

    document.getElementById("distancia").textContent = data.distancia_km + " km";

    document.getElementById("costo").textContent = "S/. " + data.costo_total;

    document.getElementById("estado").textContent = data.estado;

    if (rutaLayer !== null) {
      map.removeLayer(rutaLayer);
    }

    if (marcadorInicio !== null) {
      map.removeLayer(marcadorInicio);
    }

    if (marcadorDestino !== null) {
      map.removeLayer(marcadorDestino);
    }

    if (data.coordenadas && data.coordenadas.length > 0) {
      // Dibujamos la ruta en el mapa
      rutaLayer = L.polyline(data.coordenadas, {
        color: "#2563eb",
        weight: 6,
        opacity: 0.9
      }).addTo(map);

      const inicio = data.coordenadas[0];
      const fin = data.coordenadas[data.coordenadas.length - 1];

      marcadorInicio = L.marker(inicio)
        .addTo(map)
        .bindPopup("Punto de inicio");

      marcadorDestino = L.marker(fin)
        .addTo(map)
        .bindPopup("Punto de destino");

      map.fitBounds(rutaLayer.getBounds());
    }
  })
  .catch(error => {
    console.error("Error al calcular la ruta:", error);

    document.getElementById("estado").textContent = "Error al calcular la ruta";
  });
}

function abrirGrafoExpandido() {
  console.log("Botón Ver grafo expandido presionado");

  const origen = document.getElementById("inicio").value;

  const destino = document.getElementById("destino").value;

  console.log("Origen para grafo expandido:", origen);
  console.log("Destino para grafo expandido:", destino);

  const url = `/grafo-expandido?origen=${encodeURIComponent(origen)}&destino=${encodeURIComponent(destino)}`;

  console.log("URL generada:", url);

  window.location.href = url;
}