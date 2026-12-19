# Normas M3 e templates de folha — Serra Rocketry

> Pacote de consulta do dev-libraries · snapshot de 07/10/2026 (Helike I)
>
> **Estado atual (Helike II):** o `satellite@dev` foi reestruturado e
> `hardware/mechanical/` contém apenas `chassis/frame.*`; as peças e templates
> originais seguem no histórico do Helike I (`satellite@helike-i`) e as peças M3
> também no `flight-computer`. Este pacote preserva as cópias para referência;
> os paths abaixo descrevem o snapshot de 07/10/2026.

## Quando usar

Use este pacote quando for:

- inserir uma peça padrão (porca/parafuso M3) numa montagem SolidWorks nova;
- criar um desenho `.SLDDRW` com a folha A4 do time;
- saber qual é o naming e quais formatos de arquivo o time aceita;
- responder "existe peça M5?" — **não existe** (ver Armadilhas e o caso M5 abaixo);
- conferir se um STL/STEP que você vai subir segue as convenções de
  `hardware/mechanical/README.md`.

## Pré-requisitos

- **SolidWorks** — os arquivos `.SLDPRT` (peças) e `.slddrt` (formato de folha)
  são binários nativos; só abre no SolidWorks. Os `.slddrt` deste pacote foram
  gerados pelo SolidWorks e não são legíveis por leitor de texto.
- Formatos neutros aceitos pelo time (segundo `hardware/mechanical/README.md`):
  `.STEP` (AP214) para compartilhar/corte/CAM e `.STL` para impressão 3D.
- Sem dependência de KiCad. Para o lado eletrônico, ver `kicad/`
  (`symbols/`, `footprints/`, `packages3d/`).

## Passo a passo

### Inserir uma peça padrão numa montagem nova

1. Copie `exemplo/pecas-m3/` para uma pasta do seu projeto, por exemplo
   `<meu-projeto>/mechanical/standoff/` (mantendo o padrão de pastas abaixo).
2. No SolidWorks: `Insert → Components → Existing Part`, aponte para o
   `.SLDPRT` copiado. Nunca "Insert from file" a partir de um caminho absoluto
   de outra pessoa.
3. Monte com as mates habituais (eixo do parafuso com o furo, face da porca
   com a face da peça). As 4 peças aqui são as mesmas usadas no `satellite`
   (Helike I, branch `helike-i`) e no `flight-computer` — são byte-idênticas,
   então o que serve lá serve aqui.
4. Se a montagem for uma revisão, salve como `_v2`/`_v3` e mantenha o STEP
   neutro atualizado (regra do README mecânico: o STEP é a fonte de verdade
   para corte/CAM).

### Usar o template de folha num desenho

1. Copie `exemplo/templates/*.slddrt` para uma pasta estável do projeto ou para
   a pasta de formatos de folha do SolidWorks (arquivo de opções →
   `File Locations → Sheet Formats`).
2. Crie/abra um `.SLDDRW`, clique com o botão direito na folha
   `Edit Sheet Format` → `Properties` → carregue
   `A4_LANDSCAPE_SERRA_ROCKETRY.slddrt` (ou a versão retrato).
3. Salve o desenho junto da peça, em `hardware/mechanical/chassis/` ou na
   pasta da submontagem correspondente, seguindo o snake_case.

Obs.: no snapshot, os dois templates existiam apenas em
`satellite/hardware/mechanical/` (hoje no branch `helike-i`); o
`flight-computer` não tem nenhum. Use as cópias em `exemplo/templates/`.

## Conteúdo deste pacote

### `exemplo/pecas-m3/` — 4 peças, 3.143.216 bytes (3,0 MiB)

No snapshot, todas em `hardware/mechanical/standoff/`, **byte-idênticas** entre
`satellite@helike-i` e `flight-computer` (mesmo sha256 nos dois repos — prova de
que são a mesma peça copiada, não duas modelagens):

| Arquivo | sha256 | bytes | Origem registrada no arquivo |
|---|---|---|---|
| `m3_nut.SLDPRT` | `44f01bef20ea52703740402667d32d22591c101e400206efdbea9039c17031fa` | 903.892 | importada de `M3 Nut - Black.stp` |
| `m3_nut_2_4.SLDPRT` | `d3202124b9beaac595aa3908777a0108effd4dcb1a1713bc4385f993028d89dd` | 271.599 | importada de `M3x2.4mm Hex Nut.step` |
| `m3_screw_12.SLDPRT` | `609e613cd1c735b7893b67838aea4a4e5129eb6927bdc4c9a41ed0ece2424047` | 913.569 | sem referência a STEP legível no arquivo |
| `m3_screw_15.SLDPRT` | `ea5e184b2cb082b1caf633c2460a45aae61a03e15f39cc91479d835aa9ebee70` | 1.054.156 | sem referência a STEP legível no arquivo |

A origem em STEP comprado é legível nas propriedades internas dos dois
`.SLDPRT` de porca (`strings -e l`). Nenhum `.stp`/`.step` origem está
versionado em nenhum repositório — os STEP que existem nos repos são de
componentes eletrônicos (ver abaixo), não destas porcas/parafusos.

Os arquivos `~$m3_nut_2_4.SLDPRT` e `~$m3_screw_12.SLDPRT` (6 bytes cada) que
existem em `satellite/hardware/mechanical/standoff/` no histórico do Helike I
(branch `helike-i`) são locks de sessão do SolidWorks e **não** foram copiados
para este pacote.

### `exemplo/templates/` — 2 folhas, 1.016.067 bytes (992 KiB)

| Arquivo | sha256 | bytes |
|---|---|---|
| `A4_LANDSCAPE_SERRA_ROCKETRY.slddrt` | `c94a30a19e82e4d166ee6574be38c2b004e88c73fc35b8c667c6be03b8e905dc` | 508.646 |
| `A4_PORTRAIT_SERRA_ROCKETRY.slddrt` | `32c50c0ff096df5f56a90a1b0afe5fb6c085f2337290ac1c79805071fd86795c` | 507.421 |

Formatos de folha (sheet format) do SolidWorks em A4 paisagem e A4 retrato, com
o nome do time no nome do arquivo. No snapshot ficavam em
`satellite/hardware/mechanical/` (na raiz da pasta, ao lado do README; hoje no
branch `helike-i`), são usados com os desenhos `.SLDDRW` e só o satellite os
tinha.

### Convenções do time (lidas em `hardware/mechanical/README.md`)

No snapshot, o arquivo era **byte-idêntico** nos dois repos
(sha256 `b76ecfc56358e7f24bbd45657cf17ad242621ea713c074e59bb7a31b2c5c1fb6`):

- Árvore descrita: `assembly/` (montagens gerais `.SLDASM`), `chassis/` (corpo
  principal `.SLDPRT`), `electronics/` (PCBs, bateria, suportes `.SLDPRT`),
  `standoff/` (parafusos, porcas, separadores `.SLDPRT`), `srab/assembly/` e
  `srab/parts/`.
- `.SLDPRT` — partes nativas SolidWorks.
- `.SLDASM` — montagens nativas SolidWorks.
- `.STEP` — formato neutro para compartilhamento (AP214).
- `.STL` — para impressão 3D / visualização rápida.
- Nomes em lowercase, snake_case, sem espaços; sufixo `_v2`, `_v3` para revisões.
- Contribuir: subir `.SLDPRT`/`.SLDASM` nativo + `.STEP` neutro + `.STL` (se
  imprimível); "mantenha o STEP neutro sempre atualizado como fonte de verdade
  para corte/CAM"; anotar no README quando subir nova revisão.

**Realidade no flight-computer (snapshot):** das 5 pastas descritas, **3 não
existem** (`assembly/`, `chassis/`, `srab/`). O `hardware/mechanical/` de lá
tem só `README.md`, `standoff/` (as mesmas 4 peças M3) e `electronics/`
(`electronics.step`). Ou seja, o README documentava a estrutura do satellite
Helike I, não a do flight-computer.

### STEP de componentes comprados (existe em `electronics/`, não é peça padrão)

Arquivos observados no snapshot (hoje no `satellite@helike-i` / `flight-computer`):

| Arquivo | sha256 (12) | bytes | Observação |
|---|---|---|---|
| `satellite/.../mechanical/electronics/ESP32-C3 SuperMini_TH--3DModel-STEP-56544.STEP` | `c568b0509f6b` | 2.551.830 | duplicado |
| `satellite/.../mechanical/electronics/ESP32-C3_SUPERMINI_TH.step` | `c568b0509f6b` | 2.551.830 | byte-idêntico ao de cima (2,43 MiB × 2) |
| `satellite/.../mechanical/electronics/PCB.step` | `45a7aae72203` | 65.068 | export do KiCad; byte-idêntico a `satellite/hardware/electronics/electronics/PCB.step` |
| `flight-computer/.../mechanical/electronics/electronics.step` | `4ee5d531e1ee` | — | STEP da placa do FC, export próprio |

### O caso "M5 não existe — como contribuir uma peça nova"

Verificado: **não há nenhuma peça M5 em lugar nenhum.** Nenhum arquivo dos
dois repos tem "m5" no nome, e o `standoff/` tem só as 4 peças M3 acima. A
única ocorrência do texto "M5" nos repos é dentro de
`flight-computer/hardware/Telemetria Foguete/fp-info-cache`, que é o cache de
footprints do KiCad listando footprints padrão da biblioteca oficial
(`mountinghole M5 DIN965`) — não é uma peça do time e não tem modelo associado.

Para adicionar um M5 (ou qualquer outra peça) ao pacote:

1. Modele do zero no SolidWorks **ou** importe o STEP comprado
   (`Insert → Part` a partir do `.step`/`.stp` do fornecedor).
2. Salve o nativo em `hardware/mechanical/standoff/` com nome
   lowercase snake_case, sem espaços: `m5_screw_16.SLDPRT`,
   `m5_nut.SLDPRT` (o padrão dos M3 é `<tipo>_<medida>.SLDPRT`).
3. Exporte o neutro: `File → Save As → STEP AP214` com o MESMO nome base
   (`m5_screw_16.STEP`) — este é a fonte de verdade para corte/CAM.
4. Se for imprimível, exporte também `.STL` com o mesmo nome base.
5. Não commite locks `~$*`, não use espaços no nome, use `_v2`/`_v3` se for
   revisão.
6. Atualize `hardware/mechanical/README.md` (se a peça inaugurar uma pasta
   nova) e abra um PR tocando só a pasta `hardware/mechanical/`.
7. Depois, copie o arquivo para `CAD/normas-m3-templates/exemplo/pecas-m3/`
   deste repositório e registre o sha256 em `referencias.md`.

## Armadilhas

Armadilhas observadas no snapshot de 07/10/2026; os itens do `satellite`
valem para o branch `helike-i` (Helike I congelado).

| O que acontece | Por quê | Origem (repo/arquivo) |
|---|---|---|
| Você segue o README e cria `assembly/`, `chassis/`, `srab/` no flight-computer, ou acha que a montagem do FC está "perdida" | O `mechanical/README.md` descreve 5 pastas, mas ele é byte-idêntico em ambos os repos e só descreve a realidade do satellite; no flight-computer `assembly/`, `chassis/` e `srab/` **não existem** | `flight-computer/hardware/mechanical/README.md` vs conteúdo de `flight-computer/hardware/mechanical/` (só `README.md`, `standoff/`, `electronics/`) |
| 5,1 MB de STEP duplicados no repositório | O STEP do ESP32-C3 SuperMini foi salvo duas vezes com nomes diferentes e o conteúdo é byte-idêntico (`c568b0509f6b...`, 2.551.830 bytes cada) | `satellite/hardware/mechanical/electronics/ESP32-C3 SuperMini_TH--3DModel-STEP-56544.STEP` e `.../ESP32-C3_SUPERMINI_TH.step` |
| Uma peça de terceiro aparece como se fosse peça do time em `standoff/` | `Aerozono-Railtest-v2.stl` (3.884 bytes) é um STL de terceiro (nome com hífen/marca alheia) dentro da pasta de parafusos/porcas, e está versionado | `satellite/hardware/mechanical/standoff/Aerozono-Railtest-v2.stl` |
| `git status` sempre sujo e arquivos de 6 bytes versionados; outro usuário falha ao checar | 8 locks de sessão do SolidWorks (`~$*`, 6 bytes) estão **commitados** no satellite; nenhum deles existe no flight-computer | `satellite/hardware/mechanical/{assembly,chassis,electronics,standoff}/~$*` (8 arquivos, todos rastreados pelo git) |
| Script/CI quebra com "No such file or directory" ou o nome não vira URL amigável | STL com espaços no nome; o arquivo `helike_assy - frame-1.STL` existe no working tree (ainda não rastreado) | `satellite/hardware/mechanical/helike_assy - frame-1.STL` (untracked, `??` no `git status`) |
| Naming do README violado: espaços, maiúsculas e hifens em vez de snake_case | `ESP32-C3 SuperMini_TH--3DModel-STEP-56544.STEP`, `Aerozono-Railtest-v2.stl`, `helike_assy - frame-1.STL` e `PCB.step`/`PCB.SLDASM` não seguem "lowercase, snake_case, sem espaços" | `satellite/hardware/mechanical/electronics/` e `satellite/hardware/mechanical/` |
| Você procura uma peça M5 e conclude que o pacote está incompleto | O time ainda não tem nenhuma peça M5; hoje só existe o kit M3 (porca, porca 2,4 mm, parafuso 12 mm, parafuso 15 mm) | `satellite/hardware/mechanical/standoff/` e `flight-computer/hardware/mechanical/standoff/` |
| O STEP que você exportou não é usado e o CAM usa uma versão velha | A regra "mantenha o STEP neutro sempre atualizado como fonte de verdade para corte/CAM" só está escrita no README; nada no repo garante que o STEP seja mais novo que o `.SLDPRT` | `hardware/mechanical/README.md` (seção "Como contribuir") |
| O desenho sai com folha em branco no outro computador | Os `.slddrt` só existem no satellite; não há registro deles em `File Locations` compartilhado | `satellite/hardware/mechanical/A4_*_SERRA_ROCKETRY.slddrt` (absentes em `flight-computer`) |

## Checklist

- [ ] Peça copiada para a pasta do projeto (sem caminho absoluto de outro repo).
- [ ] Nome em lowercase snake_case, sem espaços, sem caractere especial.
- [ ] `.SLDPRT` nativo + `.STEP` AP214 + `.STL` (se imprimível) commitados
      juntos.
- [ ] STEP exportado DEPOIS da última alteração do `.SLDPRT` (fonte de verdade).
- [ ] Revisão nova salva como `_v2`/`_v3`, não sobrescrevendo a anterior.
- [ ] Nenhum lock `~$*` stageado (`git status` limpo deles).
- [ ] Template de folha carregado pelo nome (`A4_LANDSCAPE_SERRA_ROCKETRY` /
      `A4_PORTRAIT_SERRA_ROCKETRY`), não uma folha em branco.
- [ ] STL/STEP de terceiros identificados ou movidos para fora de `standoff/`.
- [ ] Antes de subir: conferir contra `hardware/mechanical/README.md`
      (formatos, pastas, naming).

## Referências

- `referencias.md` deste pacote — tabela repo | arquivo | o que tem lá.
- `satellite@helike-i:hardware/mechanical/README.md` e
  `flight-computer/hardware/mechanical/README.md` — convenções do time
  (byte-idênticos entre si).
- Biblioteca eletrônica `kicad/` (`symbols/`, `footprints/`, `packages3d/`) —
  lado eletrônico dos mesmos projetos.
