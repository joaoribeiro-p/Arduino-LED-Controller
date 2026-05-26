from app.services.arduino_service import ArduinoService
import serial.tools.list_ports

#PARA TESTAR MANUALMENTE: python -m scripts.teste_porta

arduino = ArduinoService()

for p in serial.tools.list_ports.comports():
    print(p.device, p.description)

try:
    arduino.conectar()

    print(f"Arduino conectado em {arduino.porta}")
    print(f"Status: {arduino.esta_conectado()}")

except Exception as erro:
    print(f"Erro ao conectar: {erro}")