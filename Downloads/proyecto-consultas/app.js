// Proyecto de Consultas - CRUD con localStorage y marca de tiempo de última acción.
// Autor: Generado por ChatGPT
(function(){
  const KEY = "proyecto_consultas_datos";
  const TS_KEY = "proyecto_consultas_ultima_accion";
  const $ = (q) => document.querySelector(q);
  const $$ = (q) => Array.from(document.querySelectorAll(q));

  const tbody = $("#tbody");
  const formAgregar = $("#form-agregar");
  const busqueda = $("#busqueda");
  const btnLimpiar = $("#limpiar-filtro");
  const ultimaAccion = $("#ultima-accion");

  const modalEditar = $("#modal-editar");
  const formEditar = $("#form-editar");
  const editarId = $("#editar-id");
  const editarNombre = $("#editar-nombre");
  const editarValor = $("#editar-valor");

  // Utilidades
  function nowISO(){
    return new Date().toISOString();
  }
  function formatDateTime(iso){
    try {
      const d = new Date(iso);
      return d.toLocaleString();
    } catch(e){
      return iso;
    }
  }
  function setLastAction(texto){
    const payload = { texto, timestamp: nowISO() };
    localStorage.setItem(TS_KEY, JSON.stringify(payload));
    renderLastAction();
  }
  function renderLastAction(){
    const raw = localStorage.getItem(TS_KEY);
    if(!raw){ ultimaAccion.textContent = "Aún no hay acciones."; return; }
    try{
      const { texto, timestamp } = JSON.parse(raw);
      ultimaAccion.innerHTML = `<strong>${texto}</strong> — ${formatDateTime(timestamp)}`;
    }catch{
      ultimaAccion.textContent = "Aún no hay acciones.";
    }
  }
  function load(){
    const raw = localStorage.getItem(KEY);
    return raw ? JSON.parse(raw) : [];
  }
  function save(arr){
    localStorage.setItem(KEY, JSON.stringify(arr));
  }
  function nextId(arr){
    const ids = arr.map(x=>x.id||0);
    return (ids.length ? Math.max(...ids) : 0) + 1;
  }

  // Render
  function render(items){
    tbody.innerHTML = "";
    if(items.length === 0){
      const tr = document.createElement("tr");
      const td = document.createElement("td");
      td.colSpan = 4;
      td.style.opacity = .8;
      td.textContent = "No hay resultados.";
      tr.appendChild(td);
      tbody.appendChild(tr);
      return;
    }
    for(const item of items){
      const tr = document.createElement("tr");
      tr.innerHTML = `
        <td>${item.id}</td>
        <td>${item.nombre}</td>
        <td>${item.valor}</td>
        <td class="acciones">
          <button class="btn" data-editar="${item.id}">Editar</button>
          <button class="btn" data-borrar="${item.id}">Borrar</button>
        </td>
      `;
      tbody.appendChild(tr);
    }
  }

  function applyFilter(){
    const q = (busqueda.value || "").toLowerCase().trim();
    const data = load();
    const filtrados = q ? data.filter(d =>
      String(d.nombre).toLowerCase().includes(q) ||
      String(d.valor).toLowerCase().includes(q) ||
      String(d.id).includes(q)
    ) : data;
    render(filtrados);
  }

  // Eventos
  formAgregar.addEventListener("submit", (e)=>{
    e.preventDefault();
    const nombre = $("#nombre").value.trim();
    const valor = $("#valor").value.trim();
    if(!nombre || !valor) return;

    const data = load();
    const nuevo = { id: nextId(data), nombre, valor };
    data.push(nuevo);
    save(data);
    setLastAction(`Creación de ID ${nuevo.id}`);

    formAgregar.reset();
    applyFilter();
  });

  busqueda.addEventListener("input", applyFilter);
  btnLimpiar.addEventListener("click", ()=>{
    busqueda.value = "";
    applyFilter();
    setLastAction("Limpieza de filtro");
  });

  tbody.addEventListener("click", (e)=>{
    const t = e.target;
    if(t.matches("button[data-borrar]")){
      const id = Number(t.getAttribute("data-borrar"));
      const data = load().filter(x => x.id !== id);
      save(data);
      setLastAction(`Borrado de ID ${id}`);
      applyFilter();
    }
    if(t.matches("button[data-editar]")){
      const id = Number(t.getAttribute("data-editar"));
      const item = load().find(x => x.id === id);
      if(!item) return;
      editarId.value = String(item.id);
      editarNombre.value = item.nombre;
      editarValor.value = item.valor;
      modalEditar.showModal();
    }
  });

  formEditar.addEventListener("submit", (e)=>{
    e.preventDefault();
  });

  $("#guardar-cambios").addEventListener("click", (e)=>{
    e.preventDefault();
    const id = Number(editarId.value);
    const nombre = editarNombre.value.trim();
    const valor = editarValor.value.trim();
    if(!id || !nombre || !valor) return;

    const data = load();
    const i = data.findIndex(x => x.id === id);
    if(i !== -1){
      data[i].nombre = nombre;
      data[i].valor = valor;
      save(data);
      setLastAction(`Modificación de ID ${id}`);
      applyFilter();
    }
    modalEditar.close();
  });

  // Datos iniciales opcionales sólo si no hay nada
  if(load().length === 0){
    save([
      { id: 1, nombre: "Producto A", valor: "123" },
      { id: 2, nombre: "Servicio B", valor: "XYZ" },
      { id: 3, nombre: "Ítem C", valor: "456" }
    ]);
  }

  // Inicialización
  renderLastAction();
  applyFilter();
})();