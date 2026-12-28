#!/usr/bin/env python3
"""Catálogo de modelos. `rutas` imprime la expresión del proxy; `datos`, el JSON para conftest."""

import json
import re
import sys

import yaml

from comun import RAIZ


def aprobados(directorio=None):
    modelos = [yaml.safe_load(p.read_text()) for p in sorted((directorio or RAIZ / "modelos").glob("*.yaml"))]
    for m in modelos:
        if not re.fullmatch(r"[a-z0-9][a-z0-9.-]{2,60}", m["id"]):
            raise ValueError(f"id de modelo inválido: {m['id']}")
        if m["estado"] not in ("aprobado", "retirado"):
            raise ValueError(f"estado inválido en {m['id']}")
        if (m["proveedor"], m["publisher"], m["ubicacion"]) != ("vertex-ai", "google", "global"):
            raise ValueError(f"{m['id']}: esta versión solo admite Vertex AI, google y global")
    return [m for m in modelos if m["estado"] == "aprobado"]


def rutas(modelos):
    if not modelos:
        raise ValueError("no hay modelos aprobados")
    return "(" + "|".join(m["id"].replace(".", "\\.") for m in modelos) + ")"


if __name__ == "__main__":
    if sys.argv[1:] == ["rutas"]:
        print(rutas(aprobados()))
    elif sys.argv[1:] == ["datos"]:
        print(json.dumps({"catalogo": [m["id"] for m in aprobados()]}))
    else:
        sys.exit("uso: modelos.py rutas|datos")
