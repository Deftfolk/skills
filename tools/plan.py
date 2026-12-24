"""Offline graph inspection. Never authorizes, starts, resumes or persists work."""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OPS = json.loads((ROOT / "operations.json").read_text())
ROLES = json.loads((ROOT / "personas.json").read_text())
NAMES = {v[0] for v in OPS["entry"].values()}


def entry(event, source, boundary):
    row = OPS["entry"].get(event)
    if not row or row[1:] != [source, boundary]:
        raise ValueError("unknown event, source or boundary")
    return row[0]


def card(name, stage=None):
    if name not in NAMES:
        raise ValueError("unknown playbook")
    spec = json.loads((ROOT / "workflows" / (name + ".json")).read_text())
    stage = spec["start"] if stage is None else stage
    if stage not in spec["stages"]:
        raise ValueError("unknown stage")
    node = spec["stages"][stage]
    result = dict(workflow=name, version=spec["version"], lead=spec["lead"], stage=stage, **node)
    if "gate" in node:
        result["proof"] = OPS["gates"][node["gate"]]
    else:
        role = ROLES[node["persona"]]
        result["operation"] = role["operation"]
        result["presence"] = role["presence"]
        result["path"] = f"skills/{node['persona']}/{node['skill']}/SKILL.md"
    return result


def transition(current, outcome):
    target = current["on"].get(outcome)
    if target is None:
        raise ValueError("outcome not allowed here")
    if target.startswith("!"):
        return {"terminal": target, "lead": current["lead"],
                "suggested_followup": OPS["returns"].get(target)}
    return card(current["workflow"], target)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workflow", choices=sorted(NAMES))
    parser.add_argument("stage", nargs="?")
    parser.add_argument("--outcome", help="preview a transition, never perform it")
    parser.add_argument("--body", action="store_true", help="include only the selected task instructions")
    args = parser.parse_args()
    try:
        selected = card(args.workflow, args.stage)
        if args.outcome:
            selected = transition(selected, args.outcome)
    except ValueError as exc:
        parser.error(str(exc))
    print(json.dumps(selected, indent=2))
    if args.body and "path" in selected:
        print((ROOT / selected["path"]).read_text(encoding="utf-8"))


if __name__ == "__main__":
    main()
