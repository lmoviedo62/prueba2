import { Estudiante } from '../modelos/Estudiante.js';
import { ServicioAlmacen } from '../servicios/ServicioAlmacen.js';
export class ControlRegistro{
  constructor(){ this.form=document.querySelector('#form-registro'); this.preview=document.querySelector('#registro-preview'); }
  init(){
    this.cargar();
    this.form?.addEventListener('submit',e=>{
      e.preventDefault();
      if(!this.form.checkValidity()){ this.form.classList.add('was-validated'); return;}
      const data=Object.fromEntries(new FormData(this.form).entries());
      const est=new Estudiante(data); ServicioAlmacen.guardar('registro', est);
      this.form.reset(); this.cargar();
    });
  }
  cargar(){ const d=ServicioAlmacen.leer('registro',null); this.preview.textContent=d?JSON.stringify(d,null,2):'— Sin datos —'; }
}