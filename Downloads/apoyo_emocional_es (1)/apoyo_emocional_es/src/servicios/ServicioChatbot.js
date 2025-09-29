export class ServicioChatbot{
  static responder(txt){
    const t=txt.toLowerCase();
    if(t.includes('ansiedad')) return 'Sugerencia: autoevaluación y respiración.';
    if(t.includes('estrés')||t.includes('estres')) return 'Haz pausas activas e higiene del sueño.';
    if(t.includes('bienestar')) return 'Puedes encolar tu caso en la pestaña Bienestar.';
    return 'Gracias por compartir. Mira Recursos o Bienestar.';
  }
}