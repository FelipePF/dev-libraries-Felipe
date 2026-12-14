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

### BMP390 (Bosch, módulo breakout)

Barômetro de pressão e temperatura (sucessor do BMP280), no **módulo breakout
CJMCU-390**: placa de 19 × 19 mm com header TH de 6 pinos em pitch 2,54 mm
(VCC, GND, SCL, SDA, CSB, SDO). Em I²C (endereço 0x77 por padrão, 0x76 com SDO
em GND). Atenção à diferença de pinagem em relação ao BMP280 do chip (LGA-10
2,0 × 2,0 mm): o símbolo aqui é do módulo, não do chip.

| Arquivo | Origem |
|---|---|
| `symbols/BMP390.kicad_sym` | Redesenhado com pinos conferidos no datasheet da Bosch (nomes do módulo: SCL/SDA/CSB/SDO) |
| `footprints/BMP390.pretty/BMP390.kicad_mod` | Redesenhado a partir dos dados do módulo (placa 19 × 19 mm, pitch 2,54 mm) |
| `packages3d/BMP390/BMP390.step` | Modelo 3D do módulo gerado em casa (PCB + header + chip), sem restrição de licença |

> **Atenção:** dimensões da placa (19 × 19 mm) são **valores nominais de página
> de fornecedor (Usinainfo), não medidos com paquímetro** — e há variantes de
> módulo BMP390 com tamanhos diferentes. Antes de usar o footprint em produção,
> medir com paquímetro e ajustar.
