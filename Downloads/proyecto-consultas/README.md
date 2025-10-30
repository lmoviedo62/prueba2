# Proyecto de Consultas (HTML + JS + CSS)

Pequeña app *sin backend* que permite **crear, consultar, modificar y borrar** datos guardados en `localStorage`, y muestra la **fecha y hora de la última acción** realizada.

## Cómo usar
1. Abre `index.html` en tu navegador (doble clic).
2. Agrega datos con el formulario.
3. Consulta con el buscador (filtra por id, nombre o valor).
4. Usa **Editar** y **Borrar** en la tabla.
5. Observa la sección **Última acción** para ver el sello de tiempo.

## Estructura
```
index.html
styles.css
app.js
```

## Notas
- Todo se guarda en tu navegador con `localStorage` (no requiere servidor).
- Puedes limpiar datos desde las herramientas del navegador o borrando la clave `proyecto_consultas_datos`.
