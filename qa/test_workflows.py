import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from run import ROOT, check


class WorkflowTests(unittest.TestCase):
    def test_fixtures(self):
        scripts = sorted(ROOT.glob("*/check.py"))
        self.assertGreater(len(scripts), 0)
        for script in scripts:
            base = script.parent
            with self.subTest(skill=base.name):
                self.assertTrue((base / "SKILL.md").exists())
                self.assertEqual(check(base.name, base / "pass.json")["status"], "PASS")
                self.assertEqual(check(base.name, base / "fail.json")["status"], "FAIL")

    def test_boundary(self):
        name = "deposit-confirmations"
        data = json.loads((ROOT / name / "pass.json").read_text())
        data["inputs"]["head"] += 1
        data["observed"] = {"confirmations": 6, "available_delta": 300}
        with tempfile.TemporaryDirectory() as tmp:
            sample = Path(tmp) / "case.json"
            sample.write_text(json.dumps(data))
            self.assertEqual(check(name, sample)["status"], "PASS")
            data["observed"].pop("confirmations")
            sample.write_text(json.dumps(data))
            result = subprocess.run([sys.executable, str(Path(__file__).with_name("run.py")),
                                     name, "--input", str(sample)], capture_output=True, text=True)
            self.assertEqual(result.returncode, 2)
            self.assertEqual(json.loads(result.stdout)["status"], "BLOCKED")
