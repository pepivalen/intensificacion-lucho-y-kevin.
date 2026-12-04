// Las tarjetas resumen la fase regular publicada por AMV.
const cifras = [[12,'Registros · fase regular'],[2,'Victorias · fase regular'],[10,'Derrotas · fase regular'],[5,'Puntos · fase regular'],['11.º','Puesto · fase regular'],[13,'Equipos en la tabla'],['0,21','Cociente de sets · AMV'],['0,65','Cociente de tantos · AMV']];
document.querySelector('#resumen').innerHTML = cifras.map(([valor,texto]) => `<div class="tarjeta"><strong>${valor}</strong><span>${texto}</span></div>`).join('');
// El filtro muestra solo la fase seleccionada, sin cambiar los datos originales.
function mostrarPartidos(){
  const fase = document.querySelector('#fase').value;
  const visibles = partidos.filter(p => fase === 'Todos' || p.fase === fase);
  document.querySelector('#cantidad').textContent = `${visibles.length} registros visibles.`;
  document.querySelector('#filas').innerHTML = visibles.map(p => `<tr><td>${p.fecha.split('-').reverse().join('/')}</td><td>${p.rival}</td><td class="${p.favor>p.contra?'ganado':''}">${p.favor}–${p.contra}</td><td>${p.parciales}</td><td>${p.fase}</td><td><a href="${p.fuente}">AMV</a></td></tr>`).join('');
}
document.querySelector('#fase').addEventListener('change',mostrarPartidos);
mostrarPartidos();
