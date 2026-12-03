#include "sensors.h"

#include <DHT.h>

#include "config.h"
namespace {
DHT dht(config::DHT_PIN, DHT22);
int percent(int raw, int min, int max) {
  return constrain(map(raw, min, max, 0, 100), 0, 100);
}
}  // namespace
void sensorsBegin() { dht.begin(); }
SensorData sensorsRead() {
  SensorData data;
  data.temperatureC = dht.readTemperature();
  data.humidityPercent = dht.readHumidity();
  data.soilPercent =
      percent(analogRead(config::SOIL_PIN), config::SOIL_RAW_DRY, config::SOIL_RAW_WET);
  data.lightPercent = percent(analogRead(config::LIGHT_PIN), 0, 4095);
  data.timestampMs = millis();
  return data;
}
