class TodoView:
    """Vista para consola: recibe datos del controller y los muestra."""

    @staticmethod
    def show_menu():
        print("\n== Lista de Tareas (MVC - consola) ==")
        print("1) Listar tareas")
        print("2) Agregar tarea")
        print("3) Eliminar tarea")
        print("4) Salir")

    @staticmethod
    def show_items(items):
        if not items:
            print("(sin tareas)")
            return
        for i, it in enumerate(items):
            print(f"{i}: {it}")

    @staticmethod
    def prompt(text: str) -> str:
        try:
            return input(text).strip()  # Eliminamos espacios en blanco
        except EOFError:
            return ""  # En caso de error de entrada
        except KeyboardInterrupt:
            return "4"  # Opción para salir si presiona Ctrl+C

    @staticmethod
    def show_message(msg: str) -> None:
        print(msg)
