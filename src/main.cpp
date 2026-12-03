#include <Arduino.h>

#include "actuators.h"
#include "config.h"
#include "controller.h"
#include "network.h"
#include "sensors.h"
#include "web_server.h"

namespace {
SensorData sensorData;
ActuatorState actuatorState;
unsigned long lastSensorRead = 0;
}  // namespace

void setup() {
  Serial.begin(115200);
  delay(250);
  Serial.println("\\nEstufa Inteligente iniciando...");

  actuatorsBegin();
  sensorsBegin();
  networkBegin();
  webServerBegin(&sensorData, &actuatorState);
}

void loop() {
  networkHandle();
  webServerHandle();

  if (millis() - lastSensorRead >= config::SENSOR_INTERVAL_MS) {
    lastSensorRead = millis();
    sensorData = sensorsRead();
    actuatorState = controllerUpdate(sensorData, actuatorState);
    actuatorsApply(actuatorState);
  }
}
