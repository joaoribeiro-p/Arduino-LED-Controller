from flask import Blueprint, render_template, request, jsonify

from app.services.led_service import LedService


principal = Blueprint("principal", __name__)

led_service = LedService()


@principal.route("/")
def main():
    return render_template("index.html")


@principal.route("/acionar", methods=["POST"])
def acionar_route():
    dados = request.get_json()

    if not dados:
        return jsonify({
            "sucesso": False,
            "mensagem": "JSON inválido ou ausente."
        }), 400

    comodo = dados.get("comodo")
    estado = dados.get("estado")

    resultado = led_service.acionar_luz(comodo, estado)

    status_code = 200 if resultado["sucesso"] else 400

    return jsonify(resultado), status_code