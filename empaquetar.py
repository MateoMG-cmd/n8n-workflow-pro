#!/usr/bin/env python3
"""Crea en zips/ un archivo por skill, listo para subir a Claude.  Uso: python empaquetar.py [--revisar]"""
import sys
import zipfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
FUERA = {"__pycache__", "salida", "build", "agentleak.egg-info", "tests", "docs", "pyproject.toml", "action.yml"}
TEXTO = {".md", ".py", ".txt", ".json", ".yml", ".yaml", ""}


def contenido(skill):
    for f in sorted(skill.rglob("*")):
        rel = f.relative_to(skill)
        if f.is_file() and not FUERA & set(rel.parts):
            datos = f.read_bytes()
            if f.suffix in TEXTO:
                datos = datos.replace(b"\r\n", b"\n")
            yield f"{skill.name}/{rel.as_posix()}", datos


def main():
    revisar, mal = "--revisar" in sys.argv, []
    (RAIZ / "zips").mkdir(exist_ok=True)
    for skill in sorted(p.parent for p in (RAIZ / "skills").glob("*/SKILL.md")):
        destino, nuevo = RAIZ / "zips" / f"{skill.name}.zip", dict(contenido(skill))
        if revisar:
            actual = {}
            if destino.exists():
                with zipfile.ZipFile(destino) as z:
                    actual = {n: z.read(n) for n in z.namelist()}
            if actual != nuevo:
                mal.append(destino.name)
            continue
        with zipfile.ZipFile(destino, "w", zipfile.ZIP_DEFLATED) as z:
            for nombre, datos in nuevo.items():
                z.writestr(zipfile.ZipInfo(nombre, (2026, 1, 1, 0, 0, 0)), datos, zipfile.ZIP_DEFLATED)
        print("escrito:", destino.relative_to(RAIZ).as_posix(), len(nuevo), "archivos")
    if mal:
        sys.exit("Desactualizados: " + ", ".join(mal) + ". Corre: python empaquetar.py")


if __name__ == "__main__":
    main()
