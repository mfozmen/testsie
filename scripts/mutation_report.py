#!/usr/bin/env python3
"""Summarise a mutation report: score, survivors, and tests that killed nothing.

Reads Stryker JSON (JS and .NET), PIT XML and gremlins JSON.
Usage: mutation_report.py <report>
"""
import json
import sys
import xml.etree.ElementTree as ET
from collections import Counter

DETECTED = {"KILLED", "TIMEOUT", "TIMEDOUT", "MEMORYERROR", "RUNERROR"}
MISSED = {"SURVIVED": "survived", "LIVED": "survived",
          "NOCOVERAGE": "no coverage", "NOTCOVERED": "no coverage"}


def stryker_place(path, m):
    change = " ".join(m.get("replacement", "").split())
    return (f"{path}:{m['location']['start']['line']} {m['mutatorName']}"
            + (f" -> {change[:80]}" if change else ""))


def read_stryker(data):
    labels = {t["id"]: f"{path} > {t['name']}"
              for path, f in (data.get("testFiles") or {}).items() for t in f["tests"]}
    mutants = [{"where": stryker_place(path, m),
                "status": m["status"],
                "ran": m.get("coveredBy") or [],
                "killers": m.get("killedBy") or []}
               for path, f in data["files"].items() for m in f["mutants"]]
    # Stryker.NET leaves its config out, so its reports always count as partial.
    return mutants, labels, (data.get("config") or {}).get("disableBail") is not True


def read_gremlins(data):
    mutants = [{"where": f"{f['file_name']}:{m['line']} {m['type']}",
                "status": m["status"],
                "ran": m.get("tests_run") or [],
                "killers": m.get("killed_by") or []}
               for f in data["files"] for m in f["mutations"]]
    return mutants, {}, True


def read_pit(root):
    def tests(m, tag):
        return [t for t in (m.findtext(tag) or "").split("|") if t]

    if root.tag != "mutations":
        raise ValueError("not a PIT report")
    mutants = [{"where": f"{m.findtext('mutatedClass')}:{m.findtext('lineNumber')} "
                         f"{m.findtext('description')}",
                "status": m.get("status"),
                "ran": tests(m, "coveringTests"),
                "killers": tests(m, "killingTests") or tests(m, "killingTest")}
               for m in root.iter("mutation")]
    return mutants, {}, root.find("mutation/killingTests") is None


def load(path):
    with open(path, encoding="utf-8-sig") as f:
        text = f.read()
    if text.lstrip().startswith("<"):
        mutants, labels, partial = read_pit(ET.fromstring(text))
        counted = DETECTED
    else:
        data = json.loads(text)
        gremlins = "go_module" in data
        mutants, labels, partial = (read_gremlins if gremlins else read_stryker)(data)
        # gremlins keeps timeouts out of its own score: they may be a slow machine.
        counted = DETECTED - {"TIMEDOUT"} if gremlins else DETECTED

    detected, survivors, ran, killers, skipped = 0, [], set(), set(), Counter()
    for m in mutants:
        status = m["status"].upper().replace(" ", "").replace("_", "")
        ran.update(m["ran"])
        killers.update(m["killers"])
        if status in counted:
            detected += 1
        elif status in MISSED:
            survivors.append(f"{m['where']} ({MISSED[status]})")
        else:
            skipped[m["status"]] += 1
    valid = detected + len(survivors)
    return {"score": 100 * detected / valid if valid else None,
            "survivors": survivors,
            "skipped": skipped,
            "idle": sorted(labels.get(t, t) for t in ran - killers),
            "untouched": sorted(labels[t] for t in labels.keys() - ran - killers),
            "partial": partial}


def main():
    if len(sys.argv) != 2:
        print(__doc__, file=sys.stderr)
        return 2
    try:
        r = load(sys.argv[1])
    except (OSError, ValueError, KeyError, TypeError, AttributeError, ET.ParseError) as e:
        print(f"cannot read {sys.argv[1]}: {type(e).__name__}: {e}", file=sys.stderr)
        return 2

    sys.stdout.reconfigure(encoding="utf-8")
    print("score: n/a (no valid mutants)" if r["score"] is None else f"score: {r['score']:.1f}%")
    if r["skipped"]:
        kinds = ", ".join(f"{s} x{n}" for s, n in sorted(r["skipped"].items()))
        print(f"not counted: {sum(r['skipped'].values())} ({kinds})")
    print(f"\nsurvivors: {len(r['survivors'])}")
    for s in r["survivors"]:
        print(f"- {s}")
    print(f"\nran mutated code, killed nothing: {len(r['idle'])}")
    for t in r["idle"]:
        print(f"- {t}")
    if r["partial"] and r["idle"]:
        print("Unless this run kept going after the first failing test, this list may "
              "accuse good tests: run each one alone before judging it.")
    print(f"\nnever ran mutated code (normal for tests of other files): {len(r['untouched'])}")
    for t in r["untouched"]:
        print(f"- {t}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
