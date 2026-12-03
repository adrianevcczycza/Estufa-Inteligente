#pragma once
#include <Arduino.h>
struct SensorData {
  float temperatureC = NAN;
  float humidityPercent = NAN;
  int soilPercent = 0;
  int lightPercent = 0;
  unsigned long timestampMs = 0;
};
struct ActuatorState {
  bool pump = false;
  bool fan = false;
  bool automaticMode = true;
};
