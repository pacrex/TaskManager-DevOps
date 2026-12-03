const API = "/api/tareas";
const $ = (id) => document.getElementById(id);
const ESTADOS = ["pendiente", "en proceso", "terminada"];

function mostrarMensaje(texto, tipo) {
  const m = $("mensaje");
  m.textContent = texto;
  m.className = tipo;
}

async function peticion(url, opciones = {}) {
  const resp = await fetch(url, {
    headers: { "Content-Type": "application/json" },
    ...opciones,
  });
  const datos = await resp.json();
  if (!resp.ok) throw new Error(datos.error || "Error inesperado.");
  return datos;
}

function crearElemento(tag, clase, texto) {
  const el = document.createElement(tag);
  if (clase) el.className = clase;
  if (texto !== undefined) el.textContent = texto;
  return el;
}

function pintarTarea(t) {
  const li = crearElemento("li", `tarea ${t.prioridad} ${t.estado === "terminada" ? "terminada" : ""}`);
  li.appendChild(crearElemento("div", "nombre", t.nombre));
  li.appendChild(crearElemento("div", "meta", `Prioridad: ${t.prioridad} · Estado: ${t.estado}`));
  if (t.descripcion) li.appendChild(crearElemento("div", "", t.descripcion));

  const acciones = crearElemento("div", "acciones");
  const sel = document.createElement("select");
  sel.setAttribute("aria-label", "Cambiar estado");
  ESTADOS.forEach((e) => {
    const o = crearElemento("option", "", e);
    o.value = e;
    o.selected = e === t.estado;
    sel.appendChild(o);
  });
  sel.addEventListener("change", async () => {
    try {
      await peticion(`${API}/${t.id}`, { method: "PUT", body: JSON.stringify({ estado: sel.value }) });
      mostrarMensaje("Estado actualizado.", "ok");
      cargar();
    } catch (e) { mostrarMensaje(e.message, "error"); }
  });

  const editar = crearElemento("button", "secundario", "Editar");
  editar.addEventListener("click", () => prepararEdicion(t));
  const borrar = crearElemento("button", "peligro", "Eliminar");
  borrar.addEventListener("click", async () => {
    if (!confirm("¿Eliminar esta tarea?")) return;
    try {
      await peticion(`${API}/${t.id}`, { method: "DELETE" });
      mostrarMensaje("Tarea eliminada.", "ok");
      cargar();
    } catch (e) { mostrarMensaje(e.message, "error"); }
  });

  acciones.append(sel, editar, borrar);
  li.appendChild(acciones);
  return li;
}

async function cargar() {
  const tareas = await peticion(API);
  const lista = $("lista");
  lista.replaceChildren(...tareas.map(pintarTarea));
  $("vacio").hidden = tareas.length > 0;
}

function prepararEdicion(t) {
  $("tarea-id").value = t.id;
  $("nombre").value = t.nombre;
  $("descripcion").value = t.descripcion;
  $("prioridad").value = t.prioridad;
  $("estado").value = t.estado;
  $("titulo-form").textContent = "Editar tarea";
  $("guardar").textContent = "Actualizar tarea";
  $("cancelar").hidden = false;
  window.scrollTo({ top: 0, behavior: "smooth" });
}

function limpiarFormulario() {
  $("form-tarea").reset();
  $("tarea-id").value = "";
  $("titulo-form").textContent = "Nueva tarea";
  $("guardar").textContent = "Guardar tarea";
  $("cancelar").hidden = true;
}

$("cancelar").addEventListener("click", () => { limpiarFormulario(); mostrarMensaje("", ""); });

$("form-tarea").addEventListener("submit", async (ev) => {
  ev.preventDefault();
  const id = $("tarea-id").value;
  const cuerpo = {
    nombre: $("nombre").value,
    descripcion: $("descripcion").value,
    prioridad: $("prioridad").value,
    estado: $("estado").value,
  };
  try {
    await peticion(id ? `${API}/${id}` : API, {
      method: id ? "PUT" : "POST",
      body: JSON.stringify(cuerpo),
    });
    mostrarMensaje(id ? "Tarea actualizada correctamente." : "Tarea guardada correctamente.", "ok");
    limpiarFormulario();
    cargar();
  } catch (e) { mostrarMensaje(e.message, "error"); }
});

cargar();
