#!/usr/bin/env python3
"""Walk the Five Questions through inventory.txt and print what is left.

route.py --obj explain --vars M --dv bin --dep ind     filter by the answers
route.py --obj understand                              business branch (no other answers needed)
route.py --find "price"                                search names and questions
route.py --check                                       validate the inventory and its coverage
"""
from __future__ import annotations

import argparse
import itertools
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
STATS = ["clean", "reduce", "describe", "classify", "compare", "predict", "explain", "design", "decide"]
BUSINESS = ["understand", "collect", "define", "model", "specify", "track"]
ALLOWED = {
    "obj": set(STATS + BUSINESS),
    "vars": {"1", "M", "T"},
    "dv": {"none", "cont", "bin", "nom", "ord", "count", "prop", "time", "multi"},
    "dep": {"ind", "rep", "ts", "geo"},
}
WILDCARDS = {"*", "-"}


def load() -> list[dict]:
    rows = []
    for line in (HERE / "inventory.txt").read_text().splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        cells = [c.strip() for c in line.split("|")]
        if len(cells) != 7:
            sys.exit(f"bad row ({len(cells)} cells): {line}")
        name, asks, obj, nvars, dv, dep, how = cells
        tags = {"obj": obj, "vars": nvars, "dv": dv, "dep": dep}
        rows.append({"name": name.lstrip("+"), "taught": name.startswith("+"), "asks": asks, "how": how, **{k: {x.strip() for x in v.split(",")} for k, v in tags.items()}})
    return rows


def widen(answers: dict) -> tuple[dict, list[str]]:
    """Follow the 'same as...' boxes on the Five Questions chart."""
    wide, notes = {k: list(v) for k, v in answers.items()}, []
    if not wide["obj"] or not set(wide["obj"]) <= {"describe", "classify", "compare"}:
        return wide, notes
    if "ts" in wide["dep"] or "geo" in wide["dep"]:
        wide["dep"].append("ind")
        notes.append("Chart rule: the independent-rows methods also apply, with time or location as a grouping factor.")
    if "M" in wide["vars"] and wide["dv"] == ["none"]:
        wide["vars"].append("1")
    return wide, notes


def walk(rows: list[dict], answers: dict) -> tuple[list[dict], list[str]]:
    wide, notes = widen(answers)
    found = [r for r in rows if matches(r, wide)]
    if found or not wide["dep"]:
        return found, notes
    found = [r for r in rows if matches(r, {**wide, "dep": []})]
    return found, notes + ["No exact match. These ignore the dependence between rows: handle it with a random effect, clustered errors, or lags, and say so."]


def matches(row: dict, answers: dict) -> bool:
    return all(not wanted or row[key] & WILDCARDS or row[key] & set(wanted) for key, wanted in answers.items())


def cards() -> set[str]:
    return set(re.findall(r"^### (\S+)", (HERE / "methods.md").read_text(), re.M))


def stories() -> dict[str, str]:
    found = {}
    for line in (HERE / "playbook.md").read_text().split("## Log")[0].splitlines():
        cells = [c.strip() for c in line.strip("|").split("|")]
        if line.startswith("| ") and len(cells) == 3 and cells[0] != "Method":
            found[re.sub(r" [★☆]", "", cells[0])] = ("★ " if "★" in cells[0] else "") + cells[1]
    for num, hook in re.findall(r"^- (10\.\d+) .*· \*(.+)\*$", (HERE / "babok.md").read_text(), re.M):
        found.setdefault(num, hook)
    return found


CARD_FOR = {"lasso": "regularized-regression", "ridge": "regularized-regression", "elastic-net": "regularized-regression",
            "random-forest": "tree-ensembles", "xgboost": "tree-ensembles"}


def key(name: str) -> str:
    return name.split()[0] if name.startswith("10.") else name


def show(rows: list[dict]) -> None:
    known, told = cards(), stories()
    told.update({k.split()[0]: v for k, v in told.items() if k.startswith("10.")})
    taught = [r for r in rows if key(r["name"]) in told or r["name"] in known or r["taught"] or r["name"].startswith("10.")]
    rest = [r for r in rows if r not in taught]
    for title, group in (("JOE KNOWS THESE (story, card, or class)", taught), ("ALSO IN THE INVENTORY", rest)):
        print(f"\n{title}: {len(group)}")
        for r in group:
            card = CARD_FOR.get(r["name"], r["name"])
            print(f"- {r['name']}: {r['asks']} [{r['how']}]" + (f" card: methods.md#{card}" if card in known else ""))
            if key(r["name"]) in told:
                print(f"    story: {told[key(r['name'])]}")


def check(rows: list[dict]) -> int:
    bad = []
    names = [r["name"] for r in rows]
    bad += [f"duplicate: {n}" for n in set(names) if names.count(n) > 1]
    for r in rows:
        for k, ok in ALLOWED.items():
            extra = r[k] - ok - WILDCARDS
            if extra:
                bad.append(f"{r['name']}: unknown {k} {extra}")
    bad += [f"missing technique 10.{n}" for n in range(1, 51) if sum(x.startswith(f"10.{n} ") for x in names) != 1]
    bad += [f"card not in inventory: {c}" for c in cards() - set(names) - set(CARD_FOR.values())]
    stats = [s for s in stories() if not s.startswith("10.") and " " not in s]
    bad += [f"story not in inventory: {s}" for s in stats if s not in names]
    empty = []
    for obj, nvars, dv, dep in itertools.product(STATS[2:7], "1M", sorted(ALLOWED["dv"]), sorted(ALLOWED["dep"])):
        if nvars == "1" and dv != "none":
            continue
        if not walk(rows, {"obj": [obj], "vars": [nvars], "dv": [dv], "dep": [dep]})[0]:
            empty.append(f"{obj}/{nvars}/{dv}/{dep}")
    stat_count = sum(not n.startswith("10.") for n in names)
    print(f"{len(rows)} analyses: {stat_count} statistical, {len(rows) - stat_count} business")
    print("empty leaves:", len(empty), ", ".join(empty))
    print("PROBLEMS:", *bad, sep="\n  ") if bad else print("inventory OK")
    return 1 if bad else 0


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for k, ok in ALLOWED.items():
        p.add_argument(f"--{k}", nargs="+", choices=sorted(ok), default=[])
    p.add_argument("--find")
    p.add_argument("--check", action="store_true")
    a = p.parse_args()
    rows = load()
    if a.check:
        return check(rows)
    if a.find:
        show([r for r in rows if a.find.lower() in (r["name"] + " " + r["asks"]).lower()])
        return 0
    if not a.obj:
        p.error("--obj is required (or use --find / --check)")
    found, notes = walk(rows, {k: getattr(a, k) for k in ALLOWED})
    print(*notes, sep="\n")
    show(found)
    return 0


if __name__ == "__main__":
    sys.exit(main())
