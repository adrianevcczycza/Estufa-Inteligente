# Estufa Inteligente

Projeto de IoT para monitoramento e automação de uma pequena estufa com ESP32.

## Estado atual

O firmware possui leitura de sensores, controle automático e manual, servidor web local e modo Access Point de contingência. MQTT, back-end, banco de dados, simulação e montagem física estão documentados como próximas etapas.

## Começando

1. Abra o projeto no VS Code com PlatformIO IDE.
2. Edite `include/config.h` e informe Wi-Fi e pinagem.
3. Execute `PlatformIO: Build`, `PlatformIO: Upload` e `PlatformIO: Monitor`.
4. Use o IP exibido no monitor serial para abrir o dashboard.

Sem Wi-Fi configurado, o ESP32 cria a rede `Estufa-ESP32` com senha `estufa123`. Acesse `http://192.168.4.1`.

## Pinagem padrão

| Componente | GPIO | Tipo |
| --- | ---: | --- |
| DHT22 | 4 | Digital |
| Umidade do solo | 34 | ADC |
| LDR | 35 | ADC |
| Relé da bomba | 26 | Saída |
| Relé do ventilador | 27 | Saída |

## Estrutura

```text
include/                 interfaces, configurações e modelos
src/main.cpp             ciclo principal
src/sensors.cpp          aquisição dos sensores
src/actuators.cpp        escrita segura nos relés
src/controller.cpp       regras de automação
src/network.cpp          Wi-Fi e fallback AP
src/web_server.cpp       dashboard e API HTTP
docs/                    documentação técnica
platformio.ini           ambiente PlatformIO
```

## API local

- `GET /` - dashboard web.
- `GET /api/status` - telemetria em JSON.
- `GET /api/control?mode=true` - ativa automático.
- `GET /api/control?mode=false&pump=true&fan=false` - controle manual.

## Boas práticas

- Não versionar credenciais, tokens ou arquivos de build.
- Desligar cargas antes de trabalhar na parte elétrica.
- Calibrar sensores antes de confiar nos limites.
- Executar `.clang-format` antes de criar um commit.
- Usar commits pequenos e descritivos.

Consulte [`docs/GUIA_DESENVOLVIMENTO.md`](docs/GUIA_DESENVOLVIMENTO.md) para arquitetura, requisitos, MQTT, banco, dashboard, segurança e testes.
