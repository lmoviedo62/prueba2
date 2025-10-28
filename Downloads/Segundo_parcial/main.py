from model import TodoModel
from view import TodoView
from controller import TodoController
import sys


def demo_sequence(ctrl: TodoController):
    """Secuencia automática usada cuando no hay tty o para demostración."""
    print("\n=== Demostración automática (no-interactiva) ===")
    ctrl.add_item("Completar informe")
    ctrl.add_item("Enviar correo")
    ctrl.add_item("Llamar al cliente")
    print("\nListando tareas:")
    ctrl.list_items()
    print("\nEliminando tarea índice 1:")
    ctrl.remove_item("1")
    print("\nLista final de tareas:")
    ctrl.list_items()


def main():
    model = TodoModel()
    view = TodoView()
    ctrl = TodoController(model, view)

    # Si la entrada estándar no está conectada a un terminal interactivo,
    # ejecutamos una demostración automática (útil cuando se ejecuta desde
    # un entorno que no soporta input(), ej. algunos runners o la Debug Console).
    if not sys.stdin.isatty():
        demo_sequence(ctrl)
        return

    print("\n=== Lista de Tareas ===")
    print("Por favor, ingresa un número y presiona Enter:")

    try:
        while True:
            # Mostrar el menú usando la vista (más consistente)
            view.show_menu()

            choice = view.prompt("\nTu elección (1-4): ")
            # Si la entrada está vacía (p. ej. Enter solo), se avisa y se repite
            if choice == "":
                print("No se recibió entrada. Por favor escribe 1, 2, 3 o 4 y pulsa Enter.")
                continue

            print(f"\nSeleccionaste: {choice}")

            if choice == "1":
                ctrl.list_items()
            elif choice == "2":
                text = view.prompt("Escribe la nueva tarea: ")
                if text == "":
                    print("Texto vacío. Operación cancelada.")
                else:
                    ctrl.add_item(text)
            elif choice == "3":
                ctrl.list_items()  # Primero mostramos la lista
                idx = view.prompt("Número de tarea a eliminar: ")
                if idx == "":
                    print("Índice vacío. Operación cancelada.")
                else:
                    ctrl.remove_item(idx)
            elif choice == "4":
                print("¡Hasta luego!")
                break
            else:
                print("Error: Por favor elige un número del 1 al 4")
    except KeyboardInterrupt:
        print("\nInterrupción por teclado. Saliendo...")
    except Exception as e:
        print(f"\nError inesperado: {e}")


if __name__ == "__main__":
    main()
