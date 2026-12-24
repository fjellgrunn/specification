"""Offline corpus checks. Negative vectors run in all three Schema runtimes."""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def load(file):
    return json.loads((ROOT / (file + ".json")).read_text(encoding="utf-8"))


def token(k):
    return (k["kt"], k["pk"], *((p["kt"], p["lk"]) for p in k.get("loc", [])))


def check():
    assert load("domain.schema")["$schema"].endswith("2020-12/schema")
    for name in ["cup", "ledger"]:
        rows = load(f"fixtures/{name}-items")
        d = load(f"fixtures/{name}")
        assert [row["key"] for row in rows] == load(f"examples/{name}-key")
        keys = {token(r["key"]) for r in rows}
        assert len(keys) == len(rows)
        for r in rows:
            kt, pk, *loc = token(r["key"])
            spec = d["items"][kt]
            assert type(pk) is (int if spec["id"] == "integer" else str)
            assert [p for p, _ in loc] == spec["parents"]
            if loc:
                assert (*loc[0], *loc[1:]) in keys
            for ref in r.get("refs", {}).values():
                assert token(ref["key"]) in keys
    cases = load("fixtures/cases")
    assert len({v["name"] for v in cases}) == len(cases) >= 58
    for v in cases:
        assert v["op"] in {"validate", "domain"} and type(v["valid"]) is bool
        target = load(
            "fixtures/" + v["fixture"] + ("-items" if v["op"] == "validate" else "")
        )
        for part in v["path"][:-1]:
            target = target[part]
        if v["path"] and isinstance(target, list):
            assert 0 <= v["path"][-1] < len(target)
    print(f"Checked two closed examples and {len(cases)} fixture definitions.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    check()
