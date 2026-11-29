#include <Arduino.h>

void setup() {
    // UART1 tren Tiva C: PB0 (RX) noi TXD module, PB1 (TX) noi RXD module
    Serial1.begin(38400);
}

void loop() {
    if (Serial1.available()) {
        Serial1.write(Serial1.read());
    }
}