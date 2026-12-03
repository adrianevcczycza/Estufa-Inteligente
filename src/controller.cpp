#include "controller.h"

#include "config.h"
ActuatorState controllerUpdate(const SensorData& sensors, ActuatorState state) {
  if (!state.automaticMode) return state;
  state.pump = sensors.soilPercent < config::SOIL_DRY_LIMIT_PERCENT;
  state.fan = !isnan(sensors.temperatureC) &&
              sensors.temperatureC > config::FAN_TEMPERATURE_LIMIT_C;
  return state;
}
