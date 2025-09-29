export class ServicioAlmacen{
  static leer(clave, def=null){
    const raw = localStorage.getItem(clave); if(!raw) return def;
    try{ return JSON.parse(raw);}catch{return def;}
  }
  static guardar(clave, valor){ localStorage.setItem(clave, JSON.stringify(valor)); }
  static borrar(clave){ localStorage.removeItem(clave); }
}