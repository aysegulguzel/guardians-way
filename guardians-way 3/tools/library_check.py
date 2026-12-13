"""Check the kit's libraries and build a simple audit plan.

The kit has three linked tables:
    kit/risk-taxonomy.csv       risks (R-...)
    kit/controls-library.csv    controls (CTL-...) that reduce those risks
    kit/testing-and-metrics.csv tests (TST-...) that show whether controls work
    kit/metrics-catalog.csv     ready-made metrics from open libraries, linked to tests

Usage:
    python tools/library_check.py                 check every link and print coverage
    python tools/library_check.py --plan R-203 R-501
                                                  print the controls and tests for chosen risks

No extra packages needed. Licence: MIT
"""

import csv
import sys
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent / "kit"


def load(name):
    with open(KIT / name, encoding="utf-8") as f:
        return {row["id"]: row for row in csv.DictReader(f)}


def load_metrics():
    with open(KIT / "metrics-catalog.csv", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def ids(cell):
    return [x.strip() for x in (cell or "").split(";") if x.strip() and x.strip() != "–"]


def check(risks, controls, tests, metrics):
    problems = []
    for m in metrics:
        problems += [f"metric '{m['metric']}' points to unknown test {t}" for t in ids(m["tests"]) if t not in tests]
        problems += [f"metric '{m['metric']}' points to unknown risk {r}" for r in ids(m["risks"]) if r not in risks]
    for cid, c in controls.items():
        problems += [f"{cid} points to unknown risk {r}" for r in ids(c["risks"]) if r not in risks]
        problems += [f"{cid} points to unknown test {t}" for t in ids(c["tests"]) if t not in tests]
    for tid, t in tests.items():
        problems += [f"{tid} points to unknown risk {r}" for r in ids(t["risks"]) if r not in risks]
    for rid, r in risks.items():
        if not ids(r["controls"]):
            problems.append(f"{rid} has no control")
        if not ids(r["tests"]):
            problems.append(f"{rid} has no test")
    return problems


def coverage(risks, controls, tests, metrics):
    print(f"{len(risks)} risks, {len(controls)} controls, {len(tests)} tests, {len(metrics)} metrics\n")
    by_domain = {}
    for r in risks.values():
        by_domain.setdefault(r["domain"], []).append(r)
    for domain, rows in by_domain.items():
        print(f"{domain}: {len(rows)} risks")
    print()
    by_cat = {}
    for c in controls.values():
        by_cat[c["category"]] = by_cat.get(c["category"], 0) + 1
    for cat, n in by_cat.items():
        print(f"{cat}: {n} controls")


def plan(risk_ids, risks, controls, tests, metrics):
    chosen_controls, chosen_tests = [], []
    for rid in risk_ids:
        if rid not in risks:
            sys.exit(f"Unknown risk: {rid}")
        r = risks[rid]
        print(f"## {rid} {r['risk']}")
        print(f"Ask: {r['story_prompt']}\n")
        for cid in ids(r["controls"]):
            if cid not in chosen_controls:
                chosen_controls.append(cid)
            print(f"- {cid} {controls[cid]['control']}")
        print()
        for tid in ids(r["tests"]):
            if tid not in chosen_tests:
                chosen_tests.append(tid)
    print("## Tests to run")
    for tid in chosen_tests:
        t = tests[tid]
        print(f"- {tid} {t['test']} ({t['method']}): {t['metric']}")
        print(f"  Evidence to keep: {t['evidence_to_keep']}")
        ready = [m["metric"] + " (" + m["library"] + ")" for m in metrics if tid in ids(m["tests"])]
        if ready:
            print(f"  Ready-made metrics: {'; '.join(ready)}")
    print(f"\n{len(chosen_controls)} controls to check, {len(chosen_tests)} tests to run.")


def main():
    risks = load("risk-taxonomy.csv")
    controls = load("controls-library.csv")
    tests = load("testing-and-metrics.csv")
    metrics = load_metrics()
    if len(sys.argv) > 1 and sys.argv[1] == "--plan":
        plan(sys.argv[2:], risks, controls, tests, metrics)
        return
    problems = check(risks, controls, tests, metrics)
    if problems:
        print("Problems found:")
        print("\n".join(f"- {p}" for p in problems))
        sys.exit(1)
    print("All links are valid.\n")
    coverage(risks, controls, tests, metrics)


if __name__ == "__main__":
    main()
