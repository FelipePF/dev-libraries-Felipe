#!/usr/bin/env python3
"""Varre os repositórios configurados em repos.toml e gera:

  docs/matriz.csv     -> tabela longa repo,item,categoria,contagem
  docs/inventario.md  -> ranking de recorrência, Jaccard entre pares e matriz pivot

Uso: python3 tools/scan/scan.py
"""

from __future__ import annotations

import csv
import json
import re
import sys
import tomllib
from collections import Counter, defaultdict
from configparser import ConfigParser
from datetime import date
from itertools import combinations
from pathlib import Path

BASE = Path(__file__).resolve().parents[2]
CFG_PATH = Path(__file__).with_name("repos.toml")

INCLUDE_RE = re.compile(r'^\s*#\s*include\s*[<"]([^>"]+)[>"]', re.M)
IMPORT_RE = re.compile(r'^\s*(?:from|import)\s+([A-Za-z_][A-Za-z_0-9]*)', re.M)
VERSION_RE = re.compile(r'\s*[@<>=!~\[;].*$')

EXT_CONTEUDO = {".h", ".hpp", ".c", ".cpp", ".cc", ".ino"}
EXT_PY = {".py", ".ipynb"}


def carrega_config() -> dict:
    with CFG_PATH.open("rb") as fh:
        return tomllib.load(fh)


def normaliza_bruto(token: str) -> str:
    """Remove versões/comentários de um token vindo de manifesto."""
    token = token.split("#")[0].strip()
    token = VERSION_RE.sub("", token).strip()
    return token


def aplica_alias(token: str, aliases: list[tuple[re.Pattern, str]]) -> str | None:
    for padrao, canonico in aliases:
        if padrao.match(token):
            return canonico or None  # regra com destino vazio descarta o item
    return token


def anda(root: Path, exclui_dirs: set[str]):
    """Percorre o repositório podando pastas excluídas."""
    for caminho, dirs, arquivos in root.walk(on_error=lambda _e: None):
        dirs[:] = [d for d in dirs if d not in exclui_dirs]
        for nome in arquivos:
            if nome.startswith("~$") or nome.startswith("."):
                continue
            yield caminho / nome


def coleta_arquivos(root: Path, exclui_dirs: set[str]) -> list[Path]:
    return [p for p in anda(root, exclui_dirs) if not p.is_symlink()]


def extrai_platformio(caminho: Path, saida: Counter, toolchain: Counter) -> None:
    cfg = ConfigParser(interpolation=None, strict=False)
    try:
        cfg.read(caminho, encoding="utf-8")
    except Exception:
        return
    for secao in cfg.sections():
        ops = dict(cfg.items(secao))
        if "platform" in ops:
            toolchain[f"platformio/{ops['platform'].strip()}"] += 1
        if "framework" in ops:
            for fw in re.split(r"[,\s]+", ops["framework"].strip()):
                if fw:
                    toolchain[f"framework/{fw}"] += 1
        if "board" in ops:
            toolchain[f"board/{ops['board'].strip()}"] += 1
        for linha in ops.get("lib_deps", "").splitlines():
            linha = normaliza_bruto(linha)
            if linha and not linha.startswith("["):
                saida[("biblioteca-c", linha)] += 1
        for op in ("test_framework", "monitor_speed"):
            if op in ops:
                continue


def extrai_requirements(caminho: Path, saida: Counter) -> None:
    for linha in caminho.read_text(encoding="utf-8", errors="replace").splitlines():
        item = normaliza_bruto(linha)
        if item and not item.startswith("-") and not item.startswith("."):
            saida[("biblioteca-python", item)] += 1


def extrai_pyproject(caminho: Path, saida: Counter, ferramentas: Counter) -> None:
    try:
        dados = tomllib.loads(caminho.read_text(encoding="utf-8"))
    except Exception:
        return
    for dep in dados.get("project", {}).get("dependencies", []):
        item = normaliza_bruto(dep)
        if item:
            saida[("biblioteca-python", item)] += 1
    for grupo in ("dev", "test"):
        for dep in dados.get("dependency-groups", {}).get(grupo, []):
            item = normaliza_bruto(dep)
            if item:
                ferramentas[item] += 1
    ferr = dados.get("tool", {}).keys()
    for nome in ferr:
        if nome in {"ruff", "pylint", "black", "mypy", "pytest"}:
            ferramentas[nome] += 1


def extrai_package_json(caminho: Path, saida: Counter, ferramentas: Counter) -> None:
    try:
        dados = json.loads(caminho.read_text(encoding="utf-8"))
    except Exception:
        return
    for chave, ver in {**dados.get("dependencies", {}), **dados.get("devDependencies", {})}.items():
        saida[("biblioteca-js", chave)] += 1
    if dados.get("scripts"):
        ferramentas["npm-scripts"] += 1


def extrai_imports_py(texto: str, saida: Counter) -> None:
    for linha in texto.splitlines():
        m = IMPORT_RE.match(linha)
        if m:
            saida[("biblioteca-python", m.group(1))] += 1


def extrai_notebook(caminho: Path, saida: Counter) -> None:
    try:
        nb = json.loads(caminho.read_text(encoding="utf-8"))
    except Exception:
        return
    for celula in nb.get("cells", []):
        if celula.get("cell_type") != "code":
            continue
        fonte = celula.get("source", [])
        if isinstance(fonte, str):
            fonte = fonte.splitlines(keepends=True)
        extrai_imports_py("".join(fonte), saida)


def main() -> int:
    cfg = carrega_config()
    exclui = set(cfg.get("exclui_dirs", []))
    aliases = [(re.compile(p, re.I), c) for p, c in cfg.get("aliases", {}).items()]
    categorias_cfg: dict[str, str] = cfg.get("categorias", {})

    matriz: dict[str, Counter] = {}
    origem: dict[tuple[str, str], set[str]] = defaultdict(set)
    toolchains: dict[str, Counter] = {}
    resumo_repo: dict[str, dict] = {}

    for repo in cfg["repos"]:
        nome = repo["nome"]
        root = Path(repo["path"])
        if not root.is_absolute():
            root = (BASE / root).resolve()
        if not root.is_dir():
            print(f"AVISO: não achei {root}", file=sys.stderr)
            continue

        arquivos = coleta_arquivos(root, exclui)
        basenames = {p.name for p in arquivos}
        cont: Counter = Counter()
        tc: Counter = Counter()
        fontes: dict[tuple[str, str], set[str]] = defaultdict(set)

        def add(categoria: str, bruto: str, origem_: str) -> None:
            bruto = normaliza_bruto(bruto)
            if not bruto:
                return
            cont[(categoria, bruto)] += 1
            fontes[(categoria, bruto)].add(origem_)

        for p in arquivos:
            ext = p.suffix.lower()
            rel = p.relative_to(root)

            if ext == ".ini" and p.name == "platformio.ini":
                antes = Counter()
                tc_antes = Counter()
                extrai_platformio(p, antes, tc_antes)
                for (cat, item), n in antes.items():
                    cont[(cat, item)] += n
                    fontes[(cat, item)].add(str(rel))
                tc.update(tc_antes)
            elif p.name in {"requirements.txt", "requirements-dev.txt"}:
                antes = Counter()
                extrai_requirements(p, antes)
                for (cat, item), n in antes.items():
                    cont[(cat, item)] += n
                    fontes[(cat, item)].add(str(rel))
            elif p.name == "pyproject.toml":
                antes, ferr = Counter(), Counter()
                extrai_pyproject(p, antes, ferr)
                for (cat, item), n in antes.items():
                    cont[(cat, item)] += n
                    fontes[(cat, item)].add(str(rel))
                for item in ferr:
                    cont[("ferramenta", item)] += 1
                    fontes[("ferramenta", item)].add(str(rel))
            elif p.name == "package.json" and "node_modules" not in rel.parts:
                antes, ferr = Counter(), Counter()
                extrai_package_json(p, antes, ferr)
                for (cat, item), n in antes.items():
                    cont[(cat, item)] += n
                    fontes[(cat, item)].add(str(rel))
                for item in ferr:
                    cont[("ferramenta", item)] += 1
                    fontes[("ferramenta", item)].add(str(rel))
            elif ext in EXT_CONTEUDO:
                texto = p.read_text(encoding="utf-8", errors="replace")
                for inc in INCLUDE_RE.findall(texto):
                    if Path(inc).name in basenames:
                        continue  # header local do projeto
                    add("biblioteca-c", Path(inc).name, str(rel))
            elif ext == ".py":
                texto = p.read_text(encoding="utf-8", errors="replace")
                antes = Counter()
                extrai_imports_py(texto, antes)
                for (cat, item), n in antes.items():
                    cont[(cat, item)] += n
                    fontes[(cat, item)].add(str(rel))
            elif ext == ".ipynb":
                antes = Counter()
                extrai_notebook(p, antes)
                for (cat, item), n in antes.items():
                    cont[(cat, item)] += n
                    fontes[(cat, item)].add(str(rel))
            elif ext == ".kicad_mod":
                add("hardware-kicad", f"footprint/{p.stem}", str(rel))
                cont[("ferramenta", "kicad")] += 1
            elif ext == ".kicad_sym":
                add("hardware-kicad", f"simbolo-lib/{p.stem}", str(rel))
                cont[("ferramenta", "kicad")] += 1
            elif ext == ".kicad_pro" and "_restore" not in str(rel):
                cont[("ferramenta", "kicad")] += 1
            elif ext in {".sldprt", ".sldasm"}:
                add("mecanica", f"cad/{p.stem.lower()}", str(rel))
            elif ext == ".slddrt":
                add("mecanica", f"template-desenho/{p.stem.lower()}", str(rel))
            elif ext in {".step", ".stp"} and "electronics" in rel.parts:
                add("mecanica", f"cad-eletronico/{p.stem.lower()}", str(rel))

        # aplica aliases de forma uniforme e descarta módulos python locais
        locais: set[str] = set()
        for p in arquivos:
            if p.suffix == ".py":
                locais.add(p.stem)
                locais.add(p.parent.name)

        aplicado: Counter = Counter()
        fontes_aplicado: dict[tuple[str, str], set[str]] = defaultdict(set)
        for (cat, bruto), n in cont.items():
            item = aplica_alias(bruto, aliases)
            if not item:
                continue
            if cat == "biblioteca-python" and item in locais:
                continue
            categoria = categorias_cfg.get(item, cat)
            aplicado[(categoria, item)] += n
            fontes_aplicado[(categoria, item)] |= fontes.get((cat, bruto), set())

        for (cat, item), fontes_ in fontes_aplicado.items():
            origem[(nome, item)] |= fontes_

        # toolchain inferida quando o repo não usa platformio
        exts = {p.suffix.lower() for p in arquivos}
        if ".ino" in exts:
            tc["arduino-ide"] += 1
        if ".py" in exts:
            tc["python"] += 1
        if ".ipynb" in exts:
            tc["jupyter"] += 1
        if ".sldprt" in exts or ".sldasm" in exts:
            tc["solidworks"] += 1
        if ".kicad_pro" in exts:
            tc["kicad"] += 1

        matriz[nome] = aplicado
        toolchains[nome] = tc
        resumo_repo[nome] = {
            "arquivos": len(arquivos),
            "itens": len(aplicado),
            "toolchain": sorted(tc),
        }

    escreve_csv(matriz)
    escreve_inventario(matriz, origem, toolchains, resumo_repo, cfg)
    print(f"{len(matriz)} repositórios varridos -> docs/matriz.csv, docs/inventario.md")
    return 0


def escreve_csv(matriz: dict[str, Counter]) -> None:
    destino = BASE / "docs" / "matriz.csv"
    with destino.open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["repo", "categoria", "item", "contagem"])
        for repo in sorted(matriz):
            for (cat, item), n in sorted(matriz[repo].items()):
                w.writerow([repo, cat, item, n])


def escreve_inventario(matriz, origem, toolchains, resumo_repo, cfg) -> None:
    repos = sorted(matriz)
    conjuntos = {r: {item for (_c, item) in matriz[r]} for r in repos}

    recorrencia = defaultdict(list)
    for repo in repos:
        for item in conjuntos[repo]:
            recorrencia[item].append(repo)
    ranking = sorted(
        ((item, rs) for item, rs in recorrencia.items() if len(rs) >= 2),
        key=lambda x: (-len(x[1]), x[0]),
    )

    pares = []
    for a, b in combinations(repos, 2):
        inter = conjuntos[a] & conjuntos[b]
        uni = conjuntos[a] | conjuntos[b]
        pares.append((a, b, len(inter & uni) and len(inter) / len(uni), inter))
    pares.sort(key=lambda x: -x[2])

    itens_rank = [item for item, _rs in ranking]
    linhas = [
        "# Inventário de similaridades",
        "",
        f"Gerado por `tools/scan/scan.py` em {date.today().isoformat()}.",
        "Não editar manualmente — rode o script de novo.",
        "",
        "## Repos varridos",
        "",
        "| repo | arquivos | itens únicos | toolchain |",
        "|---|---:|---:|---|",
    ]
    for r in repos:
        tc = ", ".join(resumo_repo[r]["toolchain"]) or "—"
        linhas.append(
            f"| {r} | {resumo_repo[r]['arquivos']} | {resumo_repo[r]['itens']} | {tc} |"
        )

    linhas += [
        "",
        "## Recorrência (itens em 2+ repositórios)",
        "",
        "| item | categoria | n | repos |",
        "|---|---|---:|---|",
    ]
    for item, rs in ranking:
        cat = next(
            (c for r in rs for (c, i) in matriz[r] if i == item), "?"
        )
        linhas.append(f"| `{item}` | {cat} | {len(rs)} | {', '.join(sorted(rs))} |")

    linhas += [
        "",
        "## Similaridade entre pares (Jaccard)",
        "",
        "| repo A | repo B | jaccard | itens em comum |",
        "|---|---|---:|---|",
    ]
    for a, b, j, inter in pares:
        linhas.append(f"| {a} | {b} | {j:.2f} | {len(inter)} |")

    linhas += [
        "",
        "## Matriz repo × item (contagem de sinais)",
        "",
        "| item | " + " | ".join(repos) + " |",
        "|---|" + "---:|" * len(repos),
    ]
    for item in itens_rank:
        cells = []
        for r in repos:
            n = next((n for (c, i), n in matriz[r].items() if i == item), 0)
            cells.append(str(n) if n else "·")
        linhas.append(f"| `{item}` | " + " | ".join(cells) + " |")

    linhas += [
        "",
        "## Detalhe por repositório",
        "",
    ]
    for r in repos:
        linhas.append(f"### {r}")
        linhas.append("")
        por_cat = defaultdict(list)
        for (cat, item), n in sorted(matriz[r].items()):
            por_cat[cat].append((item, n))
        for cat in sorted(por_cat):
            itens = ", ".join(f"{i} ({n})" for i, n in por_cat[cat][:12])
            linhas.append(f"- **{cat}**: {itens}")
        linhas.append("")

    linhas += [
        "## Como reproduzir",
        "",
        "```bash",
        "python3 tools/scan/scan.py",
        "```",
        "",
        "Configuração (repositórios, exclusões, aliases): `tools/scan/repos.toml`.",
        "",
    ]

    (BASE / "docs" / "inventario.md").write_text(
        "\n".join(linhas), encoding="utf-8"
    )


if __name__ == "__main__":
    sys.exit(main())
