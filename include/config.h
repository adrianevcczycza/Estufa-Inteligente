#pragma once
#include <Arduino.h>
namespace config {
constexpr char WIFI_SSID[] = "SUA_REDE_WIFI";
constexpr char WIFI_PASSWORD[] = "SUA_SENHA_WIFI";
constexpr char ACCESS_POINT_NAME[] = "Estufa-ESP32";
constexpr char ACCESS_POINT_PASSWORD[] = "estufa123";
constexpr uint8_t DHT_PIN = 4, SOIL_PIN = 34, LIGHT_PIN = 35, PUMP_PIN = 26,
                  FAN_PIN = 27;
constexpr bool RELAY_ACTIVE_LOW = true;
constexpr float FAN_TEMPERATURE_LIMIT_C = 30.0F;
constexpr int SOIL_DRY_LIMIT_PERCENT = 35, SOIL_RAW_DRY = 4095, SOIL_RAW_WET = 1200;
constexpr unsigned long SENSOR_INTERVAL_MS = 5000UL, WIFI_TIMEOUT_MS = 15000UL;
}  // namespace config
