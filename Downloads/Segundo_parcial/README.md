MVC - ejemplo en Python (consola)
=================================

Descripción
-----------
Pequeño ejemplo didáctico del patrón MVC (Model-View-Controller) en Python usando una lista de tareas.

Archivos
-------
- `model.py`: implementación del modelo (`TodoModel`).
- `view.py`: vista de consola (`TodoView`).
- `controller.py`: controlador que conecta modelo y vista (`TodoController`).
- `main.py`: entrypoint que ejecuta el loop de la aplicación.

Ejecutar
-------
Desde PowerShell en Windows:

```powershell
python .\main.py
```

Qué aprenderás
---------------
- Separación de responsabilidades: el modelo no conoce la vista, la vista no conoce el modelo.
- El controlador orquesta las acciones y traduce entradas de usuario a llamadas al modelo.

Extensiones sugeridas
---------------------
- Persistencia (guardar en JSON)
- Validaciones adicionales
- Interfaz web con Flask (ver sección opcional en el README)
