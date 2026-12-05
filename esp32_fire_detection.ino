#define BLYNK_PRINT Serial
#define BLYNK_TEMPLATE_ID "YOUR_TEMPLATE_ID"
#define BLYNK_TEMPLATE_NAME "YOUR_TEMPLATE_NAME"
#define BLYNK_AUTH_TOKEN "YOUR_BLYNK_AUTH_TOKEN"

#include <WiFi.h>
#include <BlynkSimpleEsp32.h>

#define FLAME_PIN 4
#define LED_PIN 23
#define BUZZER_PIN 22

char ssid[] = "YOUR_WIFI_NAME";
char pass[] = "YOUR_WIFI_PASSWORD";

unsigned long lastSend = 0;

void setup() {
  Serial.begin(115200);
  pinMode(FLAME_PIN, INPUT);
  pinMode(LED_PIN, OUTPUT);
  pinMode(BUZZER_PIN, OUTPUT);
  digitalWrite(LED_PIN, LOW);
  digitalWrite(BUZZER_PIN, HIGH);   // active-low buzzer: HIGH = OFF
  Blynk.begin(BLYNK_AUTH_TOKEN, ssid, pass);
}

void loop() {
  Blynk.run();
  int flameStatus = digitalRead(FLAME_PIN);

  // Send flame sensor status to Python every 300 ms
  if (millis() - lastSend > 300) {
    if (flameStatus == LOW) {         // LOW = fire detected
      Serial.print('F');
    } else {
      Serial.print('N');
    }
    lastSend = millis();
  }

  // Receive command from Python
  if (Serial.available()) {
    char cmd = Serial.read();
    if (cmd == '1') {
      digitalWrite(LED_PIN, HIGH);
      digitalWrite(BUZZER_PIN, LOW);  // buzzer ON
      Blynk.logEvent("led_on_alert", "REAL FIRE DETECTED!");
    } else if (cmd == '0') {
      digitalWrite(LED_PIN, LOW);
      digitalWrite(BUZZER_PIN, HIGH); // buzzer OFF
    }
  }
}
