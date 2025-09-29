import { EncuestaLikert } from '../modelos/EncuestaLikert.js';
export class ControlLikert{
  constructor(){ this.form=document.querySelector('#likert-form'); this.panel=document.querySelector('#likert-resultado'); this.text=document.querySelector('#likert-texto'); }
  init(){ this.form?.addEventListener('submit',e=>{ e.preventDefault(); const data=Object.fromEntries(new FormData(this.form).entries()); const enc=new EncuestaLikert(Object.values(data)); const r=enc.puntuar(); this.text.textContent=`Promedio ${r.promedio} Nivel ${r.nivel}. ${r.mensaje}`; this.panel.classList.remove('d-none'); }); }
}