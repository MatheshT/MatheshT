import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / 'scripts'))

import sigma_rule_validator


class TestSigmaRuleValidator(unittest.TestCase):
    def test_repo_sigma_rule_is_valid(self):
        rule_path = REPO_ROOT / 'docs' / 'detection-engineering' / 'sigma_rules_for_privilege_escalation.yml'
        ok, errors = sigma_rule_validator.validate_sigma_structure(rule_path.read_text(encoding='utf-8'))
        self.assertTrue(ok, msg=errors)
        self.assertEqual(errors, [])

    def test_rejects_keywords_only_in_comments(self):
        fake = "# title id status description logsource detection level\n"
        ok, errors = sigma_rule_validator.validate_sigma_structure(fake)
        self.assertFalse(ok)
        self.assertGreaterEqual(len(errors), 7)

    def test_rejects_bad_uuid_status_level_and_missing_condition(self):
        bad = """title: Bad Rule
id: not-a-uuid
status: unknown
description: Missing condition
logsource:
  product: windows
detection:
  selection:
    Image|endswith: '\\cmd.exe'
level: extreme
"""
        ok, errors = sigma_rule_validator.validate_sigma_structure(bad)
        self.assertFalse(ok)
        joined = '\n'.join(errors)
        self.assertIn("Invalid UUID", joined)
        self.assertIn("Invalid 'status'", joined)
        self.assertIn("Invalid 'level'", joined)
        self.assertIn("detection.condition", joined)


if __name__ == '__main__':
    unittest.main()
