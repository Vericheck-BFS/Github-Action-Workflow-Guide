import json
from pathlib import Path

root = Path("environments")
expected = {"dev", "qa", "staging", "preprod"}
if {p.name for p in root.iterdir()} != expected:
    raise SystemExit("Inventory must contain exactly the four nonprod environments")
for name in sorted(expected):
    data = json.loads((root / name / "config.json").read_text())
    replicas = data.get("replicas")
    minimum = 2 if name in {"staging", "preprod"} else 1
    if data.get("namespace") != name or type(replicas) is not int or replicas < minimum:
        raise SystemExit(f"{name}: check namespace and minimum replicas ({minimum})")
    print(f"{name}: valid")
