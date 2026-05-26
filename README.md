# Arduino LED Control

Sistema web para controle de LEDs utilizando Flask, PySerial e Arduino.

O projeto simula o controle de iluminação de uma casa, permitindo ligar e desligar LEDs através de uma interface web integrada com um Arduino via comunicação serial.

---

## Objetivo

O objetivo do projeto é estudar e aplicar conceitos de:

- Backend com Flask
- Comunicação serial com Arduino
- Arquitetura em camadas
- Integração hardware + software
- Estruturação de projetos reais
- Organização de código
- Separação de responsabilidades

---

# Tecnologias Utilizadas

## Backend
- Python
- Flask
- PySerial

## Hardware
- Arduino UNO
- LEDs
- Resistores
- Protoboard

## Frontend
- HTML
- CSS
- JavaScript

---

# Estrutura do Projeto

```bash
project/
│
├── app/
│   ├── routes/
│   │   └── route.py
│   │
│   ├── services/
│   │   ├── led_service.py
│   │   └── arduino_service.py
│   │
│   ├── ports/
│   │   └── port.py
│   │
│   ├── templates/
│   │   └── index.html
│   │
│   ├── static/
│   │   ├── css/
│   │   └── js/
│   │
│   └── __init__.py
│
├── arduino/
│   └── main.ino
│
├── run.py
├── requirements.txt
└── README.md
```

# Funcionamento

Ao clicar em um botão da interface web:

1. O navegador envia uma requisição HTTP para o Flask.
2. A rota recebe:
   - cômodo
   - estado do LED
3. O `LedService` valida e organiza o comando.
4. O `ArduinoService` envia o comando pela serial.
5. O Arduino interpreta o comando.
6. O LED é acionado.

---

# Detecção Automática de Porta

O sistema tenta detectar automaticamente a porta do Arduino utilizando:

```python
serial.tools.list_ports
```

Compatível com:

- Windows
- Linux

---

# Arquitetura

O projeto foi reorganizado seguindo separação de responsabilidades.

---

# Interface

A interface possui:

- Cards para cada cômodo
- Botões ON/OFF
- Feedback visual
- Atualização de estado
- Comunicação assíncrona via Fetch API

![Interface do sistema](assets/interface.png)
![Interface do sistema](assets/interfaceLEDON.png)

---

# Aprendizados

Este projeto permitiu estudar:

- Arquitetura backend
- Integração hardware/software
- Comunicação serial
- Organização de código
- Estruturação de projetos
- Separação de responsabilidades
- Debug de hardware
- Debug de comunicação serial

---

# Possíveis Melhorias Futuras

- Autenticação
- MQTT
- WebSocket
- Dashboard em tempo real
- Banco de dados
- Histórico de ações
- Integração com ESP32
- Controle remoto via internet
- Sensores
- Automação residencial

---

# Como Executar

## Clonar repositório

```bash
git clone URL_DO_REPOSITORIO
```

---

## Criar ambiente virtual

### Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

---

## Instalar dependências

```bash
pip install -r requirements.txt
```

---

## Executar aplicação

```bash
python run.py
```

---

# Requisitos

- Python 3.x
- Arduino conectado via USB

---

---

# Permissões USB no Linux

Em sistemas Linux, pode ser necessário conceder permissão de acesso à porta serial USB utilizada pelo Arduino.

Caso contrário, o projeto pode apresentar erros como:

```text
Permission denied
could not open port
```

---

## Verificar porta do Arduino

Após conectar o Arduino, utilize:

```bash
ls /dev/tty*
```

Normalmente o dispositivo será identificado como:

```bash
/dev/ttyUSB0
```

ou

```bash
/dev/ttyACM0
```

---

## Adicionar usuário ao grupo dialout

Na maioria das distribuições Linux, o acesso à serial é controlado pelo grupo `dialout`.

Adicione seu usuário ao grupo com:

```bash
sudo usermod -aG dialout $USER
```

---

## Reiniciar sessão

Após executar o comando, faça logout/login ou reinicie o computador para aplicar as permissões.

---

## Verificar grupos do usuário

Para confirmar:

```bash
groups
```

O grupo `dialout` deve aparecer na lista.

---

# Status do Projeto

- ✅ Funcional
- ✅ Comunicação serial funcionando
- ✅ Integração Flask + Arduino funcionando
- ✅ Estrutura refatorada
- 🚧 Melhorias futuras planejadas

---

# Autor

João Ribeiro

Projeto desenvolvido para estudos, portfólio e prática de integração entre software e hardware.