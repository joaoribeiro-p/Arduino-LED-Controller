import platform
import serial.tools.list_ports


def identificar_sistema():
    sistema = platform.system().lower()

    if sistema == "windows":
        return "windows"

    if sistema == "linux":
        return "linux"

    if sistema == "darwin":
        return "macos"

    return "desconhecido"


def listar_portas():
    return list(serial.tools.list_ports.comports())


def debug_portas(portas):
    print("\nPortas encontradas:")

    if not portas:
        print("Nenhuma porta serial encontrada.")
        return

    for porta in portas:
        print("-------------------------")
        print(f"Device: {porta.device}")
        print(f"Descrição: {porta.description}")
        print(f"HWID: {porta.hwid}")
        print(f"VID: {porta.vid}")
        print(f"PID: {porta.pid}")


def encontrar_porta_windows(portas):
    palavras_chave = [
        "arduino",
        "usb serial",
        "ch340",
        "wch",
        "serial",
    ]

    for porta in portas:
        descricao = porta.description.lower()

        if any(palavra in descricao for palavra in palavras_chave):
            return porta.device

    for porta in portas:
        if porta.device.upper().startswith("COM"):
            return porta.device

    return None


def encontrar_porta_linux(portas):
    palavras_chave = [
        "arduino",
        "usb serial",
        "ch340",
        "wch",
        "ttyusb",
        "ttyacm",
    ]

    for porta in portas:
        device = porta.device.lower()
        descricao = porta.description.lower()
        hwid = porta.hwid.lower()

        if any(palavra in descricao for palavra in palavras_chave):
            return porta.device

        if any(palavra in device for palavra in ["ttyusb", "ttyacm"]):
            return porta.device

        if any(palavra in hwid for palavra in ["ch340", "arduino"]):
            return porta.device

    return None


def encontrar_porta_macos(portas):
    palavras_chave = [
        "arduino",
        "usb serial",
        "ch340",
        "wch",
        "cu.usb",
        "tty.usb",
    ]

    for porta in portas:
        device = porta.device.lower()
        descricao = porta.description.lower()

        if any(palavra in descricao for palavra in palavras_chave):
            return porta.device

        if "usb" in device:
            return porta.device

    return None


def encontrar_porta(debug=True):
    sistema = identificar_sistema()
    portas = listar_portas()

    if debug:
        print(f"Sistema operacional detectado: {sistema}")
        debug_portas(portas)

    if sistema == "windows":
        return encontrar_porta_windows(portas)

    if sistema == "linux":
        return encontrar_porta_linux(portas)

    if sistema == "macos":
        return encontrar_porta_macos(portas)

    return None