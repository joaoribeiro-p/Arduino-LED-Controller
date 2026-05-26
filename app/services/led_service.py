from app.services.arduino_service import ArduinoService

service = ArduinoService()

COMODOS = {
    "quarto": "QUARTO",
    "sala": "SALA",
    "cozinha": "COZINHA"
}

ESTADOS_VALIDOS = ["on", "off"]

class LedService:

    def acionar_luz(self, comodo, estado):
        if comodo not in COMODOS:
            return {
                "sucesso": False,
                "mensagem": "Cômodo inválido."
            }

        if estado not in ESTADOS_VALIDOS:
            return {
                "sucesso": False,
                "mensagem": "Estado inválido."
            }

        comando = self._montar_comando(comodo, estado)

        try:
            service.enviar_comando(comando)

            return {
                "sucesso": True,
                "mensagem": f"Comando enviado: {comando}"
            }

        except Exception as erro:
            return {
                "sucesso": False,
                "mensagem": str(erro)
            }

    def _montar_comando(self, comodo, estado):
        return f"{COMODOS[comodo]}:{estado.upper()}"
            