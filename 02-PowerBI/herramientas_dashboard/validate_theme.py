"""Valida un tema de Power BI contra el esquema oficial. Uso: python validate_theme.py <esquema> <tema>"""
import json, sys
from jsonschema import Draft7Validator, Draft202012Validator, validators
schema = json.load(open(sys.argv[1], encoding="utf-8"))
doc = json.load(open(sys.argv[2], encoding="utf-8"))
V = validators.validator_for(schema, default=Draft7Validator)
errs = sorted(V(schema).iter_errors(doc), key=lambda e: list(e.path))
for e in errs[:40]:
    print("/".join(map(str, e.path)), "->", e.message[:220])
print(len(errs), "errores; validador:", V.__name__)
