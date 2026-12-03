#include "web_server.h"

#include <WebServer.h>

#include "actuators.h"
namespace {
WebServer server(80);
SensorData* sensors = nullptr;
ActuatorState* actuators = nullptr;
const char HTML[] PROGMEM =
    R"HTML(<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Estufa Inteligente</title><style>:root{font-family:Arial;color:#384525;background:#f0eddb}body{max-width:900px;margin:auto;padding:24px}.brand{font-size:2rem;font-weight:700}.sub{color:#68764d}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:16px;margin:24px 0}.card{background:#fff;border-radius:16px;padding:20px;box-shadow:0 3px 12px #3845251c}.label{color:#73805c}.value{font-size:2rem;font-weight:700;margin-top:8px}button{border:0;border-radius:10px;padding:12px 16px;margin:4px;background:#384525;color:#fff;cursor:pointer}button.alt{background:#b3b578;color:#384525}</style></head><body><div class="brand">🌱 Estufa Inteligente</div><div class="sub">Tecnologia, cultivo e sustentabilidade</div><div class="grid"><div class="card"><div class="label">Temperatura</div><div id="temperature" class="value">--</div></div><div class="card"><div class="label">Umidade do ar</div><div id="humidity" class="value">--</div></div><div class="card"><div class="label">Umidade do solo</div><div id="soil" class="value">--</div></div><div class="card"><div class="label">Luminosidade</div><div id="light" class="value">--</div></div></div><div class="card"><h2>Controle</h2><p>Modo: <strong id="mode">--</strong></p><p>Bomba: <strong id="pump">--</strong> | Ventilador: <strong id="fan">--</strong></p><button onclick="setControl('mode','true')">Automático</button><button class="alt" onclick="setControl('mode','false')">Manual</button><button onclick="setControl('pump','true')">Ligar bomba</button><button class="alt" onclick="setControl('pump','false')">Desligar bomba</button><button onclick="setControl('fan','true')">Ligar ventilador</button><button class="alt" onclick="setControl('fan','false')">Desligar ventilador</button></div><script>async function refresh(){const d=await fetch('/api/status').then(r=>r.json());temperature.textContent=(d.temperatureC??0).toFixed(1)+' °C';humidity.textContent=(d.humidityPercent??0).toFixed(1)+' %';soil.textContent=d.soilPercent+' %';light.textContent=d.lightPercent+' %';mode.textContent=d.automaticMode?'Automático':'Manual';pump.textContent=d.pump?'Ligada':'Desligada';fan.textContent=d.fan?'Ligado':'Desligado'}async function setControl(k,v){await fetch('/api/control?'+k+'='+v);refresh()}refresh();setInterval(refresh,5000)</script></body></html>)HTML";
void status() {
  String json =
      "{\"temperatureC\":" + String(sensors->temperatureC, 1) +
      ",\"humidityPercent\":" + String(sensors->humidityPercent, 1) +
      ",\"soilPercent\":" + String(sensors->soilPercent) +
      ",\"lightPercent\":" + String(sensors->lightPercent) +
      ",\"pump\":" + String(actuators->pump ? "true" : "false") +
      ",\"fan\":" + String(actuators->fan ? "true" : "false") +
      ",\"automaticMode\":" + String(actuators->automaticMode ? "true" : "false") + "}";
  server.send(200, "application/json", json);
}
void control() {
  if (server.hasArg("mode")) actuators->automaticMode = server.arg("mode") == "true";
  if (!actuators->automaticMode && server.hasArg("pump"))
    actuators->pump = server.arg("pump") == "true";
  if (!actuators->automaticMode && server.hasArg("fan"))
    actuators->fan = server.arg("fan") == "true";
  actuatorsApply(*actuators);
  status();
}
}  // namespace
void webServerBegin(SensorData* s, ActuatorState* a) {
  sensors = s;
  actuators = a;
  server.on("/", []() { server.send(200, "text/html", HTML); });
  server.on("/api/status", HTTP_GET, status);
  server.on("/api/control", HTTP_GET, control);
  server.onNotFound([]() { server.send(404, "text/plain", "Rota nao encontrada"); });
  server.begin();
}
void webServerHandle() { server.handleClient(); }
