export class ServicioRecursos{
  static async listar(){
    const r = await fetch('data/recomendaciones.json');
    return await r.json();
  }
}