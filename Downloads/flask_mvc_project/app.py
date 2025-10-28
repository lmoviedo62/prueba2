from flask import Flask
from controllers import todo_controller

app = Flask(__name__)

# Registra las rutas de los controladores
app.register_blueprint(todo_controller)

if __name__ == "__main__":
    app.run(debug=True)
