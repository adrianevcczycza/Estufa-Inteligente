# Estufa Inteligente — Guia técnico

## 1. Finalidade e escopo

A Estufa Inteligente é uma plataforma educacional de engenharia de software e IoT para observar o ambiente de cultivo e atuar sobre irrigação e ventilação. A base atual usa ESP32, DHT22, sensores analógicos, relés, dashboard local e Access Point de contingência. MQTT, back-end, banco, simulação completa e montagem física são etapas planejadas.

## 2. Requisitos

### Funcionais

| ID | Requisito | Critério de aceite |
| --- | --- | --- |
| RF01 | Ler temperatura e umidade | O DHT22 é lido no intervalo configurado. |
| RF02 | Ler solo e luz | As entradas ADC são convertidas para 0–100%. |
| RF03 | Irrigar solo seco | A bomba liga abaixo do limite. |
| RF04 | Ventilar alta temperatura | O ventilador liga acima do limite. |
| RF05 | Alternar modos | O usuário escolhe automático ou manual. |
| RF06 | Visualizar estado | O dashboard mostra telemetria e atuadores. |
| RF07 | Operar sem roteador | O ESP32 cria um Access Point após falha. |
| RF08 | Integrar telemetria | A futura camada MQTT publica mensagens versionadas. |

### Não funcionais

O código deve ser modular, formatado, reproduzível e sem credenciais versionadas. Os relés iniciam desligados. Falhas de sensor não devem causar acionamento perigoso. Integrações externas não devem quebrar o controle local.

## 3. Arquitetura

```text
Sensores -> Aquisição ESP32 -> Regras -> Relés
                         |              |
                         +-- HTTP ------> Dashboard local
                         +-- MQTT -> Broker -> API -> Banco -> Dashboard externo
```

Responsabilidades: `sensors` adquire dados; `actuators` escreve GPIOs; `controller` aplica regras; `network` gerencia conectividade; `web_server` expõe HTTP; `main` compõe o ciclo.

## 4. Hardware e segurança elétrica

| Componente | GPIO | Tipo |
| --- | ---: | --- |
| DHT22 | 4 | Digital |
| Umidade do solo | 34 | ADC |
| LDR | 35 | ADC |
| Relé da bomba | 26 | Saída |
| Relé do ventilador | 27 | Saída |

O ESP32 trabalha em baixa tensão. Bomba e ventilador exigem fonte e proteção compatíveis. Nunca ligar carga de rede diretamente ao microcontrolador. Antes de usar: testar GPIOs com LED, confirmar relé ativo em nível baixo, verificar corrente, separar potência e sinal e proteger contra água.

## 5. Regras de controle

Os limites iniciais ficam em `include/config.h`: solo abaixo de 35% liga a bomba; temperatura acima de 30 °C liga o ventilador. Em produção, acrescentar histerese, tempo máximo, intervalo mínimo entre ciclos e sensor de nível do reservatório.

## 6. VS Code, PlatformIO e qualidade

```bash
pio run
pio run --target upload
pio device monitor --baud 115200
clang-format -i include/*.h src/*.cpp
git diff --check
```

O arquivo `platformio.ini` fixa placa, framework e dependências. O `.clang-format` padroniza indentação e estilo C++.

## 7. MQTT

Tópicos sugeridos:

```text
estufa/v1/device/esp32-01/telemetry
estufa/v1/device/esp32-01/state
estufa/v1/device/esp32-01/command
estufa/v1/device/esp32-01/availability
```

Payload recomendado:

```json
{"schema":1,"deviceId":"esp32-01","temperatureC":26.4,"humidityPercent":68.2,"soilPercent":54,"lightPercent":72,"pump":false,"fan":false}
```

Usar autenticação, ACL por tópico, TLS, reconexão, retenção controlada e expiração para comandos.

## 8. Back-end e banco

O back-end deve validar mensagens, persistir telemetria e servir a API do dashboard. Uma tabela inicial contém `id`, `device_id`, `recorded_at`, `temperature_c`, `humidity_percent`, `soil_percent`, `light_percent`, `pump` e `fan`. Criar índices por dispositivo e horário e política de retenção. O navegador nunca deve receber credenciais do banco.

## 9. Front-end e identidade visual

O dashboard deve usar cartões, alertas, gráficos, última atualização e controles responsivos.

| Cor | Hex | Uso |
| --- | --- | --- |
| Verde-oliva | `#384525` | Títulos e navegação |
| Verde-claro | `#B3B578` | Estados e gráficos |
| Bege | `#F0EDDB` | Fundo e apoio |

## 10. Segurança e sustentabilidade

Não publicar senhas. Trocar a senha padrão do Access Point. Restringir comandos à rede confiável ou exigir autenticação. Registrar falhas. Usar limites de tempo para a bomba. Medir volume estimado de água, tempo de acionamento, disponibilidade e percentual de leituras dentro da faixa.

## 11. Testes

| Caso | Procedimento | Resultado |
| --- | --- | --- |
| T01 | Ligar sem Wi-Fi | AP disponível e relés desligados. |
| T02 | Simular solo seco | Bomba ligada no automático. |
| T03 | Simular temperatura alta | Ventilador ligado. |
| T04 | Ativar manual | Regras não substituem comando. |
| T05 | Consultar `/api/status` | JSON válido. |
| T06 | Sensor desconectado | Sistema continua sem acionamento indevido. |

## 12. Git e publicação

Use commits pequenos e convencionais: `feat:`, `fix:`, `docs:`, `test:`, `refactor:`. Antes de cada commit, executar `git status`, `git diff --check` e revisar o diff. O repositório local ainda não possui remoto configurado; depois de adicionar um remoto GitHub, publicar com `git push -u origin main`.

## 13. Critério de pronto

Uma entrega está pronta quando compila no PlatformIO, não contém segredos, possui instruções reproduzíveis, testa o fluxo principal, atualiza a documentação e tem commit identificável. A montagem física só é aprovada após testar relés sem carga e revisar a segurança elétrica.
