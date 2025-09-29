import { ServicioChatbot } from '../servicios/ServicioChatbot.js';
export class ControlChat{
  constructor(){ this.win=document.querySelector('#chat-window'); this.form=document.querySelector('#chat-form'); this.input=document.querySelector('#chat-text'); }
  init(){ this.form?.addEventListener('submit',e=>{ e.preventDefault(); const t=this.input.value.trim(); if(!t)return; this.add('yo',t); this.add('bot',ServicioChatbot.responder(t)); this.input.value=''; });}
  add(sender,txt){ const d=document.createElement('div'); d.textContent=(sender==='yo'?'Tú: ':'Bot: ')+txt; this.win.appendChild(d); this.win.scrollTop=this.win.scrollHeight; }
}