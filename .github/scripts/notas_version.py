"""Imprime la versión de manifest.json o las notas de esa versión sacadas de CHANGELOG.md.

Uso: python notas_version.py version | notas
"""

import json
import pathlib
import re
import sys

RAIZ = pathlib.Path(__file__).resolve().parents[2]


def version() -> str:
    manifest = RAIZ / "custom_components" / "repos_privados" / "manifest.json"
    return json.loads(manifest.read_text(encoding="utf-8"))["version"]


def notas(v: str) -> str:
    texto = (RAIZ / "CHANGELOG.md").read_text(encoding="utf-8")
    patron = re.compile(rf"^## \[?v?{re.escape(v)}\]?[^\n]*\n(.*?)(?=^## |\Z)", re.S | re.M)
    encontrado = patron.search(texto)
    if not encontrado or not encontrado.group(1).strip():
        sys.exit(f"CHANGELOG.md no tiene una sección «## {v}» con contenido")
    return encontrado.group(1).strip() + "\n"


if __name__ == "__main__":
    modo = sys.argv[1] if len(sys.argv) > 1 else "version"
    print(version() if modo == "version" else notas(version()), end="" if modo != "version" else "\n")
