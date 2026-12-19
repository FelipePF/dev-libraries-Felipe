# Referências — Pacote M3 e templates

Tabela de proveniência dos arquivos lidos e copiados no snapshot de 07/10/2026.
Caminhos relativos à raiz de cada repositório irmão (`../satellite`,
`../flight-computer`, etc.). As linhas `satellite` referem-se ao branch
`helike-i` (Helike I congelado); no Helike II (`satellite@dev`) só resta
`hardware/mechanical/chassis/`. Fora da tabela: `.git`, `.history`,
`.mcp-backups` e `~$*` (locks), que foram ignorados por serem artefatos —
exceto quando listados explicitamente como armadilha.

| repo | arquivo | o que tem lá |
|---|---|---|
| satellite | `hardware/mechanical/standoff/m3_nut.SLDPRT` | Porca M3 nativa, 903.892 bytes, sha256 `44f01bef20ea52703740402667d32d22591c101e400206efdbea9039c17031fa`; propriedade interna registra a origem `M3 Nut - Black.stp` |
| flight-computer | `hardware/mechanical/standoff/m3_nut.SLDPRT` | Byte-idêntico ao do satellite (mesmo sha256) |
| satellite | `hardware/mechanical/standoff/m3_nut_2_4.SLDPRT` | Porca M3 de 2,4 mm, 271.599 bytes, sha256 `d3202124b9beaac595aa3908777a0108effd4dcb1a1713bc4385f993028d89dd`; origem `M3x2.4mm Hex Nut.step` |
| flight-computer | `hardware/mechanical/standoff/m3_nut_2_4.SLDPRT` | Byte-idêntico ao do satellite |
| satellite | `hardware/mechanical/standoff/m3_screw_12.SLDPRT` | Parafuso M3 12 mm, 913.569 bytes, sha256 `609e613cd1c735b7893b67838aea4a4e5129eb6927bdc4c9a41ed0ece2424047` |
| flight-computer | `hardware/mechanical/standoff/m3_screw_12.SLDPRT` | Byte-idêntico ao do satellite |
| satellite | `hardware/mechanical/standoff/m3_screw_15.SLDPRT` | Parafuso M3 15 mm, 1.054.156 bytes, sha256 `ea5e184b2cb082b1caf633c2460a45aae61a03e15f39cc91479d835aa9ebee70` |
| flight-computer | `hardware/mechanical/standoff/m3_screw_15.SLDPRT` | Byte-idêntico ao do satellite |
| satellite | `hardware/mechanical/standoff/Aerozono-Railtest-v2.stl` | STL de terceiro, 3.884 bytes, sha256 `6f160ae98566c4e18c9bf8e40c32c04f8252ed17190568c7f70f05d846efab90`, versionado dentro da pasta de peças M3 |
| satellite | `hardware/mechanical/standoff/~$m3_nut_2_4.SLDPRT`, `~$m3_screw_12.SLDPRT` | Locks de sessão do SolidWorks, 6 bytes cada, sha256 `6ddf0714860d...` (ambos), versionados no git |
| satellite | `hardware/mechanical/A4_LANDSCAPE_SERRA_ROCKETRY.slddrt` | Formato de folha A4 paisagem do time, 508.646 bytes, sha256 `c94a30a19e82e4d166ee6574be38c2b004e88c73fc35b8c667c6be03b8e905dc` |
| satellite | `hardware/mechanical/A4_PORTRAIT_SERRA_ROCKETRY.slddrt` | Formato de folha A4 retrato do time, 507.421 bytes, sha256 `32c50c0ff096df5f56a90a1b0afe5fb6c085f2337290ac1c79805071fd86795c` |
| flight-computer | `hardware/mechanical/` | Não tem nenhum `.slddrt`; só `README.md`, `standoff/` e `electronics/electronics.step` |
| satellite | `hardware/mechanical/README.md` | Convenções: pastas `assembly/ chassis/ electronics/ standoff/ srab/`; `.SLDPRT` nativo, `.SLDASM` montagem, `.STEP` neutro AP214, `.STL` impressão 3D; lowercase snake_case sem espaços; revisões `_v2`/`_v3`; "mantenha o STEP neutro sempre atualizado como fonte de verdade para corte/CAM"; seção "Como contribuir" |
| flight-computer | `hardware/mechanical/README.md` | Byte-idêntico ao do satellite, sha256 `b76ecfc56358e7f24bbd45657cf17ad242621ea713c074e59bb7a31b2c5c1fb6` — descreve 3 pastas que não existem neste repo |
| satellite | `hardware/mechanical/electronics/ESP32-C3 SuperMini_TH--3DModel-STEP-56544.STEP` | STEP comprado do MCU, 2.551.830 bytes, sha256 `c568b0509f6b776fdff8e9dab97ab5899bdc36eb186a2e88ea1ca6ea16e15372` (duplicado) |
| satellite | `hardware/mechanical/electronics/ESP32-C3_SUPERMINI_TH.step` | Byte-idêntico ao arquivo acima (mesmo sha256, mesmo tamanho) — duplicação de 2,43 MiB |
| satellite | `hardware/mechanical/electronics/PCB.step` | STEP da placa exportado do KiCad, 65.068 bytes, sha256 `45a7aae72203ad38bbda42ace09b7d5bbf5912322826f1bfc633c910cfe03725` |
| satellite | `hardware/electronics/electronics/PCB.step` | Byte-idêntico ao `mechanical/electronics/PCB.step` (mesmo sha256) — a mesma placa exportada em duas pastas |
| satellite | `hardware/electronics/electronics/.step` | Export quase-idêntico esquecido como arquivo oculto, 65.069 bytes, sha256 `3f2221d1b99a4ff93dc2f9a68127286701a46f5d3adf9d12fa993f555acf9a51` |
| flight-computer | `hardware/mechanical/electronics/electronics.step` | STEP da placa do FC, sha256 `4ee5d531e1ee0e9963e797ae5af74486c96aa6444c679fa7e0defb8a1903ec59` |
| satellite | `hardware/mechanical/helike_assy - frame-1.STL` | STL de 278.484 bytes com **espaços** no nome, existe no working tree mas está **untracked** |
| satellite | `hardware/mechanical/` (árvore) | Pastas reais: `assembly/ chassis/ electronics/ standoff/ srab/` + README + 2 templates; 8 locks `~$*` rastreados pelo git |
| flight-computer | `hardware/Telemetria Foguete/fp-info-cache` | Cache do KiCad com 4.121.108 bytes; único lugar dos repos onde o texto "M5" aparece (footprints padrão `mountinghole M5 DIN965` da biblioteca oficial, sem peça associada) |
