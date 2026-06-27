// Coneccion
console.log("grafo_expandido.js conectado correctamente");

// Creacion de mapa
let mapaExpandido = L.map("mapaExpandido").setView([-12.0036, -77.0061], 13);

L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png", {
  attribution: "© OpenStreetMap contributors"
}).addTo(mapaExpandido);

L.marker([-12.0036, -77.0061])
  .addTo(mapaExpandido)
  .bindPopup("San Juan de Lurigancho");