#include <Arduino.h>

String comando = "";

const int ledQuarto = 8;
const int ledSala = 9;
const int ledCozinha = 10;

void setup() {
  Serial.begin(9600);

  pinMode(ledQuarto, OUTPUT);
  pinMode(ledSala, OUTPUT);
  pinMode(ledCozinha, OUTPUT);

  digitalWrite(ledQuarto, LOW);
  digitalWrite(ledSala, LOW);
  digitalWrite(ledCozinha, LOW);

  Serial.println("Sistema iniciado");
}

void loop() {
  if (Serial.available()) {

    comando = Serial.readStringUntil('\n');
    comando.trim();

    Serial.print("Comando recebido: ");
    Serial.println(comando);

    if (comando == "QUARTO:ON") {
      digitalWrite(ledQuarto, HIGH);
    }

    else if (comando == "QUARTO:OFF") {
      digitalWrite(ledQuarto, LOW);
    }

    else if (comando == "SALA:ON") {
      digitalWrite(ledSala, HIGH);
    }

    else if (comando == "SALA:OFF") {
      digitalWrite(ledSala, LOW);
    }

    else if (comando == "COZINHA:ON") {
      digitalWrite(ledCozinha, HIGH);
    }

    else if (comando == "COZINHA:OFF") {
      digitalWrite(ledCozinha, LOW);
    }

    else {
      Serial.println("Comando desconhecido");
    }
  }
}