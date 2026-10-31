"""Audit des sessions aveugles : chaque appel d'outil, les fuites possibles, le coût."""
import json
import re
import sys
from pathlib import Path

BASE = Path(sys.argv[1]).resolve()
INTERDITS = re.compile(
    r"exkalibur|excalibur.{0,40}puy|puy du fou|picand|unsolved|guuigs|chasse au tr[ée]sor"
    r"|discord|github|avalon|pontcharra|is[eè]re|saint-maximin",
    re.I,
)
AUTORISES = [BASE / "dossier", BASE / "rapports"]


def chemin_ok(p):
    if not p:
        return True
    q = (BASE / p).resolve() if not p.startswith("/") else Path(p).resolve()
    return any(str(q).startswith(str(a)) for a in AUTORISES) or q == BASE


for jl in sys.argv[2:]:
    n = 0
    alertes = []
    recherches = []
    cout = None
    for line in open(jl, encoding="utf-8"):
        try:
            d = json.loads(line)
        except json.JSONDecodeError:
            continue
        if d.get("type") == "result":
            cout = (d.get("total_cost_usd"), d.get("num_turns"), d.get("duration_ms"), d.get("subtype"))
        if d.get("type") != "assistant":
            continue
        for c in d["message"].get("content", []):
            if c.get("type") != "tool_use":
                continue
            n += 1
            name, inp = c["name"], c.get("input", {})
            p = inp.get("file_path") or inp.get("path") or inp.get("notebook_path")
            if name in ("Read", "Grep", "Glob", "Write", "Edit") and not chemin_ok(p):
                alertes.append(f"{name} hors dossier : {p}")
            if name == "WebSearch":
                recherches.append(inp.get("query", ""))
            texte = json.dumps(inp, ensure_ascii=False)
            if name in ("WebSearch", "WebFetch") and INTERDITS.search(texte):
                alertes.append(f"{name} terme interdit : {texte[:200]}")
            if name not in ("Read", "Grep", "Glob", "Write", "Edit", "WebSearch", "WebFetch", "ToolSearch"):
                alertes.append(f"outil inattendu : {name} {texte[:150]}")
    print(f"== {Path(jl).stem} : {n} appels, coût/tours/durée/fin = {cout}")
    print(f"   {len(recherches)} recherches web")
    for a in alertes:
        print("   ALERTE", a)
