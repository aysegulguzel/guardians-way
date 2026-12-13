"""Turn a risk card (YAML) into a readable one-page report in Markdown.

Usage:
    pip install pyyaml
    python tools/risk_card_report.py commons/cases/sweden-welfare-fraud.yaml > report.md

Licence: MIT
"""

import sys

try:
    import yaml
except ImportError:
    sys.exit("This script needs PyYAML. Install it with: pip install pyyaml")

VERDICT_ICON = {"ready to use": "🟢", "use with safeguards": "🟡", "not yet": "🔴"}


def level(score):
    """Risk level from likelihood x magnitude, using the toolkit's key."""
    if not score:
        return "not scored"
    if score <= 3:
        return "low"
    if score <= 6:
        return "medium"
    return "high priority"


def text(value, empty="—"):
    if value is None or value == "" or value == []:
        return empty
    if isinstance(value, list):
        return ", ".join(str(v) for v in value)
    return str(value)


def report(card):
    out = []
    system = card.get("system") or {}
    verdict = card.get("verdict") or {}
    decision = (verdict.get("decision") or "").strip().lower()

    out.append(f"# {text(card.get('title'), 'Untitled risk card')}")
    out.append("")
    out.append(f"**Verdict:** {VERDICT_ICON.get(decision, '⚪')} {text(verdict.get('decision'), 'not decided')}")
    out.append("")
    out.append(f"**System:** {text(system.get('name'))} · **Operator:** {text(system.get('operator'))} · "
               f"**Country:** {text(system.get('country'))} · **Sector:** {text(system.get('sector'))}  ")
    out.append(f"**Technology:** {text(system.get('technology'))} · "
               f"**EU AI Act:** {text(system.get('eu_ai_act_classification'))}  ")
    out.append(f"**Status:** {text(card.get('status'))} · **Last updated:** {text(card.get('last_updated'))}")
    out.append("")

    cida = card.get("cida") or {}
    out.append("## The system in plain words")
    for key, label in [("context", "Context"), ("inputs", "Inputs"), ("decision", "Decision"), ("action", "Action")]:
        out.append(f"- **{label}:** {text(cida.get(key))}")
    out.append("")

    stakeholders = card.get("stakeholders") or {}
    groups = [(k, v) for k, v in stakeholders.items() if v]
    if groups:
        out.append("## Stakeholders")
        for key, value in groups:
            out.append(f"- **{key.replace('_', ' ').capitalize()}:** {text(value)}")
        out.append("")

    stories = card.get("stories") or []
    if stories:
        out.append("## Stories")
        for s in stories:
            out.append(f"- **{text(s.get('who'))}:** {text(s.get('story'))}")
            if s.get("what_could_go_well"):
                out.append(f"  - *What could go well:* {s['what_could_go_well']}")
        out.append("")

    risks = card.get("risks") or []
    if risks:
        def assumed(r):
            return (r.get("likelihood") or 0) * (r.get("magnitude") or 0)

        def tested(r):
            return (r.get("likelihood_after") or 0) * (r.get("magnitude_after") or 0)

        def current(r):
            return tested(r) or assumed(r)

        out.append("## Risks")
        out.append("")
        out.append("Scores start as assumptions. Where a test has been run, the risk is scored again on the evidence.")
        out.append("")
        out.append("| ID | Harm | Who | Cause | Assumed score | Evidence | Score after testing | Level now | Mitigation |")
        out.append("|---|---|---|---|---|---|---|---|---|")
        for r in sorted(risks, key=current, reverse=True):
            a, t = assumed(r), tested(r)
            out.append(
                f"| {text(r.get('id'))} | {text(r.get('harm'))} | {text(r.get('affected'))} | "
                f"{text(r.get('cause'))} | {a if a else '—'} | {text(r.get('evidence'), 'not tested')} | "
                f"{t if t else '—'} | {level(current(r))} | {text(r.get('mitigation'))} |"
            )
        out.append("")

        checked = [r for r in risks if r.get("assumption") or r.get("hypothesis")]
        if checked:
            out.append("## Assumptions and evidence")
            out.append("")
            for r in checked:
                out.append(f"### {text(r.get('id'))} {text(r.get('harm'))}")
                for key, label in [("assumption", "Assumption"), ("hypothesis", "Hypothesis"),
                                   ("metric", "Metric"), ("why_this_metric", "Why this metric"),
                                   ("metrics_rejected", "Metrics considered and rejected"),
                                   ("test", "Test"), ("test_result", "Result"), ("evidence", "Evidence")]:
                    if r.get(key):
                        out.append(f"- **{label}:** {r[key]}")
                out.append("")

    controls = card.get("controls_checked") or []
    if controls:
        out.append("## Controls checked")
        out.append("")
        out.append("| Control | Design | Implementation | Effectiveness | Notes |")
        out.append("|---|---|---|---|---|")
        for c in controls:
            out.append(f"| {text(c.get('id'))} | {text(c.get('design'))} | {text(c.get('implementation'))} | "
                       f"{text(c.get('effectiveness'))} | {text(c.get('notes'))} |")
        out.append("")

    safeguards = verdict.get("safeguards") or []
    if safeguards:
        out.append("## Safeguards needed")
        out.extend(f"- {s}" for s in safeguards)
        out.append("")

    monitoring = card.get("monitoring") or {}
    out.append("## Monitoring")
    out.append(f"- **Next review:** {text(monitoring.get('next_review'))}")
    out.append(f"- **Re-test after:** {text(monitoring.get('re_test_after'))}")
    out.append("")

    sources = card.get("sources") or []
    if sources:
        out.append("## Sources")
        out.extend(f"- {s}" for s in sources)
        out.append("")

    if not card.get("publish_consent"):
        out.append("> This card is not marked for publication. Share it only inside your organization.")

    return "\n".join(out)


def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: python tools/risk_card_report.py path/to/card.yaml")
    with open(sys.argv[1], encoding="utf-8") as f:
        card = yaml.safe_load(f)
    print(report(card))


if __name__ == "__main__":
    main()
