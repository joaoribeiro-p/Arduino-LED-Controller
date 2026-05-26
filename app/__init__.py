from flask import Flask
from app.routes.routes import principal

def create_app():
    app = Flask(__name__)

    app.register_blueprint(principal)

    return app