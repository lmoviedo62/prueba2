from model import TodoModel
from view import TodoView


class TodoController:
    """Controller: recibe comandos desde main (o una UI), llama al modelo y actualiza la vista.

    Contrato mínimo:
    - input: acciones (listar, agregar, eliminar)
    - output: llamadas a la vista para mostrar datos/errores
    - errores: manejados y enviados a la vista como mensajes
    """

    def __init__(self, model: TodoModel, view: TodoView):
        self.model = model
        self.view = view

    def list_items(self):
        items = self.model.list_items()
        self.view.show_items(items)

    def add_item(self, text: str):
        try:
            self.model.add_item(text)
            self.view.show_message("Tarea agregada.")
        except ValueError as e:
            self.view.show_message(f"Error: {e}")

    def remove_item(self, index_str: str):
        try:
            idx = int(index_str)
            removed = self.model.remove_item(idx)
            self.view.show_message(f"Eliminada: {removed}")
        except ValueError:
            self.view.show_message("Error: índice inválido (no es un número)")
        except IndexError as e:
            self.view.show_message(f"Error: {e}")
