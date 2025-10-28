class Task:
    def __init__(self, id, title, done=False):
        self.id = id
        self.title = title
        self.done = done

    def __repr__(self):
        return f'<Task {self.title}>'
