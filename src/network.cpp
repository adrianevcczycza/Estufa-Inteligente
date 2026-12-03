#include "network.h"

#include <Arduino.h>
#include <WiFi.h>

#include "config.h"
void networkBegin() {
  WiFi.mode(WIFI_STA);
  WiFi.begin(config::WIFI_SSID, config::WIFI_PASSWORD);
  const unsigned long startedAt = millis();
  while (WiFi.status() != WL_CONNECTED &&
         millis() - startedAt < config::WIFI_TIMEOUT_MS) {
    delay(250);
    Serial.print('.');
  }
  if (WiFi.status() == WL_CONNECTED) {
    Serial.println();
    Serial.print("Wi-Fi conectado. IP: ");
    Serial.println(WiFi.localIP());
    return;
  }
  WiFi.mode(WIFI_AP);
  WiFi.softAP(config::ACCESS_POINT_NAME, config::ACCESS_POINT_PASSWORD);
  Serial.println();
  Serial.print("Access Point ativo. IP: ");
  Serial.println(WiFi.softAPIP());
}
void networkHandle() {}
