# Biblioteca KiCad da Serra Rocketry

Biblioteca de símbolos, footprints e modelos 3D próprios, organizada para ser
importada direto nas library tables do KiCad.

## Estrutura

```
kicad/
├── symbols/                    # bibliotecas de símbolo (.kicad_sym)
│   └── RFM95W.kicad_sym
├── footprints/                 # bibliotecas de footprint (.pretty)
│   └── RFM95W.pretty/
│       └── RFM95W.kicad_mod
└── packages3d/                 # modelos 3D (.step)
    └── RFM95W/
        └── RFM95W.step
```

## Nomenclatura

- Arquivos e bibliotecas nomeados pelo modelo do componente, sem espaços.
- O footprint tem o mesmo nome do modelo; variantes recebem sufixo.
- O caminho do modelo 3D dentro do footprint usa a variável de projeto
  `${SERRA_PACKAGES3D}`, definida em **Preferences > Configure Paths**.

## Configuração no KiCad

1. Crie a variável de ambiente do KiCad `SERRA_PACKAGES3D` apontando para o
   caminho absoluto desta pasta `packages3d/` (ex.:
   `C:/dev-libraries/kicad/packages3d`).
2. Registre as bibliotecas no projeto (`Preferences > Manage Symbol Libraries`
   e `Manage Footprint Libraries`):

   | Tipo      | Apelido  | Caminho                                             |
   |-----------|----------|-----------------------------------------------------|
   | Símbolo   | `RFM95W` | `${KIPRJMOD}/../kicad/symbols/RFM95W.kicad_sym`     |
   | Footprint | `RFM95W` | `${KIPRJMOD}/../kicad/footprints/RFM95W.pretty`     |

   Ajuste `${KIPRJMOD}` para o caminho relativo real até este repositório.

## Componentes

### RFM95W-915S2 (HopeRF)

Rádio LoRa 915 MHz, SPI, SMD-16 com pads castelados de 2 mm.

| Arquivo | Origem |
|---|---|
| `symbols/RFM95W.kicad_sym` | Símbolo da placa `placalora` (adaptador LoRa/SMA do flight computer), convertido do formato legado `.lib` |
| `footprints/RFM95W.pretty/RFM95W.kicad_mod` | Footprint oficial do KiCad `RF_Module:HOPERF_RFM9XW_SMD`, geometria preservada |
| `packages3d/RFM95W/RFM95W.step` | Modelo 3D do módulo RFM95W (origem de terceiros, ver nota) |

Validado contra a placa `placalora` (resp. `hardware/lora_breakout` no
repositório `flight-computer`).

> **Nota sobre o modelo 3D:** o `RFM95W.step` veio de uma biblioteca de
> terceiros (`RFM95 LoRa v15.step`) e a licença de redistribuição não está
> documentada. Antes de tornar este repositório público, confirme a origem do
> arquivo ou substitua pelo STEP oficial do componente.

### MICROSD (módulo de cartão MicroSD)

Módulo genérico de cartão MicroSD (registro de voo), SPI, header TH de 6 pinos
(VCC, CS, MOSI, SCK, MISO, GND), placa de 18 × 24 mm, pitch de 2,72 mm.

| Arquivo | Origem |
|---|---|
| `symbols/MICROSD.kicad_sym` | Símbolo `SD_Card_mini_module` do flight computer (resp. `hardware/electronics` no repositório `flight-computer`), pinos renomeados conforme o padrão (`CLK` → `SCK`) |
| `footprints/MICROSD.pretty/MICROSD.kicad_mod` | Footprint `SD Card mini module` do flight computer (resp. `hardware/electronics.pretty`), geometria preservada e recentrada |
| `packages3d/MICROSD/MICROSD.step` | Modelo 3D do módulo gerado em casa (PCB 18 × 24 × 1,6 mm + header de 6 pinos + slot do cartão), sem restrição de licença |

Validado contra o schematic `Telemetria Foguete` (resp. `hardware/Telemetria
Foguete` no repositório `flight-computer`).

> **Atenção:** dimensões nominais herdadas do projeto original, **não medidas
> com paquímetro**. Antes de usar o footprint em produção, conferir pitch dos
> pinos (2,72 mm no arquivo de origem), largura da placa e posição do slot com
> o módulo físico.

