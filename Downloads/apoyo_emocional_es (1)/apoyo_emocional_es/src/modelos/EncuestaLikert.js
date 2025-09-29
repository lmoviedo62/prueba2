export class EncuestaLikert {
  constructor(valores){ this.valores = valores.map(Number); }
  puntuar(){
    const promedio = this.valores.reduce((a,b)=>a+b,0)/this.valores.length;
    let nivel="bajo", mensaje="Malestar bajo.";
    if(promedio>=3 && promedio<4){ nivel="moderado"; mensaje="Malestar moderado."; }
    else if(promedio>=4){ nivel="alto"; mensaje="Malestar alto. Recomendable derivar a Bienestar."; }
    return { promedio: promedio.toFixed(2), nivel, mensaje };
  }
}