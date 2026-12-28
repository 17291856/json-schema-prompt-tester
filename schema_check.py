"""Zero-dependency strict JSON Schema validator CLI for LLM outputs."""
from __future__ import annotations

import json
import sys
from pathlib import Path


def validate(obj: dict, schema: dict) -> list[str]:
    errs = []
    if schema.get("type") == "object" and not isinstance(obj, dict):
        return ["Root value must be a JSON object."]
    for k in schema.get("required", []):
        if k not in obj:
            errs.append(f"Missing required field: {k}")
    props = schema.get("properties", {})
    if schema.get("additionalProperties") is False:
        for k in obj:
            if k not in props:
                errs.append(f"Unexpected extra field: {k}")
    for k, spec in props.items():
        if k not in obj:
            continue
        v = obj[k]
        t = spec.get("type")
        if t == "string" and not isinstance(v, str):
            errs.append(f"{k}: expected string")
        elif t == "boolean" and not isinstance(v, bool):
            errs.append(f"{k}: expected boolean")
        elif t == "integer" and (not isinstance(v, int) or isinstance(v, bool)):
            errs.append(f"{k}: expected integer")
        elif t == "number" and (not isinstance(v, (int, float)) or isinstance(v, bool)):
            errs.append(f"{k}: expected number")
        if "enum" in spec and v not in spec["enum"]:
            errs.append(f"{k}: {v!r} not in enum")
    return errs


def main(argv=None) -> int:
    args = argv if argv is not None else sys.argv[1:]
    if len(args) != 2:
        print("Usage: python schema_check.py <schema.json> <output.json>", file=sys.stderr)
        return 2
    errs = validate(json.loads(Path(args[1]).read_text("utf-8")), json.loads(Path(args[0]).read_text("utf-8")))
    print(json.dumps({"valid": not errs, "errors": errs}, indent=2))
    return 0 if not errs else 1


if __name__ == "__main__":
    raise SystemExit(main())
