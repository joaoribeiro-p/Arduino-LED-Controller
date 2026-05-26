import time
import serial

from app.ports.port import encontrar_porta


class ArduinoService:
    def __init__(self, porta=None, baudrate=9600, timeout=1):
        self.porta = porta
        self.baudrate = baudrate
        self.timeout = timeout
        self.conexao = None

    def conectar(self):
        if self.esta_conectado():
            return

        if self.porta is None:
            self.porta = encontrar_porta()

        if self.porta is None:
            raise ConnectionError("Nenhuma porta de Arduino encontrada.")

        try:
            self.conexao = serial.Serial(
                port=self.porta,
                baudrate=self.baudrate,
                timeout=self.timeout
            )

            time.sleep(2)

        except serial.SerialException as erro:
            raise ConnectionError(f"Erro ao conectar ao Arduino: {erro}")

    def enviar_comando(self, comando):
        self.conectar()

        try:
            comando_formatado = f"{comando}\n"
            self.conexao.write(comando_formatado.encode("utf-8"))

        except serial.SerialException as erro:
            raise RuntimeError(f"Erro ao enviar comando para o Arduino: {erro}")

    def esta_conectado(self):
        return self.conexao is not None and self.conexao.is_open

    def desconectar(self):
        if self.esta_conectado():
            self.conexao.close()