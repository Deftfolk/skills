import importlib.util
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest
import unittest.mock

ROOT = Path(__file__).resolve().parents[1]
PICK = ROOT / "tools/pick.py"
spec = importlib.util.spec_from_file_location("pick", PICK)
pick = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pick)


def run_pick(*args):
    return subprocess.run([sys.executable, "-B", str(PICK), *args], capture_output=True)


class Integration(unittest.TestCase):
    def test_index(self):
        paths = set()
        files = set()
        readme = (ROOT / "README.md").read_text()
        for link in re.findall(r'\]\(([^)]+)\)', readme):
            if not link.startswith(("https:", "#")):
                self.assertTrue((ROOT / link).is_file(), link)
        for key, item in pick.MAP["routes"].items():
            f = pick.FILES[key]
            files.add(f)
            self.assertIn(str(f.relative_to(ROOT)), readme)
            self.assertTrue(item["roles"] and set(item["roles"]) <= set(pick.ROLES))
            text = f.read_text()
            self.assertTrue(text.startswith("---\nname: df-" + key + "\ndescription: Use when "))
            self.assertLess(len(text.encode()), 3500)
            self.assertEqual(re.findall("^## (.*)$", text, re.M)[-1], "Check before you hand off")
            for ref in item["sources"] + item["tests"]:
                paths.add(ref)
                self.assertFalse(Path(ref).is_absolute() or ".." in Path(ref).parts)
                self.assertIn(Path(ref).name, text)
        self.assertEqual(paths, set(pick.MAP["sha256"]))
        self.assertEqual(files, set((ROOT / "integrations").rglob("SKILL.md")))
        self.assertEqual(len(pick.FILES), len({f.parent.name for f in pick.FILES.values()}))

    def test_select(self):
        r = run_pick("holmesgpt", "holmesgpt")
        self.assertEqual(r.returncode, 0)
        self.assertEqual(r.stdout, pick.FILES["holmesgpt"].read_bytes())
        for key in ["../outside", "does-not-exist"]:
            self.assertNotEqual(run_pick(key).returncode, 0)

    def test_plugin(self):
        with tempfile.TemporaryDirectory() as dest:
            with unittest.mock.patch.dict("os.environ", {"TMPDIR": dest}):
                r = run_pick("mattermost-thread", "df-triage-impact", "--plugin")
            self.assertEqual(r.returncode, 0, r.stderr)
            folder = Path(r.stdout.decode().strip()).resolve()
            self.assertTrue(folder.is_relative_to(Path(dest).resolve()))
            self.assertEqual(json.loads((folder / ".claude-plugin/plugin.json").read_text())["name"], "deftfolk")
            selected = {p.parent.name: p.read_bytes() for p in (folder / "skills").glob("*/SKILL.md")}
            self.assertEqual(selected, {pick.FILES[k].parent.name: pick.FILES[k].read_bytes()
                                        for k in ["mattermost-thread", "df-triage-impact"]})

    def test_drift_blocks_export(self):
        with tempfile.TemporaryDirectory() as dest:
            f = Path(dest) / pick.MAP["routes"]["holmesgpt"]["sources"][0]
            f.parent.mkdir(parents=True)
            f.write_text("synthetic private content")
            r = run_pick("holmesgpt", "--repo", dest, "--plugin")
            self.assertEqual(r.returncode, 1)
            self.assertEqual(r.stdout, b"")
            self.assertIn(b"changed:", r.stderr)
            self.assertIn(b"missing or indirect:", r.stderr)
            self.assertNotIn(b"private content", r.stderr)
