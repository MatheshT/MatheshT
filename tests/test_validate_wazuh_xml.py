import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / 'scripts'))

import validate_wazuh_xml


class TestValidateWazuhXml(unittest.TestCase):
    def test_repo_wazuh_rules_are_valid(self):
        xml_path = REPO_ROOT / 'docs' / 'detection-engineering' / 'wazuh_custom_detection_rules.xml'
        ok, errors = validate_wazuh_xml.validate_wazuh_xml(xml_path.read_text(encoding='utf-8'))
        self.assertTrue(ok, msg=errors)
        self.assertEqual(errors, [])

    def test_rejects_missing_trailing_comma_and_bad_rule(self):
        bad_xml = """<group name="windows,sysmon">
  <rule id="500" level="99">
  </rule>
</group>"""
        ok, errors = validate_wazuh_xml.validate_wazuh_xml(bad_xml)
        self.assertFalse(ok)
        joined = '\n'.join(errors)
        self.assertIn('trailing comma', joined)
        self.assertIn('100000-120000', joined)
        self.assertIn('invalid level', joined)
        self.assertIn('<description>', joined)

    def test_rejects_malformed_xml(self):
        ok, errors = validate_wazuh_xml.validate_wazuh_xml('<group><rule></group>')
        self.assertFalse(ok)
        self.assertIn('XML parse error', errors[0])


if __name__ == '__main__':
    unittest.main()
