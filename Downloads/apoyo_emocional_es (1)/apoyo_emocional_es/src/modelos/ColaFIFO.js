export class ColaFIFO {
  constructor(items = []){ this.items = items; }
  encolar(item){ this.items.push(item); }
  atender(){ return this.items.shift(); }
  verPrimero(){ return this.items[0]; }
  estaVacia(){ return this.items.length === 0; }
  vaciar(){ this.items = []; }
  aArreglo(){ return [...this.items]; }
}