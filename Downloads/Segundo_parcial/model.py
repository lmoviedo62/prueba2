class TodoModel:
    """Modelo simple: mantiene una lista de cadenas (tareas).

    Responsabilidades:
    - Guardar y validar datos
    - Proveer operaciones atómicas sobre los datos (add, remove, list)
    """

    def __init__(self):
        self._items = []

    def add_item(self, text: str) -> None:
        if text is None or text.strip() == "":
            raise ValueError("El texto de la tarea no puede estar vacío")
        self._items.append(text)

    def remove_item(self, index: int) -> str:
        if index < 0 or index >= len(self._items):
            raise IndexError("Índice fuera de rango")
        return self._items.pop(index)

    def list_items(self) -> list:
        return list(self._items)
