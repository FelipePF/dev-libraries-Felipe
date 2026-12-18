# Inventário de similaridades

Gerado por `tools/scan/scan.py` em 2026-10-07.
Não editar manualmente — rode o script de novo.

## Repos varridos

| repo | arquivos | itens únicos | toolchain |
|---|---:|---:|---|
| analysis | 59 | 15 | jupyter, python |
| flight-computer | 110 | 38 | arduino-ide, jupyter, kicad, python, solidworks |
| flight-simulations | 45 | 3 | jupyter |
| recovery-webui | 2254 | 16 | arduino-ide, board/esp32-c3-devkitm-1, board/esp32doit-devkit-v1, framework/arduino, kicad, platformio/espressif32, python |
| satellite | 382 | 64 | arduino-ide, board/esp32-c3-devkitm-1, framework/arduino, jupyter, kicad, platformio/espressif32, platformio/native, python, solidworks |

## Recorrência (itens em 2+ repositórios)

| item | categoria | n | repos |
|---|---|---:|---|
| `pandas` | biblioteca-python | 4 | analysis, flight-computer, flight-simulations, satellite |
| `Arduino.h` | biblioteca-c | 3 | flight-computer, recovery-webui, satellite |
| `arduino-spi` | biblioteca-c | 3 | flight-computer, recovery-webui, satellite |
| `kicad` | ferramenta | 3 | flight-computer, recovery-webui, satellite |
| `littlefs` | biblioteca-c | 3 | flight-computer, recovery-webui, satellite |
| `lora-sandeepmistry` | biblioteca-c | 3 | flight-computer, recovery-webui, satellite |
| `matplotlib` | biblioteca-python | 3 | analysis, flight-computer, satellite |
| `numpy` | biblioteca-python | 3 | flight-computer, flight-simulations, satellite |
| `scipy` | biblioteca-python | 3 | analysis, flight-computer, satellite |
| `tinygpsplus` | biblioteca-c | 3 | flight-computer, recovery-webui, satellite |
| `adafruit-bmp280` | biblioteca-c | 2 | flight-computer, satellite |
| `adafruit-bmp5xx` | biblioteca-c | 2 | flight-computer, satellite |
| `adafruit-sensor` | biblioteca-c | 2 | flight-computer, satellite |
| `arduino-fs` | biblioteca-c | 2 | flight-computer, satellite |
| `arduino-sd` | biblioteca-c | 2 | flight-computer, satellite |
| `arduino-wire` | biblioteca-c | 2 | flight-computer, satellite |
| `cad/m3_nut` | mecanica | 2 | flight-computer, satellite |
| `cad/m3_nut_2_4` | mecanica | 2 | flight-computer, satellite |
| `cad/m3_screw_12` | mecanica | 2 | flight-computer, satellite |
| `cad/m3_screw_15` | mecanica | 2 | flight-computer, satellite |
| `esp-idf` | framework | 2 | flight-computer, satellite |
| `flask` | biblioteca-python | 2 | analysis, recovery-webui |
| `footprint/BME280` | hardware-kicad | 2 | flight-computer, satellite |
| `footprint/ICM-20602` | hardware-kicad | 2 | flight-computer, satellite |
| `footprint/SD Card mini module` | hardware-kicad | 2 | flight-computer, satellite |
| `pyserial` | biblioteca-python | 2 | flight-computer, recovery-webui |
| `rocketpy` | biblioteca-python | 2 | flight-simulations, satellite |
| `simbolo-lib/custom_lib` | hardware-kicad | 2 | flight-computer, satellite |

## Similaridade entre pares (Jaccard)

| repo A | repo B | jaccard | itens em comum |
|---|---|---:|---|
| flight-computer | satellite | 0.32 | 25 |
| flight-computer | recovery-webui | 0.15 | 7 |
| recovery-webui | satellite | 0.08 | 6 |
| analysis | flight-simulations | 0.06 | 1 |
| analysis | flight-computer | 0.06 | 3 |
| flight-computer | flight-simulations | 0.05 | 2 |
| flight-simulations | satellite | 0.05 | 3 |
| analysis | satellite | 0.04 | 3 |
| analysis | recovery-webui | 0.03 | 1 |
| flight-simulations | recovery-webui | 0.00 | 0 |

## Matriz repo × item (contagem de sinais)

| item | analysis | flight-computer | flight-simulations | recovery-webui | satellite |
|---|---:|---:|---:|---:|---:|
| `pandas` | 11 | 2 | 7 | · | 5 |
| `Arduino.h` | · | 14 | · | 16 | 12 |
| `arduino-spi` | · | 3 | · | 6 | 4 |
| `kicad` | · | 9 | · | 2 | 12 |
| `littlefs` | · | 2 | · | 2 | 6 |
| `lora-sandeepmistry` | · | 2 | · | 10 | 2 |
| `matplotlib` | 7 | 3 | · | · | 10 |
| `numpy` | · | 6 | 10 | · | 17 |
| `scipy` | 6 | 1 | · | · | 7 |
| `tinygpsplus` | · | 2 | · | 11 | 2 |
| `adafruit-bmp280` | · | 4 | · | · | 8 |
| `adafruit-bmp5xx` | · | 2 | · | · | 2 |
| `adafruit-sensor` | · | 1 | · | · | 2 |
| `arduino-fs` | · | 2 | · | · | 8 |
| `arduino-sd` | · | 2 | · | · | 4 |
| `arduino-wire` | · | 5 | · | · | 12 |
| `cad/m3_nut` | · | 1 | · | · | 1 |
| `cad/m3_nut_2_4` | · | 1 | · | · | 1 |
| `cad/m3_screw_12` | · | 1 | · | · | 1 |
| `cad/m3_screw_15` | · | 1 | · | · | 1 |
| `esp-idf` | · | 3 | · | · | 2 |
| `flask` | 4 | · | · | 2 | · |
| `footprint/BME280` | · | 1 | · | · | 1 |
| `footprint/ICM-20602` | · | 1 | · | · | 1 |
| `footprint/SD Card mini module` | · | 1 | · | · | 1 |
| `pyserial` | · | 2 | · | 3 | · |
| `rocketpy` | · | · | 11 | · | 19 |
| `simbolo-lib/custom_lib` | · | 2 | · | · | 1 |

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

- **biblioteca-c**: Arduino.h (12), HardwareSerial.h (2), SPIFFS.h (1), adafruit-bme280 (4), adafruit-bmp280 (8), adafruit-bmp5xx (2), adafruit-busio (1), adafruit-sensor (2), arduino-fs (8), arduino-sd (4), arduino-spi (4), arduino-wire (12)
- **biblioteca-js**: pptxgenjs (1)
- **biblioteca-python**: IPython (1), edge_tts (2), ezdxf (2), folium (1), matplotlib (10), mpl_toolkits (1), numpy (17), pandas (5), rocketpy (19), scipy (7), zoneinfo (2)
- **ferramenta**: kicad (12), unity-test (3)
- **framework**: esp-idf (2)
- **hardware-kicad**: footprint/BME280 (1), footprint/BMP585 (1), footprint/GPS N8M (1), footprint/ICM-20602 (1), footprint/LSM6DS3 (1), footprint/SD Card mini module (1), footprint/STEP DOWN MINI 560 (1), footprint/Sem título (1), footprint/Sem título_1 (1), footprint/Sem título_2 (1), simbolo-lib/custom_lib (1)
- **mecanica**: cad-eletronico/esp32-c3 supermini_th--3dmodel-step-56544 (1), cad-eletronico/esp32-c3_supermini_th (1), cad-eletronico/pcb (2), cad/battery (1), cad/botton_support (1), cad/frame (1), cad/helike_assy (1), cad/left_cover (1), cad/limit_switch (1), cad/limit_switch_2 (1), cad/m3_nut (1), cad/m3_nut_2_4 (1)

## Como reproduzir

```bash
python3 tools/scan/scan.py
```

Configuração (repositórios, exclusões, aliases): `tools/scan/repos.toml`.
