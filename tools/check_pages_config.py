"""Check .pages.yml against the data files, before Pages CMS does.

Run from the repo root:  python tools/check_pages_config.py

Catches what would otherwise surface as a confusing red box (or lost data)
for an editor:
  - a key in a data file with no field in .pages.yml (a save can drop it)
  - a select value that isn't one of the options
  - a value that fails its field's pattern, INCLUDING empty values, because
    Pages CMS checks patterns on empty boxes too (DECISIONS D-20)
  - a required field that's empty, or text longer than its maxlength
    (the editor would refuse to save the whole section)
Sidebar groups (type: group) are walked into.
"""
import re
import sys
import yaml

cfg = yaml.safe_load(open(".pages.yml"))
comps = cfg.get("components", {})
problems = []


def resolve(f):
    while "component" in f:
        base = dict(comps[f["component"]])
        base.update({k: v for k, v in f.items() if k != "component"})
        f = base
    return f


def options(f):
    return [o["value"] if isinstance(o, dict) else o for o in f["options"]["values"]]


def check_value(f, v, where):
    t = f.get("type")
    empty = v is None or v == ""
    if f.get("required") and empty:
        problems.append(f"{where}: required but empty")
    if t == "select" and not empty and v not in options(f):
        problems.append(f"{where}: {v!r} not an option")
    elif t == "boolean" and not isinstance(v, bool):
        problems.append(f"{where}: not true/false")
    if f.get("pattern") and t in ("string", "text"):
        if not re.match(f["pattern"]["regex"], "" if v is None else str(v)):
            problems.append(f"{where}: {v!r} fails pattern" + (" (empty box would be blocked)" if empty else ""))
    maxlen = (f.get("options") or {}).get("maxlength")
    if maxlen and isinstance(v, str) and len(v) > maxlen:
        problems.append(f"{where}: {len(v)} characters, over the {maxlen} limit")


def check(d, fields, path):
    fm = {}
    for f in fields:
        f = resolve(f)
        if "name" not in f:
            problems.append(f"{path}: field without a name")
            continue
        fm[f["name"]] = f
    if not isinstance(d, dict):
        problems.append(f"{path}: expected an object")
        return
    for k, v in d.items():
        if k not in fm:
            problems.append(f"{path}.{k}: NOT IN CONFIG")
            continue
        f = fm[k]
        if f.get("type") == "object":
            if f.get("list") and not isinstance(v, list):
                problems.append(f"{path}.{k}: config says list")
                continue
            for i, it in enumerate(v if f.get("list") else [v]):
                check(it, f["fields"], f"{path}.{k}[{i}]")
        else:
            check_value(f, v, f"{path}.{k}")


def entries(items):
    for c in items:
        if c.get("type") == "group":
            yield from entries(c["items"])
        else:
            yield c


for c in entries(cfg["content"]):
    check(yaml.safe_load(open(c["path"])), c["fields"], c["name"])

print("\n".join(problems) or "ALL KEYS COVERED, ALL VALUES VALID")
sys.exit(1 if problems else 0)
