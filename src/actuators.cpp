#include "actuators.h"

#include <Arduino.h>

#include "config.h"
namespace {
void relay(uint8_t pin, bool enabled) {
  digitalWrite(pin, config::RELAY_ACTIVE_LOW ? !enabled : enabled);
}
}  // namespace
void actuatorsBegin() {
  pinMode(config::PUMP_PIN, OUTPUT);
  pinMode(config::FAN_PIN, OUTPUT);
  relay(config::PUMP_PIN, false);
  relay(config::FAN_PIN, false);
}
void actuatorsApply(const ActuatorState& state) {
  relay(config::PUMP_PIN, state.pump);
  relay(config::FAN_PIN, state.fan);
}
