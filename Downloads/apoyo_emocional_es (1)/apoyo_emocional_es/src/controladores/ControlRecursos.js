import { ServicioRecursos } from '../servicios/ServicioRecursos.js';
export class ControlRecursos{
  constructor(){ this.cont=document.querySelector('#lista-recursos'); }
  async init(){ const items=await ServicioRecursos.listar(); this.cont.innerHTML=''; items.forEach(it=>{const d=document.createElement('div'); d.className='col-md-6'; d.innerHTML=`<div class="card p-2 bg-dark"><h6>${it.titulo}</h6><p>${it.descripcion}</p></div>`; this.cont.appendChild(d);}); }
}