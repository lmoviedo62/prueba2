import { ControlRegistro } from './controladores/ControlRegistro.js';
import { ControlChat } from './controladores/ControlChat.js';
import { ControlLikert } from './controladores/ControlLikert.js';
import { ControlBienestar } from './controladores/ControlBienestar.js';
import { ControlRecursos } from './controladores/ControlRecursos.js';

window.addEventListener('DOMContentLoaded',()=>{
  new ControlRegistro().init();
  new ControlChat().init();
  new ControlLikert().init();
  new ControlBienestar().init();
  new ControlRecursos().init();
});
