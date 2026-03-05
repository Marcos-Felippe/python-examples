from flask import Flask
from application.controllers.item_controller import item_blueprint

app = Flask(__name__)

app.register_blueprint(item_blueprint)

if __name__ == "__main__":
    app.run(debug=True)