"""Revisión estricta: cada objeto y propiedad del tema debe existir en el esquema oficial para ese tipo de visual.
Uso: python strict_theme.py <esquema> <tema>"""
import json, sys
schema = json.load(open(sys.argv[1], encoding="utf-8"))
doc = json.load(open(sys.argv[2], encoding="utf-8"))
def res(node):
    while isinstance(node, dict) and "$ref" in node:
        path = node["$ref"].lstrip("#/").split("/")
        node = schema
        for p in path: node = node[p]
    return node
def props(node):
    node = res(node); out = {}
    if not isinstance(node, dict): return out
    for k in ("allOf", "anyOf", "oneOf"):
        for sub in node.get(k, []): out.update(props(sub))
    out.update(node.get("properties", {}))
    return out
vs_schema = props(schema["properties"]["visualStyles"])
problemas = 0
for vt, styles in doc["visualStyles"].items():
    if vt not in vs_schema:
        print(f"[tipo no definido en esquema] {vt} (aceptado por patternProperties si es visual personalizado)"); continue
    star = props(vs_schema[vt]).get("*")
    objs = props(star) if star else {}
    for obj, arr in styles["*"].items():
        if obj not in objs:
            print(f"[objeto desconocido] {vt}.{obj}"); problemas += 1; continue
        item = res(objs[obj]).get("items", {})
        known = props(item)
        for entry in arr:
            for p in entry:
                if p not in known and p != "$id":
                    print(f"[propiedad desconocida] {vt}.{obj}.{p}"); problemas += 1
print(problemas, "problemas")
