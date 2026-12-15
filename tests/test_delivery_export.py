"""Synthetic black-box tests for the local delivery metrics exporter."""

import json
from pathlib import Path
import subprocess
import sys
import unittest


SCRIPT = (Path(__file__).resolve().parents[1] / "skills" /
          "rtly-delivery-approach-review" / "scripts" / "export_metrics.py")


def export(rows):
    return subprocess.run(
        [sys.executable, str(SCRIPT)], input="\n".join(rows),
        capture_output=True, text=True, check=False,
    )


class DeliveryExportTests(unittest.TestCase):
    def test_suppression_and_pooling(self):
        small = json.dumps(dict(approach="C", features=1))
        pair = json.dumps(dict(approach="D", features=2, corrections=0, tokens=600))
        larger = json.dumps(dict(approach="D", features=8, corrections=8))
        result = export([small] * 4 + [pair] * 4 + [larger])
        self.assertEqual(result.returncode, 0)
        self.assertEqual(json.loads(result.stdout), {
            "schema": 1,
            "groups": {"D": {"cycles": "[5,10)", "features_per_cycle": "[2,4)",
                              "corrections_per_feature": "[0.5,1)"}},
        })

    def test_no_qualifying_group(self):
        result = export(['{"approach":"C","features":1}'] * 4)
        self.assertEqual(json.loads(result.stdout)["groups"], {})

    def test_bad_input_discloses_nothing(self):
        for bad in [
            '{"approach":"C","features":1,"prompt":"private-canary"}',
            '{"approach":"C","features":1,"tokens":"private-canary"}',
            '{"approach":"private-canary","features":1}',
            '{"approach":"C","features":1,"features":1}',
            '{"approach":"C","features":true}',
            '{"approach":"D","features":1}',
            '{"approach":"C","features":1,"accepted":2}',
            '{"approach":"C","features":1,"charge_cents":-1}',
            'private-canary',
        ]:
            with self.subTest(row=bad):
                result = export(['{"approach":"C","features":1}'] * 5 + [bad])
                self.assertNotEqual(result.returncode, 0)
                self.assertEqual(result.stdout, "")
                self.assertNotIn("private-canary", result.stderr)


if __name__ == "__main__":
    unittest.main()
