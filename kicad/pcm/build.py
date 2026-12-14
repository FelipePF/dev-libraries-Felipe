#!/usr/bin/env python3
"""Gera os pacotes do KiCad PCM (Plugin and Content Manager) e os JSONs do repositório.

Uso (a partir da raiz do repositório):
    python3 kicad/pcm/build.py                # URLs apontando para a branch main
    python3 kicad/pcm/build.py --ref feat/x   # URLs apontando para outra branch

Saída em kicad/pcm/: repository.json, packages.json e packages/<id>-<versão>.zip.
"""
import argparse
import datetime
import hashlib
import json
import re
import zipfile
from pathlib import Path

KICAD = Path(__file__).resolve().parent.parent
PCM = KICAD / "pcm"

REPO_WEB = "https://github.com/Serra-Rocketry/dev-libraries"
RAW = "https://raw.githubusercontent.com/Serra-Rocketry/dev-libraries/{ref}"
SCHEMA = "https://go.kicad.org/pcm/schemas/v2"
AUTHOR = {"name": "Serra Rocketry", "contact": {"web": REPO_WEB}}
VERSION = "1.0.0"
KICAD_MIN = "10.0"
LICENSE = "unrestricted"
THIRD_PARTY = "${KICAD10_3RD_PARTY}"
LIB_PREFIX = "PCM_"

COMPONENTS = {
    "MICROSD": ("MicroSD card module", "Módulo de cartão MicroSD (SPI) para registro de voo."),
    "GY-NEO-M8N": ("GY-NEO-M8N GPS module", "Módulo GPS/GNSS u-blox NEO-M8N (GY-GPSV3-NEO-M8N), UART."),
    "BMP280": ("BMP280 barometer", "Barômetro Bosch BMP280 (módulo GY-BMP280), I2C/SPI."),
    "BMP390": ("BMP390 barometer", "Barômetro Bosch BMP390 (módulo CJMCU-390), I2C/SPI."),
    "ICM20602": ("ICM20602 IMU", "IMU TDK ICM-20602 (módulo GY-ICM20602), I2C/SPI."),
    "PLACALORA": ("LoRa RFM95W breakout with SMA", "Placa adaptadora LoRa RFM95W com conector SMA (placalora rev 1), headers 1x8."),
    "LSM6DS3": ("LSM6DS3 IMU breakout", "Breakout SparkFun SEN-13339 do IMU LSM6DS3 (acelerômetro + giroscópio), headers 2,54 mm."),
}

EXCLUDED = {
    "RFM95W": "modelo 3D de terceiros sem licença de redistribuição documentada (ver kicad/README.md)",
}


def identifier(name):
    return f"com.github.serra-rocketry.{name.lower()}"


def build_archive(name, ref_base):
    ident = identifier(name)
    ident_us = ident.replace(".", "_")
    title, short = COMPONENTS[name]

    sym = (KICAD / "symbols" / f"{name}.kicad_sym").read_text(encoding="utf-8")
    sym, n = re.subn(
        r'\(property "Footprint" ""',
        lambda _: f'(property "Footprint" "{LIB_PREFIX}{name}:{name}"',
        sym,
    )
    assert n == 1, f"{name}: campo Footprint do símbolo não encontrado"

    fp_path = KICAD / "footprints" / f"{name}.pretty" / f"{name}.kicad_mod"
    fp = fp_path.read_text(encoding="utf-8")
    model_dir = f"{THIRD_PARTY}/3dmodels/{ident_us}/{name}.3dshapes/"
    fp, n = re.subn(
        r"\$\{SERRA_PACKAGES3D\}/[^/]+/",
        lambda _: model_dir,
        fp,
    )
    assert n == 1, f"{name}: referência 3D não encontrada no footprint"

    step = (KICAD / "packages3d" / name / f"{name}.step").read_bytes()

    meta = {
        "name": title,
        "description": short,
        "description_full": (
            f"{short} Símbolo com footprint associado, footprint e modelo 3D, "
            f"do repositório Serra Rocketry dev-libraries. Dimensões nominais: "
            f"conferir com paquímetro antes de produção (ver README do repositório)."
        ),
        "identifier": ident,
        "type": "library",
        "author": AUTHOR,
        "license": LICENSE,
        "resources": {"homepage": REPO_WEB},
        "versions": [
            {"version": VERSION, "status": "testing", "kicad_version": KICAD_MIN}
        ],
    }

    files = {
        f"symbols/{name}.kicad_sym": sym.encode("utf-8"),
        f"footprints/{name}.pretty/{name}.kicad_mod": fp.encode("utf-8"),
        f"3dmodels/{name}.3dshapes/{name}.step": step,
    }
    install_size = sum(len(v) for v in files.values())
    archive_meta = {"$schema": SCHEMA, **meta}
    files = {"metadata.json": (json.dumps(archive_meta, indent=4, ensure_ascii=False) + "\n").encode("utf-8"), **files}

    out_dir = PCM / "packages"
    out_dir.mkdir(parents=True, exist_ok=True)
    zip_name = f"{ident}-{VERSION}.zip"
    zip_path = out_dir / zip_name
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for arc, data in files.items():
            info = zipfile.ZipInfo(arc, date_time=(2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            zf.writestr(info, data)

    blob = zip_path.read_bytes()
    version = {
        "version": VERSION,
        "status": "testing",
        "kicad_version": KICAD_MIN,
        "download_url": f"{ref_base}/kicad/pcm/packages/{zip_name}",
        "download_sha256": hashlib.sha256(blob).hexdigest(),
        "download_size": len(blob),
        "install_size": install_size,
    }
    pkg = {k: v for k, v in meta.items() if k != "versions"}
    pkg["versions"] = [version]
    return pkg


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--ref", default="main", help="branch ou tag usada nas URLs de download")
    args = parser.parse_args()
    ref_base = RAW.format(ref=args.ref)

    known = set(COMPONENTS) | set(EXCLUDED)
    found = {p.stem for p in (KICAD / "symbols").glob("*.kicad_sym")}
    assert found <= known, f"componentes sem entrada em COMPONENTS/EXCLUDED: {sorted(found - known)}"

    for stale in (PCM / "packages").glob("*.zip"):
        stale.unlink()

    packages = [build_archive(n, ref_base) for n in COMPONENTS if n in found]

    packages_json = json.dumps({"packages": packages}, indent=4, ensure_ascii=False) + "\n"
    (PCM / "packages.json").write_text(packages_json, encoding="utf-8")
    packages_sha = hashlib.sha256(packages_json.encode("utf-8")).hexdigest()

    now = datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0)
    repository = {
        "$schema": SCHEMA,
        "schema_version": 2,
        "name": "Serra Rocketry - dev-libraries",
        "maintainer": AUTHOR,
        "packages": {
            "url": f"{ref_base}/kicad/pcm/packages.json",
            "sha256": packages_sha,
            "update_timestamp": int(now.timestamp()),
            "update_time_utc": now.strftime("%Y-%m-%d %H:%M:%S"),
        },
    }
    (PCM / "repository.json").write_text(
        json.dumps(repository, indent=4, ensure_ascii=False) + "\n", encoding="utf-8"
    )

    print(f"Repositório: {ref_base}/kicad/pcm/repository.json")
    for p in packages:
        v = p["versions"][0]
        print(f"  {p['identifier']}  {v['download_size']:>7} bytes  sha256 {v['download_sha256'][:12]}")
    for name, why in EXCLUDED.items():
        print(f"  (fora do pacote) {name}: {why}")


if __name__ == "__main__":
    main()
