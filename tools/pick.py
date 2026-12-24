"""Select reviewed Markdown. No model calls, network, shell or repository edits."""
import argparse
import hashlib
import json
from pathlib import Path
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
MAP = json.loads((ROOT / "routes.json").read_text())
ROLES = json.loads((ROOT / "personas.json").read_text())
FILES = {key: ROOT / "integrations" / ("df-" + key) / "SKILL.md" for key in MAP["routes"]}
for role, record in ROLES.items():
    for name in record["skills"]:
        if name in FILES:
            raise ValueError("Ambiguous selection")
        FILES[name] = ROOT / "skills" / role / name / "SKILL.md"


def drift(repo, keys):
    paths = set()
    for key in keys:
        if key in MAP["routes"]:
            route = MAP["routes"][key]
            paths.update(route["sources"] + route["tests"])
    root = repo.resolve(strict=True)
    for path in sorted(paths):
        f = root / path
        if not f.is_file() or f.resolve() != f:
            yield "missing or indirect: " + path
        elif hashlib.sha256(f.read_bytes()).hexdigest() != MAP["sha256"][path]:
            yield "changed: " + path


def plugin(files):
    # A private fresh directory avoids modifying the user's project or global settings.
    out = Path(tempfile.mkdtemp(prefix="deftfolk-"))
    (out / ".claude-plugin").mkdir()
    manifest = {"name": "deftfolk", "description": "Selected Deftfolk task instructions"}
    (out / ".claude-plugin/plugin.json").write_text(json.dumps(manifest), encoding="utf-8")
    for name, data in files.items():
        folder = out / "skills" / name
        folder.mkdir(parents=True)
        (folder / "SKILL.md").write_bytes(data)
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("keys", nargs="*", help="integration alias or full persona skill name")
    parser.add_argument("--repo", type=Path, help="check mapped files against this Deftfolk checkout")
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--plugin", action="store_true", help="emit a temporary Claude Code plugin path")
    modes.add_argument("--check-all", action="store_true", help="check every mapped source and test")
    modes.add_argument("--list", action="store_true", help="list keys without loading skill bodies")
    args = parser.parse_args()
    if args.list:
        for k, r in MAP["routes"].items():
            print(k, "-", r["summary"])
        for k, r in ROLES.items():
            print(k, "-", *r["skills"])
        return 0
    if args.check_all:
        if not args.repo or args.keys:
            parser.error("--check-all requires --repo and no selection")
        args.keys = list(MAP["routes"])
    if not args.keys:
        parser.error("choose a topic with --list")
    for key in args.keys:
        if key not in FILES:
            parser.error(f"unknown key {key!r}, see --list")
    if args.repo:
        if not args.repo.is_dir():
            parser.error("--repo must point to a readable Deftfolk checkout directory")
        if not any(key in MAP["routes"] for key in args.keys):
            print("Persona skills have no mapped source files. No source check performed.", file=sys.stderr)
        try:
            changes = list(drift(args.repo, args.keys))
        except OSError as exc:
            parser.error(f"cannot inspect mapped sources ({type(exc).__name__})")
        if changes:
            print("Review against " + MAP["baseline"] + " before using these assumptions.", file=sys.stderr)
            print(*changes, sep="\n", file=sys.stderr)
            return 1
    if args.check_all:
        print(f"{len(MAP['sha256'])} mapped files match {MAP['baseline']}")
        return 0
    selected = {}
    for key in dict.fromkeys(args.keys):
        f = FILES[key]
        if f.resolve() != f or not f.is_relative_to(ROOT) or not f.is_file():
            parser.error("unexpected skill path")
        selected[f.parent.name] = f.read_bytes()
    if args.plugin:
        print(plugin(selected))
    else:
        sys.stdout.buffer.write(b"\n".join(selected.values()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
