# -*- coding: utf-8 -*-
"""Valida un informe PBIR contra los esquemas oficiales y contra el modelo (TMDL).

Uso: python -P validate_report.py <carpeta_definition> <carpeta_esquemas> <carpeta_tmdl>
"""
import glob
import json
import os
import re
import sys

from jsonschema import Draft7Validator
from referencing import Registry, Resource
from referencing.jsonschema import DRAFT7

BASE = "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/"


def build_registry(schema_dir):
    resources = []
    for path in glob.glob(os.path.join(schema_dir, "**", "*.json"), recursive=True):
        rel = os.path.relpath(path, schema_dir).replace(os.sep, "/")
        contents = json.load(open(path, encoding="utf-8"))
        res = Resource.from_contents(contents, default_specification=DRAFT7)
        resources.append((BASE + rel, res))
        if isinstance(contents, dict) and contents.get("$id"):
            resources.append((contents["$id"], res))
    return Registry().with_resources(resources)


def model_objects(tmdl_dir):
    cols, meas = set(), set()
    for path in glob.glob(os.path.join(tmdl_dir, "tables", "*.tmdl")):
        table = None
        for line in open(path, encoding="utf-8"):
            m = re.match(r"^table\s+'?(.+?)'?\s*$", line)
            if m:
                table = m.group(1)
                continue
            m = re.match(r"^\tcolumn\s+'?(.+?)'?\s*(=.*)?$", line)
            if m:
                cols.add((table, m.group(1).strip()))
                continue
            m = re.match(r"^\tmeasure\s+'(.+?)'\s*=|^\tmeasure\s+([^'=\s][^=]*?)\s*=", line)
            if m:
                meas.add((table, (m.group(1) or m.group(2)).strip()))
    return cols, meas


def walk_fields(node, out):
    if isinstance(node, dict):
        for kind in ("Column", "Measure"):
            if kind in node and isinstance(node[kind], dict) and "Property" in node[kind]:
                src = node[kind].get("Expression", {}).get("SourceRef", {})
                if "Entity" in src:
                    out.append((kind, src["Entity"], node[kind]["Property"]))
        for v in node.values():
            walk_fields(v, out)
    elif isinstance(node, list):
        for v in node:
            walk_fields(v, out)


def main(defdir, schema_dir, tmdl_dir):
    registry = build_registry(schema_dir)
    cols, meas = model_objects(tmdl_dir)
    errors = 0
    files = sorted(glob.glob(os.path.join(defdir, "**", "*.json"), recursive=True))
    for path in files:
        doc = json.load(open(path, encoding="utf-8"))
        sid = doc.get("$schema")
        if not sid:
            continue
        schema = registry.contents(sid)
        validator = Draft7Validator(schema, registry=registry)
        errs = sorted(validator.iter_errors(doc), key=lambda e: list(e.path))
        rel = os.path.relpath(path, defdir)
        for e in errs[:5]:
            errors += 1
            print(f"ESQUEMA {rel}: {'/'.join(map(str, e.path))}: {e.message[:200]}")
        fields = []
        walk_fields(doc, fields)
        for kind, ent, prop in fields:
            ok = (ent, prop) in (cols if kind == "Column" else meas)
            if not ok:
                errors += 1
                print(f"MODELO {rel}: no existe {kind} {ent}[{prop}]")
    print(f"{len(files)} archivos revisados; {errors} errores")
    print(f"(modelo: {len(cols)} columnas, {len(meas)} medidas)")
    return errors


if __name__ == "__main__":
    sys.exit(1 if main(*sys.argv[1:4]) else 0)
