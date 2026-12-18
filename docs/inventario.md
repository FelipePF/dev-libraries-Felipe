# Inventário de similaridades

Gerado por `tools/scan/scan.py` em 2026-12-18.
Não editar manualmente — rode o script de novo.

## Repos varridos

| repo | arquivos | itens únicos | toolchain |
|---|---:|---:|---|
| analysis | 59 | 15 | jupyter, python |
| flight-computer | 110 | 38 | arduino-ide, jupyter, kicad, python, solidworks |
| flight-simulations | 45 | 3 | jupyter |
| recovery-webui | 2254 | 16 | arduino-ide, board/esp32-c3-devkitm-1, board/esp32doit-devkit-v1, framework/arduino, kicad, platformio/espressif32, python |
| satellite | 49 | 1 | solidworks |

## Recorrência (itens em 2+ repositórios)

| item | categoria | n | repos |
|---|---|---:|---|
| `pandas` | biblioteca-python | 3 | analysis, flight-computer, flight-simulations |
| `Arduino.h` | biblioteca-c | 2 | flight-computer, recovery-webui |
| `arduino-spi` | biblioteca-c | 2 | flight-computer, recovery-webui |
| `flask` | biblioteca-python | 2 | analysis, recovery-webui |
| `kicad` | ferramenta | 2 | flight-computer, recovery-webui |
| `littlefs` | biblioteca-c | 2 | flight-computer, recovery-webui |
| `lora-sandeepmistry` | biblioteca-c | 2 | flight-computer, recovery-webui |
| `matplotlib` | biblioteca-python | 2 | analysis, flight-computer |
| `numpy` | biblioteca-python | 2 | flight-computer, flight-simulations |
| `pyserial` | biblioteca-python | 2 | flight-computer, recovery-webui |
| `scipy` | biblioteca-python | 2 | analysis, flight-computer |
| `tinygpsplus` | biblioteca-c | 2 | flight-computer, recovery-webui |

## Similaridade entre pares (Jaccard)

| repo A | repo B | jaccard | itens em comum |
|---|---|---:|---|
| flight-computer | recovery-webui | 0.15 | 7 |
| analysis | flight-simulations | 0.06 | 1 |
| analysis | flight-computer | 0.06 | 3 |
| flight-computer | flight-simulations | 0.05 | 2 |
| analysis | recovery-webui | 0.03 | 1 |
| analysis | satellite | 0.00 | 0 |
| flight-computer | satellite | 0.00 | 0 |
| flight-simulations | recovery-webui | 0.00 | 0 |
| flight-simulations | satellite | 0.00 | 0 |
| recovery-webui | satellite | 0.00 | 0 |

## Matriz repo × item (contagem de sinais)

| item | analysis | flight-computer | flight-simulations | recovery-webui | satellite |
|---|---:|---:|---:|---:|---:|
| `pandas` | 11 | 2 | 7 | · | · |
| `Arduino.h` | · | 14 | · | 16 | · |
| `arduino-spi` | · | 3 | · | 6 | · |
| `flask` | 4 | · | · | 2 | · |
| `kicad` | · | 9 | · | 2 | · |
| `littlefs` | · | 2 | · | 2 | · |
| `lora-sandeepmistry` | · | 2 | · | 10 | · |
| `matplotlib` | 7 | 3 | · | · | · |
| `numpy` | · | 6 | 10 | · | · |
| `pyserial` | · | 2 | · | 3 | · |
| `scipy` | 6 | 1 | · | · | · |
| `tinygpsplus` | · | 2 | · | 11 | · |

## Detalhe por repositório

### analysis

- **biblioteca-python**: black (1), flask (4), importlib (5), isort (1), matplotlib (7), pandas (11), pylint (1), pytest-cov (1), reportlab (8), scipy (6), which (1)
- **ferramenta**: gunicorn (2), pylint (1), pytest (7), ruff (2)

### flight-computer

- **biblioteca-c**: Arduino.h (14), ESP32Servo.h (6), FreeRTOS.h (3), Preferences.h (1), adafruit-bmp280 (4), adafruit-bmp5xx (2), adafruit-lsm6ds3 (2), adafruit-sensor (1), arduino-fs (2), arduino-sd (2), arduino-spi (3), arduino-wire (5)
- **biblioteca-python**: bisect (2), matplotlib (3), numpy (6), pandas (2), pyserial (2), scipy (1)
- **ferramenta**: kicad (9)
- **framework**: esp-idf (3)
- **hardware-kicad**: footprint/BME280 (1), footprint/ICM-20602 (1), footprint/SD Card mini module (1), simbolo-lib/My_Library (1), simbolo-lib/New_Library (1), simbolo-lib/custom_lib (2)
- **mecanica**: cad-eletronico/electronics (1), cad/m3_nut (1), cad/m3_nut_2_4 (1), cad/m3_screw_12 (1), cad/m3_screw_15 (1)

### flight-simulations

- **biblioteca-python**: numpy (10), pandas (7), rocketpy (11)

### recovery-webui

- **biblioteca-c**: Arduino.h (16), ESPmDNS.h (2), arduino-spi (6), arduino-webserver (2), arduino-wifi (2), littlefs (2), lora-sandeepmistry (10), tinygpsplus (11)
- **biblioteca-python**: SCons (2), flask (2), flask-socketio (2), pyserial (3), simple-term-menu (1), simple_term_menu (1), socketio (1)
- **ferramenta**: kicad (2)

### satellite

- **mecanica**: cad/frame (1)

## Como reproduzir

```bash
python3 tools/scan/scan.py
```

Configuração (repositórios, exclusões, aliases): `tools/scan/repos.toml`.
